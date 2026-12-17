class Task:
    task_count = 0

    def __init__(self, title, assigned_to=None):
        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to
        self.contributors = []

        Task.task_count += 1
        self.task_id = Task.task_count

        if assigned_to is not None:
            self.add_contributor(assigned_to)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    # Mark the task as completed
    def mark_complete(self):
        self.status = "Completed"

    # Allow multiple users to contribute to a task
    def add_contributor(self, user):
        if user not in self.contributors:
            self.contributors.append(user)

    @classmethod
    def get_task_count(cls):
        return cls.task_count

    def __str__(self):
        return f"{self.task_id}. {self.title} - {self.status}"