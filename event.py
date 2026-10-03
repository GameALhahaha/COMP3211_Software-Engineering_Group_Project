class Event:
    event_name = ""
    description = ""
    starting_time = ""
    alarm = ""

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