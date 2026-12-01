import reflex as rx


def help_view() -> rx.Component:
    return _module_placeholder(
        "Líneas reportadas a Help",
        "Control y seguimiento de líneas telefónicas o SIM reportadas al área de soporte.",
        "life-buoy",
    )


def _module_placeholder(title: str, description: str, icon: str) -> rx.Component:
    return rx.vstack(
        rx.icon(icon, size=30, color="#60A5FA"),
        rx.heading(title, size="8"),
        rx.text(description, class_name="page-description"),
        rx.box(
            rx.heading("Módulo preparado", size="4"),
            rx.text("La interfaz y los flujos de este módulo se construirán en la siguiente iteración.", class_name="kpi-detail"),
            class_name="panel-card",
            width="100%",
        ),
        align="start",
        width="100%",
        spacing="3",
    )
