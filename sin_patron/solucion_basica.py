"""Solución básica SIN patrón (Figura 2 del enunciado), solo para comparar.

Noticias conoce y llama directamente a cada canal concreto. Para añadir
un canal nuevo (por ejemplo, una red social) hay que modificar esta clase.
"""


class Web:
    def actualizar_web(self, titular: str) -> None:
        print(f"Web – {titular}")


class AppMovil:
    def difundir_movil(self, titular: str) -> None:
        print(f"App – {titular}")


class CanalesTV:
    def difundir_tvs(self, titular: str) -> None:
        print(f"TV – {titular}")


class Noticias:
    def __init__(self) -> None:
        # Dependencias concretas fijadas en el código: acoplamiento fuerte.
        self.web = Web()
        self.app = AppMovil()
        self.canales = CanalesTV()

    def actualizar(self, titular: str) -> None:
        # Cada canal tiene su propio método: no hay interfaz común.
        self.web.actualizar_web(titular)
        self.app.difundir_movil(titular)
        self.canales.difundir_tvs(titular)


if __name__ == "__main__":
    Noticias().actualizar("La bolsa ha caído")
