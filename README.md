# Python Task Manager

A terminal-based task management application built with Python. It provides a command-line interface and an interactive terminal dashboard using Textual and Rich.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using JSON
- Interactive terminal user interface
- Modular Python architecture
- Automated unit tests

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

The task data file is excluded from Git tracking.

## Author

Siddhant Kumar Singh

GitHub: [@sid5600](https://github.com/sid5600)

---

This project was developed as a hands-on Python learning project, focusing on modular programming, file handling, testing and terminal UI development.
