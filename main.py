"""Simulación por consola del sistema de noticias con el patrón Observer.

Uso:
    python main.py          modo interactivo (entrada y salida por pantalla)
    python main.py --demo   reproduce el escenario del enunciado
"""

from __future__ import annotations

import argparse
import re
import sys

from noticias import AppMovil, CanalTV, CentralNoticias, PaginaWeb, Reportero

NUM_REPORTEROS = 4

AYUDA = """\
Escriba una noticia con el formato:  <n.º de reportero> <titular>
  Ejemplos:  1 La bolsa ha caído
             Reportero 3 – El Real Madrid de nuevo gana la Champions
Comandos:
  /baja <web|tv|app>   da de baja un canal (deja de recibir noticias)
  /alta <web|tv|app>   vuelve a suscribir un canal
  /canales             muestra los canales suscritos
  /ayuda               muestra esta ayuda
  /salir               termina la simulación"""

PATRON_NOTICIA = re.compile(r"^(?:reportero\s*)?(\d+)\s*[-–:]?\s*(.+)$", re.IGNORECASE)


class Simulador:
    """Arma el sistema (4 reporteros, 3 salidas) e interpreta la entrada."""

    def __init__(self) -> None:
        self.central = CentralNoticias()
        self.canales = {"web": PaginaWeb(), "tv": CanalTV(), "app": AppMovil()}
        for canal in self.canales.values():
            self.central.agregar_observador(canal)
        self.reporteros = [
            Reportero(f"Reportero {i}", self.central)
            for i in range(1, NUM_REPORTEROS + 1)
        ]

    def procesar(self, linea: str) -> bool:
        """Procesa una línea de entrada. Devuelve False si hay que salir."""
        linea = linea.strip()
        if not linea:
            return True
        if linea.startswith("/"):
            return self._comando(linea)

        coincidencia = PATRON_NOTICIA.match(linea)
        if not coincidencia:
            print("Formato no válido. Escriba /ayuda para ver ejemplos.")
            return True
        numero, titular = int(coincidencia.group(1)), coincidencia.group(2)
        if not 1 <= numero <= NUM_REPORTEROS:
            print(f"Solo hay reporteros del 1 al {NUM_REPORTEROS}.")
            return True
        self.reporteros[numero - 1].reportar(titular)
        return True

    def _comando(self, linea: str) -> bool:
        partes = linea.lower().split()
        orden = partes[0]
        if orden == "/salir":
            return False
        if orden == "/ayuda":
            print(AYUDA)
        elif orden == "/canales":
            print("Canales suscritos:", self._suscritos())
        elif orden in ("/alta", "/baja") and len(partes) == 2:
            canal = self.canales.get(partes[1])
            if canal is None:
                print("Canal desconocido. Use: web, tv o app.")
            elif orden == "/alta":
                self.central.agregar_observador(canal)
                print(f"[Canal {canal} suscrito] Canales suscritos: {self._suscritos()}")
            else:
                self.central.eliminar_observador(canal)
                print(f"[Canal {canal} dado de baja] Canales suscritos: {self._suscritos()}")
        else:
            print("Comando no reconocido. Escriba /ayuda.")
        return True

    def _suscritos(self) -> str:
        return ", ".join(str(o) for o in self.central.observadores) or "(ninguno)"


def modo_interactivo(sim: Simulador) -> None:
    print("=== Sistema de noticias – patrón Observer ===")
    print(AYUDA)
    print()
    while True:
        try:
            linea = input("Esperando noticia: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not sim.procesar(linea):
            break
        print()
    print("Simulación finalizada.")


def modo_demo(sim: Simulador) -> None:
    guion = [
        "Reportero 1 – La bolsa ha caído",
        "Reportero 3 – El Real Madrid de nuevo gana la Champions",
        "/baja app",
        "Reportero 2 – Alerta por lluvias este fin de semana",
        "/alta app",
        "Reportero 4 – Lanzan un nuevo satélite de comunicaciones",
    ]
    print("=== Sistema de noticias – patrón Observer (demo) ===")
    print("Canales suscritos:", sim._suscritos())
    print()
    for linea in guion:
        print(f"Esperando noticia: {linea}")
        sim.procesar(linea)
        print()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Sistema de noticias (Observer)")
    parser.add_argument("--demo", action="store_true", help="ejecuta el escenario del enunciado")
    args = parser.parse_args()
    sim = Simulador()
    modo_demo(sim) if args.demo else modo_interactivo(sim)


if __name__ == "__main__":
    main()
