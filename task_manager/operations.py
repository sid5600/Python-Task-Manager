
def add_task(tasks, title):
    if not title.strip():
        return False

    task = {
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    return True


def view_tasks(tasks):
    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['title']} [{status}]")


def complete_task(tasks, number):
    if number < 1 or number > len(tasks):
        return False

    index = number - 1

    if tasks[index]["completed"]:
        return False

    tasks[index]["completed"] = True
    return True


def delete_task(tasks, number):
    if number < 1 or number > len(tasks):
        return False

    tasks.pop(number - 1)
    return True

