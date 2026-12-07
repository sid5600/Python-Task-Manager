import json

tasks = [
    {"title": "Learn Python", "completed": False},
    {"title": "Practice coding", "completed": True}
]

# Save data
with open("tasks.json", "w") as file:
    json.dump(tasks, file, indent=4)

# Read data
with open("tasks.json", "r") as file:
    saved_tasks = json.load(file)

print(saved_tasks)
