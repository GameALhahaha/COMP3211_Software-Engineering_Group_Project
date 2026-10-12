class Event:
    event_name = ""
    description = ""
    starting_time = ""
    alarm = ""

    def getEvent_name(self):
        return self.event_name

    def getDescription(self):
        return self.description

    def getStarting_time(self):
        return self.starting_time

    def getAlarm(self):
        return self.alarm

    def __init__(self, event_name, description, starting_time):
        self.event_name = event_name
        self.description = description
        self.starting_time = starting_time

    def printing(self):
        print("Event: ", self.event_name, self.description, self.starting_time)

    def update(self, event_name, description, starting_time):
        self.event_name = event_name
        self.description = description
        self.starting_time = starting_time

    def writing(self, target_file, event_name, description, starting_time, alarm):
        try:  #check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
            return False
        except Exception as e:
            print("Other errors founded" , e, "\n")
            return False
        else:
            with open(target_file, "a") as f:
                f.write("Event:\n" +
                        "event name: " + event_name + "\n" +
                        "description: " + description + "\n" +
                        "starting time: " + starting_time + "\n" +
                        "alarm: " + alarm + "\n\n")
            return True