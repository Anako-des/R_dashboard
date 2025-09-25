import reflex as rx
from typing import TypedDict, Literal
import uuid
import datetime

Priority = Literal["Low", "Medium", "High"]
Status = Literal["To Do", "In Progress", "Done"]


class Task(TypedDict):
    id: str
    title: str
    description: str
    priority: Priority
    due_date: str
    status: Status


class TaskState(rx.State):
    tasks: list[Task] = [
        Task(
            id=str(uuid.uuid4()),
            title="Design the new dashboard",
            description="Create mockups for the new analytics dashboard.",
            priority="High",
            due_date="2024-07-15",
            status="In Progress",
        ),
        Task(
            id=str(uuid.uuid4()),
            title="Develop API endpoints",
            description="Implement the user authentication and profile endpoints.",
            priority="High",
            due_date="2024-07-20",
            status="To Do",
        ),
        Task(
            id=str(uuid.uuid4()),
            title="Write documentation",
            description="Document the new features for the upcoming release.",
            priority="Medium",
            due_date="2024-07-25",
            status="To Do",
        ),
        Task(
            id=str(uuid.uuid4()),
            title="Test mobile responsiveness",
            description="Ensure the application looks good on all devices.",
            priority="Low",
            due_date="2024-07-18",
            status="Done",
        ),
        Task(
            id=str(uuid.uuid4()),
            title="Refactor the database schema",
            description="Optimize the database for better performance.",
            priority="Medium",
            due_date="2024-08-01",
            status="To Do",
        ),
    ]
    is_modal_open: bool = False
    editing_task_id: str | None = None
    form_title: str = ""
    form_description: str = ""
    form_priority: Priority = "Medium"
    form_due_date: str = ""
    filter_status: str = "All"
    filter_priority: str = "All"

    @rx.var
    def filtered_tasks(self) -> list[Task]:
        def filter_func(task: Task) -> bool:
            status_match = (
                self.filter_status == "All" or task["status"] == self.filter_status
            )
            priority_match = (
                self.filter_priority == "All"
                or task["priority"] == self.filter_priority
            )
            return status_match and priority_match

        return [task for task in self.tasks if filter_func(task)]

    @rx.var
    def todo_count(self) -> int:
        return len([t for t in self.tasks if t["status"] == "To Do"])

    @rx.var
    def in_progress_count(self) -> int:
        return len([t for t in self.tasks if t["status"] == "In Progress"])

    @rx.var
    def done_count(self) -> int:
        return len([t for t in self.tasks if t["status"] == "Done"])

    @rx.event
    def open_modal(self, task_id: str | None = None):
        self.is_modal_open = True
        if task_id:
            self.editing_task_id = task_id
            task = next((t for t in self.tasks if t["id"] == task_id), None)
            if task:
                self.form_title = task["title"]
                self.form_description = task["description"]
                self.form_priority = task["priority"]
                self.form_due_date = task["due_date"]
        else:
            self.editing_task_id = None
            self._reset_form()

    @rx.event
    def close_modal(self):
        self.is_modal_open = False
        self.editing_task_id = None
        self._reset_form()

    @rx.event
    def handle_submit(self, form_data: dict):
        title = form_data.get("title", "").strip()
        if not title:
            return rx.toast.error("Title is required.")
        new_task_data = {
            "title": title,
            "description": form_data.get("description", ""),
            "priority": form_data.get("priority", "Medium"),
            "due_date": form_data.get("due_date", datetime.date.today().isoformat()),
        }
        if self.editing_task_id:
            task_index = next(
                (
                    i
                    for i, t in enumerate(self.tasks)
                    if t["id"] == self.editing_task_id
                ),
                -1,
            )
            if task_index != -1:
                self.tasks[task_index].update(new_task_data)
        else:
            new_task = Task(id=str(uuid.uuid4()), status="To Do", **new_task_data)
            self.tasks.append(new_task)
        yield TaskState.close_modal()
        yield rx.toast.success(f"Task '{new_task_data['title']}' saved!")

    @rx.event
    def delete_task(self, task_id: str):
        task_title = next(
            (t["title"] for t in self.tasks if t["id"] == task_id), "Task"
        )
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        yield rx.toast.info(f"Deleted '{task_title}'.")

    @rx.event
    def update_task_status(self, task_id: str, status: Status):
        task_index = next(
            (i for i, t in enumerate(self.tasks) if t["id"] == task_id), -1
        )
        if task_index != -1:
            self.tasks[task_index]["status"] = status

    def _reset_form(self):
        self.form_title = ""
        self.form_description = ""
        self.form_priority = "Medium"
        self.form_due_date = ""