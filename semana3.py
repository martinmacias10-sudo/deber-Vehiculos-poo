"""
Semana 3: Polimorfismo, interfaces y clases abstractas
Sistema de gestión de vehículos

- Cliente: clase abstracta (ABC) que define el "contrato" calcular_descuento().
- ClienteMayorista y ClienteMinorista: heredan de Cliente y sobrescriben
  calcular_descuento() con su propia lógica de negocio (polimorfismo).
- Se integra con Vehiculo/Auto/Moto/Motor de las semanas 1 y 2: un cliente
  puede comprar un vehículo y se le calcula el precio final según su tipo.
"""

from abc import ABC, abstractmethod
from semana1 import Vehiculo
from semana2 import Motor, Auto, Moto


class Cliente(ABC):
    """Clase abstracta que representa un cliente genérico.

    Define la estructura común (atributos encapsulados) y declara el
    método abstracto calcular_descuento(), que cada subclase debe
    implementar con su propia lógica.
    """

    def __init__(self, nombre, identificacion):
        self.__nombre = nombre
        self.__identificacion = identificacion

    # ---------- Getters ----------
    def get_nombre(self):
        return self.__nombre

    def get_identificacion(self):
        return self.__identificacion

    # ---------- Setters ----------
    def set_nombre(self, nombre):
        if nombre:
            self.__nombre = nombre

    def set_identificacion(self, identificacion):
        if identificacion:
            self.__identificacion = identificacion

    # ---------- Método abstracto (el "contrato") ----------
    @abstractmethod
    def calcular_descuento(self, precio):
        """Debe devolver el MONTO de descuento (no el precio final)."""
        pass

    # ---------- Método concreto que reutiliza el abstracto ----------
    def calcular_precio_final(self, precio):
        """Usa calcular_descuento(), que en tiempo de ejecución ejecuta la
        versión sobrescrita según el tipo REAL del objeto (polimorfismo)."""
        descuento = self.calcular_descuento(precio)
        return precio - descuento

    def mostrar_info(self):
        return f"Cliente -> Nombre: {self.__nombre}, ID: {self.__identificacion}"


class ClienteMayorista(Cliente):
    """Cliente que compra en volumen: descuento fijo del 15%."""

    PORCENTAJE_DESCUENTO = 0.15

    def __init__(self, nombre, identificacion, ruc):
        super().__init__(nombre, identificacion)
        self.__ruc = ruc

    def get_ruc(self):
        return self.__ruc

    def set_ruc(self, ruc):
        if ruc:
            self.__ruc = ruc

    def calcular_descuento(self, precio):
        return precio * ClienteMayorista.PORCENTAJE_DESCUENTO

    def mostrar_info(self):
        info_base = super().mostrar_info()
        return f"{info_base}, RUC: {self.__ruc} (Mayorista)"


class ClienteMinorista(Cliente):
    """Cliente individual: descuento fijo del 5%."""

    PORCENTAJE_DESCUENTO = 0.05

    def __init__(self, nombre, identificacion, cedula):
        super().__init__(nombre, identificacion)
        self.__cedula = cedula

    def get_cedula(self):
        return self.__cedula

    def set_cedula(self, cedula):
        if cedula:
            self.__cedula = cedula

    def calcular_descuento(self, precio):
        return precio * ClienteMinorista.PORCENTAJE_DESCUENTO

    def mostrar_info(self):
        info_base = super().mostrar_info()
        return f"{info_base}, Cédula: {self.__cedula} (Minorista)"


def procesar_compra(cliente: Cliente, vehiculo: Vehiculo):
    """Función que demuestra el POLIMORFISMO: recibe cualquier objeto que
    sea un Cliente (sin importar su tipo real) y llama a los mismos
    métodos. Python decide en tiempo de ejecución qué versión de
    calcular_descuento() ejecutar, sin necesidad de if/else por tipo."""
    precio_original = vehiculo.get_precio()
    precio_final = cliente.calcular_precio_final(precio_original)
    print(f"{cliente.mostrar_info()}")
    print(f"  Compra: {vehiculo.mostrar_info()}")
    print(f"  Precio original: ${precio_original:,.2f}  ->  "
          f"Precio final: ${precio_final:,.2f}")
    print()


if __name__ == "__main__":
    # Vehículos (de semanas 1 y 2)
    motor_auto = Motor(180, "Gasolina")
    auto = Auto("PBX-1001", "Mazda", "CX-5", 2023, 28000, 4, motor_auto)

    motor_moto = Motor(40, "Gasolina")
    moto = Moto("PBX-1002", "Yamaha", "MT-07", 2023, 8500, 689, motor_moto)

    # Clientes de distinto tipo (Semana 3)
    mayorista = ClienteMayorista("Distribuidora Andina S.A.", "C-001", "RUC-0999999999")
    minorista = ClienteMinorista("Juan Pérez", "C-002", "CI-0102030405")

    # Se procesan ambos con LA MISMA función, sin importar su tipo real:
    # esto es polimorfismo en acción.
    clientes_y_compras = [
        (mayorista, auto),
        (minorista, moto),
    ]

    for cliente, vehiculo in clientes_y_compras:
        procesar_compra(cliente, vehiculo)
