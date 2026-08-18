"""
Semana 1: POO, UML - Clases, objetos y encapsulación
Sistema de gestión de vehículos

Clase base: Vehiculo
- Atributos privados con getters y setters (encapsulación)
"""


class Vehiculo:
    """Clase base que representa un vehículo genérico."""

    def __init__(self, marca, modelo, anio, precio):
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__precio = precio

    # ---------- Getters ----------
    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_anio(self):
        return self.__anio

    def get_precio(self):
        return self.__precio

    # ---------- Setters (con validación básica) ----------
    def set_marca(self, marca):
        if marca:
            self.__marca = marca

    def set_modelo(self, modelo):
        if modelo:
            self.__modelo = modelo

    def set_anio(self, anio):
        if anio > 1885:  # año del primer automóvil
            self.__anio = anio
        else:
            raise ValueError("Año inválido")

    def set_precio(self, precio):
        if precio >= 0:
            self.__precio = precio
        else:
            raise ValueError("El precio no puede ser negativo")

    # ---------- Comportamiento ----------
    def mostrar_info(self):
        return (f"Vehiculo -> Marca: {self.__marca}, Modelo: {self.__modelo}, "
                f"Año: {self.__anio}, Precio: ${self.__precio:,.2f}")


if __name__ == "__main__":
    v = Vehiculo("Toyota", "Corolla", 2022, 21000)
    print(v.mostrar_info())

    v.set_precio(19500)
    print(f"Nuevo precio: ${v.get_precio():,.2f}")
