import reflex as rx
from app.states.task_state import TaskState
from app.components.sidebar import sidebar
from app.components.task_modal import task_modal
from app.components.task_item import task_item


def stats_card(
    title: str, value: rx.Var[int], icon_name: str, color_class: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon_name, class_name=f"text-xl {color_class}"),
            class_name=f"p-3 rounded-lg bg-opacity-10 {color_class.replace('text-', 'bg-')}",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-2xl font-bold text-gray-800"),
        ),
        class_name="flex items-center gap-4 bg-white p-4 rounded-xl border border-gray-200 shadow-sm",
    )


def index() -> rx.Component:
    return rx.el.main(
        sidebar(),
        rx.el.div(
            rx.el.header(
                rx.el.h1("Tasks", class_name="text-3xl font-bold text-gray-900"),
                task_modal(),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                stats_card("To Do", TaskState.todo_count, "list-todo", "text-blue-500"),
                stats_card(
                    "In Progress",
                    TaskState.in_progress_count,
                    "loader-circle",
                    "text-yellow-500",
                ),
                stats_card(
                    "Completed", TaskState.done_count, "square_check", "text-violet-500"
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8",
            ),
            rx.el.div(
                rx.cond(
                    TaskState.filtered_tasks.length() > 0,
                    rx.el.div(
                        rx.foreach(TaskState.filtered_tasks, task_item),
                        class_name="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-6",
                    ),
                    rx.el.div(
                        rx.icon("folder-check", size=48, class_name="text-gray-300"),
                        rx.el.h3(
                            "All tasks completed!",
                            class_name="text-xl font-semibold text-gray-500 mt-4",
                        ),
                        rx.el.p(
                            "Looks like you're all caught up.",
                            class_name="text-gray-400",
                        ),
                        class_name="flex flex-col items-center justify-center text-center p-16 bg-gray-50 rounded-xl border-2 border-dashed border-gray-200",
                    ),
                )
            ),
            class_name="p-8",
        ),
        class_name="ml-64 font-['Lora'] bg-gray-50 min-h-screen",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Lora:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)