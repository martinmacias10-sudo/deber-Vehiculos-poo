"""
Semana 7: pruebas unitarias con pytest.

Para probar la Concesionaria SIN depender de archivos reales, se usa un
RepositorioVehiculos "falso" que guarda todo en memoria (una lista). Esto
es posible gracias al patrón Repository: a la Concesionaria no le importa
qué repositorio concreto recibe, solo que cumpla la interfaz
RepositorioVehiculos -- así que para las pruebas se le inyecta uno falso,
y para producción (main.py) se le inyecta el de JSON.
"""

import os

import pytest

from semana2 import Auto, Moto, Motor
from semana5_6 import Concesionaria
from semana7 import RepositorioVehiculos, RepositorioVehiculosJSON, ColaPruebasDeManejo


class RepositorioVehiculosMemoria(RepositorioVehiculos):
    """Repositorio falso (in-memory) para pruebas: no toca el disco."""

    def __init__(self):
        self._vehiculos = []

    def cargar_todos(self):
        return list(self._vehiculos)

    def guardar_todos(self, vehiculos):
        self._vehiculos = list(vehiculos)


def _auto(placa="PBX-0001"):
    return Auto(placa, "Mazda", "CX-5", 2023, 28000, 4, Motor(180, "Gasolina"))


def _moto(placa="PBX-0002"):
    return Moto(placa, "Yamaha", "MT-07", 2023, 8500, 689, Motor(40, "Gasolina"))


# ============================================================
# Concesionaria (CRUD + colecciones), con repositorio en memoria
# ============================================================

def test_concesionaria_arranca_vacia():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    assert concesionaria.cantidad_vehiculos() == 0


def test_agregar_y_buscar_vehiculo():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))

    encontrado = concesionaria.buscar_vehiculo("PBX-1001")
    assert encontrado is not None
    assert encontrado.get_marca() == "Mazda"


def test_buscar_placa_inexistente_retorna_none():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    assert concesionaria.buscar_vehiculo("NO-EXISTE") is None


def test_rechaza_placa_duplicada():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))

    with pytest.raises(ValueError):
        concesionaria.agregar_vehiculo(_auto("PBX-1001"))


def test_actualizar_vehiculo():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))

    concesionaria.actualizar_vehiculo("PBX-1001", precio=25000, num_puertas=2)

    actualizado = concesionaria.buscar_vehiculo("PBX-1001")
    assert actualizado.get_precio() == 25000
    assert actualizado.get_num_puertas() == 2


def test_actualizar_placa_inexistente_lanza_error():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    with pytest.raises(KeyError):
        concesionaria.actualizar_vehiculo("NO-EXISTE", precio=1000)


def test_eliminar_vehiculo():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))

    concesionaria.eliminar_vehiculo("PBX-1001")

    assert concesionaria.cantidad_vehiculos() == 0
    assert concesionaria.buscar_vehiculo("PBX-1001") is None


def test_eliminar_placa_inexistente_lanza_error():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    with pytest.raises(KeyError):
        concesionaria.eliminar_vehiculo("NO-EXISTE")


def test_marcas_disponibles_sin_repetidos():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))  # Mazda
    concesionaria.agregar_vehiculo(Auto("PBX-1003", "Mazda", "3", 2022, 19000, 4, Motor(150, "Gasolina")))
    concesionaria.agregar_vehiculo(_moto("PBX-1002"))  # Yamaha

    assert concesionaria.marcas_disponibles() == ["Mazda", "Yamaha"]


def test_admite_autos_y_motos_polimorficamente():
    concesionaria = Concesionaria(repositorio=RepositorioVehiculosMemoria())
    concesionaria.agregar_vehiculo(_auto("PBX-1001"))
    concesionaria.agregar_vehiculo(_moto("PBX-1002"))

    assert concesionaria.cantidad_vehiculos() == 2
    tipos = {type(v).__name__ for v in concesionaria.listar_vehiculos()}
    assert tipos == {"Auto", "Moto"}


# ============================================================
# Patrón Repository: persistencia automática
# ============================================================

def test_agregar_guarda_automaticamente_en_el_repositorio():
    repo = RepositorioVehiculosMemoria()
    concesionaria = Concesionaria(repositorio=repo)

    concesionaria.agregar_vehiculo(_auto("PBX-1001"))

    # El repositorio (no solo la Concesionaria) debe reflejar el cambio
    assert len(repo.cargar_todos()) == 1


def test_repositorio_json_persiste_en_archivo(tmp_path):
    archivo = tmp_path / "vehiculos_test.json"
    repo = RepositorioVehiculosJSON(str(archivo))

    repo.guardar_todos([_auto("PBX-1001"), _moto("PBX-1002")])
    assert os.path.exists(archivo)

    repo_2 = RepositorioVehiculosJSON(str(archivo))
    recuperados = repo_2.cargar_todos()
    assert len(recuperados) == 2
    assert {v.get_placa() for v in recuperados} == {"PBX-1001", "PBX-1002"}


def test_concesionaria_recupera_datos_al_reiniciar(tmp_path):
    archivo = str(tmp_path / "vehiculos_test.json")

    concesionaria_1 = Concesionaria(archivo=archivo)
    concesionaria_1.agregar_vehiculo(_auto("PBX-1001"))

    # Simula "cerrar y volver a abrir" el programa: un objeto Concesionaria
    # nuevo, con un repositorio nuevo apuntando al mismo archivo.
    concesionaria_2 = Concesionaria(archivo=archivo)
    assert concesionaria_2.cantidad_vehiculos() == 1
    assert concesionaria_2.buscar_vehiculo("PBX-1001") is not None


# ============================================================
# TDA lineal: ColaPruebasDeManejo (FIFO)
# ============================================================

def test_cola_arranca_vacia():
    cola = ColaPruebasDeManejo()
    assert cola.esta_vacia()
    assert cola.tamanio() == 0


def test_cola_respeta_orden_fifo():
    cola = ColaPruebasDeManejo()
    cola.encolar("Juan")
    cola.encolar("Ana")
    cola.encolar("Luis")

    assert cola.desencolar() == "Juan"
    assert cola.desencolar() == "Ana"
    assert cola.desencolar() == "Luis"
    assert cola.esta_vacia()


def test_cola_siguiente_en_fila_no_saca_el_elemento():
    cola = ColaPruebasDeManejo()
    cola.encolar("Juan")

    assert cola.siguiente_en_fila() == "Juan"
    assert cola.tamanio() == 1  # sigue ahí


def test_cola_vacia_lanza_error_al_desencolar():
    cola = ColaPruebasDeManejo()
    with pytest.raises(IndexError):
        cola.desencolar()
