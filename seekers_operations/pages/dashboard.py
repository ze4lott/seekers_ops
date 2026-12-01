import reflex as rx

from seekers_operations.components.kpi_card import kpi_card


def dashboard_view() -> rx.Component:
    return rx.vstack(
        rx.vstack(
            rx.text("CENTRO DE OPERACIONES", class_name="eyebrow"),
            rx.heading("Dashboard", size="8"),
            rx.text(
                "Resumen general de la actividad operativa de G3 Seekers México.",
                class_name="page-description",
            ),
            align="start",
            spacing="2",
            width="100%",
        ),
        rx.grid(
            kpi_card("Líneas reportadas a Help", "12", "Pendientes de atención", "life-buoy", "blue"),
            kpi_card("Unidades sin reportar", "08", "Más de 48 horas", "radio-tower", "amber"),
            kpi_card("Actividades del turno", "36", "Registros de monitoristas", "clipboard-list", "green"),
            kpi_card("Monitoristas", "04", "Actividad registrada hoy", "users", "violet"),
            columns={"initial": "1", "sm": "2", "lg": "4"},
            spacing="4",
            width="100%",
        ),
        rx.grid(
            rx.box(
                rx.hstack(
                    rx.heading("Actividad reciente", size="4"),
                    rx.spacer(),
                    rx.badge("DATOS DE DEMOSTRACIÓN", color_scheme="gray"),
                    width="100%",
                    align="center",
                ),
                rx.vstack(
                    _activity_row("Unidad reportada a Help", "Hace 12 minutos", "Pendiente", "amber"),
                    _activity_row("Seguimiento de unidad", "Hace 28 minutos", "En seguimiento", "blue"),
                    _activity_row("Cierre de actividad", "Hace 43 minutos", "Resuelto", "green"),
                    width="100%",
                    align="stretch",
                    spacing="3",
                ),
                class_name="panel-card",
                grid_column={"initial": "span 1", "lg": "span 2"},
            ),
            rx.box(
                rx.heading("Estado operativo", size="4"),
                rx.text("Indicadores ilustrativos para validar la interfaz.", class_name="kpi-detail"),
                rx.vstack(
                    _status_line("Help", "12 casos", "amber"),
                    _status_line("Unidades +48 h", "08 unidades", "red"),
                    _status_line("Bitácoras", "36 registros", "green"),
                    width="100%",
                    align="stretch",
                    spacing="4",
                ),
                class_name="panel-card",
            ),
            columns={"initial": "1", "lg": "3"},
            spacing="4",
            width="100%",
        ),
        width="100%",
        align="stretch",
        spacing="6",
    )


def _activity_row(title: str, time: str, status: str, tone: str) -> rx.Component:
    return rx.hstack(
        rx.box(class_name=f"status-dot dot-{tone}"),
        rx.vstack(
            rx.text(title, class_name="activity-title"),
            rx.text(time, class_name="activity-time"),
            align="start",
            spacing="0",
            flex="1",
        ),
        rx.badge(status, color_scheme=tone, variant="soft"),
        width="100%",
        align="center",
    )


def _status_line(label: str, value: str, tone: str) -> rx.Component:
    return rx.hstack(
        rx.box(class_name=f"status-dot dot-{tone}"),
        rx.text(label, class_name="activity-title", flex="1"),
        rx.text(value, class_name="activity-time"),
        width="100%",
        align="center",
    )
