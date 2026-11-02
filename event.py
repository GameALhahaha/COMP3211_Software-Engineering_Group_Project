import json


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
        with open(target_file, "a") as f:
            f.write("Event:\n" +
                    "event name: " + json.dumps(event_name) + "\n" +
                    "starting time: " + json.dumps(starting_time) + "\n" +
                    "alarm: " + json.dumps(alarm) + "\n" +
                    "description: " + json.dumps(description) + "\n\n")

    def deleting(self, target_file):
        pass