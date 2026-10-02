"""
Semana 5 y 6: Colecciones, Genéricos, Interfaz Gráfica y Manejo de Eventos
Sistema de gestión de vehículos (continuación de semanas 1, 2 y 3)

Se agrega una Concesionaria que administra una COLECCIÓN de vehículos
(Auto y Moto, de semana2.py), usando tres tipos de colecciones de Python,
cada una con un propósito distinto:

- dict (self._vehiculos): almacenamiento principal (placa -> Vehiculo),
  para buscar/actualizar/eliminar un vehículo de forma inmediata por su
  placa, sin recorrer toda la colección.
- set  (self._placas): guarda las placas ya registradas, para rechazar
  vehículos duplicados antes de tocar el diccionario.
- list (self._historial): guarda un historial de cada operación
  realizada sobre la concesionaria.

PERSISTENCIA DE DATOS (y patrón Repository, Semana 7): la Concesionaria
no sabe CÓMO se guardan los datos -- eso se lo delega a un
RepositorioVehiculos (definido en semana7.py), que recibe por inyección
de dependencias. Por defecto usa RepositorioVehiculosJSON, que persiste
en un archivo JSON y lo recarga automáticamente al iniciar.
"""

from semana1 import Vehiculo
from semana2 import Auto, Moto, Motor
from semana7 import RepositorioVehiculos, RepositorioVehiculosJSON


class Concesionaria:
    def __init__(self, repositorio: RepositorioVehiculos = None, archivo: str = "concesionaria_datos.json"):
        # Inyección de dependencias: si no se pasa un repositorio, se usa
        # el de JSON por defecto (pero se podría pasar cualquier otro que
        # cumpla la interfaz RepositorioVehiculos, por ejemplo uno en
        # memoria para pruebas unitarias).
        self._repositorio = repositorio if repositorio is not None else RepositorioVehiculosJSON(archivo)
        self._vehiculos: dict[str, Vehiculo] = {}
        self._placas: set[str] = set()
        self._historial: list[str] = []
        self._cargar_desde_repositorio()

    # ---------- Persistencia (delegada al repositorio) ----------

    def _cargar_desde_repositorio(self) -> None:
        vehiculos = self._repositorio.cargar_todos()
        for vehiculo in vehiculos:
            self._vehiculos[vehiculo.get_placa()] = vehiculo
            self._placas.add(vehiculo.get_placa())
        if vehiculos:
            self._historial.append(f"CARGAR: {len(vehiculos)} vehículo(s) desde el repositorio")

    def _guardar_en_repositorio(self) -> None:
        self._repositorio.guardar_todos(list(self._vehiculos.values()))

    # ---------- Operaciones CRUD ----------

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        """Agrega un vehículo nuevo. Lanza ValueError si la placa ya existe."""
        placa = vehiculo.get_placa()
        if placa in self._placas:
            raise ValueError(f"Ya existe un vehículo con la placa '{placa}'")

        self._vehiculos[placa] = vehiculo
        self._placas.add(placa)
        self._historial.append(f"AGREGAR: {placa} - {vehiculo.get_marca()} {vehiculo.get_modelo()}")
        self._guardar_en_repositorio()

    def buscar_vehiculo(self, placa: str) -> Vehiculo | None:
        """Retorna el vehículo con esa placa, o None si no existe."""
        return self._vehiculos.get(placa)

    def listar_vehiculos(self) -> list[Vehiculo]:
        """Retorna todos los vehículos de la concesionaria, como una lista."""
        return list(self._vehiculos.values())

    def actualizar_vehiculo(self, placa: str, **cambios) -> Vehiculo:
        """
        Actualiza uno o más atributos del vehículo con esa placa, usando
        sus setters (precio, marca, modelo, etc). Lanza KeyError si la
        placa no existe.
        """
        vehiculo = self.buscar_vehiculo(placa)
        if vehiculo is None:
            raise KeyError(f"No existe un vehículo con la placa '{placa}'")

        if "precio" in cambios:
            vehiculo.set_precio(cambios["precio"])
        if "marca" in cambios:
            vehiculo.set_marca(cambios["marca"])
        if "modelo" in cambios:
            vehiculo.set_modelo(cambios["modelo"])
        if "anio" in cambios:
            vehiculo.set_anio(cambios["anio"])
        if isinstance(vehiculo, Auto) and "num_puertas" in cambios:
            vehiculo.set_num_puertas(cambios["num_puertas"])
        if isinstance(vehiculo, Moto) and "cilindrada" in cambios:
            vehiculo.set_cilindrada(cambios["cilindrada"])

        self._historial.append(f"ACTUALIZAR: {placa}")
        self._guardar_en_repositorio()
        return vehiculo

    def eliminar_vehiculo(self, placa: str) -> None:
        """Elimina el vehículo con esa placa. Lanza KeyError si no existe."""
        if placa not in self._placas:
            raise KeyError(f"No existe un vehículo con la placa '{placa}'")

        del self._vehiculos[placa]
        self._placas.discard(placa)
        self._historial.append(f"ELIMINAR: {placa}")
        self._guardar_en_repositorio()

    # ---------- Consultas auxiliares ----------

    def marcas_disponibles(self) -> list[str]:
        """Retorna, sin repetidos, las marcas presentes en la concesionaria."""
        marcas = {v.get_marca() for v in self._vehiculos.values()}
        return sorted(marcas)

    def cantidad_vehiculos(self) -> int:
        return len(self._vehiculos)

    def historial(self) -> list[str]:
        """Retorna una copia del historial de operaciones realizadas."""
        return list(self._historial)


if __name__ == "__main__":
    import os

    # Se arranca desde cero para que la demo sea siempre reproducible
    archivo_demo = "concesionaria_demo.json"
    if os.path.exists(archivo_demo):
        os.remove(archivo_demo)

    print("--- Creando la concesionaria (archivo aún no existe) ---")
    concesionaria = Concesionaria(archivo=archivo_demo)
    print(f"Vehículos cargados al iniciar: {concesionaria.cantidad_vehiculos()}")

    print("\n--- Agregando vehículos ---")
    concesionaria.agregar_vehiculo(Auto("PBX-1001", "Mazda", "CX-5", 2023, 28000, 4, Motor(180, "Gasolina")))
    concesionaria.agregar_vehiculo(Moto("PBX-1002", "Yamaha", "MT-07", 2023, 8500, 689, Motor(40, "Gasolina")))
    concesionaria.agregar_vehiculo(Auto("PBX-1003", "Toyota", "Corolla", 2022, 21000, 4, Motor(140, "Gasolina")))
    for v in concesionaria.listar_vehiculos():
        print(v.mostrar_info())

    print("\n--- Intentando agregar una placa duplicada (debe fallar) ---")
    try:
        concesionaria.agregar_vehiculo(Auto("PBX-1001", "Kia", "Rio", 2024, 18000, 4, Motor(120, "Gasolina")))
        print("ERROR: no debería haber permitido el duplicado")
    except ValueError as e:
        print(f"Rechazado correctamente: {e}")

    print("\n--- Actualizando el precio de PBX-1002 ---")
    concesionaria.actualizar_vehiculo("PBX-1002", precio=7900)
    print(concesionaria.buscar_vehiculo("PBX-1002").mostrar_info())

    print("\n--- Eliminando PBX-1003 ---")
    concesionaria.eliminar_vehiculo("PBX-1003")
    print(f"Total de vehículos después de eliminar: {concesionaria.cantidad_vehiculos()}")

    print("\n--- Marcas disponibles (sin repetidos, usando set) ---")
    print(concesionaria.marcas_disponibles())

    print("\n--- Historial de operaciones (list) ---")
    for linea in concesionaria.historial():
        print(linea)

    print("\n--- Persistencia: recargando la concesionaria desde un objeto nuevo ---")
    print(f"Archivo '{archivo_demo}' ya existe:", os.path.exists(archivo_demo))
    concesionaria_2 = Concesionaria(archivo=archivo_demo)
    print(f"Vehículos recuperados del archivo: {concesionaria_2.cantidad_vehiculos()}")
    for v in concesionaria_2.listar_vehiculos():
        print(" ", v.mostrar_info())

    os.remove(archivo_demo)
