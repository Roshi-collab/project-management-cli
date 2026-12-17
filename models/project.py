class Project:
    project_count = 0

    def __init__(self, title, description="", due_date=None):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

        Project.project_count += 1
        self.project_id = Project.project_count

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    # Add a task to the project
    def add_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)

    # Calculate the percentage of completed tasks
    def calculate_progress(self):
        if not self.tasks:
            return 0

        completed = sum(
            1 for task in self.tasks
            if task.status == "Completed"
        )

        return round(completed / len(self.tasks) * 100, 2)

    @classmethod
    def get_project_count(cls):
        return cls.project_count

    def __str__(self):
        return f"{self.project_id}. {self.title}"