import contact, event, plainText, task

def create_new_file():
    open("myPIM.pim", "x")
    print("myPIM.pim is created\n")

def print_all(file):
    try: #error check needed
        with open(file, "r") as f:
            print(f.read() + "\n")
    except FileNotFoundError:
        print("File Not Found!", "\n")
    except Exception as e:
        print("Other errors founded", e, "\n")

dict_list = {}                                  #{"Contact_name": c}
values = list(dict_list.values())

"""
c1 = str(input())
c2 = str(input())
c3 = str(input())
c = contact.Contact(c1, c2, c3)
c.printing()
"""
"""
c1 = str(input())
c2 = str(input())
create_new_file()
c = plainText.PlainText(c1, c2)
c.writing("myPIM.pim", c.getText_name(), c.getContent())
print_all("myPIM.pim")
"""
"""
c1 = str(input())
c2 = str(input())
c3 = str(input())
create_new_file()
c = contact.Contact(c1, c2, c3)
c.writing("myPIM.pim", c.getName(), c.getAddress(), c.getMobile_number())
print_all("myPIM.pim")
"""
