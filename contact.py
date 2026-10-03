class Contact:
    name = ""
    address = ""
    mobile_number = ""

    def __init__(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number

    def printing(self):
        print("Contact: ", self.name, self.address, self.mobile_number)

    def update(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number