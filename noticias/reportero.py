"""Reporteros: productores de noticias."""

from .central import CentralNoticias
from .noticia import Noticia


class Reportero:
    """Envía noticias a la central. No sabe quién las recibirá."""

    def __init__(self, nombre: str, central: CentralNoticias) -> None:
        self.nombre = nombre
        self._central = central

    def reportar(self, titular: str) -> Noticia:
        titular = titular.strip()
        if not titular:
            raise ValueError("El titular no puede estar vacío")
        noticia = Noticia(reportero=self.nombre, titular=titular)
        self._central.publicar(noticia)
        return noticia

    def __repr__(self) -> str:
        return f"Reportero({self.nombre!r})"
