"""Sistema de noticias implementado con el patrón de comportamiento Observer."""

from .noticia import Noticia
from .observer import Observador, Sujeto
from .central import CentralNoticias
from .reportero import Reportero
from .suscriptores import AppMovil, CanalTV, PaginaWeb

__all__ = [
    "Noticia",
    "Observador",
    "Sujeto",
    "CentralNoticias",
    "Reportero",
    "PaginaWeb",
    "CanalTV",
    "AppMovil",
]
