from models.user import User
from models.project import Project
from models.task import Task

from utils.helpers import find_by_id
from utils.validation import (
    validate_text,
    validate_email,
    validate_due_date,
    validate_unique_user,
    validate_unique_project
)

from utils.display import (
    console,
    display_users,
    display_projects,
    display_tasks
)


# Find a user by name
def find_user(users, name):
    name = validate_text(name, "Name")

    for user in users:
        if user.name.casefold() == name.casefold():
            return user

    raise ValueError("User not found.")


# Find a project by title and optionally its owner
def find_project(projects, title, users, owner=None):
    title = validate_text(title, "Project title")

    if owner:
        user = find_user(users, owner)
        projects = user.projects

    matches = [
        project for project in projects
        if project.title.casefold() == title.casefold()
    ]

    if not matches:
        raise ValueError("Project not found.")

    if len(matches) > 1:
        raise ValueError("Multiple projects found. Specify --user.")

    return matches[0]


# Create a new user
def add_user(args, users):
    name = validate_text(args.name, "Name")
    email = validate_email(args.email)

    validate_unique_user(users, name, email)

    user = User(name, email)
    users.append(user)

    return "User added successfully."


# Update an existing user
def update_user(args, users):
    user = find_by_id(users, "user_id", args.id)

    if args.name is None and args.email is None:
        raise ValueError("Provide a name or email to update.")

    name = user.name
    email = user.email

    if args.name is not None:
        name = validate_text(args.name, "Name")

    if args.email is not None:
        email = validate_email(args.email)

    other_users = [
        item for item in users if item != user
    ]

    validate_unique_user(other_users, name, email)

    user.name = name
    user.email = email

    return "User updated successfully."


# Create a project and assign it to a user
def add_project(args, users, projects):
    user = find_user(users, args.user)

    title = validate_text(args.title, "Project title")
    due_date = validate_due_date(args.due_date)

    validate_unique_project(user, title)

    project = Project(
        title,
        args.description,
        due_date
    )

    projects.append(project)
    user.add_project(project)

    return "Project added successfully."


# Update project details
def update_project(args, users, projects):
    project = find_by_id(
        projects, "project_id", args.id
    )

    if all(value is None for value in (
        args.title, args.description, args.due_date
    )):
        raise ValueError("Provide project details to update.")

    title = project.title
    due_date = project.due_date

    if args.title is not None:
        title = validate_text(args.title, "Project title")

        for user in users:
            if project in user.projects:
                for other in user.projects:
                    if other != project and (
                        other.title.casefold() == title.casefold()
                    ):
                        raise ValueError("Project already exists.")

    if args.due_date is not None:
        due_date = validate_due_date(args.due_date)

    project.title = title
    project.due_date = due_date

    if args.description is not None:
        project.description = args.description

    return "Project updated successfully."


# Display projects belonging to a specific user
def list_projects(args, users, projects):
    if args.user:
        user = find_user(users, args.user)
        display_projects(user.projects)
    else:
        display_projects(projects)


# Search projects using a keyword
def search_projects(args, users, projects):
    keyword = validate_text(args.keyword, "Keyword")

    if args.user:
        user = find_user(users, args.user)
        results = user.search_projects(keyword)
    else:
        results = [
            project for project in projects
            if keyword.casefold() in project.title.casefold()
        ]

    display_projects(results)


# Create a task and associate it with a project
def add_task(args, users, projects, tasks):
    project = find_project(
        projects, args.project, users, args.user
    )

    title = validate_text(args.title, "Task title")
    assigned_to = None

    if args.assigned_to:
        assigned_to = find_user(users, args.assigned_to)

    task = Task(title, assigned_to)

    tasks.append(task)
    project.add_task(task)

    return "Task added successfully."


# Display tasks and filter by project or assigned user
def list_tasks(args, users, projects, tasks):
    if args.project:
        project = find_project(
            projects, args.project, users, args.user
        )
        display_tasks(project.tasks)

    elif args.user:
        user = find_user(users, args.user)

        results = [
            task for task in tasks
            if task.assigned_to == user
            or user in task.contributors
        ]

        display_tasks(results)

    else:
        display_tasks(tasks)


# Update a task's title or assigned user
def update_task(args, users, tasks):
    task = find_by_id(tasks, "task_id", args.id)

    if args.title is None and args.assigned_to is None:
        raise ValueError("Provide task details to update.")

    title = task.title
    assigned_to = task.assigned_to

    if args.title is not None:
        title = validate_text(args.title, "Task title")

    if args.assigned_to is not None:
        assigned_to = find_user(users, args.assigned_to)

    task.title = title
    task.assigned_to = assigned_to

    if assigned_to:
        task.add_contributor(assigned_to)

    return "Task updated successfully."


# Mark an existing task as complete
def complete_task(args, tasks):
    task = find_by_id(tasks, "task_id", args.id)

    if task.status == "Completed":
        raise ValueError("Task is already completed.")

    task.mark_complete()

    return "Task completed successfully."


# Allow multiple users to contribute to one task
def add_contributor(args, users, tasks):
    task = find_by_id(
        tasks, "task_id", args.task_id
    )

    user = find_user(users, args.user)

    if user in task.contributors:
        raise ValueError("User is already a contributor.")

    task.add_contributor(user)

    return "Contributor added successfully."

def link_task(args, users, projects, tasks):
    """Attach a saved task to a project while preserving its ID and status."""
    project = find_project(projects, args.project, users, args.user)
    task = find_by_id(tasks, "task_id", args.task_id)
    project.add_task(task)
    return f'Project "{project.title}" includes task {task.task_id}: {task.title}'
