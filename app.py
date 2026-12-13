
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
        padding: 1;
        border: round purple;
        background: #181825;
    }

    #sidebar {
        width: 24;
        height: 1fr;
        padding: 1;
        border: round #45475a;
        background: #1e1e2e;
    }

    #sidebar-title {
        color: #cba6f7;
        text-style: bold;
        text-align: center;
        height: 3;
    }

    #sidebar Button {
        width: 100%;
        margin-bottom: 1;
    }

    #main-panel {
        width: 1fr;
        height: 1fr;
        padding: 1 2;
    }

    #title {
        color: #cba6f7;
        text-style: bold;
        text-align: center;
        height: 3;
    }

    #stats {
        height: 5;
        margin-bottom: 1;
    }

    .stat-box {
        width: 1fr;
        border: round #45475a;
        padding: 0 1;
        content-align: center middle;
    }

    .stat-value {
        color: #cba6f7;
        text-style: bold;
        text-align: center;
    }

    .stat-label {
        color: #a6adc8;
        text-align: center;
    }

    #task-list {
        border: round #45475a;
        height: 1fr;
        min-height: 10;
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
        self.current_view = "all"

    def compose(self) -> ComposeResult:
        yield Header()

        with Horizontal(id="dashboard"):

            with Vertical(id="sidebar"):
                yield Static("WORKSPACE", id="sidebar-title")
                yield Button("Dashboard", id="nav-dashboard")
                yield Button("All Tasks", id="nav-all")
                yield Button("Pending", id="nav-pending")
                yield Button("Completed", id="nav-completed")

            with Vertical(id="main-panel"):
                yield Static("TASK MANAGER", id="title")
                yield Input(
                    placeholder="Search tasks...",
                    id="search-input"
                )

                with Horizontal(id="stats"):
                    with Vertical(classes="stat-box"):
                        yield Static("0", id="total-count", classes="stat-value")
                        yield Static("TOTAL", classes="stat-label")

                    with Vertical(classes="stat-box"):
                        yield Static("0", id="completed-count", classes="stat-value")
                        yield Static("COMPLETED", classes="stat-label")

                    with Vertical(classes="stat-box"):
                        yield Static("0", id="pending-count", classes="stat-value")
                        yield Static("PENDING", classes="stat-label")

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
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["completed"])
        pending = total - completed

        self.query_one("#total-count", Static).update(str(total))
        self.query_one("#completed-count", Static).update(str(completed))
        self.query_one("#pending-count", Static).update(str(pending))

        display = "YOUR TASKS\n\n"
        search_query = self.query_one("#search-input,Input").value.strip().lower()

        visible_tasks = []

        for index, task in enumerate(self.tasks, start=1):
                title = task["title"].lower()

                if search_query and search_query not in title:
                    continue

                if self.current_view == "pending" and task["completed"]:
                    continue

                if self.current_view == "completed" and not task["completed"]:
                    continue

                visible_tasks.append((index, task))
        if not visible_tasks:
            display += "No tasks available."
        else:
            for index, task in visible_tasks:
                status = "✓" if task["completed"] else "○"
                display += f"{index}. {status}  {task['title']}\n"

        self.query_one("#task-list", Static).update(display)

    


    def on_input_changed(self, event: Input.Changed):
        if event.input.id == "search-input":
            self.refresh_tasks()


    def on_button_pressed(self, event: Button.Pressed):
        button_id = event.button.id

        navigation = {
            "nav-dashboard": "all",
            "nav-all": "all",
            "nav-pending": "pending",
            "nav-completed": "completed"
        }

        if button_id in navigation:
            self.current_view = navigation[button_id]
            self.refresh_tasks()
            self.show_status("View changed.")
            return

        if button_id == "add":
            title_input = self.query_one("#task-title", Input)
            title = title_input.value

            if add_task(self.tasks, title):
                save_tasks(self.tasks)
                title_input.value = ""
                self.refresh_tasks()
                self.show_status("Task added successfully!")
            else:
                self.show_status("Task name cannot be empty.")

        elif button_id == "complete":
            self.update_task("complete")

        elif button_id == "delete":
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
