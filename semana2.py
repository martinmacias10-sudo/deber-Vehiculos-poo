"""
Semana 2: POO, UML - Herencia y composición
Sistema de gestión de vehículos

- Motor: clase encapsulada que se usa por COMPOSICIÓN dentro de Auto y Moto.
- Auto y Moto: heredan de Vehiculo (creada en la semana 1) -> HERENCIA.
"""

from semana1 import Vehiculo


class Motor:
    """Clase que representa un motor. Se compone dentro de Auto y Moto."""

    def __init__(self, potencia_hp, tipo_combustible):
        self.__potencia_hp = potencia_hp
        self.__tipo_combustible = tipo_combustible

    def get_potencia_hp(self):
        return self.__potencia_hp

    def set_potencia_hp(self, potencia_hp):
        if potencia_hp > 0:
            self.__potencia_hp = potencia_hp
        else:
            raise ValueError("La potencia debe ser mayor a 0")

    def get_tipo_combustible(self):
        return self.__tipo_combustible

    def set_tipo_combustible(self, tipo_combustible):
        if tipo_combustible:
            self.__tipo_combustible = tipo_combustible

    def mostrar_info(self):
        return f"Motor -> {self.__potencia_hp}HP, Combustible: {self.__tipo_combustible}"

    # ---------- Serialización (persistencia, Semana 5 y 6) ----------
    def to_dict(self):
        return {
            "potencia_hp": self.__potencia_hp,
            "tipo_combustible": self.__tipo_combustible,
        }

    @classmethod
    def from_dict(cls, datos):
        return cls(datos["potencia_hp"], datos["tipo_combustible"])


class Auto(Vehiculo):
    """Auto hereda de Vehiculo y compone un objeto Motor."""

    def __init__(self, placa, marca, modelo, anio, precio, num_puertas, motor: Motor):
        super().__init__(placa, marca, modelo, anio, precio)
        self.__num_puertas = num_puertas
        self.__motor = motor  # composición: Auto "tiene un" Motor

    def get_num_puertas(self):
        return self.__num_puertas

    def set_num_puertas(self, num_puertas):
        if num_puertas > 0:
            self.__num_puertas = num_puertas
        else:
            raise ValueError("El número de puertas debe ser mayor a 0")

    def get_motor(self):
        return self.__motor

    def set_motor(self, motor: Motor):
        self.__motor = motor

    def mostrar_info(self):
        # Reutiliza el método de la clase base (herencia) y añade lo propio
        info_base = super().mostrar_info()
        return (f"{info_base}, Puertas: {self.__num_puertas} | "
                f"{self.__motor.mostrar_info()}")

    def to_dict(self):
        datos = super().to_dict()
        datos["tipo"] = "Auto"
        datos["num_puertas"] = self.__num_puertas
        datos["motor"] = self.__motor.to_dict()
        return datos


class Moto(Vehiculo):
    """Moto hereda de Vehiculo y compone un objeto Motor."""

    def __init__(self, placa, marca, modelo, anio, precio, cilindrada, motor: Motor):
        super().__init__(placa, marca, modelo, anio, precio)
        self.__cilindrada = cilindrada
        self.__motor = motor  # composición: Moto "tiene un" Motor

    def get_cilindrada(self):
        return self.__cilindrada

    def set_cilindrada(self, cilindrada):
        if cilindrada > 0:
            self.__cilindrada = cilindrada
        else:
            raise ValueError("La cilindrada debe ser mayor a 0")

    def get_motor(self):
        return self.__motor

    def set_motor(self, motor: Motor):
        self.__motor = motor

    def mostrar_info(self):
        info_base = super().mostrar_info()
        return (f"{info_base}, Cilindrada: {self.__cilindrada}cc | "
                f"{self.__motor.mostrar_info()}")

    def to_dict(self):
        datos = super().to_dict()
        datos["tipo"] = "Moto"
        datos["cilindrada"] = self.__cilindrada
        datos["motor"] = self.__motor.to_dict()
        return datos


def vehiculo_from_dict(datos):
    """Función fábrica: reconstruye un Auto o una Moto a partir de un
    diccionario (leído del archivo JSON de persistencia), según el campo
    "tipo" que cada to_dict() guarda."""
    motor = Motor.from_dict(datos["motor"])
    tipo = datos["tipo"]
    if tipo == "Auto":
        return Auto(
            datos["placa"], datos["marca"], datos["modelo"], datos["anio"],
            datos["precio"], datos["num_puertas"], motor,
        )
    elif tipo == "Moto":
        return Moto(
            datos["placa"], datos["marca"], datos["modelo"], datos["anio"],
            datos["precio"], datos["cilindrada"], motor,
        )
    raise ValueError(f"Tipo de vehículo desconocido: {tipo!r}")


if __name__ == "__main__":
    motor_auto = Motor(180, "Gasolina")
    auto = Auto("PBX-1001", "Mazda", "CX-5", 2023, 28000, 4, motor_auto)
    print(auto.mostrar_info())

    motor_moto = Motor(40, "Gasolina")
    moto = Moto("PBX-1002", "Yamaha", "MT-07", 2023, 8500, 689, motor_moto)
    print(moto.mostrar_info())
