import contact, event, plainText, task
from datetime import datetime, date
import sys
from pathlib import Path

from contact import Contact
from event import Event
from task import Task
from plainText import PlainText

def create_new_file():
    open("myPIM.pim", "x")
    print("myPIM.pim is created\n")

def print_all(file):
    try:
        with open(file, "r") as f:
            print("result:\n")
            print(f.read() + "\n")
    except FileNotFoundError:
        print("File Not Found!\n")
    except Exception as e:
        print("Other errors founded", e, "\n")

def print_target(target, dlist):
    for x, y in dlist.items():
        if x == target:
            print("result:\n")
            y.printing()
            return
    print("no such record\n")

def print_key(dlist):
    print("result:\n")
    for x in dlist.keys():
        print(x)
    print("\n")

dict_list = {}
target_file = "myPIM.pim"

def save_all_to_file():
    """Overwrites the entire file with the current dictionary state."""
    try:
        with open(target_file, "w") as f:
            pass # Clear file
        for obj in dict_list.values():
            if isinstance(obj, Contact):
                obj.writing(target_file, obj.getName(), obj.getAddress(), obj.getMobile_number())
            elif isinstance(obj, Task):
                obj.writing(target_file, obj.getTask_name(), obj.getDeadline(), obj.getDescription())
            elif isinstance(obj, Event):
                obj.writing(target_file, obj.getEvent_name(), obj.getStarting_time(), obj.getAlarm(), obj.getDescription())
            elif isinstance(obj, PlainText):
                obj.writing(target_file, obj.getText_name(), obj.getContent())
    except Exception as e:
        print("Error saving file:", e)

def check_duplicate(name, dict_list1):
    if name in dict_list1:
        print("Duplicate name, Please change the name.\n")
        return False
    return True

def create_contact(name, address, mobile_number):
    if check_duplicate(name, dict_list):
        dict_list.update({name: Contact(name, address, mobile_number)})
        return True
    return False

def create_new_contact(name, address, mobile_number):
    if create_contact(name, address, mobile_number):
        save_all_to_file()
        print("new contact created\n")

def create_event(event_name, starting_time, alarm, description):
    if check_duplicate(event_name, dict_list):
        dict_list.update({event_name: Event(event_name, starting_time, alarm, description)})
        return True
    return False

def create_new_event(event_name, starting_time, alarm, description):
    if create_event(event_name, starting_time, alarm, description):
        save_all_to_file()
        print("new event created\n")

def create_plain(text_name, content):
    if check_duplicate(text_name, dict_list):
        dict_list.update({text_name: PlainText(text_name, content)})
        return True
    return False

def create_new_plain(text_name, content):
    if create_plain(text_name, content):
        save_all_to_file()
        print("new plaintext created\n")

def create_task(task_name, deadline, description):
    if check_duplicate(task_name, dict_list):
        dict_list.update({task_name: Task(task_name, deadline, description)})
        return True
    return False

def create_new_task(task_name, deadline, description):
    if create_task(task_name, deadline, description):
        save_all_to_file()
        print("new task created\n")

def read_file(file):
    try:
        with open(file, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print("File Not Found!\n")
        return

    if content == "":
        print("empty file!\n")
        return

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
                if value == "":
                    obj_data["Category"] = line.replace(":", "").strip()
                else: 
                    obj_data[key.strip()] = value.strip()

        parsed_objects.append(obj_data)

    for d in parsed_objects:
        dlist = list(d.values())     
        first_value = dlist[0]
        match first_value:
            case "Contact":
                create_contact(dlist[1], dlist[2], dlist[3])
            case "Event":
                create_event(dlist[1], dlist[2], dlist[3], dlist[4])
            case "PlainText" | "Text":
                create_plain(dlist[1], dlist[2])
            case "Task":
                create_task(dlist[1], dlist[2], dlist[3])
            case _:
                print("Fail to match!\n", "Please use other files!\n")
                return

# --- US7: Advanced Search Implementation (No Regex) ---
def evaluate_condition(obj, condition):
    condition = condition.strip()
    
    # Negation handling (e.g., !Meeting)
    if condition.startswith("!"):
        return not evaluate_condition(obj, condition[1:].strip())
    
    # Date / Time comparison handling
    condition_lower = condition.lower()
    fields = ["deadline", "starting_time", "alarm"]
    
    for field in fields:
        if condition_lower.startswith(field):
            # Remove the field name and any spaces
            remainder = condition_lower[len(field):].strip()
            
            # Check if the next character is a comparison operator
            if remainder and remainder[0] in ['<', '>', '=']:
                op = remainder[0]
                val = remainder[1:].strip() # The date or time value
                
                obj_val = None
                if isinstance(obj, Task) and field == 'deadline':
                    obj_val = obj.getDeadline()
                elif isinstance(obj, Event) and field == 'starting_time':
                    obj_val = obj.getStarting_time()
                elif isinstance(obj, Event) and field == 'alarm':
                    obj_val = obj.getAlarm()
                else:
                    return False # Field doesn't match object type
                
                try:
                    if field == 'alarm': # Time format HH:MM
                        fmt = "%H:%M"
                        obj_dt = datetime.strptime(obj_val, fmt).time()
                        val_dt = datetime.strptime(val, fmt).time()
                    else: # Date format DD/MM/YYYY
                        fmt = "%d/%m/%Y"
                        obj_dt = datetime.strptime(obj_val, fmt).date()
                        val_dt = datetime.strptime(val, fmt).date()
                        
                    if op == '<': return obj_dt < val_dt
                    if op == '>': return obj_dt > val_dt
                    if op == '=': return obj_dt == val_dt
                except ValueError:
                    return False # Format error
                break # Stop checking other fields once matched

    # Standard String search across all fields
    strings_to_check = []
    if isinstance(obj, Contact):
        strings_to_check = [obj.getName(), obj.getAddress(), obj.getMobile_number()]
    elif isinstance(obj, Task):
        strings_to_check = [obj.getTask_name(), obj.getDescription(), obj.getDeadline()]
    elif isinstance(obj, Event):
        strings_to_check = [obj.getEvent_name(), obj.getDescription(), obj.getStarting_time(), obj.getAlarm()]
    elif isinstance(obj, PlainText):
        strings_to_check = [obj.getText_name(), obj.getContent()]

    return any(condition.lower() in str(s).lower() for s in strings_to_check)

def search_pir(query, dlist):
    found_any = False
    print("Search results:")
    for name, obj in dlist.items():
        # Evaluate OR logic (split by ||)
        or_parts = query.split("||")
        is_match = False
        
        for or_part in or_parts:
            # Evaluate AND logic (split by &&)
            and_parts = or_part.split("&&")
            if all(evaluate_condition(obj, part.strip()) for part in and_parts):
                is_match = True
                break
                
        if is_match:
            obj.printing()
            found_any = True
            
    if not found_any:
        print("target not found!\n")

def delete_target(target):
    if target in dict_list:
        dict_list.pop(target)
        save_all_to_file()
        print("Deleting done\n")
    else:
        print("no such record\n")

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
        match token[0].lower():
            case "create":
                if not _need(2, "create <task|event|text|contact> ..."):
                    return
                if token[1] == "task" and _need(5, "create task <name> <desc> <deadline>"):
                    create_new_task(token[2], token[4], token[3]) # Fixed order: Name, Deadline, Desc
                elif token[1] == "event" and _need(6, "create event <name> <desc> <starting_time> <alarm>"):
                    create_new_event(token[2], token[4], token[5], token[3]) # Fixed order
                elif token[1] == "text" and _need(4, "create text <name> <content>"):
                    create_new_plain(token[2], token[3])
                elif token[1] == "contact" and _need(5, "create contact <name> <address> <mobile>"):
                    create_new_contact(token[2], token[3], token[4])

            case "search":
                if _need(2, "search <query>"):
                    # Join tokens in case the user uses spaces in search query 
                    query_str = " ".join(token[1:])
                    search_pir(query_str, dict_list)

            case "print":
                if not _need(2, "print <all|key|target>"):
                    return
                if token[1] == "all":
                    print_all(target_file)
                    return
                if token[1] == "key":
                    print_key(dict_list)
                    return
                else:
                    print_target(token[1], dict_list)

            case "delete":
                if _need(2, "delete <target>"):
                    delete_target(token[1])

            case "update":
                if not _need(3, "update <task|event|text|contact> <target> ..."):
                    return
                target_name = token[2]
                if target_name not in dict_list:
                    print("Target not found.\n")
                    return

                if token[1] == "task" and _need(6, "update task <name> <new name> <new desc> <new deadline>"):
                    delete_target(target_name)
                    create_new_task(token[3], token[5], token[4]) # Fixed order
                elif token[1] == "event" and _need(7, "update event <name> <new name> <new desc> <new starting_time> <new alarm>"):
                    delete_target(target_name)
                    create_new_event(token[3], token[5], token[6], token[4]) # Fixed order
                elif token[1] == "text" and _need(5, "update text <name> <new name> <new content>"):
                    delete_target(target_name)
                    create_new_plain(token[3], token[4])
                elif token[1] == "contact" and _need(6, "update contact <name> <new name> <new address> <new mobile>"):
                    delete_target(target_name)
                    create_new_contact(token[3], token[4], token[5])

            case "load":
                if _need(2, "load <target file>"):
                    read_file(token[1])

            case "exit":
                print("program exited\n")
                sys.exit(0)

            case "man":
                print("#########Manual##########\n"
                      "These are the commands' structures:\n"
                      "create task <name> <desc> <deadline>\n"
                      "create event <name> <desc> <starting_time> <alarm>\n"
                      "create text <name> <content>\n"
                      "create contact <name> <address> <mobile>\n"
                      "search <query>\n"
                      "print <all|key|target>\n"
                      "delete <target>\n"
                      "update <task|event|text|contact> <target> ...\n"
                      "load <target file>\n"
                      "exit\n"
                      "#######Manual End#######\n")

            case _:
                print("wrong command!\n")
                return

    except Exception as e:
        print("Errors found", e, "\n")

# Create file if it doesn't exist, then load it
try:
    read_file(target_file)
except Exception:
    pass


###################### Test Cases #########################
if __name__ == "__main__":
    # Create some test data
    command_handler(["create", "event", "Meeting", "Discuss project", "20/10/2026", "10:00"])
    command_handler(["create", "task", "Homework", "Finish math assignment", "12/10/2026"])
    
    print("\n--- Testing Advanced Search (US7) ---")
    command_handler(["search", "Meeting", "||", "Homework"])
    command_handler(["search", "deadline<12/12/2026"])
    command_handler(["search", "alarm=10:00"])
    command_handler(["search", "deadline < 12/12/2026", "&&", "math"])
    command_handler(["search", "!", "Meeting"])
    
    print("\n--- Testing Print All ---")
    command_handler(["print", "all"])
    command_handler(["man"])

"""
    current_file = Path(__file__).resolve()
    print(f"current file path: {current_file}")

    search_dir = Path(".")

    for path in search_dir.rglob("myPIM.pim"):
        print(f"found! absulote path: {path.resolve()}")
"""

###################### Test Cases #########################
if __name__ == "__main__":
    # Create some test data
    command_handler(["create", "event", "Meeting", "Discuss project", "20/10/2026", "10:00"])
    command_handler(["create", "task", "Homework", "Finish math assignment", "12/10/2026"])

    print("\n--- Testing Advanced Search (US7) ---")
    command_handler(["search", "Meeting", "||", "Homework"])
    command_handler(["search", "deadline<12/12/2026"])
    command_handler(["search", "alarm=10:00"])
    command_handler(["search", "deadline < 12/12/2026", "&&", "math"])
    command_handler(["search", "!", "Meeting"])

    print("\n--- Testing Print All ---")
    command_handler(["print", "all"])
    command_handler(["man"])

    """
    current_file = Path(__file__).resolve()
    print(f"current file path: {current_file}")

    search_dir = Path(".")

    for path in search_dir.rglob("myPIM.pim"):
        print(f"found! absulote path: {path.resolve()}")
    """
    while True:
            typed_command = input("command: ").split()
            if not typed_command:           # user pressed Enter
                continue
            command_handler(typed_command)          ########need to fix bug on detecting user input as "this is a text" is not consider as one whole string####