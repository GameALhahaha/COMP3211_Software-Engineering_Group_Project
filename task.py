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

    def writing(self, target_file, task_name, description, deadline):       #check file exist or not
        with open(target_file, "w") as f:
            f.write("Task: \n" +
                    "task_name: " + task_name + "\n" +
                    "deadline: " + deadline + "\n" +
                    "description: " + description + "\n")