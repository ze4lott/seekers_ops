import reflex as rx

from seekers_operations.core.navigation.navbar_items import navbar_items
from seekers_operations.core.states.app_state import AppState


def _nav_item(item: dict) -> rx.Component:
    return rx.button(
        rx.icon(tag=item["icon"], size=18),
        rx.text(item["label"], class_name="nav-label"),
        on_click=AppState.navegar(item["route"]),
        variant="ghost",
        width="100%",
        justify="start",  # Alineación izquierda
        class_name=rx.cond(
            AppState.pagina_activa == item["route"],
            "nav-item nav-item-active",
            "nav-item",
        ),
    )


def sidebar() -> rx.Component:
    return rx.cond(
        AppState.sidebar_abierto,
        rx.box(
            rx.vstack(
                rx.foreach(navbar_items, _nav_item),
                width="100%",
                align="stretch",
                spacing="2",
            ),
            class_name="sidebar",
            width="260px",
            min_width="260px",
        ),
        rx.box(width="0px", min_width="0px"),
    )
