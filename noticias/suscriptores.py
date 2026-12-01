"""Observadores concretos: los tres tipos de salida del sistema."""

from .noticia import Noticia
from .observer import Observador, Sujeto


class SuscriptorBase(Observador):
    """Comportamiento común: imprimir con su prefijo y guardar lo recibido."""

    prefijo = "?"

    def __init__(self) -> None:
        self.recibidas: list[Noticia] = []

    def actualizar(self, sujeto: Sujeto, noticia: Noticia) -> None:
        self.recibidas.append(noticia)
        print(self.formatear(noticia))

    def formatear(self, noticia: Noticia) -> str:
        return f"{self.prefijo} – {noticia.titular}"

    def __str__(self) -> str:
        return self.prefijo


class PaginaWeb(SuscriptorBase):
    """Publica la noticia en la página web."""

    prefijo = "Web"


class CanalTV(SuscriptorBase):
    """Emite la noticia en el canal de televisión."""

    prefijo = "TV"


class AppMovil(SuscriptorBase):
    """Envía una notificación push a la app móvil."""

    prefijo = "App"
