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

dict_list = {}            #{"Contact_name": Contact("a","b","c")}
key_list = list(dict_list.keys())
record_list = list(dict_list.values())

def create_new_contact(name, address, mobile_number):
    dict_list.update({name: contact.Contact(name, address, mobile_number)})

def create_new_event(event_name, description, starting_time):
    dict_list.update({event_name: event.Event(event_name, description, starting_time)})

def create_new_plain(text_name, content):
    dict_list.update({text_name: plainText.PlainText(text_name, content)})

def create_new_task(task_name, description, deadline):
    dict_list.update({task_name: task.Task(task_name, description, deadline)})

def read_file(file):
    with open(file, "r") as f:
        content = f.read()

    blocks = content.strip().split("\n\n")
    parsed_objects = []
    for block in blocks:
        obj_data = {}
        lines = block.strip().split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if ":" in line:
                key, value = line.split(":", 1)
                obj_data[key.strip()] = value.strip()
            else:
                obj_data["Category"] = line.replace(":", "").strip()

        parsed_objects.append(obj_data)

        del blocks
        del lines
        del obj_data

    #[{'Category': 'Contact', 'name': 'Bob', 'address': 'hk', 'mobile number': '12345678'}] a list of dict

    for dict in parsed_objects:
        temp_list = list(dict.values())     #[Contact, Bob, hk, 12345678]
        first_value = [0]
        match first_value:
            case "Contact":
                create_new_contact(list[1], list[2], list[3])
            case "Event":
                create_new_event(list[1], list[2], list[3], llist[4])
            case "PlainText":
                create_new_plain(list[1], list[2])
            case "Task":
                create_new_task(list[1], list[2], llist[3])
            case _:
                print("Fail to match!\n","Please use other files!\n")
                return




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
