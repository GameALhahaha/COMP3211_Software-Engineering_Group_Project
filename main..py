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

create_new_contact("Andy", "hk", "114514")
dict_list["Andy"].printing()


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
