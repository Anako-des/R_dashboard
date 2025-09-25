import reflex as rx
from app.states.task_state import Task, TaskState


def priority_badge(priority: rx.Var[str]) -> rx.Component:
    return rx.el.span(
        priority,
        class_name=rx.match(
            priority,
            (
                "High",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-red-100 text-red-800",
            ),
            (
                "Medium",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-yellow-100 text-yellow-800",
            ),
            (
                "Low",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-green-100 text-green-800",
            ),
            "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-gray-100 text-gray-800",
        ),
    )


def status_badge(status: rx.Var[str]) -> rx.Component:
    return rx.el.span(
        status,
        class_name=rx.match(
            status,
            (
                "To Do",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-gray-100 text-gray-800",
            ),
            (
                "In Progress",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-blue-100 text-blue-800",
            ),
            (
                "Done",
                "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-violet-100 text-violet-800",
            ),
            "text-xs font-semibold px-2.5 py-0.5 rounded-full bg-gray-100 text-gray-800",
        ),
    )


def task_item(task: Task) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(task["title"], class_name="font-semibold text-gray-800"),
                rx.el.p(task["description"], class_name="text-sm text-gray-500 mt-1"),
                class_name="flex-1",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", size=14),
                    on_click=lambda: TaskState.open_modal(task["id"]),
                    class_name="p-1.5 text-gray-500 hover:text-violet-600 hover:bg-gray-100 rounded-md transition-colors",
                ),
                rx.el.button(
                    rx.icon("trash-2", size=14),
                    on_click=lambda: TaskState.delete_task(task["id"]),
                    class_name="p-1.5 text-gray-500 hover:text-red-600 hover:bg-gray-100 rounded-md transition-colors",
                ),
                class_name="flex items-center gap-1",
            ),
            class_name="flex justify-between items-start",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("calendar", size=14, class_name="text-gray-400 mr-1.5"),
                rx.el.span(task["due_date"], class_name="text-sm text-gray-600"),
                class_name="flex items-center",
            ),
            rx.el.div(
                priority_badge(task["priority"]),
                status_badge(task["status"]),
                class_name="flex items-center gap-2",
            ),
            class_name="flex justify-between items-center mt-4",
        ),
        class_name="bg-white p-4 rounded-xl border border-gray-200 shadow-sm hover:shadow-md hover:-translate-y-0.5 transition-all duration-200",
    )