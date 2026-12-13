# Python Task Manager

A terminal-based task management application built with Python. It provides a command-line interface and an interactive terminal dashboard using Textual and Rich.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using JSON
- Interactive terminal dashboard
- Dashboard with live task statistics
- Sidebar navigation
- Filter tasks by All, Pending and Completed
- Live task search
- Modular Python architecture
- Automated unit tests

## Screenshots

### Dashboard

![Task Manager Dashboard](screenshots/dashboard.png)

### All Tasks

![All Tasks](screenshots/all-tasks.png)

### Pending Tasks

![Pending Tasks](screenshots/pending-tasks.png)

### Completed Tasks

![Completed Tasks](screenshots/completed-tasks.png)

### Search

![Search Tasks](screenshots/search.png)

## Tech Stack

- Python
- Textual
- Rich
- JSON
- Git and GitHub
- unittest

## Project Structure

```text
Python-Task-Manager/
│
├── main.py
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── test_operations.py
├── test_json.py
│
├── screenshots/
│   ├── dashboard.png
│   ├── all-tasks.png
│   ├── pending-tasks.png
│   ├── completed-tasks.png
│   └── search.png
│
└── task_manager/
    ├── __init__.py
    ├── operations.py
    └── storage.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sid5600/Python-Task-Manager.git
cd Python-Task-Manager
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Interactive Terminal Dashboard

```bash
python app.py
```

### Command-Line Version

```bash
python main.py
```

## Run Tests

```bash
python3 -m unittest test_operations -v
```

## Data Storage

Tasks are stored locally in `tasks.json` using JSON persistence.

The task data file is excluded from Git tracking to avoid uploading personal task data.

## Author

Siddhant Kumar Singh

GitHub: [@sid5600](https://github.com/sid5600)

---

This project was developed as a hands-on Python learning project, focusing on modular programming, file handling, data persistence, automated testing and terminal UI development.
