class Task:
    task_name = ""
    description = ""
    deadline = ""

    def __init__(self, task_name, description, deadline):
        self.task_name = task_name
        self.description = description
        self.deadline = deadline

    def printing(self):
        print("Task: ", self.task_name, self.description, self.deadline)

    def update(self, task_name, description, deadline):
        self.task_name = task_name
        self.description = description
        self.deadline = deadline
