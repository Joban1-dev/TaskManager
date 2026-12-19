from logic import (Task, add_task, read_tasks, update_task, remove_task, load_json, mark)
import sys

def main():
    # Load the json file and convert the data into a class objects
    data = load_json({})
    for key in data.keys():
        data[key] = Task(data[key]["status"], data[key]["name"], data[key]["created"], data[key]["updated"])

    if len(sys.argv) < 2:
        print("Enter a command(add,list,update,delete,mark)")
        return None

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) != 3:
            print("Usage: python main.py add <task name(write in quotes)>")
            return None

        sys.argv[2] = sys.argv[2].strip()

        if len(sys.argv[2]) == 0:
            print("Invalid name")
            return None

        add_task(data, sys.argv[2])

    elif command == "delete":
        if len(sys.argv) != 3:
            print("Usage: python main.py delete <task number>")
            return None

        remove_task(data,sys.argv[2])

    elif command == "update":
        if len(sys.argv) != 4:
            print("Usage: python main.py update <task number> <task name(write in quotes)> ")
            return None

        sys.argv[3] = sys.argv[3].strip()

        if len(sys.argv[3]) == 0:
            print("Invalid name")
            return None

        update_task(data,sys.argv[2],sys.argv[3])

    elif command == "mark":
        if len(sys.argv) != 4:
            print("Usage: python main.py mark <task number> <task status(todo,done,in-progress)> ")
            return None

        mark(data,sys.argv[2],sys.argv[3])

    elif command == "list":
        if len(sys.argv) > 3:
            print("Usage: python main.py list [todo|in-progress|done]")
            return None

        status = sys.argv[2] if len(sys.argv) == 3 else "all"
        read_tasks(data,status)
    else:
        print("Invalid command")
        return None

if __name__ == "__main__":
    main()
