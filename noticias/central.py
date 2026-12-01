"""Sujeto concreto: la central de noticias (caja «Noticias» de la Figura 1)."""

from __future__ import annotations

from .noticia import Noticia
from .observer import Sujeto


class CentralNoticias(Sujeto):
    """Recibe las noticias de los reporteros y las difunde a los suscriptores.

    No conoce ninguna clase concreta de salida (Web, TV, App): solo trabaja
    con la interfaz Observador, por lo que se pueden añadir canales nuevos
    sin modificar esta clase.
    """

    def __init__(self) -> None:
        super().__init__()
        self._ultima_noticia: Noticia | None = None
        self._historial: list[Noticia] = []

    def publicar(self, noticia: Noticia) -> None:
        """Guarda el nuevo estado y lo notifica (antes: Actualizar())."""
        self._ultima_noticia = noticia
        self._historial.append(noticia)
        self.notificar_observadores(noticia)

    @property
    def ultima_noticia(self) -> Noticia | None:
        """Estado actual del sujeto, disponible para el modelo pull."""
        return self._ultima_noticia

    @property
    def historial(self) -> tuple[Noticia, ...]:
        return tuple(self._historial)
