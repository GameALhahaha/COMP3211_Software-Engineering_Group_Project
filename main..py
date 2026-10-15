import contact, event, plainText, task
from datetime import datetime, date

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

dict_list = {}            #{"Contact_name": Contact("a","b","c")}
key_list = list(dict_list.keys())
object_list = list(dict_list.values())

def check_duplicate(name, dict_list):
    for key in dict_list:
        if dict_list[key] == name:
            print("Duplicate name, Please change the name.\n")
            return False
    return True

def create_new_contact(name, address, mobile_number):
    if check_duplicate(name, dict_list):
        dict_list.update({name: contact.Contact(name, address, mobile_number)})

def create_new_event(event_name, description, starting_time):
    if check_duplicate(event_name, dict_list):
        dict_list.update({event_name: event.Event(event_name, description, starting_time)})

def create_new_plain(text_name, content):
    if check_duplicate(text_name, dict_list):
        dict_list.update({text_name: plainText.PlainText(text_name, content)})

def create_new_task(task_name, description, deadline):
    if check_duplicate(task_name, dict_list):
        dict_list.update({task_name: task.Task(task_name, description, deadline)})

def read_file(file):
    with open(file, "r") as f:
        content = f.read()

    blocks = content.strip().split("\n\n")
    parsed_objects = []
    for block in blocks:
        obj_data = {}
        lines = block.strip().split("\n")
        #print("lines",lines)
        for line in lines:
            line = line.strip()
            #print("line",line)
            if not line:
                continue
            if ":" in line:
                key, value = line.split(":", 1)
                if value == "":
                    obj_data["Category"] = line.replace(":", "").strip()
                #print("v",value)
                else: obj_data[key.strip()] = value.strip()
            else:
                print("Error!")
                return
                #obj_data["Category"] = line.replace(":", "").strip()

        parsed_objects.append(obj_data)
        #del blocks
        #del lines
        #del obj_data
    #[{'Category': 'Contact', 'name': 'Bob', 'address': 'hk', 'mobile number': '12345678'}] a list of dict

    for dict in parsed_objects:
        dlist = list(dict.values())     #[Contact, Bob, hk, 12345678]
        first_value = dlist[0]
        match first_value:
            case "Contact":
                create_new_contact(dlist[1], dlist[2], dlist[3])
            case "Event":
                create_new_event(dlist[1], dlist[2], dlist[3], dlist[4])
            case "PlainText":
                create_new_plain(dlist[1], dlist[2])
            case "Task":
                create_new_task(dlist[1], dlist[2], dlist[3])
            case _:
                print("Fail to match!\n","Please use other files!\n")
                return

read_file("sample.pim")
for x in dict_list.items():
    print(x)
for x in dict_list.values():
    x.printing()
print_all("sample.pim")

#search and compare date
# Suppose this came from your file parser:
deadline_str = "12/10/2026"
# 1. Convert string to a date object (format: Day/Month/Year -> %d/%m/%Y)
deadline_date = datetime.strptime(deadline_str, "%d/%m/%Y").date()
# 2. Get today's date
today = date.today()
# 3. Compare them
if deadline_date < today:
    print("This task is overdue!")
elif deadline_date == today:
    print("The deadline is today!")
else:
    print("The task is upcoming.")



"""
create_new_contact("Andy", "hk", "114514")
dict_list["Andy"].printing()
"""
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
