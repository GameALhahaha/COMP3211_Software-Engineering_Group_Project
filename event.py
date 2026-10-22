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

    def __init__(self, event_name, starting_time, alarm, description):
        self.event_name = event_name
        self.description = description
        self.starting_time = starting_time
        self.alarm = alarm

    def printing(self):
        print("Event: ", self.event_name, self.starting_time, self.alarm, self.description, "\n")

    def update(self, event_name, starting_time, alarm, description):
        self.event_name = event_name
        self.description = description
        self.starting_time = starting_time
        self.alarm = alarm

    def writing(self, target_file, event_name, starting_time, alarm, description):
        try:  #check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            with open(target_file, "a") as f:
                f.write("Event:\n" +
                        "event name: " + event_name + "\n" +
                        "starting time: " + starting_time + "\n" +
                        "alarm: " + alarm + "\n" +
                        "description: " + description + "\n\n")
                print("writing done\n")

    def deleting(self, target_file, event_name, starting_time, alarm, description):
        try:
            with open(target_file, "r") as f:
                contents = f.read()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            dtext = (f"Event:\n"
                     f"event name: {event_name}\n"
                     f"starting time: {starting_time}\n"
                     f"alarm: {alarm}\n"
                     f"description: {description}\n\n")
            updated_content = contents.replace(dtext, "")
            with open(target_file, "w") as f:
                f.write(updated_content)
                print("deleting done\n")