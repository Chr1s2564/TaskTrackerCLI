from src import task as tk

def menu():
    print(" ")
    print("===== Task Tracker =====")
    print(" ")
    print("1. Add a task")
    print("2. Remove a task")
    print("3. Edit a task")
    print("4. List all tasks")
    print("5. Mark task as done")
    print("6. Mark task as in-progress")
    print("7. List done tasks")
    print("8. List in-progress tasks")
    print("9. List undone tasks")
    print("10. Save & quit")
    print(" ")

def user_choice(filename):
    choice = input("Choose an action (1-10) : ")
    print(" ")
    if choice.isnumeric() == False:
        print("Value must be a number")
    else:
        choice = int(choice)
        match choice :
            case 1:
                print("===== Add a task =====")
                tk.add_task(filename)
            case 2:
                print("===== Delete a task =====")
                tk.del_task(filename)
            case 3:
                print("===== Edit a task =====")
                tk.edit_task(filename)
            case 4:
                print("===== List all tasks =====")
                tk.list_tasks(filename)
            case 5:
                print("===== Mark task as done =====")
                tk.task_done(filename)
            case 6:
                print("===== Mark task as in-progress =====")
                tk.task_inprogress(filename)
            case 7:
                print("===== List done tasks =====")
                tk.list_done(filename)
            case 8:
                print("===== List tasks in-progress")
                tk.list_inprogress(filename)
            case 9:
                print("===== List undone tasks =====")
                tk.list_undone(filename)
            case 10:
                print("===== Quitting program =====")
                print(" ")
                raise SystemExit