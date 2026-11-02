import os
import json
import shlex
from datetime import datetime

from contact import Contact
from event import Event
from task import Task
from plainText import PlainText


class PimManager:

    def __init__(self, filename="myPIM.pim"):
        self.records = {}
        self.current_file = filename
        self.load(self.current_file)

    @staticmethod
    def _is_pim(name):
        return name.lower().endswith(".pim")

    def list_files(self):
        try:
            return sorted(f for f in os.listdir(".") if PimManager._is_pim(f))
        except OSError:
            return []

    def print_files(self):
        files = self.list_files()
        if not files:
            print("(no .pim files)")
            return
        for f in files:
            mark = "  <- current" if f == self.current_file else ""
            print(f + mark)

    def save(self, filename=None):
        target = filename or self.current_file
        with open(target, "w", encoding="utf-8") as f:
            pass
        for obj in self.records.values():
            if isinstance(obj, Contact):
                obj.writing(target, obj.getName(), obj.getAddress(), obj.getMobile_number())
            elif isinstance(obj, Task):
                obj.writing(target, obj.getTask_name(), obj.getDeadline(), obj.getDescription())
            elif isinstance(obj, Event):
                obj.writing(target, obj.getEvent_name(), obj.getStarting_time(),
                            obj.getAlarm(), obj.getDescription())
            elif isinstance(obj, PlainText):
                obj.writing(target, obj.getText_name(), obj.getContent())
        return target

    def save_as(self, filename):
        if filename != self.current_file and os.path.exists(filename):
            print(f"{filename} already exists; use 'use {filename}' to open it instead.")
            return None
        self.current_file = filename
        return self.save(filename)

    def load(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            return False
        except OSError as e:
            print(f"cannot read {filename}: {e}")
            return False

        records = {}
        categories = {"Contact", "Event", "Text", "PlainText", "Task"}
        for block in content.strip().split("\n\n"):
            block = block.strip()
            if not block:
                continue
            obj = {}
            for line in block.split("\n"):
                line = line.strip()
                if not line or ":" not in line:
                    continue
                key, value = line.split(":", 1)
                key = key.strip()
                value = value.strip()
                if value.startswith('"') and value.endswith('"'):
                    try:
                        decoded = json.loads(value)
                        if isinstance(decoded, str):
                            value = decoded
                    except json.JSONDecodeError:
                        pass
                if key in categories and not value:
                    obj["_category"] = key
                else:
                    obj[key] = value
            if "_category" not in obj:
                continue
            cat = obj["_category"]
            if cat == "Contact":
                name = obj.get("name", "")
                records[name] = Contact(name, obj.get("address", ""),
                                        obj.get("mobile number", ""))
            elif cat == "Event":
                name = obj.get("event name", "")
                records[name] = Event(name, obj.get("starting time", ""),
                                      obj.get("alarm", ""), obj.get("description", ""))
            elif cat in ("Text", "PlainText"):
                name = obj.get("text name", "")
                records[name] = PlainText(name, obj.get("content", ""))
            elif cat == "Task":
                name = obj.get("task name", "")
                records[name] = Task(name, obj.get("deadline", ""),
                                     obj.get("description", ""))
        self.records = records
        self.current_file = filename
        return True

    def new_file(self, filename):
        if os.path.exists(filename):
            print(f"{filename} already exists; use 'use {filename}' to open it instead.")
            return None
        self.records = {}
        self.current_file = filename
        self.save(filename)
        return filename

    def _check_duplicate(self, name):
        if name in self.records:
            print("Duplicate name, Please change the name.")
            return False
        return True

    def create_contact(self, name, address, mobile):
        if self._check_duplicate(name):
            self.records[name] = Contact(name, address, mobile)
            return True
        return False

    def create_task(self, name, deadline, description):
        if self._check_duplicate(name):
            self.records[name] = Task(name, deadline, description)
            return True
        return False

    def create_event(self, name, starting_time, alarm, description):
        if self._check_duplicate(name):
            self.records[name] = Event(name, starting_time, alarm, description)
            return True
        return False

    def create_text(self, name, content):
        if self._check_duplicate(name):
            self.records[name] = PlainText(name, content)
            return True
        return False

    def update(self, target, **kwargs):
        if target not in self.records:
            return False
        old = self.records[target]
        new_name = kwargs.get("new_name", target)
        if new_name != target and new_name in self.records:
            print("Duplicate name, Please change the name.")
            return False
        if isinstance(old, Contact):
            new_obj = Contact(kwargs.get("new_name", old.getName()),
                              kwargs.get("new_address", old.getAddress()),
                              kwargs.get("new_mobile", old.getMobile_number()))
        elif isinstance(old, Task):
            new_obj = Task(kwargs.get("new_name", old.getTask_name()),
                           kwargs.get("new_deadline", old.getDeadline()),
                           kwargs.get("new_description", old.getDescription()))
        elif isinstance(old, Event):
            new_obj = Event(kwargs.get("new_name", old.getEvent_name()),
                            kwargs.get("new_starting_time", old.getStarting_time()),
                            kwargs.get("new_alarm", old.getAlarm()),
                            kwargs.get("new_description", old.getDescription()))
        elif isinstance(old, PlainText):
            new_obj = PlainText(kwargs.get("new_name", old.getText_name()),
                                kwargs.get("new_content", old.getContent()))
        else:
            return False
        del self.records[target]
        self.records[new_name] = new_obj
        return True

    def delete(self, target):
        if target in self.records:
            del self.records[target]
            return True
        return False

    def print_all(self):
        if not self.records:
            print("(empty)")
            return
        for obj in self.records.values():
            obj.printing()

    def print_key(self):
        for k in self.records:
            print(k)

    def print_target(self, target):
        if target in self.records:
            self.records[target].printing()
        else:
            print("no such record")

    @staticmethod
    def _type_name(obj):
        if isinstance(obj, Contact):
            return "contact"
        if isinstance(obj, Task):
            return "task"
        if isinstance(obj, Event):
            return "event"
        if isinstance(obj, PlainText):
            return "text"
        return ""

    @staticmethod
    def _parse_time(value, field):
        value = value.strip()
        if field == "alarm":
            for fmt in ("%H:%M", "%d/%m/%Y %H:%M"):
                try:
                    return datetime.strptime(value, fmt)
                except ValueError:
                    continue
        else:
            for fmt in ("%d/%m/%Y", "%d/%m/%Y %H:%M"):
                try:
                    return datetime.strptime(value, fmt)
                except ValueError:
                    continue
        raise ValueError(value)

    @staticmethod
    def _string_fields(obj):
        if isinstance(obj, Contact):
            return [obj.getName(), obj.getAddress(), obj.getMobile_number()]
        if isinstance(obj, Task):
            return [obj.getTask_name(), obj.getDescription(), obj.getDeadline()]
        if isinstance(obj, Event):
            return [obj.getEvent_name(), obj.getDescription(),
                    obj.getStarting_time(), obj.getAlarm()]
        if isinstance(obj, PlainText):
            return [obj.getText_name(), obj.getContent()]
        return []

    def evaluate_condition(self, obj, condition):
        condition = condition.strip()
        if not condition:
            return True
        if condition.startswith("!"):
            return not self.evaluate_condition(obj, condition[1:].strip())

        lower = condition.lower()

        for prefix in ("type=", "type:", "type "):
            if lower.startswith(prefix):
                return self._type_name(obj) == lower[len(prefix):].strip()

        for field in ("deadline", "starting_time", "alarm"):
            if lower.startswith(field):
                remainder = lower[len(field):].strip()
                if remainder and remainder[0] in "<>=":
                    op = remainder[0]
                    val = remainder[1:].strip()
                    if isinstance(obj, Task) and field == "deadline":
                        obj_val = obj.getDeadline()
                    elif isinstance(obj, Event) and field == "starting_time":
                        obj_val = obj.getStarting_time()
                    elif isinstance(obj, Event) and field == "alarm":
                        obj_val = obj.getAlarm()
                    else:
                        return False
                    try:
                        a = self._parse_time(obj_val, field)
                        b = self._parse_time(val, field)
                    except ValueError:
                        return False
                    if op == "<":
                        return a < b
                    if op == ">":
                        return a > b
                    if op == "=":
                        return a == b
                    return False

        needle = condition.lower()
        return any(needle in str(s).lower() for s in self._string_fields(obj))

    def search(self, query):
        results = []
        for name, obj in self.records.items():
            matched = False
            for or_part in query.split("||"):
                and_parts = or_part.split("&&")
                if all(self.evaluate_condition(obj, p) for p in and_parts):
                    matched = True
                    break
            if matched:
                results.append((name, obj))
        return results

    def handle_create(self, tokens):
        kind = tokens[1].lower()
        if kind == "task":
            if len(tokens) < 5:
                print("usage: create task <name> <desc> <deadline>")
                return
            if self.create_task(tokens[2], tokens[4], tokens[3]):
                self.save()
                print("new task created")
        elif kind == "event":
            if len(tokens) < 6:
                print("usage: create event <name> <desc> <starting_time> <alarm>")
                return
            if self.create_event(tokens[2], tokens[4], tokens[5], tokens[3]):
                self.save()
                print("new event created")
        elif kind == "text":
            if len(tokens) < 4:
                print("usage: create text <name> <content>")
                return
            if self.create_text(tokens[2], tokens[3]):
                self.save()
                print("new text created")
        elif kind == "contact":
            if len(tokens) < 5:
                print("usage: create contact <name> <address> <mobile>")
                return
            if self.create_contact(tokens[2], tokens[3], tokens[4]):
                self.save()
                print("new contact created")
        else:
            print("unknown type; use task | event | text | contact")

    def handle_update(self, tokens):
        kind = tokens[1].lower()
        target = tokens[2]
        ok = False
        if kind == "task":
            if len(tokens) < 6:
                print("usage: update task <name> <new name> <new desc> <new deadline>")
                return
            ok = self.update(target, new_name=tokens[3], new_description=tokens[4],
                             new_deadline=tokens[5])
        elif kind == "event":
            if len(tokens) < 7:
                print("usage: update event <name> <new name> <new desc> <new starting_time> <new alarm>")
                return
            ok = self.update(target, new_name=tokens[3], new_description=tokens[4],
                             new_starting_time=tokens[5], new_alarm=tokens[6])
        elif kind == "text":
            if len(tokens) < 5:
                print("usage: update text <name> <new name> <new content>")
                return
            ok = self.update(target, new_name=tokens[3], new_content=tokens[4])
        elif kind == "contact":
            if len(tokens) < 6:
                print("usage: update contact <name> <new name> <new address> <new mobile>")
                return
            ok = self.update(target, new_name=tokens[3], new_address=tokens[4],
                             new_mobile=tokens[5])
        else:
            print("unknown type; use task | event | text | contact")
            return
        if ok:
            self.save()
            print("update done")
        else:
            print("update failed (target not found, or new name duplicated)")

    def handle_delete(self, tokens):
        if self.delete(tokens[1]):
            self.save()
            print("deleting done")
        else:
            print("no such record")

    def handle_search(self, tokens):
        query = " ".join(tokens[1:])
        results = self.search(query)
        if results:
            print("Search results:")
            for _name, obj in results:
                obj.printing()
        else:
            print("target not found!")

    def handle_print(self, tokens):
        if tokens[1] == "all":
            self.print_all()
        elif tokens[1] == "key":
            self.print_key()
        else:
            self.print_target(tokens[1])

    def print_manual(self):
        print("######### Manual ##########")
        print("create task <name> <desc> <deadline>")
        print("create event <name> <desc> <starting_time> <alarm>")
        print("create text <name> <content>")
        print("create contact <name> <address> <mobile>")
        print("update task <name> <new name> <new desc> <new deadline>")
        print("update event <name> <new name> <new desc> <new starting_time> <new alarm>")
        print("update text <name> <new name> <new content>")
        print("update contact <name> <new name> <new address> <new mobile>")
        print("delete <target>")
        print("search <query>    (use && for AND, || for OR, ! for NOT;")
        print("                    type=task|event|contact|text;")
        print("                    deadline<dd/mm/yyyy, starting_time>..., alarm=hh:mm)")
        print("print all | key | <target>")
        print("--- File management ---")
        print("new <file.pim>       create a new empty .pim file and switch to it")
        print("use <file.pim>       switch to an existing .pim file")
        print("save                 save records to the current file")
        print("saveas <file.pim>    save records to a new file and switch to it")
        print("list                 list all .pim files in this directory")
        print("current              show the current file")
        print("man                  show this manual")
        print("exit                 save and exit")
        print("######### Manual End #########")

    def handle_command(self, raw):
        try:
            tokens = shlex.split(raw)
        except ValueError as e:
            print(f"invalid input: {e}")
            return False
        if not tokens:
            return False
        cmd = tokens[0].lower()

        if cmd in ("exit", "quit"):
            print("program exited")
            return True

        if cmd in ("man", "help"):
            self.print_manual()
        elif cmd == "list":
            self.print_files()
        elif cmd == "current":
            print(self.current_file)
        elif cmd == "new":
            if len(tokens) < 2:
                print("usage: new <file.pim>")
            elif self.new_file(tokens[1]):
                print(f"switched to new file: {self.current_file}")
        elif cmd in ("use", "open", "load"):
            if len(tokens) < 2:
                print("usage: use <file.pim>")
            else:
                if self.load(tokens[1]):
                    print(f"switched to: {self.current_file}")
                else:
                    print(f"could not open: {tokens[1]}")
        elif cmd == "save":
            self.save()
            print(f"saved to: {self.current_file}")
        elif cmd == "saveas":
            if len(tokens) < 2:
                print("usage: saveas <file.pim>")
            elif self.save_as(tokens[1]):
                print(f"saved to: {self.current_file}")
        elif cmd == "create":
            if len(tokens) < 2:
                print("usage: create <task|event|text|contact> ...")
            else:
                self.handle_create(tokens)
        elif cmd == "update":
            if len(tokens) < 3:
                print("usage: update <task|event|text|contact> <target> ...")
            else:
                self.handle_update(tokens)
        elif cmd == "delete":
            if len(tokens) < 2:
                print("usage: delete <target>")
            else:
                self.handle_delete(tokens)
        elif cmd == "search":
            if len(tokens) < 2:
                print("usage: search <query>")
            else:
                self.handle_search(tokens)
        elif cmd == "print":
            if len(tokens) < 2:
                print("usage: print <all|key|<target>>")
            else:
                self.handle_print(tokens)
        else:
            print("wrong command!")
        return False


def main():
    pm = PimManager()
    print(f"PIM Manager loaded. Current file: {pm.current_file}")
    print("Type 'man' for the command list.")
    while True:
        try:
            raw = input("command: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        raw = raw.strip()
        if not raw:
            continue
        if pm.handle_command(raw):
            break
    pm.save()


if __name__ == "__main__":
    main()
