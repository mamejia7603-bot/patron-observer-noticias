"""Pruebas del patrón Observer en el sistema de noticias."""

import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from noticias import (
    AppMovil,
    CanalTV,
    CentralNoticias,
    Noticia,
    Observador,
    PaginaWeb,
    Reportero,
)


class RedSocial(Observador):
    """Canal NUEVO creado solo en la prueba: no se toca CentralNoticias."""

    def __init__(self) -> None:
        self.publicaciones: list[str] = []

    def actualizar(self, sujeto, noticia: Noticia) -> None:
        self.publicaciones.append(f"#ÚltimaHora {noticia.titular}")


class ObservadorRoto(Observador):
    def actualizar(self, sujeto, noticia: Noticia) -> None:
        raise RuntimeError("servicio caído")


class PruebasObserver(unittest.TestCase):
    def setUp(self) -> None:
        self.central = CentralNoticias()
        self.web, self.tv, self.app = PaginaWeb(), CanalTV(), AppMovil()
        for canal in (self.web, self.tv, self.app):
            self.central.agregar_observador(canal)
        self.reporteros = [Reportero(f"Reportero {i}", self.central) for i in range(1, 5)]
        self.salida = io.StringIO()

    def publicar(self, indice: int, titular: str) -> None:
        with redirect_stdout(self.salida):
            self.reporteros[indice].reportar(titular)

    def test_los_tres_canales_reciben_la_noticia(self):
        self.publicar(0, "La bolsa ha caído")
        lineas = self.salida.getvalue().splitlines()
        self.assertEqual(
            lineas,
            ["Web – La bolsa ha caído", "TV – La bolsa ha caído", "App – La bolsa ha caído"],
        )

    def test_los_cuatro_reporteros_publican_en_la_misma_central(self):
        for i in range(4):
            self.publicar(i, f"Noticia {i + 1}")
        self.assertEqual(len(self.central.historial), 4)
        self.assertEqual(len(self.web.recibidas), 4)
        self.assertEqual(self.central.ultima_noticia.reportero, "Reportero 4")

    def test_un_canal_dado_de_baja_deja_de_recibir(self):
        self.central.eliminar_observador(self.app)
        self.publicar(2, "El Real Madrid de nuevo gana la Champions")
        self.assertEqual(len(self.app.recibidas), 0)
        self.assertEqual(len(self.web.recibidas), 1)

    def test_no_se_admiten_suscripciones_duplicadas(self):
        self.central.agregar_observador(self.web)
        self.assertEqual(len(self.central.observadores), 3)

    def test_canal_nuevo_sin_modificar_la_central(self):
        red = RedSocial()
        self.central.agregar_observador(red)
        self.publicar(1, "Nueva tarifa de transporte")
        self.assertEqual(red.publicaciones, ["#ÚltimaHora Nueva tarifa de transporte"])

    def test_el_fallo_de_un_observador_no_bloquea_al_resto(self):
        self.central.agregar_observador(ObservadorRoto())
        self.central.agregar_observador(red := RedSocial())
        with redirect_stderr(io.StringIO()):
            self.publicar(3, "Lanzan un satélite")
        self.assertEqual(len(red.publicaciones), 1)

    def test_solo_se_aceptan_observadores(self):
        with self.assertRaises(TypeError):
            self.central.agregar_observador(object())


if __name__ == "__main__":
    unittest.main()
