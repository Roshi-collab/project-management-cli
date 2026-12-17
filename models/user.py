from models.person import Person


class User(Person):
    user_count = 0

    def __init__(self, name, email=""):
        super().__init__(name, email)

        User.user_count += 1
        self.user_id = User.user_count
        self.projects = []

    # Add a project to the user
    def add_project(self, project):
        if project not in self.projects:
            self.projects.append(project)

    # Find projects by title
    def search_projects(self, keyword):
        return [
            project for project in self.projects
            if keyword.lower() in project.title.lower()
        ]

    @classmethod
    def get_user_count(cls):
        return cls.user_count

    def __str__(self):
        return f"{self.user_id}. {self.name} - {self.email}"