# Project Management CLI Tool

A Python command-line application for managing users, projects
and tasks.

## Technologies

- Python 3.12
- Pipenv
- Argparse
- JSON
- Rich
- Python-dateutil
- Pytest

## Installation

Install the project dependencies:

    pipenv sync --dev
## Using the tracker

Run commands from the project directory. To see all available commands or the options for one command, run:

```bash
pipenv run python main.py --help
pipenv run python main.py add-task --help
```

### Create a user, project, and task

The following example starts with a fresh tracker. A user owns projects, and each project groups its tasks. A task can have an assignee and additional contributors.

```bash
pipenv run python main.py add-user --name "Alex" --email "alex@example.com"
pipenv run python main.py add-user --name "Roshi"
pipenv run python main.py add-project --user "Alex" --title "CLI Tool" --description "Build the team tracker" --due-date "2027-03-15"
pipenv run python main.py add-task --user "Alex" --project "CLI Tool" --title "Write help text" --assigned-to "Alex"
```

### List and search

```bash
pipenv run python main.py list-users
pipenv run python main.py list-projects --user "Alex"
pipenv run python main.py search-projects --user "Alex" --keyword "CLI"
pipenv run python main.py list-tasks --user "Alex" --project "CLI Tool"
```

### Edit records and complete work

Use the IDs shown by the list commands. On a fresh tracker, Alex, the first project, and the first task each have ID `1`. With existing data, substitute the IDs displayed on your screen.

```bash
pipenv run python main.py update-user --id 1 --email "alex.team@example.com"
pipenv run python main.py update-project --id 1 --due-date "2027-03-20"
pipenv run python main.py update-task --id 1 --title "Write command examples"
pipenv run python main.py add-contributor --task-id 1 --user "Roshi"
pipenv run python main.py complete-task --id 1
pipenv run python main.py list-projects --user "Alex"
```

Project progress is the percentage of its tasks marked complete. For example, one completed task out of two gives 50%.

## Project structure

- `main.py` reads the command and runs the requested operation.
- `models/` defines people, users, projects, and tasks.
- `utils/` contains command definitions, operations, validation, terminal display, and JSON storage.
- `data/data.json` stores records and the IDs that connect them between runs.
- `tests/` contains automated model and CLI tests.

## Running the tests

Install the development dependencies with `pipenv sync --dev`, then run:

```bash
pipenv run python -m pytest -q --cov=models --cov=utils --cov=main --cov-report=term-missing
```

The CLI tests use temporary JSON files. They check saved relationships, project progress, owner-specific searches, edits, and how the tracker handles invalid input and damaged JSON.

## Known limitations

This tracker simulates multiple users on one computer. It has no login system and is designed for one command to write to the JSON file at a time. When different users own projects with the same title, include `--user` to identify the owner.


## Share an existing task between projects

Use `list-tasks` to find the task ID. For example, if Alex owns a second
project called Mobile and the task ID is 1, run:

    pipenv run python main.py link-task --task-id 1 --project "Mobile" --user "Alex"

Alex’s CLI Tool and Mobile projects share the same task. When that task is marked complete, both projects count it as finished.
