"""Objeto de datos que viaja del sujeto a los observadores."""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class Noticia:
    """Noticia inmutable enviada por un reportero.

    Es inmutable (frozen) para que ningún observador pueda modificarla
    mientras se está notificando al resto.
    """

    reportero: str
    titular: str
    fecha: datetime = field(default_factory=datetime.now)

    def __str__(self) -> str:
        return f"{self.reportero} – {self.titular}"
