from logic import (Task, add_task, read_tasks, update_task, remove_task, load_json, save_json)

def main():
    while True:
        # Load the json file and convert the data into a class objects
        data = {}
        data = load_json(data)
        for key in data.keys():
            data[key] = Task(data[key]["status"], data[key]["name"])
        choice = input("1: read task\n"
                       "2: add task\n"
                       "3: update task\n"
                       "4: remove task\n"
                       "5: quit\n"
                       "Enter a choice: ")

        choice = choice.replace(" ", "")

        if choice == "1":
            read_tasks(data)
        elif choice == "2":
            add_task(data)
            save_json(data)
        elif choice == "3":
            update_task(data)
            save_json(data)
        elif choice == "4":
            remove_task(data)
            save_json(data)
        elif choice == "5":
            save_json(data)
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
