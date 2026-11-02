import json


class Task:
    task_name = ""
    description = ""
    deadline = ""

    def getTask_name(self):
        return self.task_name

    def getDescription(self):
        return self.description

    def getDeadline(self):
        return self.deadline

    def __init__(self, task_name, deadline, description):
        self.task_name = task_name
        self.description = description
        self.deadline = deadline

    def printing(self):
        print("Task: ", self.task_name, self.deadline, self.description, "\n")

    def update(self, task_name, deadline, description):
        self.task_name = task_name
        self.description = description
        self.deadline = deadline

    def writing(self, target_file, task_name, deadline, description):
        with open(target_file, "a") as f:
            f.write("Task:\n" +
                    "task name: " + json.dumps(task_name) + "\n" +
                    "deadline: " + json.dumps(deadline) + "\n" +
                    "description: " + json.dumps(description) + "\n\n")

    def deleting(self, target_file):
        pass