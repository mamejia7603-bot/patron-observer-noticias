"""Interfaces del patrón Observer.

Equivalen a java.util.Observable / java.util.Observer (Figura 3 del
enunciado), pero implementadas a mano: Observable está obsoleta desde
Java 9 y obliga a heredar de una clase concreta.
"""

from __future__ import annotations

import sys
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .noticia import Noticia


class Observador(ABC):
    """Interfaz Observer: todo suscriptor debe implementar actualizar()."""

    @abstractmethod
    def actualizar(self, sujeto: Sujeto, noticia: Noticia) -> None:
        """Equivale a update(Observable o, Object data) de Java."""


class Sujeto(ABC):
    """Interfaz Subject (Observable): gestiona y notifica observadores."""

    def __init__(self) -> None:
        self._observadores: list[Observador] = []

    def agregar_observador(self, observador: Observador) -> None:
        """addObserver(o): registra un observador (sin duplicados)."""
        if not isinstance(observador, Observador):
            raise TypeError("Solo se pueden suscribir objetos Observador")
        if observador not in self._observadores:
            self._observadores.append(observador)

    def eliminar_observador(self, observador: Observador) -> None:
        """deleteObserver(o): da de baja a un observador si estaba suscrito."""
        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar_observadores(self, noticia: Noticia) -> None:
        """notifyObservers(data): avisa a todos los suscritos.

        Se recorre una copia de la lista para que un observador pueda
        darse de baja durante la notificación, y el fallo de uno no
        impide que el resto reciba la noticia.
        """
        for observador in list(self._observadores):
            try:
                observador.actualizar(self, noticia)
            except Exception as error:  # aislamiento de fallos
                print(
                    f"[aviso] {observador} no pudo procesar la noticia: {error}",
                    file=sys.stderr,
                )

    @property
    def observadores(self) -> tuple[Observador, ...]:
        """Copia de solo lectura de los observadores registrados."""
        return tuple(self._observadores)
