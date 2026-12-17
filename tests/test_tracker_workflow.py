"""Check the project models, CLI commands, validation, and JSON storage."""

import sys

import pytest

from main import main
from models.project import Project
from models.task import Task
from models.user import User
from utils import storage
from utils.helpers import load_objects


@pytest.fixture
def run_cli(tmp_path, monkeypatch):
    """Run a CLI command using a temporary data file for each test."""
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "data.json")

    def run(*arguments):
        monkeypatch.setattr(sys, "argv", ["main.py", *arguments])
        return main()

    return run


def test_project_progress():
    """Progress reflects the number of completed tasks."""
    project = Project("Website")
    homepage = Task("Design homepage")
    navigation = Task("Build navigation")

    assert project.calculate_progress() == 0
    project.add_task(homepage)
    project.add_task(navigation)
    homepage.mark_complete()
    assert project.calculate_progress() == 50
    navigation.mark_complete()
    assert project.calculate_progress() == 100


def test_user_project_search():
    """A user can find their project using part of its title."""
    user = User("Roshi")
    website = Project("Website Development")
    user.add_project(website)
    user.add_project(Project("Shop"))

    assert user.search_projects("WEB") == [website]
    assert user.search_projects("missing") == []


def test_cli_saves_relationships_and_completion(run_cli):
    """Separate CLI calls rebuild the same owner, tasks, and contributors."""
    assert run_cli("add-user", "--name", "Roshi") == 0
    assert run_cli("add-user", "--name", "Rahma") == 0
    assert run_cli("add-project", "--user", "Roshi", "--title", "Website") == 0
    assert run_cli("add-task", "--project", "Website", "--title", "Design",
                   "--assigned-to", "Roshi") == 0
    assert run_cli("add-task", "--project", "Website", "--title", "Build") == 0

    _, _, tasks = load_objects()
    design_id = str(next(task.task_id for task in tasks if task.title == "Design"))
    assert run_cli("add-contributor", "--task-id", design_id, "--user", "Rahma") == 0
    assert run_cli("complete-task", "--id", design_id) == 0

    users, projects, tasks = load_objects()
    roshi = next(user for user in users if user.name == "Roshi")
    design = next(task for task in tasks if task.title == "Design")
    assert roshi.projects == projects
    assert {task.title for task in projects[0].tasks} == {"Design", "Build"}
    assert design.assigned_to is roshi
    assert {person.name for person in design.contributors} == {"Roshi", "Rahma"}
    assert design.status == "Completed"
    assert projects[0].calculate_progress() == 50


def test_cli_search_respects_owner(run_cli, capsys):
    """Searching by owner excludes another user's matching project."""
    for name, title in [("Roshi", "Website"), ("Rahma", "Webshop")]:
        assert run_cli("add-user", "--name", name) == 0
        assert run_cli("add-project", "--user", name, "--title", title) == 0

    capsys.readouterr()
    assert run_cli("search-projects", "--keyword", "web", "--user", "Roshi") == 0
    output = capsys.readouterr().out
    assert "Website" in output
    assert "Webshop" not in output


def test_invalid_date_leaves_saved_projects_unchanged(run_cli):
    """An impossible calendar date cannot create a project."""
    assert run_cli("add-user", "--name", "Roshi") == 0
    before = storage.load_data()
    assert run_cli("add-project", "--user", "Roshi", "--title", "Website",
                   "--due-date", "2027-02-30") != 0
    assert storage.load_data() == before


def test_malformed_json_is_preserved(run_cli):
    """A failed command leaves a damaged file available for recovery."""
    storage.DATA_FILE.write_text("{broken", encoding="utf-8")
    assert run_cli("add-user", "--name", "Roshi") != 0
    assert storage.DATA_FILE.read_text(encoding="utf-8") == "{broken"
