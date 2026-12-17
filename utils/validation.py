import re
from dateutil.parser import isoparse


# Ensure required fields contain meaningful text
def validate_text(value, field_name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} cannot be empty.")

    return value.strip()


# Check whether an email address has a valid format
def validate_email(email):
    if email == "":
        return email

    email = validate_text(email, "Email")

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.fullmatch(pattern, email):
        raise ValueError("Invalid email address.")

    return email


# Validate the project deadline
def validate_due_date(due_date):
    if due_date is None:
        return None

    if not isinstance(due_date, str):
        raise ValueError("Date must be a string.")

    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", due_date):
        raise ValueError("Use YYYY-MM-DD format.")

    try:
        parsed_date = isoparse(due_date)
        return parsed_date.date().isoformat()

    except ValueError:
        raise ValueError("Invalid calendar date.")


# Prevent duplicate users
def validate_unique_user(users, name, email):
    for user in users:
        if user.name.casefold() == name.strip().casefold():
            raise ValueError("A user with this name already exists.")

        if email and user.email.casefold() == email.strip().casefold():
            raise ValueError("This email is already registered.")

    return True


# Prevent duplicate project titles for the same user
def validate_unique_project(user, title):
    for project in user.projects:
        if project.title.casefold() == title.strip().casefold():
            raise ValueError("This project already exists.")

    return True