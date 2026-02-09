# In-Memory Task Manager Console App
# Hackathon 2 - Phase 1

tasks = []

def add_task():
    count = int(input("How many tasks do you want to add? "))
    for i in range(count):
        print(f"\nTask {i+1}")
        title = input("Enter task title: ")
        description = input("Enter task description: ")
        task = {
            "id": len(tasks) + 1,
            "title": title,
            "description": description
        }
        tasks.append(task)
    print("\n✅ All tasks added successfully!\n")

def view_tasks():
    if not tasks:
        print("⚠️ No tasks available.\n")
        return
    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print("-" * 30)

def update_task():
    task_id = int(input("Enter task ID to update: "))
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = input("New title: ")
            task["description"] = input("New description: ")
            print("✅ Task updated!\n")
            return
    print("❌ Task not found.\n")

def delete_task():
    task_id = int(input("Enter task ID to delete: "))
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            print("🗑️ Task deleted!\n")
            return
    print("❌ Task not found.\n")

def menu():
    while True:
        print("=== TASK MANAGER ===")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("👋 Exiting App. Data cleared (In-Memory).")
            break
        else:
            print("⚠️ Invalid choice.\n")

menu()
