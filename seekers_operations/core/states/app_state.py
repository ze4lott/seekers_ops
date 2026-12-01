import reflex as rx


class AppState(rx.State):
    """Estado global de navegación y composición de la aplicación."""

    pagina_activa: str = "dashboard"
    sidebar_abierto: bool = True

    def navegar(self, pagina: str):
        self.pagina_activa = pagina

    def toggle_sidebar(self):
        self.sidebar_abierto = not self.sidebar_abierto
