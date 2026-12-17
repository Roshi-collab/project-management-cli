from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


# Find an object using its ID
def find_by_id(objects, attribute, object_id):
    for obj in objects:
        if getattr(obj, attribute) == object_id:
            return obj

    raise ValueError(f"Record with ID {object_id} not found.")


# Convert objects into dictionaries and save them
def save_objects(users, projects, tasks):
    data = {
        "users": [],
        "projects": [],
        "tasks": []
    }

    for user in users:
        data["users"].append({
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "project_ids": [
                project.project_id for project in user.projects
            ]
        })

    for project in projects:
        data["projects"].append({
            "project_id": project.project_id,
            "title": project.title,
            "description": project.description,
            "due_date": project.due_date,
            "task_ids": [
                task.task_id for task in project.tasks
            ]
        })

    for task in tasks:
        data["tasks"].append({
            "task_id": task.task_id,
            "title": task.title,
            "status": task.status,
            "assigned_to": (
                task.assigned_to.user_id
                if task.assigned_to else None
            ),
            "contributor_ids": [
                user.user_id for user in task.contributors
            ]
        })

    save_data(data)


# Recreate objects from saved JSON data
def load_objects():
    data = load_data()

    users = []
    projects = []
    tasks = []

    User.user_count = 0
    Project.project_count = 0
    Task.task_count = 0

    for record in data["users"]:
        user = User(record["name"], record["email"])
        user.user_id = record["user_id"]
        users.append(user)

    for record in data["projects"]:
        project = Project(
            record["title"],
            record["description"],
            record["due_date"]
        )

        project.project_id = record["project_id"]
        projects.append(project)

    for record in data["tasks"]:
        assigned_to = None

        if record["assigned_to"] is not None:
            assigned_to = find_by_id(
                users, "user_id", record["assigned_to"]
            )

        task = Task(record["title"], assigned_to)
        task.task_id = record["task_id"]
        task.status = record["status"]

        for user_id in record["contributor_ids"]:
            user = find_by_id(users, "user_id", user_id)
            task.add_contributor(user)

        tasks.append(task)

    # Restore the relationship between users and projects
    for user, record in zip(users, data["users"]):
        for project_id in record["project_ids"]:
            project = find_by_id(
                projects, "project_id", project_id
            )
            user.add_project(project)

    # Restore the relationship between projects and tasks
    for project, record in zip(projects, data["projects"]):
        for task_id in record["task_ids"]:
            task = find_by_id(tasks, "task_id", task_id)
            project.add_task(task)

    # Keep new IDs from conflicting with existing IDs
    User.user_count = max(
        (user.user_id for user in users), default=0
    )

    Project.project_count = max(
        (project.project_id for project in projects), default=0
    )

    Task.task_count = max(
        (task.task_id for task in tasks), default=0
    )

    return users, projects, tasks