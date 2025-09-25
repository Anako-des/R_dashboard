import reflex as rx
from app.states.task_state import Task, TaskState


def form_field(
    label: str,
    placeholder: str,
    name: str,
    type: str = "text",
    default_value: rx.Var | str = "",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="text-sm font-medium text-gray-700 mb-1"),
        rx.el.input(
            placeholder=placeholder,
            name=name,
            type=type,
            default_value=default_value,
            class_name="w-full px-3 py-2 text-gray-800 bg-white border border-gray-300 rounded-lg focus:ring-2 focus:ring-violet-500 focus:border-violet-500 transition-colors",
        ),
        class_name="w-full",
    )


def task_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.el.button(
                rx.icon("plus", size=16, class_name="mr-2"),
                "Add Task",
                on_click=lambda: TaskState.open_modal(None),
                class_name="flex items-center bg-violet-600 text-white font-semibold px-4 py-2 rounded-lg hover:bg-violet-700 transition-all duration-200 shadow-sm hover:shadow-md",
            )
        ),
        rx.dialog.content(
            rx.el.form(
                rx.dialog.title(
                    rx.cond(TaskState.editing_task_id, "Edit Task", "Create New Task"),
                    class_name="text-xl font-bold text-gray-900 mb-4",
                ),
                rx.el.div(
                    form_field(
                        "Title",
                        "e.g., Finalize presentation",
                        "title",
                        default_value=TaskState.form_title,
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Description",
                            class_name="text-sm font-medium text-gray-700 mb-1",
                        ),
                        rx.el.textarea(
                            placeholder="Add more details...",
                            name="description",
                            default_value=TaskState.form_description,
                            class_name="w-full px-3 py-2 text-gray-800 bg-white border border-gray-300 rounded-lg focus:ring-2 focus:ring-violet-500 focus:border-violet-500 transition-colors h-24",
                        ),
                        class_name="w-full",
                    ),
                    rx.el.div(
                        form_field(
                            "Due Date",
                            "",
                            "due_date",
                            type="date",
                            default_value=TaskState.form_due_date,
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Priority",
                                class_name="text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.select.root(
                                rx.select.trigger(
                                    placeholder="Select priority...",
                                    class_name="w-full",
                                ),
                                rx.select.content(
                                    rx.select.item("High", value="High"),
                                    rx.select.item("Medium", value="Medium"),
                                    rx.select.item("Low", value="Low"),
                                ),
                                name="priority",
                                default_value=TaskState.form_priority,
                            ),
                            class_name="w-full",
                        ),
                        class_name="flex gap-4 w-full",
                    ),
                    class_name="flex flex-col gap-4",
                ),
                rx.el.div(
                    rx.dialog.close(
                        rx.el.button(
                            "Cancel",
                            type="button",
                            on_click=TaskState.close_modal,
                            class_name="px-4 py-2 bg-gray-100 text-gray-700 font-semibold rounded-lg hover:bg-gray-200 transition-colors",
                        )
                    ),
                    rx.el.button(
                        "Save Task",
                        type="submit",
                        class_name="px-4 py-2 bg-violet-600 text-white font-semibold rounded-lg hover:bg-violet-700 transition-colors",
                    ),
                    class_name="flex justify-end gap-3 mt-6",
                ),
                on_submit=TaskState.handle_submit,
            ),
            style={"max_width": "500px", "border_radius": "12px"},
        ),
        open=TaskState.is_modal_open,
    )