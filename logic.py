import json

class Task:
    def __init__(self,status,name):
        self.name = name
        self.status = status

    def to_dict(self):
        return {
            "name": self.name,
            "status": self.status
        }

def add_task(data):
    keys = list(data.keys())
    if not len(keys) == 0:
        # Converts the list in int, gets the biggest number, converts it into an int
        max_num = int(max(list(map(int,keys)))) + 1
    else:
        max_num = 1
    while True:
        name = input("Enter name of task: ")
        name = name.strip()
        if not len(name) == 0:
            break
        else:
            print("Invalid name")

    data[max_num] = Task(0, name)

def read_tasks(data):
    if len(data) <= 0:
        print("Data is currently empty")
        return None

    print("1: All tasks\n"
          "2: All completed tasks\n"
          "3: All tasks in progress\n")

    choice = input("Enter a choice: ")
    choice = choice.replace(" ","")

    if choice == "1":
        for key,value in data.items():
            if value.status == 0:
                status = "in progress"
            else:
                status = "done"
            print(f"{key}: {value.name}, {status}")
    elif choice == "2":
        for key,value in data.items():
            if value.status == 1:
                status = "done"
                print(f"{key}: {value.name}, {status}")
    elif choice == "3":
        for key,value in data.items():
            if value.status == 0:
                status = "in progress"
                print(f"{key}: {value.name}, {status}")

    print("\n")

def update_task(data):
    key = input("Enter task number: ")
    try:
        check = data[key]
        while True:
            name = input("Enter name of task(!keep to keep the same name): ")
            name = name.strip()
            if not len(name) == 0:
                break
            else:
                print("Invalid name")

        if not name == "!keep":
            check.name = name

        print("0: in progress\n1: done")
        status_input = input("Enter a choice: ")
        status_input = status_input.replace(" ","")

        if not status_input == "1" and not status_input == "0":
            print("Invalid choice")
        else:
            check.status = int(status_input)
    except KeyError:
        print("Task number is incorrect")

def remove_task(data):
    print("1: Remove by task number\n"
          "2: Remove all completed tasks\n"
          "3: Remove all in progress tasks\n"
          "4: Remove all tasks\n")
    choice = input("Enter a choice: ")
    choice = choice.replace(" ", "")

    if choice not in ("1","2","3","4"):
        print("Invalid choice")
        return None

    if choice == "1":
        key = input("Enter task number: ")
        try:
            del data[key]
        except KeyError:
            print("Invalid task number")
    else:
        confirmation = input("Enter 'CONFIRM' to confirm: ")
        confirmation = confirmation.replace(" ", "")

        if not confirmation == "CONFIRM":
            print("Invalid")
            return None

        if choice == "2":
            if confirmation == "CONFIRM":
                keys = list()
                for key,value in data.items():
                    if data[key].status == 1:
                        keys.append(key)
                for i in keys:
                    del data[i]
        elif choice == "3":
            if confirmation == "CONFIRM":
                keys = list()
                for key, value in data.items():
                    if data[key].status == 0:
                        keys.append(key)
                for i in keys:
                    del data[i]
        elif choice == "4":
            if confirmation == "CONFIRM":
                data.clear()

def load_json(data):
    try:
        with open("data.json","r") as file:
            data = json.load(file)
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        with open("data.json","w") as file:
            json.dump(data,file,indent=4)
        return {}

def save_json(data):
    for key in data.keys():
        data[key] = data[key].to_dict()
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4, )
