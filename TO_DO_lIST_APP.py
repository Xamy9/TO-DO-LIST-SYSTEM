import psycopg2
from dotenv import load_dotenv
import os


# LOAD ENVIRONMENT VARIABLES

load_dotenv()

USER = os.getenv("user")
PASSWORD = os.getenv("password")
HOST = os.getenv("host")
PORT = int(os.getenv("port"))      # must be int
DBNAME = os.getenv("dbname")


# DATABASE CONNECTION FUNCTION

def get_connection():
    return psycopg2.connect(
        user=USER,
        password=PASSWORD,
        host=HOST,
        port=PORT,
        dbname=DBNAME
    )

# ADD TASK

def add_task():
    task = input("Enter a task name: ")

    connection = get_connection()
    cur = connection.cursor()

    cur.execute(
        "INSERT INTO tasks (title) VALUES (%s);",
        (task,)
    )

    connection.commit()
    cur.close()
    connection.close()

    print("✅ Task is saved!")


# VIEW TASKS

def view_task():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, title FROM tasks ORDER BY id;")
    tasks = cursor.fetchall()

    cursor.close()
    connection.close()

    if not tasks:
        print("📭 No tasks found")
        return

    print("\n--- TASK LIST ---")
    for task in tasks:
        print(f"{task[0]}. {task[1]}")


# DELETE TASK

def delete_task():
    task_id = int(input("Enter task id to delete: "))

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s;",
        (task_id,)   
    )

    connection.commit()
    cursor.close()
    connection.close()

    print("🗑️ Task is deleted!")


# MAIN MENU LOOP

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Exit")

    choice = input("Choose from the above options: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_task()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("👋 Task has stopped!")
        break

    else:
        print("❌ Please enter a valid option")