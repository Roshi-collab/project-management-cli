import json
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "data.json"


# Load saved application data
def load_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid data structure.")

        for key in ["users", "projects", "tasks"]:
            if not isinstance(data.get(key), list):
                raise ValueError(f"Invalid or missing {key} list.")

        return data

    except FileNotFoundError:
        return {
            "users": [],
            "projects": [],
            "tasks": []
        }

    except json.JSONDecodeError as error:
        raise ValueError("The data file contains invalid JSON.") from error

    except OSError as error:
        raise OSError("Unable to read the data file.") from error


# Save application data to the JSON file
def save_data(data):
    try:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        temporary_file = DATA_FILE.with_suffix(".tmp")

        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temporary_file.replace(DATA_FILE)

    except OSError as error:
        raise OSError("Unable to save application data.") from error