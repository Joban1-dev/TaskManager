import json
from datetime import datetime

class Task:
    def __init__(self,status,name,created=None,updated=None):
        self.name = name
        self.status = status
        if created is None:
            self.created = datetime.now().replace(microsecond=0).isoformat(" ")
        else:
            self.created = created
        if updated is None:
            self.updated = datetime.now().replace(microsecond=0).isoformat(" ")
        else:
            self.updated = updated

    def to_dict(self):
        return {
            "name": self.name,
            "status": self.status,
            "created": self.created,
            "updated": self.updated
        }

def add_task(data,name):
    keys = list(data.keys())
    if not len(keys) == 0:
        # Converts the list in int, gets the biggest number, converts it into an int
        max_num = int(max(list(map(int,keys)))) + 1
    else:
        max_num = 1

    data[max_num] = Task(0, name)
    save_json(data)

def read_tasks(data,criteria):
    if criteria == "all":
        for key in data.keys():
            if data[key].status == 0:
                status = "todo"
            elif data[key].status == 1:
                status = "in-progress"
            elif data[key].status == 2:
                status = "done"
            print(f"{key}: {data[key].name}, {status}, created: {data[key].created}, updated: {data[key].updated}")
    elif criteria == "todo":
        for key in data.keys():
            if data[key].status == 0:
                print(f"{key}: {data[key].name}, created: {data[key].created}, updated: {data[key].updated}")
    elif criteria == "in-progress":
        for key in data.keys():
            if data[key].status == 1:
                print(f"{key}: {data[key].name}, created: {data[key].created}, updated: {data[key].updated}")
    elif criteria == "done":
        for key in data.keys():
            if data[key].status == 2:
                print(f"{key}: {data[key].name}, created: {data[key].created}, updated: {data[key].updated}")
    else:
        print("Invalid argument")
    print("\n")

def update_task(data,key,name):
    try:
        data[key]
    except KeyError:
        print("Invalid key")
        return None

    data[key].name = name
    data[key].updated = datetime.now().replace(microsecond=0).isoformat(" ")
    save_json(data)

def mark(data,key,status):
    try:
        data[key]
    except KeyError:
        print("Invalid key")
        return None

    if status == "todo":
        data[key].status = 0
        data[key].updated = datetime.now().replace(microsecond=0).isoformat(" ")
        save_json(data)
    elif status == "in-progress":
        data[key].status = 1
        data[key].updated = datetime.now().replace(microsecond=0).isoformat(" ")
        save_json(data)
    elif status == "done":
        data[key].status = 2
        data[key].updated = datetime.now().replace(microsecond=0).isoformat(" ")
        save_json(data)
    else:
        print("Invalid status")

def remove_task(data,key):
    try:
        del data[key]
        save_json(data)
    except KeyError:
        print("Invalid task number")
        return None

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
        json.dump(data, file, indent=4,)
