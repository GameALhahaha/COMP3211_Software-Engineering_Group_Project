import json


class Contact:
    name = ""
    address = ""
    mobile_number = ""

    def getName(self):
        return self.name

    def getAddress(self):
        return self.address

    def getMobile_number(self):
        return self.mobile_number

    def __init__(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number

    def printing(self):
        print("Contact:\n"
              "name:", self.name, "\n",
              "address:", self.address, "\n",
              "mobile number:", self.mobile_number, "\n")

    def update(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number

    def writing(self, target_file, name, address, mobile_number):
        with open(target_file, "a") as f:
            f.write("Contact:\n" +
                    "name: " + json.dumps(name) + "\n" +
                    "address: " + json.dumps(address) + "\n" +
                    "mobile number: " + json.dumps(mobile_number) + "\n\n")

    def deleting(self, target_file):
        pass 