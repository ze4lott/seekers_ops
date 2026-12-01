import reflex as rx


def kpi_card(title: str, value: str, detail: str, icon: str, tone: str = "blue") -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(rx.icon(icon, size=19), class_name=f"kpi-icon kpi-{tone}"),
            rx.spacer(),
            rx.text("MOCK", class_name="mock-label"),
            align="center",
        ),
        rx.vstack(
            rx.text(title, class_name="kpi-title"),
            rx.heading(value, size="7", class_name="kpi-value"),
            rx.text(detail, class_name="kpi-detail"),
            align="start",
            spacing="1",
        ),
        class_name="kpi-card",
        width="100%",
    )
