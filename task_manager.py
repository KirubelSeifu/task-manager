import json
import os

#this forces the file to be stored where the script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TASKS_FILE = os.path.join(SCRIPT_DIR, 'tasks.json')

def add_task(tasks):
    print("\n--- Add New Task ---")
    title = input("Enter Task Title: ")
    
    # Create Task With Unique ID
    task_id  = len(tasks) + 1
    task = {
        'id': task_id,
        'title': title,
        'completed': False
    }
    tasks.append(task)
    save_tasks(tasks)    #save To File Immediately
    print(f"Task '{title}' Added Successfully!")
    
def save_tasks(tasks):
    """ Save Tasks To JSON File."""
    
    try:
         with open(TASKS_FILE, 'w') as file:
                  json.dump(tasks, file,indent=4)
    except Exception as e:
        print(f"Error Saving Tasks: {e}")
                         
def load_tasks():
    """Load Task From JSON File. Return Empty List If File Doesn't Exist."""
    if not os.path.exists(TASKS_FILE):
        return[]
    try:
        with open(TASKS_FILE,'r') as file:
            tasks = json.load(file)
            return tasks
    except (json.JSONDecodeError, Exception) as e:
        print(f"Error Loading Tasks: {e}")
        return[]
            
def view_tasks(tasks):
    print("\n--- Your Tasks ---")
    if not tasks:
        print("No Tasks Found. Add Some Tasks")
        return 
    for task in  tasks:
        status = "✓" if task['completed'] else "✗"
        print(f"{task['id']}. [{status}] {task['title']}")
        
def complete_task(tasks):
    try:
        task_id = int(input("Enter Task ID to mark as completed: "))
        
        for task in tasks:
            if task['id'] == task_id:
                task['completed'] = True
                save_tasks(tasks)
                print(f"Task '{task['title']}' marked as completed!")
                return
        
        print("Task ID not found!")
    except ValueError:
        print("Please enter a valid number!")

def delete_task(tasks):
    try:
        task_id = int(input("Enter Task ID to delete: "))
        
        for i, task in enumerate(tasks):
            if task['id'] == task_id:
                confirm = input(f"Delete '{task['title']}'? (y/n): ")
                if confirm.lower() == 'y':
                    del tasks[i]
                    save_tasks(tasks)
                    print("Task deleted successfully!")
                return
        
        print("Task ID not found!")
    except ValueError:
        print("Please enter a valid number!")
def main():
    tasks = load_tasks()
    
    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter Your Choice (1-5): ")
        
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Good Bye!")
            break
        else:
            print("Invalid Choice")

if __name__ == "__main__":
    main()