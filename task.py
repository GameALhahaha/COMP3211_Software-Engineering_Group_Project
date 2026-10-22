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
        try:  # check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            with open(target_file, "a") as f:
                f.write("Task:\n" +
                        "task name: " + task_name + "\n" +
                        "deadline: " + deadline + "\n" +
                        "description: " + description + "\n\n")
                print("writing done\n")

    def deleting(self, target_file, task_name, deadline, description):
        try:  # check file exist or not
            with open(target_file, "r") as f:
                content = f.read()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded: " , e, "\n")
        else:
            dtext = (f"Task:\n"
                     f"task name: {task_name}\n"
                     f"deadline: {deadline}\n"
                     f"description: {description}\n\n")
            updated_content = content.replace(dtext, "")
            with open(target_file, "w") as f:
                f.write(updated_content)
                print("deleting done\n")