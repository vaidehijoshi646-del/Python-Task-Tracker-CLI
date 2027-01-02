import json
import os
from datetime import datetime
FILE_NAME = "tasks.json"

# Check if JSON file exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        json.dump([], file)

# Read existing tasks
with open(FILE_NAME, "r") as file:
    tasks = json.load(file)

# Add new task

# Add new task
task = input("Enter your task: ")

now = datetime.now().isoformat(timespec="seconds")

new_task = {
    "id": len(tasks) + 1,
    "description": task,
    "status": "todo",
    "createdAt": now,
    "updatedAt": now
}
tasks.append(new_task)

# Save tasks in JSON file
with open(FILE_NAME, "w") as file:
    json.dump(tasks, file, indent=4)

print("Task added successfully!")
print("Task ID:", new_task["id"])
# Update task
task_id = int(input("Enter task ID to update: "))
new_description = input("Enter new task description: ")

for task in tasks:
    if task["id"] == task_id:
        task["description"] = new_description
        task["updatedAt"] = datetime.now().isoformat(timespec="seconds")

        print("Task updated successfully!")
        break
else:
    print("Task not found!")

with open(FILE_NAME, "w") as file:
    json.dump(tasks, file, indent=4)
    
# Delete task
delete_id = int(input("Enter task ID to delete: "))

for index, task in enumerate(tasks):
    if task["id"] == delete_id:
        tasks.pop(index)
        print("Task deleted successfully!")
        break
else:
    print("Task not found!")

with open(FILE_NAME, "w") as file:
    json.dump(tasks, file, indent=4)
# List all tasks
print("\n--- ALL TASKS ---")

if len(tasks) == 0:
    print("No tasks found!")

else:
    for task in tasks:
        print("--------------------")
        print("ID:", task["id"])
        print("Description:", task["description"])
        print("Status:", task["status"])
        print("Created At:", task["createdAt"])
        print("Updated At:", task["updatedAt"])
# Change task status
status_id = int(input("Enter task ID: "))

print("1. Mark as In Progress")
print("2. Mark as Done")

choice = input("Enter your choice: ")

for task in tasks:
    if task["id"] == status_id:

        if choice == "1":
            task["status"] = "in-progress"
            print("Task marked as In Progress!")

        elif choice == "2":
            task["status"] = "done"
            print("Task marked as Done!")

        else:
            print("Invalid choice!")

        task["updatedAt"] = datetime.now().isoformat(timespec="seconds")
        break

else:
    print("Task not found!")

with open(FILE_NAME, "w") as file:
    json.dump(tasks, file, indent=4)

# Filter tasks by status

print("\n--- FILTER TASKS ---")
print("1. Todo Tasks")
print("2. In Progress Tasks")
print("3. Done Tasks")

filter_choice = input("Enter your choice: ")

if filter_choice == "1":
    selected_status = "todo"

elif filter_choice == "2":
    selected_status = "in-progress"

elif filter_choice == "3":
    selected_status = "done"

else:
    selected_status = None
    print("Invalid choice!")

if selected_status is not None:
    found = False

    for task in tasks:
        if task["status"] == selected_status:
            print(task["id"], "-", task["description"])
            found = True

    if not found:
        print("No tasks found!")