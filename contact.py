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
        print("Contact: ", self.name, self.address, self.mobile_number)

    def update(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number

    def writing(self, target_file, name, address, mobile_number):       #check file exist or not
        with open(target_file, "w") as f:
            f.write("Contact: \n" +
                    "name: " + name + "\n" +
                    "address: " + address + "\n" +
                    "mobile_number: " + mobile_number + "\n")
