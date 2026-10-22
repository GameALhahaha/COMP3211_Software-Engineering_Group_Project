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
        print("Contact:", "\n"
              "name:", self.name,"\n",
              "address:", self.address, "\n",
              "mobile number:", self.mobile_number, "\n")
        #print("Contact:\n", self.name, self.address, self.mobile_number)

    def update(self, name, address, mobile_number):
        self.name = name
        self.address = address
        self.mobile_number = mobile_number

    def writing(self, target_file, name, address, mobile_number):
        try:  # check file exist or not
            with open(target_file, "r") as f:
                f.close()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            with open(target_file, "a") as f:
                f.write("Contact:\n" +
                        "name: " + name + "\n" +
                        "address: " + address + "\n" +
                        "mobile number: " + mobile_number + "\n\n")
                print("writing done\n")

    def deleting(self, target_file, name, address, mobile_number):
        try:
            with open(target_file, "r") as f:
                content = f.read()
        except FileNotFoundError:
            print("File Not Found!", "\n")
        except Exception as e:
            print("Other errors founded" , e, "\n")
        else:
            dtext = (f"Contact:\n"
                     f"name:: {name}\n"
                     f"address:: {address}\n"
                     f"mobile number: {mobile_number}\n")
            updated_content = content.replace(dtext, "")
            with open(target_file, "w") as f:
                f.write(updated_content)
                print("deleting done\n")