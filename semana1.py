"""
Semana 1: POO, UML - Clases, objetos y encapsulación
Sistema de gestión de vehículos

Clase base: Vehiculo
- Atributos privados con getters y setters (encapsulación)
- La placa identifica a cada vehículo de forma única (se usa más adelante,
  en las semanas 5 y 6, como clave de la colección de vehículos y en la
  persistencia de datos).
"""


class Vehiculo:
    """Clase base que representa un vehículo genérico."""

    def __init__(self, placa, marca, modelo, anio, precio):
        self.__placa = placa
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__precio = precio

    # ---------- Getters ----------
    def get_placa(self):
        return self.__placa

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
        return (f"Vehiculo -> Placa: {self.__placa}, Marca: {self.__marca}, "
                f"Modelo: {self.__modelo}, Año: {self.__anio}, Precio: ${self.__precio:,.2f}")

    # ---------- Serialización (persistencia, Semana 5 y 6) ----------
    def to_dict(self):
        """Campos comunes a todo vehículo. Las subclases (Auto, Moto) la
        reutilizan con super().to_dict() y le agregan sus propios campos."""
        return {
            "placa": self.__placa,
            "marca": self.__marca,
            "modelo": self.__modelo,
            "anio": self.__anio,
            "precio": self.__precio,
        }


if __name__ == "__main__":
    v = Vehiculo("PBA-1234", "Toyota", "Corolla", 2022, 21000)
    print(v.mostrar_info())

    v.set_precio(19500)
    print(f"Nuevo precio: ${v.get_precio():,.2f}")
