
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Input, Button

from task_manager.storage import load_tasks, save_tasks
from task_manager.operations import (
    add_task,
    complete_task,
    delete_task
)


class TaskManagerApp(App):

    CSS = """
    Screen {
        background: #11111b;
    }

    #dashboard {
        width: 100%;
        height: 1fr;
        margin: 0;
        padding: 2 3;
        border: round purple;
        background: #181825;
    }

    #title {
        color: #cba6f7;
        text-style: bold;
        text-align: center;
        height: 3;
    }

    #task-list {
        border: round #45475a;
        height: 1fr;
        min-height: 15;
        padding: 1 2;
        color: #cdd6f4;
    }

    #task-title {
        width: 1fr;
    }

    #task-number {
        width: 1fr;
    }

    Button {
        margin-left: 1;
    }

    #status {
        height: 2;
        color: #a6adc8;
        content-align: center middle;
    }
    """

    def __init__(self):
        super().__init__()
        self.tasks = load_tasks()

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="dashboard"):
            yield Static("TASK MANAGER", id="title")
            yield Static("", id="task-list")

            with Horizontal():
                yield Input(
                    placeholder="Enter a task...",
                    id="task-title"
                )
                yield Button("Add Task", id="add")

            with Horizontal():
                yield Input(
                    placeholder="Enter task number...",
                    id="task-number"
                )
                yield Button("Complete", id="complete")
                yield Button("Delete", id="delete")

            yield Static("Ready", id="status")

        yield Footer()

    def on_mount(self):
        self.refresh_tasks()

    def refresh_tasks(self):
        display = "YOUR TASKS\n\n"

        if not self.tasks:
            display += "No tasks available."
        else:
            for index, task in enumerate(self.tasks, start=1):
                status = "✓" if task["completed"] else "○"
                display += f"{index}. {status}  {task['title']}\n"

        self.query_one("#task-list", Static).update(display)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "add":
            title_input = self.query_one("#task-title", Input)
            title = title_input.value

            if add_task(self.tasks, title):
                save_tasks(self.tasks)
                title_input.value = ""
                self.refresh_tasks()
                self.show_status("Task added successfully!")
            else:
                self.show_status("Task name cannot be empty.")

        elif event.button.id == "complete":
            self.update_task("complete")

        elif event.button.id == "delete":
            self.update_task("delete")

    def update_task(self, action):
        number_input = self.query_one("#task-number", Input)

        try:
            number = int(number_input.value)

            if action == "complete":
                success = complete_task(self.tasks, number)
            else:
                success = delete_task(self.tasks, number)

            if success:
                save_tasks(self.tasks)
                self.refresh_tasks()
                self.show_status("Task updated successfully!")
            else:
                self.show_status("Invalid task number or task already completed.")

            number_input.value = ""

        except ValueError:
            self.show_status("Enter a valid task number.")

    def show_status(self, message):
        self.query_one("#status", Static).update(message)


if __name__ == "__main__":
    TaskManagerApp().run()
