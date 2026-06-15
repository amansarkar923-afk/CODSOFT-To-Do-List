# Aman Sarkar
---
#  **CODSOFT Python Programming Internship**
---
# To-Do List Application

##  Description

This project is a simple command-line To-Do List Application developed using Python. It allows users to manage their daily tasks efficiently by adding, viewing, marking tasks as completed, and deleting tasks. All tasks are stored in a text file, ensuring that data persists even after the application is closed.

---

##  Features

- View all tasks
- Add new tasks
- Mark tasks as completed
- Delete tasks
- Save tasks automatically using file handling
- Load previously saved tasks when the application starts
- Input validation using exception handling

---

##  Tools Used

- Python 
- File Handling 
- Functions
- Lists
- Loops
- Conditional Statements
- Exception Handling (try-except)

---

##  Project Structure


TO-DO LIST
│
├── todo.py
├── tasks.txt
└── README.md
---

##  How to Run

1. Download the project files
2. Open the project folder in VS Code.
3. Open the terminal.
4. In terminal get into Command Prompt
5. Run the following command: python todo.py

## Program Workfow
### **The following steps were implemented in this project**

1. Load task from tasks.txt 
2. Display Menu
3. Menu Consists of:
   * View task
   * Add task
   * Mark Task
   * Delete task
   * Exit the programe
4. Display all task present in tasks.txt
5. Get new task from user
   * Add task to list
   * Save updated list to file
   * Show successful message  
6. Add task will 
   * add task if your choice is 2
   * show succesfuly added message
7. Mark task as completed 
   * shows (✓) as your task has completed
   * Save updated list to file
   * Show success message 
8. Delete task will
   * delete your existing task if your choice is 4          




##  Menu Options


======== TO-DO LIST ========
1. View Tasks
2. Add Task
3. Mark Task as Completed
4. Delete Task
5. Exit

---
##  Function Overview

| Function | Purpose |
|-----------|----------|
| `show_menu()` | Displays the main menu options |
| `load_tasks()` | Loads tasks from `tasks.txt` |
| `save_tasks(tasks)` | Saves the updated task list to `tasks.txt` |
| `view_tasks(tasks)` | Displays all current tasks |
| `add_task(tasks)` | Adds a new task to the list |
| `mark_task_completed(tasks)` | Marks a selected task as completed |
| `delete_task(tasks)` | Deletes a selected task |
| `main()` | Controls the overall flow of the application |

---

## 💡 What I Learned

Through this project, I gained practical experience with:

- Creating reusable functions
- Working with lists and indexing
- Using loops and conditional statements
- Enumerate function as its adds index number
- Reading from and writing to text files
- Handling user input errors using `try-except`
- Building a complete command-line application using Python
- How python and user intrepet different index number ,So converted user index number to python's index number

---




