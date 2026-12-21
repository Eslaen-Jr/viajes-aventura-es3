# ---------------------------------------------------------------------
# MenuDestinos.py
# Submenú del administrador para gestionar destinos (RF-06 a RF-09).
# Sigue el flujo "¿Qué operación sobre destinos?" del BPMN.
# ---------------------------------------------------------------------

from model.Destino import Destino
from controller.DestinoController import (
    registrarDestino,
    listarDestinos,
    buscarDestino,
    modificarDestino,
    eliminarDestino
)
from view.Consola import (
    pedirTexto, pedirDecimal, pedirEntero,
    pedirTextoOMantener, pedirDecimalOMantener, confirmar
)


# Da formato de pesos chilenos: 250000.0 -> "$250.000"
def formatoPesos(valor):
    return "$" + f"{valor:,.0f}".replace(",", ".")


# Muestra los datos de un destino en pantalla.
def mostrarDestino(d):
    print("--------------------------------")
    print("ID:", d.getId())
    print("Nombre:", d.getNombre())
    print("Ubicación:", d.getCiudad() + ", " + d.getPais())
    print("Descripción:", d.getDescripcion())
    print("Costo base:", formatoPesos(d.getCostoBase()))


# REGISTRAR (RF-06)
def registrar():
    print("\n------ REGISTRAR DESTINO ------")
    # Los largos coinciden con las columnas de la tabla destinos.
    nombre = pedirTexto("Nombre: ", 80)
    pais = pedirTexto("País: ", 60)
    ciudad = pedirTexto("Ciudad: ", 60)
    descripcion = pedirTexto("Descripción: ", 255)
    costoBase = pedirDecimal("Costo base por persona: ", 0)

    destino = Destino(None, nombre, pais, ciudad, descripcion, costoBase)
    exito, mensaje = registrarDestino(destino)
    print(mensaje)


# LISTAR (RF-09)
def listar():
    print("\n------ LISTADO DE DESTINOS ------")
    destinos = listarDestinos()

    if len(destinos) == 0:
        print("No hay destinos registrados.")
        return

    for d in destinos:
        mostrarDestino(d)


# MODIFICAR (RF-07)
def modificar():
    print("\n------ MODIFICAR DESTINO ------")
    idDestino = pedirEntero("ID del destino: ", 1, 2147483647)

    # Primero se busca, para mostrar sus datos actuales y avisar si no existe.
    destino = buscarDestino(idDestino)
    if destino is None:
        print("No se encontró el destino.")
        return

    print("Presione Enter para mantener el valor actual.")
    # Se usan los setters del objeto: cada dato pasa por su validación.
    destino.setNombre(pedirTextoOMantener("Nombre", 80, destino.getNombre()))
    destino.setPais(pedirTextoOMantener("País", 60, destino.getPais()))
    destino.setCiudad(pedirTextoOMantener("Ciudad", 60, destino.getCiudad()))
    destino.setDescripcion(pedirTextoOMantener("Descripción", 255, destino.getDescripcion()))
    destino.setCostoBase(pedirDecimalOMantener("Costo base", 0, destino.getCostoBase()))

    exito, mensaje = modificarDestino(destino)
    print(mensaje)


# ELIMINAR (RF-08)
def eliminar():
    print("\n------ ELIMINAR DESTINO ------")
    idDestino = pedirEntero("ID del destino: ", 1, 2147483647)

    destino = buscarDestino(idDestino)
    if destino is None:
        print("No se encontró el destino.")
        return

    mostrarDestino(destino)
    # Se pide confirmación antes de eliminar (RNF-12).
    if not confirmar("¿Seguro que desea eliminar este destino?"):
        print("Eliminación cancelada.")
        return

    exito, mensaje = eliminarDestino(idDestino)
    print(mensaje)


# SUBMENÚ DE DESTINOS
def menuDestinos():
    while True:
        print("\n------ GESTIÓN DE DESTINOS ------")
        print("1. Registrar destino")
        print("2. Listar destinos")
        print("3. Modificar destino")
        print("4. Eliminar destino")
        print("5. Volver")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar()
        elif opcion == "2":
            listar()
        elif opcion == "3":
            modificar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")