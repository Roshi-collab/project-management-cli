import argparse


# Define the available commands and their arguments
def create_parser():
    parser = argparse.ArgumentParser(
        description="Manage users, projects and tasks."
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    # User commands
    add_user = commands.add_parser(
        "add-user",
        help="Create a new user"
    )
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", default="")

    commands.add_parser(
        "list-users",
        help="Display all users"
    )

    update_user = commands.add_parser(
        "update-user",
        help="Update user information"
    )
    update_user.add_argument("--id", type=int, required=True)
    update_user.add_argument("--name")
    update_user.add_argument("--email")

    # Project commands
    add_project = commands.add_parser(
        "add-project",
        help="Create a project for a user"
    )
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date")

    list_projects = commands.add_parser(
        "list-projects",
        help="Display all projects or projects belonging to a user"
    )
    list_projects.add_argument("--user")

    search_projects = commands.add_parser(
        "search-projects",
        help="Search projects by title"
    )
    search_projects.add_argument("--keyword", required=True)
    search_projects.add_argument("--user")

    update_project = commands.add_parser(
        "update-project",
        help="Update project information"
    )
    update_project.add_argument("--id", type=int, required=True)
    update_project.add_argument("--title")
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    # Task commands
    add_task = commands.add_parser(
        "add-task",
        help="Add a task to a project"
    )
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument("--assigned-to")
    add_task.add_argument("--user")

    list_tasks = commands.add_parser(
        "list-tasks",
        help="Display tasks"
    )
    list_tasks.add_argument("--project")
    list_tasks.add_argument("--user")

    update_task = commands.add_parser(
        "update-task",
        help="Update task information"
    )
    update_task.add_argument("--id", type=int, required=True)
    update_task.add_argument("--title")
    update_task.add_argument("--assigned-to")

    complete_task = commands.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task.add_argument("--id", type=int, required=True)

    add_contributor = commands.add_parser(
        "add-contributor",
        help="Add a contributor to a task"
    )
    add_contributor.add_argument("--task-id", type=int, required=True)
    add_contributor.add_argument("--user", required=True)

    link = commands.add_parser(
        "link-task", help="Link an existing task to another project"
    )
    link.add_argument("--task-id", type=int, required=True, help="Existing task ID")
    link.add_argument("--project", required=True, help="Destination project title")
    link.add_argument("--user", help="Owner of the destination project")

    return parser