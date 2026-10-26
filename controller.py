import contact, event, plainText, task
from datetime import datetime, date

from contact import Contact
from event import Event
from task import Task


def create_new_file():
    open("myPIM.pim", "x")
    print("myPIM.pim is created\n")

def print_all(file):
    try: #error check needed
        with open(file, "r") as f:
            print("result:\n")
            print(f.read() + "\n")
    except FileNotFoundError:
        print("File Not Found!", "\n")
    except Exception as e:
        print("Other errors founded", e, "\n")

def print_target(target, dlist):
    for x, y in dlist.items():
        if x == target:
            print("result:\n")
            y.printing()
            return
        else:
            print("no such record\n")

dict_list = {}            #{"Contact_name": Contact("a","b","c")}
key_list = list(dict_list.keys())
object_list = list(dict_list.values())
target_file = "sample.pim"

def check_duplicate(name, dict_list1):
    for key in dict_list1:
        if dict_list1[key] == name:
            print("Duplicate name, Please change the name.\n")
            return False
    return True

def create_contact(name, address, mobile_number):
    if check_duplicate(name, dict_list):
        dict_list.update({name: contact.Contact(name, address, mobile_number)})
    else:
        print("fail to create new contact\n")
def create_new_contact(name, address, mobile_number):
    if check_duplicate(name, dict_list):
        dict_list.update({name: contact.Contact(name, address, mobile_number)})
        dict_list[name].writing(target_file, name, address, mobile_number)
        print("new contact created\n")
    else:
        print("fail to create new contact\n")

def create_event(event_name, starting_time, alarm, description):
    if check_duplicate(event_name, dict_list):
        dict_list.update({event_name: event.Event(event_name, starting_time, alarm, description)})
    else:
        print("fail to create new event\n")
def create_new_event(event_name, starting_time, alarm, description):
    if check_duplicate(event_name, dict_list):
        dict_list.update({event_name: event.Event(event_name, starting_time, alarm, description)})
        dict_list[event_name].writing(target_file, event_name, starting_time, alarm, description)
        print("new event created\n")
    else:
        print("fail to create new event\n")

def create_plain(text_name, content):
    if check_duplicate(text_name, dict_list):
        dict_list.update({text_name: plainText.PlainText(text_name, content)})
    else:
        print("fail to create new plaintext\n")
def create_new_plain(text_name, content):
    if check_duplicate(text_name, dict_list):
        dict_list.update({text_name: plainText.PlainText(text_name, content)})
        dict_list[text_name].writing(target_file, text_name, content)
        print("new plaintext created\n")
    else:
        print("fail to create new plaintext\n")

def create_task(task_name, deadline, description,):
    if check_duplicate(task_name, dict_list):
        dict_list.update({task_name: task.Task(task_name, deadline, description)})
    else:
        print("fail to create new task\n")
def create_new_task(task_name, deadline, description):
    if check_duplicate(task_name, dict_list):
        dict_list.update({task_name: task.Task(task_name, deadline, description)})
        dict_list[task_name].writing(target_file, task_name, deadline, description)
        print("new task created\n")
    else:
        print("fail to create new task\n")

def read_file(file):
    with open(file, "r") as f:
        content = f.read()
    if content == "":
        print("empty file!")
        return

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
                create_contact(dlist[1], dlist[2], dlist[3])
            case "Event":
                create_event(dlist[1], dlist[2], dlist[3], dlist[4])
            case "PlainText":
                create_plain(dlist[1], dlist[2])
            case "Task":
                create_task(dlist[1], dlist[2], dlist[3])
            case _:
                print("Fail to match!\n","Please use other files!\n")
                return

def searching(target, dlist):   ######since may need to search few times, need y.printing() after all searching######
    for x, y in dlist.items():
        if target == x:
            found = True
        elif isinstance(y, contact.Contact):
            found = target == y.getAddress() or target == y.getMobile_number()
        elif isinstance(y, event.Event):
            found = target in (y.getDescription() or "")
        elif isinstance(y, plainText.PlainText):
            found = target in (y.getContent() or "")
        elif isinstance(y, task.Task):
            found = target in (y.getDescription() or "")
        else:
            found = False

        if found:
            print("target found:")
            y.printing()
            return

    print("target not found!\n")

def date_search(operator, date_str, dlist):
    # search and compare date
    #deadline_str = "12/10/2026"
    for y in dlist.values():
        if isinstance(y, Task):
            dlist_date = datetime.strptime(y.getDeadline(), "%d/%m/%Y").date()
            # 1. Convert string to a date object (format: Day/Month/Year -> %d/%m/%Y)
            deadline_date = datetime.strptime(date_str, "%d/%m/%Y").date()
            #today = date.today()
            match operator:
                case "<":
                    if deadline_date < dlist_date:
                        print("These tasks are overdue!")
                        y.printing()
                    else:
                        print("No record found\n")
                    return
                case "=":
                    if deadline_date == dlist_date:
                        print("The deadline is today!")
                        y.printing()
                    else:
                        print("No record found\n")
                    return
                case ">":
                    if deadline_date > dlist_date:
                        print("These tasks are upcoming.")
                        y.printing()
                    else:
                        print("No record found\n")
                    return
                case _:
                    print("Wrong operator\n")
                    return

        else:
            if isinstance(y, Event):
                dlist_date = datetime.strptime(y.getStarting_time(), "%d/%m/%Y").date()
                # 1. Convert string to a date object (format: Day/Month/Year -> %d/%m/%Y)
                deadline_date = datetime.strptime(date_str, "%d/%m/%Y").date()
                # today = date.today()
                match operator:
                    case "<":
                        if deadline_date < dlist_date:
                            print("This task is overdue!")
                            y.printing()
                        else:
                            print("No record found\n")
                        return
                    case "=":
                        if deadline_date == dlist_date:
                            print("The deadline is today!")
                            y.printing()
                        else:
                            print("No record found\n")
                        return
                    case ">":
                        if deadline_date > dlist_date:
                            print("The task is upcoming.")
                            y.printing()
                        else:
                            print("No record found\n")
                        return
                    case _:
                        print("wrong operator\n")
                        return
            else:
                print("No Task or Event record in the file\n")
                return

def delete_target(target): ######need to create an error class to handle error from this function and class deleting()
    try:
        for x, y in dict_list.items():
            if x == target:
                y.deleting(target_file)
                dict_list.pop(target)
                return
        print("no such record\n")

    except Exception as e:
        print("errors found", e,"\n")

def command_handler(token):
    if not token:
        print("Empty command!\n")
        return

    def _need(n, usage):
        if len(token) < n:
            print(f"wrong command!\nplease follow this structure : {usage}\n")
            return False
        return True

    try:
        match token[0]:
            case "create":
                if not _need(2, "create <task|event|text|contact> ..."):
                    return
                if token[1] == "task":
                    if _need(5, "create task <name> <desc> <date>"):
                        create_new_task(token[2], token[3], token[4])
                    return
                elif token[1] == "event":
                    if _need(6, "create event <name> <desc> <date> <location>"):
                        create_new_event(token[2], token[3], token[4], token[5])
                    return
                elif token[1] == "text":
                    if _need(4, "create text <name> <content>"):
                        create_new_plain(token[2], token[3])
                    return
                elif token[1] == "contact":
                    if _need(5, "create contact <name> <address> <mobile>"):
                        create_new_contact(token[2], token[3], token[4])
                    return
                return

            case "search":
                if _need(2, "search <target>"):
                    searching(token[1], dict_list)
                return

            case "print":
                if not _need(2, "print <all|target>"):
                    return
                if token[1] == "all":
                    print_all(target_file)
                else:
                    print_target(token[1], dict_list)
                return

            case "delete":
                if _need(2, "delete <target>"):
                    delete_target(token[1])
                return

            case "update":
                if not _need(3, "update <task|event|text|contact> <target> ..."):
                    return
                if token[1] == "task":
                    if _need(6, "update task <name> <new name> <new desc> <new date>"):
                        delete_target(token[2])
                        create_new_task(token[3], token[4], token[5])
                        print("new task update\n")
                    return
                elif token[1] == "event":
                    if _need(7, "update event <name> <new name> <new desc> <new date> <new location>"):
                        delete_target(token[2])
                        create_new_event(token[3], token[4], token[5], token[6])
                        print("new event update\n")
                    return
                elif token[1] == "text":
                    if _need(5, "update text <name> <new name> <new content>"):
                        delete_target(token[2])
                        create_new_plain(token[3], token[4])
                        print("new text update\n")
                    return
                elif token[1] == "contact":
                    if _need(6, "update contact <name> <new name> <new address> <new mobile>"):
                        delete_target(token[2])
                        create_new_contact(token[3], token[4], token[5])
                        print("new contact update\n")
                    return
                return

            case "load":
                if  _need(2, "load <target file>"):
                    read_file(token[1])
                return
            case _:
                print("wrong command!\n")
                return

    except Exception as e:
        print("Errors found", e, "\n")
        return

#c1 = str(input())
#c2 = str(input())
#c3 = str(input())
#c = task.Task(c1, c2, c3)
#c.writing("sample.pim", c.getTask_name(), c.getDeadline(), c.getDescription(),)
#create_new_task(c.getTask_name(), c.getDeadline(), c.getDescription())
read_file(target_file)
#print_all(target_file)
#date_search("<", "20/10/2026", dict_list) ###why bug###
#searching("11111", dict_list)
#ii = input()
#c.deleting(target_file, c1, c2, c3)
command_handler(["search","11111"])
command_handler(["search", "22222"])
command_handler(["delete", "ccccc"])
command_handler(["delete", "t1"])


######################test#########################
"""
read_file("sample.pim")
for x in dict_list.items():
    print(x)
for x in dict_list.values():
    x.printing()
print_all("sample.pim")
"""




"""
c1 = str(input())
c2 = str(input())
c3 = str(input())
c = contact.Contact(c1, c2, c3)
c.writing("sample.pim", c.getName(), c.getAddress(), c.getMobile_number())
print_all("sample.pim")
"""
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
