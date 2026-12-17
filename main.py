import logging

from utils.commands import create_parser
from utils.helpers import load_objects, save_objects
from utils.display import console, display_users

from utils.operations import (
    link_task,
    add_user,
    update_user,
    add_project,
    update_project,
    list_projects,
    search_projects,
    add_task,
    list_tasks,
    update_task,
    complete_task,
    add_contributor
)


# Record application activity for debugging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# Run the selected command
def main():
    parser = create_parser()
    args = parser.parse_args()

    try:
        users, projects, tasks = load_objects()

        message = None

        if args.command == "add-user":
            message = add_user(args, users)

        elif args.command == "list-users":
            display_users(users)

        elif args.command == "update-user":
            message = update_user(args, users)

        elif args.command == "add-project":
            message = add_project(args, users, projects)

        elif args.command == "list-projects":
            list_projects(args, users, projects)

        elif args.command == "search-projects":
            search_projects(args, users, projects)

        elif args.command == "update-project":
            message = update_project(args, users, projects)

        elif args.command == "add-task":
            message = add_task(args, users, projects, tasks)

        elif args.command == "link-task":
            message = link_task(args, users, projects, tasks)

        elif args.command == "list-tasks":
            list_tasks(args, users, projects, tasks)

        elif args.command == "update-task":
            message = update_task(args, users, tasks)

        elif args.command == "complete-task":
            message = complete_task(args, tasks)

        elif args.command == "add-contributor":
            message = add_contributor(args, users, tasks)

        if message:
            save_objects(users, projects, tasks)
            console.print(message, style="green")

        logging.info("Executed command: %s", args.command)

        return 0

    except (ValueError, OSError, KeyError, TypeError) as error:
        console.print(f"Error: {error}", style="red", markup=False)
        logging.error("%s", error)

        return 1


if __name__ == "__main__":
    raise SystemExit(main())