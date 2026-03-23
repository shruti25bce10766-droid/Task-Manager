import json
import os

# Filename for my data
my_file = "tasks_data.json"

def get_tasks():
    # Check if file exists so the program doesn't crash on the first run
    if os.path.exists(my_file):
        f = open(my_file, "r")
        data = json.load(f)
        f.close()
        return data
    else:
        # Return an empty list if no file is found
        return []

def save_all(list_of_tasks):
    # Standard way to save json data
    with open(my_file, "w") as outfile:
        json.dump(list_of_tasks, outfile, indent=2)

def add_item(current_list):
    print("\n--- ENTER NEW TASK DETAILS ---")
    thing_to_do = input("Task name: ")
    
    # Simple priority input
    print("Options: 1 for High, 2 for Medium, 3 for Low")
    p_choice = input("Enter choice: ")
    
    if p_choice == "1":
        prio = "High"
    elif p_choice == "2":
        prio = "Medium"
    else:
        prio = "Low" # Default fallback

    # Creating the dictionary object
    temp_task = {
        "title": thing_to_do,
        "priority": prio,
        "completed": False
    }

    current_list.append(temp_task)
    save_all(current_list)
    print("Added! Don't forget to do it.")

def show_list(current_list):
    if len(current_list) == 0:
        print("\nNothing to show here. Your schedule is clear!")
        return

    # Using a helper dict for sorting logic
    # (High = 1, Med = 2, Low = 3)
    sort_map = {"High": 1, "Medium": 2, "Low": 3}
    
    # Sorting by priority value
    sorted_view = sorted(current_list, key=lambda x: sort_map.get(x["priority"], 3))

    print("\nMY UPCOMING TASKS:")
    print("-" * 30)
    for index, t in enumerate(sorted_view, 1):
        status = "[DONE]" if t["completed"] else "[ ]"
        print(f"{index}. {status} {t['title']} ({t['priority']})")
    print("-" * 30)

def finish_task(current_list):
    show_list(current_list)
    if not current_list: return
    
    val = input("\nWhich one did you finish? (Enter number): ")
    if val.isdigit():
        idx = int(val) - 1
        if 0 <= idx < len(current_list):
            current_list[idx]["completed"] = True
            save_all(current_list)
            print("Status updated! Nice work.")
        else:
            print("Invalid number.")
    else:
        print("Please enter a digit.")

def delete_task(current_list):
    show_list(current_list)
    if not current_list: return
    
    val = input("\nEnter number to DELETE: ")
    if val.isdigit():
        idx = int(val) - 1
        if 0 <= idx < len(current_list):
            removed = current_list.pop(idx)
            save_all(current_list)
            print(f"Removed '{removed['title']}' from the list.")
        else:
            print("Number out of range.")

def run_app():
    # Load data at the very beginning
    tasks = get_tasks()

    while True:
        print("\n*** TASK MANAGER ***")
        print("a) View List")
        print("b) Add Task")
        print("c) Mark Done")
        print("d) Remove Task")
        print("e) Exit")
        
        user_choice = input("Select an option: ").lower()

        if user_choice == 'a':
            show_list(tasks)
        elif user_choice == 'b':
            add_item(tasks)
        elif user_choice == 'c':
            finish_task(tasks)
        elif user_choice == 'd':
            delete_task(tasks)
        elif user_choice == 'e':
            print("Exiting... Bye!")
            break
        else:
            print("Not a valid option, try again.")

# TODO: Add a feature to search for a task by name later
if __name__ == "__main__":
    run_app()