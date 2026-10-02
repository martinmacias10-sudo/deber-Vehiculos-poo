"""
Semana 7: Patrones de diseño y TDA lineales
Sistema de gestión de vehículos

- Patrón Repository: separa la lógica de la Concesionaria (semana5_6.py) de
  CÓMO se guardan y leen los datos. RepositorioVehiculos es la interfaz
  abstracta (el "contrato"); RepositorioVehiculosJSON es la implementación
  concreta que persiste en un archivo JSON. La Concesionaria recibe el
  repositorio por inyección de dependencias (igual que en el deber de
  turnos), así que en el futuro se podría cambiar a otro almacenamiento
  (por ejemplo una base de datos) sin modificar la lógica de negocio.

- TDA lineal (cola / FIFO), con nodos enlazados: ColaPruebasDeManejo, para
  la lista de espera de clientes que solicitan una prueba de manejo
  (primero en llegar, primero en ser atendido).

Las pruebas unitarias de este módulo (y de la Concesionaria) están en
test_concesionaria.py.
"""

from abc import ABC, abstractmethod
import json
import os

from semana1 import Vehiculo
from semana2 import vehiculo_from_dict


# ============================================================
# Patrón Repository
# ============================================================

class RepositorioVehiculos(ABC):
    """Interfaz abstracta: define el contrato para guardar y cargar
    vehículos, sin importar el mecanismo de almacenamiento concreto."""

    @abstractmethod
    def cargar_todos(self) -> list[Vehiculo]:
        """Retorna todos los vehículos almacenados."""

    @abstractmethod
    def guardar_todos(self, vehiculos: list[Vehiculo]) -> None:
        """Reemplaza el contenido almacenado por la lista dada."""


class RepositorioVehiculosJSON(RepositorioVehiculos):
    """Implementación concreta: persiste los vehículos en un archivo JSON."""

    def __init__(self, archivo: str = "concesionaria_datos.json"):
        self._archivo = archivo

    def cargar_todos(self) -> list[Vehiculo]:
        if not os.path.exists(self._archivo):
            return []
        try:
            with open(self._archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
        except (json.JSONDecodeError, OSError):
            return []
        return [vehiculo_from_dict(item) for item in datos]

    def guardar_todos(self, vehiculos: list[Vehiculo]) -> None:
        datos = [v.to_dict() for v in vehiculos]
        with open(self._archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=2, ensure_ascii=False)


# ============================================================
# TDA lineal: Cola (FIFO) para pruebas de manejo, con nodos enlazados
# ============================================================

class _NodoCola:
    __slots__ = ("dato", "siguiente")

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ColaPruebasDeManejo:
    """Cola (FIFO) implementada con nodos enlazados: el primer cliente en
    pedir una prueba de manejo es el primero en ser atendido."""

    def __init__(self):
        self._primero = None
        self._ultimo = None
        self._tamanio = 0

    def esta_vacia(self) -> bool:
        return self._tamanio == 0

    def tamanio(self) -> int:
        return self._tamanio

    def encolar(self, solicitud: str) -> None:
        """Agrega una solicitud al final de la cola
        (ej: 'Juan Pérez - interesado en PBX-1001')."""
        nodo = _NodoCola(solicitud)
        if self._ultimo is None:
            self._primero = nodo
        else:
            self._ultimo.siguiente = nodo
        self._ultimo = nodo
        self._tamanio += 1

    def desencolar(self) -> str:
        """Atiende (y retorna) la solicitud más antigua.
        Lanza IndexError si la cola está vacía."""
        if self._primero is None:
            raise IndexError("No hay solicitudes de prueba de manejo en espera")
        nodo = self._primero
        self._primero = nodo.siguiente
        if self._primero is None:
            self._ultimo = None
        self._tamanio -= 1
        return nodo.dato

    def siguiente_en_fila(self):
        """Consulta quién sigue, sin sacarlo de la cola."""
        return self._primero.dato if self._primero else None


if __name__ == "__main__":
    from semana2 import Auto, Moto, Motor

    print("--- Patrón Repository ---")
    archivo_demo = "repo_demo.json"
    if os.path.exists(archivo_demo):
        os.remove(archivo_demo)

    repo = RepositorioVehiculosJSON(archivo_demo)
    print("Vehículos cargados (archivo nuevo):", repo.cargar_todos())

    vehiculos = [
        Auto("PBX-2001", "Kia", "Sportage", 2024, 32000, 4, Motor(170, "Gasolina")),
        Moto("PBX-2002", "Honda", "CB500", 2023, 7200, 471, Motor(47, "Gasolina")),
    ]
    repo.guardar_todos(vehiculos)
    print("Guardados:", [v.get_placa() for v in vehiculos])

    repo_2 = RepositorioVehiculosJSON(archivo_demo)
    recuperados = repo_2.cargar_todos()
    print("Recuperados desde el archivo con un repositorio nuevo:")
    for v in recuperados:
        print(" ", v.mostrar_info())
    os.remove(archivo_demo)

    print("\n--- TDA lineal: Cola de pruebas de manejo ---")
    cola = ColaPruebasDeManejo()
    cola.encolar("Juan Pérez - interesado en PBX-1001")
    cola.encolar("Ana Torres - interesada en PBX-1002")
    cola.encolar("Luis Mendoza - interesado en PBX-1003")
    print("Tamaño de la cola:", cola.tamanio())
    print("Siguiente en fila (sin sacarlo):", cola.siguiente_en_fila())

    while not cola.esta_vacia():
        print("Atendiendo a:", cola.desencolar())

    print("¿Cola vacía?", cola.esta_vacia())
    try:
        cola.desencolar()
    except IndexError as e:
        print("Rechazado correctamente:", e)
