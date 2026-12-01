"""Configuración centralizada de navegación."""

navbar_items = [
    {
        "label": "Dashboard",
        "icon": "layout-dashboard",
        "route": "dashboard",
        "section": "GENERAL",
    },
    {
        "label": "Líneas reportadas a Help",
        "icon": "life-buoy",
        "route": "help",
        "section": "OPERACIONES",
    },
    {
        "label": "Unidades sin reportar",
        "icon": "radio-tower",
        "route": "unidades",
        "section": "OPERACIONES",
    },
    {
        "label": "Bitácora de monitoreo",
        "icon": "clipboard-list",
        "route": "monitoreo",
        "section": "OPERACIONES",
    },
    {
        "label": "Reportes e indicadores",
        "icon": "chart-no-axes-combined",
        "route": "reportes",
        "section": "ANÁLISIS",
    },
]
