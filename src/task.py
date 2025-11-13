import json
from datetime import datetime
import os
from pprint import pprint

def add_task(filename):
    print(" ")
    try:
        with open(filename, "r") as file :
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = []
    
    id = input("ID of the task : ")
    description = input("Description of the task : ")
    status = "todo"
    created_at = datetime.now()
    updated_at = created_at
    new_task = {"id": id, "description": description, "status": status, "created_at": created_at.isoformat(), "updated_at": updated_at.isoformat()}
    tasks.append(new_task)
    with open(filename, "w") as file:
        json.dump(tasks, file, indent=4)
    print("Task added")

def del_task(filename):
    print(" ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    id_del = input("ID of the task you want to delete : ")
    with open(filename, "r") as file:
        task_del = json.load(file)
        infile = any(str(t["id"]).lower() == id_del.lower() for t in task_del)
        if infile:
            new_task2 = [t for t in task_del if t["id"] != id_del]
            tasks = new_task2
            with open(filename, "w") as file:
                json.dump(tasks, file, indent=4)
            print("Task deleted")
            return tasks, filename
        else:
            print("This ID doesn't exist.")

def edit_task(filename):
    print(" ")
    id_edit = input("ID of the task you want to edit : ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    for t in tasks:
        if str(t["id"]) == id_edit:
            new_desc = input("Enter the new description : ")
            updated_at = datetime.now().isoformat()
            t["description"] = new_desc
            t["updated_at"] = updated_at
            with open(filename, "w") as file:
                json.dump(tasks, file, indent=4)
            print("Task updated")
  
def list_tasks(filename):
    print(" ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    for t in tasks:
        print("Task ID : ", t["id"])
        print("Task description : ", t["description"])
        print("Task status : ", t["status"])
        print("Creation date : ", t["created_at"])
        print("Edition date : ", t["updated_at"])
        print(" ")

def task_done(filename):
    print(" ")
    id_done = input("ID of the task you want to mark as done : ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    for t in tasks:
        if str(t["id"]) == id_done:
            t["status"] = "done"
            t["updated_at"] = datetime.now().isoformat()
            with open(filename, "w") as file:
                json.dump(tasks, file, indent=4)
            print("Task marked as done")

def task_inprogress(filename):
    print(" ")
    id_inprogress = input("ID of the task you want to mark as in-progress : ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    for t in tasks:
        if str(t["id"]) == id_inprogress:
            t["status"] = "in-progress"
            t["updated_at"] = datetime.now().isoformat()
            with open(filename, "w") as file:
                json.dump(tasks, file, indent=4)
            print("Task marked as in-progress")

def list_done(filename):
    print(" ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return

    for t in tasks:
        if str(t["status"]) == "done":
            print("Task ID : ", t["id"])
            print("Task description : ", t["description"])
            print("Task status : ", t["status"])
            print("Creation date : ", t["created_at"])
            print("Edition date : ", t["updated_at"])
            print(" ")

def list_inprogress(filename):
    print(" ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return

    for t in tasks:
        if str(t["status"]) == "in-progress":
            print("Task ID : ", t["id"])
            print("Task description : ", t["description"])
            print("Task status : ", t["status"])
            print("Creation date : ", t["created_at"])
            print("Edition date : ", t["updated_at"])
            print(" ")

def list_undone(filename):
    print(" ")
    try:
        with open(filename, "r") as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No task found")
        return
    
    for t in tasks:
        if str(t["status"]) == "in-progress" or str(t["status"]) == "todo":
            print("Task ID : ", t["id"])
            print("Task description : ", t["description"])
            print("Task status : ", t["status"])
            print("Creation date : ", t["created_at"])
            print("Edition date : ", t["updated_at"])
            print(" ")
        