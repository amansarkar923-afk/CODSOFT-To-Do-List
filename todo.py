def show_menu():
    print("\n======== TO-DO LIST ========")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")




def load_tasks():
    """This Function Load tasks from tasks.txt"""

    try:
        with open("tasks.txt", "r") as file:
            tasks = []

            for line in file.readlines():
                tasks.append(line.strip())

            return tasks

    except FileNotFoundError:
        return []



def save_tasks(tasks):
    """This Function Saves tasks to tasks.txt"""

    with open("tasks.txt", "w") as file:

        for task in tasks:
            file.write(task + "\n")




def view_tasks(tasks):
    """This Function Display all tasks present in text file"""

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n===== YOUR TASKS =====")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")




def add_task(tasks):
    """This function adds a new task  """

    task = input("Enter the new task: ")

    tasks.append(task)

    save_tasks(tasks)

    print("Task added successfully!")

def mark_task_completed(tasks):
    """   This function places a tick mark to show that the task has been completed              """
    if not tasks:
        print("No Tasks available.")
        return

    view_tasks(tasks)

    try:
        task_number = int(input("Enter task number to mark as completed: "))

        if task_number < 1 or task_number > len(tasks):
            print("Task number do not exist.")
            return

        if tasks[task_number - 1].startswith("✓ "):
            print("Task is already marked as completed.")
            return

        tasks[task_number - 1] = "✓ " + tasks[task_number - 1]

        save_tasks(tasks)

        print("\nTask marked as completed successfully!")

    except ValueError:
        print("Please enter a valid number.")




def delete_task(tasks):
    """This Function Delete an existing task """

    if not tasks:
        print("No tasks available to delete.")
        return

    view_tasks(tasks)

    try:
        task_number = int(input("Enter task number to delete: "))

        if task_number < 1 or task_number > len(tasks):
            print("Task number does not exist.")
            return

        deleted_task = tasks.pop(task_number - 1)

        save_tasks(tasks)

        print(f"Task '{deleted_task}' has been removed successfully!")

    except ValueError:
        print("Please enter a valid number.")




def main():

    tasks = load_tasks()
    while True:

        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            mark_task_completed(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Exiting the application...")
            break

        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main()