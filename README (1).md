# Sistema de Gestión de Vehículos

## Descripción breve
Proyecto desarrollado en **Python** para la materia Programación Estructurada, que implementa un sistema de gestión de vehículos aplicando los principios fundamentales de la Programación Orientada a Objetos (POO): encapsulación, herencia, composición, polimorfismo y clases abstractas.

## Objetivo
Modelar un sistema donde distintos tipos de vehículos (autos y motos) y distintos tipos de clientes (mayoristas y minoristas) comparten una estructura común, pero cada uno con comportamientos específicos, demostrando de forma práctica los conceptos de POO vistos en las semanas 1 a 3 del curso.

## Principales funcionalidades

- **Encapsulación** (`semana1.py`): la clase `Vehiculo` protege sus atributos (`marca`, `modelo`, `anio`, `precio`) como privados, exponiéndolos solo mediante getters y setters con validación.
- **Herencia y composición** (`semana2.py`): `Auto` y `Moto` heredan de `Vehiculo` (reutilizan sus atributos y métodos con `super()`), y ambas **componen** un objeto `Motor` (relación "tiene un").
- **Polimorfismo, clases abstractas** (`semana3.py`): `Cliente` es una clase abstracta (usa `ABC` y `@abstractmethod`) que define el método `calcular_descuento()`. `ClienteMayorista` (15% de descuento) y `ClienteMinorista` (5% de descuento) heredan de `Cliente` y sobrescriben ese método, cada una con su propia lógica. La función `procesar_compra()` trabaja con cualquier tipo de cliente sin usar `if/else` para distinguirlos: Python ejecuta automáticamente la versión correcta según el tipo real del objeto.

## Estructura del proyecto

```
├── semana1.py   # Clase Vehiculo (encapsulación)
├── semana2.py   # Clases Motor, Auto, Moto (herencia + composición)
├── semana3.py   # Clases Cliente (abstracta), ClienteMayorista, ClienteMinorista (polimorfismo)
└── README.md
```

## Lenguaje utilizado
Python 3.

## Instrucciones para ejecutar el proyecto

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/martinmacias10-sudo/deber-Vehiculos-poo.git
   cd deber-Vehiculos-poo
   ```
2. No requiere librerías externas (solo Python estándar).
3. Ejecutar cada archivo de forma independiente para ver su demostración:
   ```bash
   python3 semana1.py
   python3 semana2.py
   python3 semana3.py
   ```

`semana3.py` importa las clases de `semana1.py` y `semana2.py`, por lo que integra todo el sistema: crea vehículos, crea clientes de distinto tipo, y calcula el precio final de una compra aplicando el descuento correspondiente a cada cliente.
