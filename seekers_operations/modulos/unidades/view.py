from seekers_operations.modulos.help.view import _module_placeholder


def unidades_view():
    return _module_placeholder(
        "Unidades sin reportar",
        "Seguimiento de unidades que superan el umbral de tiempo sin transmitir.",
        "radio-tower",
    )
