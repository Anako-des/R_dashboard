import reflex as rx
from app.states.task_state import TaskState


def filter_button(
    text: str, value: str, state_var: rx.Var[str], state_setter
) -> rx.Component:
    is_active = state_var == value
    return rx.el.button(
        text,
        on_click=lambda: state_setter(value),
        class_name=rx.cond(
            is_active,
            "w-full text-left px-4 py-2 rounded-lg bg-violet-100 text-violet-700 font-semibold",
            "w-full text-left px-4 py-2 rounded-lg text-gray-500 hover:bg-gray-100 hover:text-gray-800 font-medium",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("layout-dashboard", class_name="text-violet-500"),
                rx.el.h1("TaskFlow", class_name="text-2xl font-bold text-gray-800"),
                class_name="flex items-center gap-3 p-4",
            ),
            rx.el.nav(
                rx.el.div(
                    rx.el.h3(
                        "Status",
                        class_name="px-4 text-sm font-semibold text-gray-400 uppercase tracking-wider mb-2",
                    ),
                    filter_button(
                        "All",
                        "All",
                        TaskState.filter_status,
                        TaskState.set_filter_status,
                    ),
                    filter_button(
                        "To Do",
                        "To Do",
                        TaskState.filter_status,
                        TaskState.set_filter_status,
                    ),
                    filter_button(
                        "In Progress",
                        "In Progress",
                        TaskState.filter_status,
                        TaskState.set_filter_status,
                    ),
                    filter_button(
                        "Done",
                        "Done",
                        TaskState.filter_status,
                        TaskState.set_filter_status,
                    ),
                    class_name="flex flex-col gap-1",
                ),
                rx.el.div(
                    rx.el.h3(
                        "Priority",
                        class_name="px-4 text-sm font-semibold text-gray-400 uppercase tracking-wider mb-2 mt-6",
                    ),
                    filter_button(
                        "All",
                        "All",
                        TaskState.filter_priority,
                        TaskState.set_filter_priority,
                    ),
                    filter_button(
                        "High",
                        "High",
                        TaskState.filter_priority,
                        TaskState.set_filter_priority,
                    ),
                    filter_button(
                        "Medium",
                        "Medium",
                        TaskState.filter_priority,
                        TaskState.set_filter_priority,
                    ),
                    filter_button(
                        "Low",
                        "Low",
                        TaskState.filter_priority,
                        TaskState.set_filter_priority,
                    ),
                    class_name="flex flex-col gap-1",
                ),
                class_name="flex flex-col gap-4 py-4",
            ),
            class_name="flex flex-col",
        ),
        class_name="h-screen w-64 bg-gray-50 border-r border-gray-200 p-4 fixed top-0 left-0",
    )