# Sistema de Gestión de Vehículos — POO, UML, Herencia y Composición

Actividad Semanas 1 y 2 — Programación Estructurada

## Contenido

- `semana1.py` — Clase `Vehiculo` (encapsulación: atributos privados + getters/setters).
- `semana2.py` — Clases `Auto` y `Moto` (heredan de `Vehiculo`) y clase `Motor`
  (compuesta dentro de `Auto`/`Moto`).

## Cómo ejecutar

```bash
python3 semana1.py
python3 semana2.py
```

## Conceptos aplicados

- **Encapsulación**: atributos privados (`__atributo`) con getters/setters y validación.
- **Herencia**: `Auto` y `Moto` extienden `Vehiculo` y reutilizan su lógica con `super()`.
- **Composición**: `Auto` y `Moto` contienen un objeto `Motor`; su ciclo de vida
  depende del vehículo que lo contiene.
