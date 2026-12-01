# Sistema de noticias con el patrón Observer

Laboratorio **Patrones de comportamiento** – Reutilización de Software (UNIR).
Autor: Michael Alexander Mejía Mejía.

Varios reporteros envían noticias a una central, y la central las difunde a
tres tipos de suscriptores (**Web**, **canal de TV** y **app móvil**). El
diseño aplica el patrón de comportamiento **Observer** (GoF):

| Rol del patrón     | Clase                                   |
|--------------------|-----------------------------------------|
| Subject            | `Sujeto` (`noticias/observer.py`)       |
| ConcreteSubject    | `CentralNoticias` (`noticias/central.py`) |
| Observer           | `Observador` (`noticias/observer.py`)   |
| ConcreteObserver   | `PaginaWeb`, `CanalTV`, `AppMovil` (`noticias/suscriptores.py`) |
| Productor (cliente)| `Reportero` ×4 (`noticias/reportero.py`) |

`Sujeto` y `Observador` equivalen a `java.util.Observable` y
`java.util.Observer`, pero se implementan a mano porque `Observable` está
obsoleta desde Java 9 y obliga a heredar de una clase concreta.

## Requisitos

- Python 3.10 o superior. No necesita librerías externas.

## Cómo ejecutar

```bash
git clone https://github.com/mamejia7603-bot/patron-observer-noticias.git
cd patron-observer-noticias

# Modo interactivo (entrada y salida por pantalla)
python main.py

# Escenario del enunciado, sin escribir nada
python main.py --demo

# Pruebas unitarias
python -m unittest -v

# Solución básica sin patrón (Figura 2), para comparar
python -m sin_patron.solucion_basica
```

En Windows puede usarse `py` en lugar de `python`.

### Uso del modo interactivo

En el indicador `Esperando noticia:` escriba el número del reportero (1 a 4)
y el titular:

```
Esperando noticia: Reportero 1 – La bolsa ha caído
Web – La bolsa ha caído
TV – La bolsa ha caído
App – La bolsa ha caído
```

Comandos disponibles: `/baja <web|tv|app>`, `/alta <web|tv|app>`,
`/canales`, `/ayuda` y `/salir`.

## Estructura

```
patron-observer-noticias/
├── main.py                  # simulación por consola (interactiva y demo)
├── noticias/
│   ├── observer.py          # interfaces Sujeto y Observador
│   ├── central.py           # CentralNoticias (sujeto concreto)
│   ├── reportero.py         # Reportero (productor de noticias)
│   ├── suscriptores.py      # PaginaWeb, CanalTV, AppMovil
│   └── noticia.py           # Noticia (dato inmutable)
├── sin_patron/
│   └── solucion_basica.py   # versión acoplada de la Figura 2
├── tests/
│   └── test_observer.py     # 7 pruebas con unittest
└── docs/                    # diagramas UML (PlantUML y PNG)
```

## Diagramas

Diagrama de clases:

![Diagrama de clases](docs/diagrama_clases.png)

Diagrama de secuencia de una publicación:

![Diagrama de secuencia](docs/diagrama_secuencia.png)
