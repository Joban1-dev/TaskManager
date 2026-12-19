from logic import (Task, add_task, read_tasks, update_task, remove_task, load_json, save_json, mark)
import sys
import datetime

def main():
    # Load the json file and convert the data into a class objects
    data = {}
    data = load_json(data)
    for key in data.keys():
        data[key] = Task(data[key]["status"], data[key]["name"], data[key]["created"], data[key]["updated"])

    if len(sys.argv) < 2:
        print("Enter a command(add,read,update,remove,mark)")
        return None

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Usage: python main.py add <task name>")
            return None

        add_task(data, sys.argv[2])
        save_json(data)
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Usage: python main.py delete <task number>")
            return None

        remove_task(data,sys.argv[2])
        save_json(data)
    elif command == "update":
        if len(sys.argv) < 4:
            print("Usage: python main.py update <task number> <task name> ")
            return None

        update_task(data,sys.argv[2],sys.argv[3])
        save_json(data)
    elif command == "mark":
        if len(sys.argv) < 4:
            print("Usage: python main.py mark <task number> <task status(todo,done,in-progress)> ")
            return None

        mark(data,sys.argv[2],sys.argv[3])
        save_json(data)
    elif command == "list":
        status = sys.argv[2] if len(sys.argv) > 2 else "all"
        read_tasks(data,status)
    else:
        print("Invalid command")
        return None


if __name__ == "__main__":
    main()
