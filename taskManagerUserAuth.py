import json
import hashlib
import os

USERS_FILE = "users.txt"
TASKS_FILE = "tasks.json"


# ---------------- USER AUTHENTICATION ----------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register():
    username = input("Enter username: ")

    users = {}

    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as file:
            for line in file:
                user, pwd = line.strip().split(",")
                users[user] = pwd

    if username in users:
        print("Username already exists!")
        return

    password = input("Enter password: ")
    hashed_pwd = hash_password(password)

    with open(USERS_FILE, "a") as file:
        file.write(f"{username},{hashed_pwd}\n")

    print("Registration successful!")


def login():
    username = input("Username: ")
    password = input("Password: ")

    hashed_pwd = hash_password(password)

    if not os.path.exists(USERS_FILE):
        print("No users registered.")
        return None

    with open(USERS_FILE, "r") as file:
        for line in file:
            user, pwd = line.strip().split(",")

            if user == username and pwd == hashed_pwd:
                print("Login successful!")
                return username

    print("Invalid username or password.")
    return None


# ---------------- TASK MANAGEMENT ----------------

def load_tasks():
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as file:
            return json.load(file)
    return {}


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(username):
    tasks = load_tasks()

    description = input("Enter task description: ")

    if username not in tasks:
        tasks[username] = []

    task_id = 1

    if tasks[username]:
        task_id = tasks[username][-1]["id"] + 1

    task = {
        "id": task_id,
        "description": description,
        "status": "Pending"
    }

    tasks[username].append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks(username):
    tasks = load_tasks()

    if username not in tasks or len(tasks[username]) == 0:
        print("No tasks found.")
        return

    print("\nYour Tasks:")
    print("-" * 40)

    for task in tasks[username]:
        print(
            f"ID: {task['id']} | "
            f"Task: {task['description']} | "
            f"Status: {task['status']}"
        )


def mark_completed(username):
    tasks = load_tasks()

    if username not in tasks:
        print("No tasks available.")
        return

    task_id = int(input("Enter Task ID: "))

    for task in tasks[username]:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task not found.")


def delete_task(username):
    tasks = load_tasks()

    if username not in tasks:
        print("No tasks available.")
        return

    task_id = int(input("Enter Task ID to delete: "))

    for task in tasks[username]:
        if task["id"] == task_id:
            tasks[username].remove(task)
            save_tasks(tasks)
            print("Task deleted successfully.")
            return

    print("Task not found.")


# ---------------- MENU ----------------

def task_menu(username):
    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task(username)

        elif choice == "2":
            view_tasks(username)

        elif choice == "3":
            mark_completed(username)

        elif choice == "4":
            delete_task(username)

        elif choice == "5":
            print("Logged out successfully.")
            break

        else:
            print("Invalid choice.")


# ---------------- MAIN PROGRAM ----------------

while True:
    print("\n===== WELCOME =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        user = login()

        if user:
            task_menu(user)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")