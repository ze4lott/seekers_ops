import reflex as rx

from seekers_operations.core.states.app_state import AppState
from seekers_operations.pages.dashboard import dashboard_view
from seekers_operations.modulos.help.view import help_view
from seekers_operations.modulos.unidades.view import unidades_view
from seekers_operations.modulos.monitoreo.view import monitoreo_view
from seekers_operations.modulos.reportes.view import reportes_view


def page_router() -> rx.Component:
    return rx.match(
        AppState.pagina_activa,
        ("dashboard", dashboard_view()),
        ("help", help_view()),
        ("unidades", unidades_view()),
        ("monitoreo", monitoreo_view()),
        ("reportes", reportes_view()),
        dashboard_view(),
    )
