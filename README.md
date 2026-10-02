# Sistema de Gestión de Vehículos

**Autor:** Martín Macías

**Lenguaje utilizado:** Python 3

## Descripción breve

Proyecto desarrollado para la materia Programación Estructurada. Modela un sistema de gestión de vehículos (autos y motos) y de clientes que los compran, y evolucionó semana a semana aplicando los temas vistos en el curso: desde la Programación Orientada a Objetos básica (semanas 1-3) hasta colecciones, interfaz gráfica, patrón Repository, TDA lineales y persistencia de datos (semanas 5-7).

## Objetivo del proyecto

Construir, de forma incremental, un sistema que permita administrar un inventario de vehículos de una concesionaria: crear, consultar, actualizar y eliminar vehículos (CRUD), aplicando POO (encapsulación, herencia, composición, polimorfismo), colecciones nativas de Python, una interfaz gráfica para interactuar con el sistema, el patrón de diseño Repository, un TDA lineal (cola), y persistencia de datos para que la información no se pierda al cerrar el programa.

## Principales funcionalidades

- **Encapsulación** (`semana1.py`): la clase `Vehiculo` protege sus atributos (`placa`, `marca`, `modelo`, `anio`, `precio`) como privados, exponiéndolos solo mediante getters y setters con validación.
- **Herencia y composición** (`semana2.py`): `Auto` y `Moto` heredan de `Vehiculo`, y ambas **componen** un objeto `Motor` (relación "tiene un").
- **Polimorfismo y clases abstractas** (`semana3.py`): `Cliente` es una clase abstracta (`ABC`) que define `calcular_descuento()`. `ClienteMayorista` (15%) y `ClienteMinorista` (5%) la sobrescriben cada una con su propia lógica, y `procesar_compra()` trabaja con cualquier tipo de cliente sin usar `if/else`.
- **Colecciones y genéricos** (`semana5_6.py`): la clase `Concesionaria` administra los vehículos usando `dict` (placa → vehículo, para acceso inmediato), `set` (placas registradas, para rechazar duplicados) y `list` (historial de operaciones).
- **Interfaz gráfica** (`main.py`), hecha con [Flet](https://flet.dev/): formulario (con selector Auto/Moto), botones para las 4 operaciones CRUD y una tabla interactiva, con manejo de eventos, validación de los datos ingresados y mensajes de éxito/error.
- **Patrón Repository** (`semana7.py`): `RepositorioVehiculos` es la interfaz abstracta que define cómo guardar/cargar vehículos; `RepositorioVehiculosJSON` es la implementación concreta (persiste en un archivo JSON). `Concesionaria` recibe el repositorio **por inyección de dependencias**, así que no le importa el mecanismo de almacenamiento concreto — esto también permite probarla con un repositorio falso en memoria, sin tocar el disco (ver `test_concesionaria.py`).
- **TDA lineal: cola (FIFO)** (`semana7.py`): `ColaPruebasDeManejo`, implementada con nodos enlazados, modela la lista de espera de clientes que piden una prueba de manejo (primero en llegar, primero en ser atendido).
- **Persistencia de datos**: gracias al patrón Repository, cada vez que se agrega, actualiza o elimina un vehículo, `Concesionaria` guarda automáticamente el estado en `concesionaria_datos.json`, y lo recupera al iniciar. La serialización es polimórfica (`to_dict`/`from_dict` en `semana1.py`/`semana2.py`): un mismo archivo guarda tanto `Auto` como `Moto`.
- **Pruebas unitarias con pytest** (`test_concesionaria.py`): cubren el CRUD de `Concesionaria`, el rechazo de placas duplicadas, la persistencia (con `RepositorioVehiculosJSON` y con un repositorio en memoria), y el comportamiento FIFO de `ColaPruebasDeManejo`.

## Estructura del proyecto

```
├── semana1.py              # Clase Vehiculo (encapsulación) + to_dict()
├── semana2.py              # Motor, Auto, Moto (herencia + composición) + serialización polimórfica
├── semana3.py               # Cliente (abstracta), ClienteMayorista, ClienteMinorista (polimorfismo)
├── semana5_6.py             # Concesionaria: colecciones (dict/set/list)
├── semana7.py               # Patrón Repository + ColaPruebasDeManejo (TDA lineal)
├── test_concesionaria.py    # Pruebas unitarias (pytest)
├── main.py                  # Interfaz gráfica (Flet) sobre Concesionaria
└── README.md
```

## Requisitos

- Python 3.10 o superior
- [Flet](https://flet.dev/) 1.0 o superior para la interfaz gráfica (usa la API nueva: `ft.run(main)`, `ft.Button`)
- [pytest](https://pytest.org/) para correr las pruebas unitarias

## Instalación

```bash
pip install flet pytest
```

## Cómo ejecutar

**Ver la evolución del proyecto por consola, semana a semana:**

```bash
python semana1.py    # Encapsulación
python semana2.py    # Herencia y composición
python semana3.py    # Polimorfismo y clases abstractas
python semana5_6.py  # Colecciones + persistencia (demo completa: agrega vehículos, los guarda,
                      # y los vuelve a cargar con un objeto Concesionaria nuevo)
python semana7.py    # Patrón Repository (guarda/carga vehículos) + cola de pruebas de manejo
```

**Correr las pruebas unitarias:**

```bash
pytest -v
```

**Abrir la interfaz gráfica:**

```bash
python main.py
```

La primera vez que se ejecuta, abre una ventana con la concesionaria cargada con algunos vehículos de ejemplo (y crea el archivo `concesionaria_datos.json`). Las siguientes veces, carga los vehículos guardados en ese archivo en vez de los de ejemplo — así se demuestra que los datos persisten entre ejecuciones. Desde la ventana se puede:

- **Agregar** un vehículo nuevo (eligiendo Auto o Moto) llenando el formulario y presionando "Agregar".
- **Buscar** un vehículo escribiendo su placa y presionando "Buscar".
- **Actualizar** un vehículo: hacer clic en su fila de la tabla (esto carga sus datos en el formulario), cambiar los valores deseados y presionar "Actualizar".
- **Eliminar** un vehículo: hacer clic en su fila y presionar "Eliminar".

Cada una de estas operaciones guarda automáticamente el estado actualizado en `concesionaria_datos.json`.
