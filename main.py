"""
Interfaz gráfica de la concesionaria de vehículos, hecha con Flet.
Semana 6: Interfaz Gráfica y Manejo de Eventos.

Implementa las 4 operaciones CRUD (Crear, Consultar, Actualizar,
Eliminar) desde botones, con manejo de eventos, validación de los
datos ingresados y mensajes de éxito/error. Usa la clase Concesionaria
(semana5_6.py), que persiste automáticamente a través de un
RepositorioVehiculos (semana7.py, patrón Repository): cualquier cambio
hecho desde esta interfaz queda guardado en disco.
"""

import flet as ft

from semana2 import Auto, Moto, Motor
from semana5_6 import Concesionaria


def main(page: ft.Page):
    page.title = "Concesionaria de Vehículos"
    page.padding = 20
    page.scroll = "auto"

    concesionaria = Concesionaria()

    # ---------- Controles del formulario ----------
    tipo_vehiculo = ft.Dropdown(
        label="Tipo",
        width=120,
        options=[ft.dropdown.Option("Auto"), ft.dropdown.Option("Moto")],
        value="Auto",
    )
    campo_placa = ft.TextField(label="Placa", width=120)
    campo_marca = ft.TextField(label="Marca", width=150)
    campo_modelo = ft.TextField(label="Modelo", width=150)
    campo_anio = ft.TextField(label="Año", width=90)
    campo_precio = ft.TextField(label="Precio", width=110)
    campo_extra = ft.TextField(label="Puertas", width=100)  # Puertas (Auto) o Cilindrada (Moto)
    campo_potencia = ft.TextField(label="Potencia (HP)", width=120)
    campo_combustible = ft.TextField(label="Combustible", width=130)

    mensaje = ft.Text(value="", size=14)

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(label=ft.Text("Placa")),
            ft.DataColumn(label=ft.Text("Tipo")),
            ft.DataColumn(label=ft.Text("Marca")),
            ft.DataColumn(label=ft.Text("Modelo")),
            ft.DataColumn(label=ft.Text("Año")),
            ft.DataColumn(label=ft.Text("Precio")),
            ft.DataColumn(label=ft.Text("Puertas/Cilindrada")),
        ],
        rows=[],
    )

    # ---------- Funciones auxiliares ----------
    def actualizar_etiqueta_extra():
        campo_extra.label = "Puertas" if tipo_vehiculo.value == "Auto" else "Cilindrada"
        page.update()

    def tipo_cambiado(e):
        actualizar_etiqueta_extra()

    tipo_vehiculo.on_change = tipo_cambiado

    def limpiar_campos():
        campo_placa.value = ""
        campo_placa.disabled = False
        campo_marca.value = ""
        campo_modelo.value = ""
        campo_anio.value = ""
        campo_precio.value = ""
        campo_extra.value = ""
        campo_potencia.value = ""
        campo_combustible.value = ""
        tipo_vehiculo.disabled = False

    def mostrar_mensaje(texto, es_error=False):
        mensaje.value = texto
        mensaje.color = "red" if es_error else "green"
        page.update()

    def validar_campos():
        if not campo_placa.value or not campo_marca.value or not campo_modelo.value:
            return "La placa, marca y modelo son obligatorios."
        try:
            anio = int(campo_anio.value)
            if anio <= 1885:
                return "El año no es válido."
        except (TypeError, ValueError):
            return "El año debe ser un número entero (ej: 2023)."
        try:
            precio = float(campo_precio.value)
            if precio < 0:
                return "El precio no puede ser negativo."
        except (TypeError, ValueError):
            return "El precio debe ser un número válido (ej: 21000)."
        try:
            extra = int(campo_extra.value)
            if extra <= 0:
                etiqueta = "puertas" if tipo_vehiculo.value == "Auto" else "cilindrada"
                return f"El valor de {etiqueta} debe ser mayor a 0."
        except (TypeError, ValueError):
            return f"{campo_extra.label} debe ser un número entero."
        try:
            potencia = float(campo_potencia.value)
            if potencia <= 0:
                return "La potencia debe ser mayor a 0."
        except (TypeError, ValueError):
            return "La potencia debe ser un número (ej: 180)."
        if not campo_combustible.value:
            return "El tipo de combustible es obligatorio."
        return None

    def construir_vehiculo():
        motor = Motor(float(campo_potencia.value), campo_combustible.value.strip())
        placa = campo_placa.value.strip()
        marca = campo_marca.value.strip()
        modelo = campo_modelo.value.strip()
        anio = int(campo_anio.value)
        precio = float(campo_precio.value)
        extra = int(campo_extra.value)
        if tipo_vehiculo.value == "Auto":
            return Auto(placa, marca, modelo, anio, precio, extra, motor)
        return Moto(placa, marca, modelo, anio, precio, extra, motor)

    def refrescar_tabla():
        tabla.rows.clear()
        for v in concesionaria.listar_vehiculos():
            es_auto = isinstance(v, Auto)
            extra = v.get_num_puertas() if es_auto else v.get_cilindrada()
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(v.get_placa())),
                        ft.DataCell(ft.Text("Auto" if es_auto else "Moto")),
                        ft.DataCell(ft.Text(v.get_marca())),
                        ft.DataCell(ft.Text(v.get_modelo())),
                        ft.DataCell(ft.Text(str(v.get_anio()))),
                        ft.DataCell(ft.Text(f"${v.get_precio():,.2f}")),
                        ft.DataCell(ft.Text(str(extra))),
                    ],
                    on_select_change=lambda e, placa=v.get_placa(): cargar_vehiculo(placa),
                )
            )
        page.update()

    def cargar_vehiculo(placa):
        """Se ejecuta al hacer clic en una fila de la tabla: carga ese
        vehículo en el formulario para poder editarlo o eliminarlo."""
        v = concesionaria.buscar_vehiculo(placa)
        if v is None:
            return
        es_auto = isinstance(v, Auto)
        tipo_vehiculo.value = "Auto" if es_auto else "Moto"
        tipo_vehiculo.disabled = True  # el tipo no se edita, identifica la subclase
        campo_placa.value = v.get_placa()
        campo_placa.disabled = True  # la placa no se edita, identifica al vehículo
        campo_marca.value = v.get_marca()
        campo_modelo.value = v.get_modelo()
        campo_anio.value = str(v.get_anio())
        campo_precio.value = str(v.get_precio())
        campo_extra.value = str(v.get_num_puertas() if es_auto else v.get_cilindrada())
        campo_potencia.value = str(v.get_motor().get_potencia_hp())
        campo_combustible.value = v.get_motor().get_tipo_combustible()
        actualizar_etiqueta_extra()
        mostrar_mensaje(f"Vehículo '{placa}' cargado. Puedes actualizarlo o eliminarlo.")

    # ---------- Manejadores de eventos (botones) ----------
    def agregar_click(e):
        error = validar_campos()
        if error:
            mostrar_mensaje(error, es_error=True)
            return
        try:
            vehiculo = construir_vehiculo()
            concesionaria.agregar_vehiculo(vehiculo)
            mostrar_mensaje(f"Vehículo '{vehiculo.get_placa()}' agregado correctamente.")
            limpiar_campos()
            refrescar_tabla()
        except ValueError as ex:
            mostrar_mensaje(str(ex), es_error=True)

    def actualizar_click(e):
        if not campo_placa.value:
            mostrar_mensaje("Selecciona un vehículo de la tabla para actualizar.", es_error=True)
            return
        error = validar_campos()
        if error:
            mostrar_mensaje(error, es_error=True)
            return
        try:
            cambios = dict(
                marca=campo_marca.value.strip(),
                modelo=campo_modelo.value.strip(),
                anio=int(campo_anio.value),
                precio=float(campo_precio.value),
            )
            if tipo_vehiculo.value == "Auto":
                cambios["num_puertas"] = int(campo_extra.value)
            else:
                cambios["cilindrada"] = int(campo_extra.value)
            concesionaria.actualizar_vehiculo(campo_placa.value, **cambios)
            mostrar_mensaje("Vehículo actualizado correctamente.")
            limpiar_campos()
            refrescar_tabla()
        except KeyError as ex:
            mostrar_mensaje(str(ex), es_error=True)

    def eliminar_click(e):
        if not campo_placa.value:
            mostrar_mensaje("Selecciona un vehículo de la tabla para eliminar.", es_error=True)
            return
        try:
            concesionaria.eliminar_vehiculo(campo_placa.value)
            mostrar_mensaje("Vehículo eliminado correctamente.")
            limpiar_campos()
            refrescar_tabla()
        except KeyError as ex:
            mostrar_mensaje(str(ex), es_error=True)

    def limpiar_click(e):
        limpiar_campos()
        mensaje.value = ""
        page.update()

    def buscar_click(e):
        placa = campo_placa.value
        if not placa:
            mostrar_mensaje("Escribe una placa para buscar.", es_error=True)
            return
        v = concesionaria.buscar_vehiculo(placa)
        if v is None:
            mostrar_mensaje(f"No se encontró ningún vehículo con la placa '{placa}'.", es_error=True)
        else:
            cargar_vehiculo(placa)

    # ---------- Construcción de la página ----------
    page.add(
        ft.Text("Concesionaria de Vehículos", size=24, weight="bold"),
        ft.Text("Semanas 5, 6 y 7 — Colecciones, Interfaz Gráfica, Persistencia y Repository", size=13, italic=True),
        ft.Row([tipo_vehiculo, campo_placa, campo_marca, campo_modelo, campo_anio, campo_precio], wrap=True),
        ft.Row([campo_extra, campo_potencia, campo_combustible], wrap=True),
        ft.Row(
            [
                ft.Button(content="Agregar", on_click=agregar_click),
                ft.Button(content="Buscar", on_click=buscar_click),
                ft.Button(content="Actualizar", on_click=actualizar_click),
                ft.Button(content="Eliminar", on_click=eliminar_click),
                ft.OutlinedButton(content="Limpiar formulario", on_click=limpiar_click),
            ],
            wrap=True,
        ),
        mensaje,
        ft.Divider(),
        ft.Text("Vehículos registrados (haz clic en una fila para editarla):", size=14),
        tabla,
    )

    # ---------- Datos de prueba iniciales ----------
    # Solo se agregan la primera vez que se ejecuta el programa (concesionaria
    # vacía). Si ya existe el archivo concesionaria_datos.json de una
    # ejecución anterior, esos son los vehículos que se muestran: esto es
    # justamente lo que demuestra la persistencia.
    if concesionaria.cantidad_vehiculos() == 0:
        concesionaria.agregar_vehiculo(Auto("PBX-1001", "Mazda", "CX-5", 2023, 28000, 4, Motor(180, "Gasolina")))
        concesionaria.agregar_vehiculo(Moto("PBX-1002", "Yamaha", "MT-07", 2023, 8500, 689, Motor(40, "Gasolina")))
        concesionaria.agregar_vehiculo(Auto("PBX-1003", "Toyota", "Corolla", 2022, 21000, 4, Motor(140, "Gasolina")))
    refrescar_tabla()


if __name__ == "__main__":
    ft.run(main)
