tasks = []
def add_task():
    title = input("Enter your task: ").strip()
    new_task = {"title": title, "done": False }
    tasks.append(new_task)
    print("Task added successfully! ")

def show_tasks():
    if not tasks:
        print("Error: Not Found! ")
        return
    for i in range(len(tasks)):
        print(f"{i + 1}: {tasks[i]}")

def mark_done():
    show_tasks()
    finished = int(input("Enter the number of task: "))
    if finished > 0 and finished <= len(tasks):
        tasks[finished - 1]["done"] = True
        print("Saved your task successfully! ")
    else:
        print("Error: Task Not Found! ")

def delete_task():
    show_tasks()
    deleted = int(input("Enter the number of task: "))
    if deleted > 0 and deleted <= len(tasks):
        tasks.pop(deleted - 1)
        print("deleted your task successfully! ")
    else:
        print("Error: Task Not Found! ")

while True:
    print("""
    1: Add Task
    2: Show Tasks
    3: Mark Done
    4: Delete Task
    5: Exit
    """)
    choice = input("Enter Your Choice (1-5): ").strip()
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Goodbye! ")
        break
    else:
        print ("invalid choice ")    