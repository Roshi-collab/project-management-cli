from rich.console import Console
from rich.table import Table


console = Console()


# Display all registered users
def display_users(users):
    if not users:
        console.print("No users found.", style="yellow")
        return

    table = Table(title="Registered Users")

    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email")
    table.add_column("Projects")

    for user in users:
        table.add_row(
            str(user.user_id),
            user.name,
            user.email or "Not provided",
            str(len(user.projects))
        )

    console.print(table)


# Display projects and their progress
def display_projects(projects):
    if not projects:
        console.print("No projects found.", style="yellow")
        return

    table = Table(title="Projects")

    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Description")
    table.add_column("Due Date")
    table.add_column("Progress")

    for project in projects:
        table.add_row(
            str(project.project_id),
            project.title,
            project.description or "Not provided",
            project.due_date or "Not set",
            f"{project.calculate_progress()}%"
        )

    console.print(table)


# Display tasks and their assigned users
def display_tasks(tasks):
    if not tasks:
        console.print("No tasks found.", style="yellow")
        return

    table = Table(title="Tasks")

    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Assigned To")
    table.add_column("Contributors")

    for task in tasks:
        assigned_to = (
            task.assigned_to.name
            if task.assigned_to else "Unassigned"
        )

        contributors = ", ".join(
            user.name for user in task.contributors
        )

        table.add_row(
            str(task.task_id),
            task.title,
            task.status,
            assigned_to,
            contributors or "None"
        )

    console.print(table)