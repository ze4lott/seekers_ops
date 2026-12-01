# Seekers Operations — Frontend MVP

Frontend inicial de Seekers Operations construido con Reflex. Incluye shell de aplicación, navegación centralizada, sidebar, topbar, router por estado y vistas mock.

## Requisitos

- Python 3.10+
- Entorno virtual recomendado

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
reflex init
reflex run
```

Si `reflex init` pregunta por sobrescribir archivos, conserva `app.py` y `rxconfig.py` de este proyecto.

## Estructura

- `core/navigation`: topbar, sidebar y navbar_items.
- `core/states`: estado global de navegación.
- `pages`: dashboard y router.
- `modulos`: vistas independientes por módulo.
- `components`: componentes visuales reutilizables.
- `assets/styles.css`: identidad visual inicial.

## Nota

Los indicadores y actividades del Dashboard son datos ficticios para validar la interfaz. No existe backend ni integración con RedGPS en esta etapa.
