import reflex as rx

from seekers_operations.core.navigation.topbar import topbar
from seekers_operations.core.navigation.sidebar import sidebar
from seekers_operations.core.states.app_state import AppState
from seekers_operations.pages.page_router import page_router


def app_shell() -> rx.Component:
    return rx.box(
        topbar(),
        rx.flex(
            sidebar(),
            rx.box(
                page_router(),
                class_name="page-content",
                width="100%",
                min_width="0",
            ),
            class_name="app-body",
            width="100%",
            align="stretch",
        ),
        class_name="app-shell",
        min_height="100vh",
    )


app = rx.App(
    theme=rx.theme(
        appearance="dark",
        accent_color="blue",
        gray_color="slate",
        radius="large",
    ),
    stylesheets=["styles.css"]
)

app.add_page(app_shell, route="/", title="Seekers Operations")
