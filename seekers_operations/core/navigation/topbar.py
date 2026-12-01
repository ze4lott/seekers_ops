import reflex as rx

from seekers_operations.core.states.app_state import AppState


def topbar() -> rx.Component:
    return rx.hstack(
        rx.hstack(
            rx.icon_button(
                rx.icon("menu", size=20),
                on_click=AppState.toggle_sidebar,
                variant="ghost",
                aria_label="Abrir o cerrar menú",
                class_name="topbar-trigger",
            ),
            rx.box(
                rx.icon("radar", size=22, color="#60A5FA"),
                class_name="brand-mark",
            ),
            rx.vstack(
                rx.text("SEEKERS", class_name="brand-name"),
                rx.text("OPERATIONS", class_name="brand-caption"),
                spacing="0",
                align="start",
            ),
            spacing="3",
            align="center",
        ),
        rx.spacer(),
        rx.hstack(
            rx.badge("OPERACIONES", color_scheme="blue", variant="soft"),
            rx.avatar(fallback="GS", size="2"),
            align="center",
            spacing="3",
        ),
        class_name="topbar",
        width="100%",
        height="68px",
        padding_x="24px",
        align="center",
    )
