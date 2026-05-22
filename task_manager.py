# task_manager.py
import json, os

DATA_FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE) as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(title):
    tasks = load_tasks()
    tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    save_tasks(tasks)
    print(f"Added: {title}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks.")
    for t in tasks:
        status = "✓" if t["done"] else "○"
        print(f"[{status}] {t['id']}. {t['title']}")

def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Completed: {t['title']}")
            return
    print("Task not found.")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "add":    add_task(" ".join(sys.argv[2:]))
    elif cmd == "list": list_tasks()
    elif cmd == "done": complete_task(int(sys.argv[2]))
    else: print("Commands: add <title> | list | done <id>")