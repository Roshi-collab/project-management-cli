"""Verify that edits persist and that list commands display the saved records."""

import sys

import pytest

from main import main
from utils import storage
from utils.helpers import load_objects


@pytest.fixture
def run_cli(tmp_path, monkeypatch):
    """Give each test its own JSON file and run commands against it."""
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "data.json")

    def run(*arguments):
        monkeypatch.setattr(sys, "argv", ["main.py", *arguments])
        return main()

    return run


def test_edit_user_project_and_task(run_cli):
    """Edit linked records, reload them, and check their values and relationships."""
    assert run_cli("add-user", "--name", "Roshi") == 0
    assert run_cli("add-user", "--name", "Rahma") == 0
    assert run_cli("add-project", "--user", "Roshi", "--title", "Website") == 0
    assert run_cli("add-task", "--project", "Website", "--title", "Design",
                   "--assigned-to", "Roshi") == 0

    users, projects, tasks = load_objects()
    owner_id = next(user.user_id for user in users if user.name == "Roshi")
    project_id = projects[0].project_id
    task_id = tasks[0].task_id

    assert run_cli("update-user", "--id", str(owner_id),
                   "--name", "Roshi Ahmed", "--email", "roshi@example.com") == 0
    assert run_cli("update-project", "--id", str(project_id),
                   "--title", "Portfolio", "--description", "Personal website",
                   "--due-date", "2027-03-15") == 0
    assert run_cli("update-task", "--id", str(task_id),
                   "--title", "Design homepage", "--assigned-to", "Rahma") == 0

    users, projects, tasks = load_objects()
    owner = next(user for user in users if user.user_id == owner_id)
    project = projects[0]
    task = tasks[0]

    assert (owner.name, owner.email) == ("Roshi Ahmed", "roshi@example.com")
    assert owner.projects == [project]
    assert project.project_id == project_id
    assert project.title == "Portfolio"
    assert project.description == "Personal website"
    assert project.due_date == "2027-03-15"
    assert project.tasks == [task]
    assert task.task_id == task_id
    assert task.title == "Design homepage"
    assert task.assigned_to.name == "Rahma"


def test_list_commands_display_saved_records(run_cli, capsys):
    """Read each command's output separately from the setup messages."""
    assert run_cli("add-user", "--name", "Roshi") == 0
    assert run_cli("add-project", "--user", "Roshi", "--title", "Portfolio") == 0
    assert run_cli("add-task", "--project", "Portfolio", "--title", "Sketch") == 0
    capsys.readouterr()

    assert run_cli("list-users") == 0
    assert "Roshi" in capsys.readouterr().out

    assert run_cli("list-projects", "--user", "Roshi") == 0
    assert "Portfolio" in capsys.readouterr().out

    assert run_cli("list-tasks", "--project", "Portfolio") == 0
    assert "Sketch" in capsys.readouterr().out


def test_duplicate_user_preserves_saved_data(run_cli):
    """A second spelling of the same username cannot create another record."""
    assert run_cli("add-user", "--name", "Roshi") == 0
    before = storage.load_data()

    assert run_cli("add-user", "--name", "roshi") != 0
    assert storage.load_data() == before


def test_link_task_command_shares_one_saved_task(run_cli):
    """Linking twice keeps one task that both projects can complete together."""
    assert run_cli("add-user", "--name", "Alex") == 0
    for title in ("Website", "Mobile"):
        assert run_cli("add-project", "--user", "Alex", "--title", title) == 0
    assert run_cli("add-task", "--project", "Website", "--title", "Review") == 0

    _, _, tasks = load_objects()
    task_id = str(tasks[0].task_id)
    for _ in range(2):
        assert run_cli("link-task", "--task-id", task_id,
                       "--project", "Mobile", "--user", "Alex") == 0

    assert run_cli("complete-task", "--id", task_id) == 0
    _, projects, tasks = load_objects()
    assert len(tasks) == 1
    assert len(projects) == 2
    assert all(project.tasks == [tasks[0]] for project in projects)
    assert all(project.calculate_progress() == 100 for project in projects)


def test_link_task_rejects_unknown_id(run_cli):
    """An unknown task ID leaves the saved project unchanged."""
    assert run_cli("add-user", "--name", "Alex") == 0
    assert run_cli("add-project", "--user", "Alex", "--title", "Mobile") == 0
    before = storage.load_data()
    assert run_cli("link-task", "--task-id", "999", "--project", "Mobile") != 0
    assert storage.load_data() == before
