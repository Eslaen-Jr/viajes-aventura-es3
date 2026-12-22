# ---------------------------------------------------------------------
# MenuReservas.py
# Opciones del administrador sobre las reservas: resolver las
# solicitudes de cancelación (RF-21).
# ---------------------------------------------------------------------

from model.Reserva import Reserva
from controller.ReservaController import (
    listarReservas,
    aprobarCancelacion,
    rechazarCancelacion
)
from view.Consola import pedirEntero, confirmar
from view.MenuDestinos import formatoPesos
from view.MenuCliente import NOMBRES_ESTADO
from view.Consola import pedirEntero, pedirCorreo, confirmar


# Muestra una reserva con los datos del cliente que la hizo.
def mostrarReserva(r):
    c = r.getCliente()
    p = r.getPaquete()
    print("--------------------------------")
    print("Reserva N°:", r.getId())
    print("Cliente:", c.getNombre(), c.getApellido(), "-", c.getCorreo())
    print("Fecha de reserva:", r.getFechaReserva().strftime("%d-%m-%Y %H:%M"))
    print("Paquete:", p.getNombre())
    print("Viaje:", p.getFechaInicio().strftime("%d-%m-%Y"),
          "al", p.getFechaFin().strftime("%d-%m-%Y"))
    print("Pasajeros:", r.getCantidadPasajeros())
    print("Total (IVA incluido):", formatoPesos(r.getTotal()))
    print("Estado:", NOMBRES_ESTADO[r.getEstado()])


# RESOLVER SOLICITUDES DE CANCELACIÓN (RF-21)
def resolverSolicitudes():
    print("\n------ SOLICITUDES DE CANCELACIÓN ------")
    solicitudes = listarReservas(Reserva.CANCELACION_SOLICITADA)

    if len(solicitudes) == 0:
        print("No hay solicitudes pendientes.")
        return

    for r in solicitudes:
        mostrarReserva(r)
    print("--------------------------------")

    # Solo se puede elegir una reserva de la lista mostrada.
    porId = {r.getId(): r for r in solicitudes}
    idReserva = pedirEntero("N° de reserva a resolver (0 para volver): ", 0, 2147483647)
    if idReserva == 0:
        return
    if idReserva not in porId:
        print("Esa reserva no está en la lista de solicitudes.")
        return
    reserva = porId[idReserva]

    print("1. Aprobar la cancelación")
    print("2. Rechazar la solicitud")
    print("3. Volver")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        # Una reserva cancelada no se puede recuperar: se pide confirmar (RNF-12).
        if not confirmar("¿Seguro que desea cancelar esta reserva?"):
            print("No se realizaron cambios.")
            return
        exito, mensaje = aprobarCancelacion(reserva)
        print(mensaje)
    elif opcion == "2":
        exito, mensaje = rechazarCancelacion(reserva)
        print(mensaje)
    elif opcion != "3":
        print("Opción no válida.")



# LISTAR TODAS LAS RESERVAS (RF-22)
# Se traen todas y el filtro elegido deja solo las que corresponden.
def listarTodas():
    print("\n------ LISTADO DE RESERVAS ------")
    print("1. Todas")
    print("2. Filtrar por estado")
    print("3. Filtrar por paquete")
    print("4. Filtrar por cliente")
    print("5. Volver")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        reservas = listarReservas()

    elif opcion == "2":
        # Lista con los tres estados, para elegir uno por su número.
        estados = list(NOMBRES_ESTADO)
        # enumerate(..., 1) entrega cada estado con su número, desde 1.
        for numero, estado in enumerate(estados, 1):
            print(f"  {numero}. {NOMBRES_ESTADO[estado]}")
        numero = pedirEntero("Estado: ", 1, len(estados))
        reservas = listarReservas(estados[numero - 1])

    elif opcion == "3":
        idPaquete = pedirEntero("ID del paquete: ", 1, 2147483647)
        reservas = [r for r in listarReservas() if r.getPaquete().getId() == idPaquete]

    elif opcion == "4":
        correo = pedirCorreo("Correo del cliente: ")
        reservas = [r for r in listarReservas() if r.getCliente().getCorreo() == correo]

    elif opcion == "5":
        return

    else:
        print("Opción no válida.")
        return

    if len(reservas) == 0:
        print("No se encontraron reservas.")
        return

    for r in reservas:
        mostrarReserva(r)
    print("--------------------------------")
    print("Cantidad de reservas:", len(reservas))