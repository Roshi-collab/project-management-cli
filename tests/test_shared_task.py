"""Check that two projects can share one saved task."""

from models.project import Project
from models.task import Task
from models.user import User
from utils import storage
from utils.helpers import load_objects, save_objects


def test_shared_task_stays_linked_after_reload(tmp_path, monkeypatch):
    """Completing a shared task updates progress in both projects."""
    monkeypatch.setattr(storage, "DATA_FILE", tmp_path / "data.json")

    owner = User("Alex")
    website = Project("Website")
    mobile = Project("Mobile")
    review = Task("Review accessibility")

    for project in (website, mobile):
        owner.add_project(project)
        project.add_task(review)

    save_objects([owner], [website, mobile], [review])
    users, projects, tasks = load_objects()

    assert len(projects) == 2
    assert len(tasks) == 1
    assert all(project.tasks[0] is tasks[0] for project in projects)

    projects[0].tasks[0].mark_complete()
    save_objects(users, projects, tasks)
    _, projects, tasks = load_objects()

    assert len(tasks) == 1
    assert all(project.calculate_progress() == 100 for project in projects)
