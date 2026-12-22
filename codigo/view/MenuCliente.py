# ---------------------------------------------------------------------
# MenuCliente.py
# Menú del cliente (grupos "Consulta y reserva" e "Historial y
# cancelación" del BPMN).
# ---------------------------------------------------------------------

from model.Reserva import Reserva
from controller.PaqueteController import listarPaquetesDisponibles
from controller.ReservaController import registrarReserva, listarReservasCliente
from view.Consola import pedirEntero, confirmar
from view.MenuDestinos import formatoPesos
from view.MenuPaquetes import mostrarPaquete

# Texto que ve el usuario para cada estado guardado en la BD.
NOMBRES_ESTADO = {
    Reserva.CONFIRMADA: "Confirmada",
    Reserva.CANCELACION_SOLICITADA: "Cancelación solicitada",
    Reserva.CANCELADA: "Cancelada"
}


# VER Y RESERVAR PAQUETES (RF-13, RF-17)
def verYReservar(cliente):
    print("\n------ PAQUETES DISPONIBLES ------")
    paquetes = listarPaquetesDisponibles()

    if len(paquetes) == 0:
        print("No hay paquetes disponibles por el momento.")
        return

    for p in paquetes:
        mostrarPaquete(p)
    print("--------------------------------")

    if not confirmar("¿Desea reservar un paquete?"):
        return

    # Solo se puede elegir un paquete de la lista mostrada.
    # Diccionario {id: paquete} para encontrarlo por su ID.
    porId = {p.getId(): p for p in paquetes}
    idPaquete = pedirEntero("ID del paquete: ", 1, 2147483647)
    if idPaquete not in porId:
        print("Ese paquete no está en la lista de disponibles.")
        return
    paquete = porId[idPaquete]

    # Se vuelve a pedir la cantidad hasta que alcancen los cupos (RN-01).
    while True:
        cantidad = pedirEntero("Cantidad de pasajeros: ", 1, 500)
        if paquete.hayCupos(cantidad):
            break
        print(f"No hay cupos suficientes. Quedan {paquete.getCupos()}.")

    # id y fecha en None: los asigna la BD al guardar.
    reserva = Reserva(None, cliente, paquete, None, cantidad, Reserva.CONFIRMADA)

    # Desglose antes de confirmar (RN-08).
    print("\n------ RESUMEN DE LA RESERVA ------")
    print("Paquete:", paquete.getNombre())
    print("Costo por persona:", formatoPesos(paquete.calcularCosto()))
    print("Pasajeros:", cantidad)
    print("Subtotal:", formatoPesos(reserva.calcularSubtotal()))
    print("IVA:", formatoPesos(reserva.calcularIva()))
    print("TOTAL:", formatoPesos(reserva.getTotal()))

    if not confirmar("¿Confirma la reserva?"):
        print("Reserva no realizada.")
        return

    exito, mensaje = registrarReserva(reserva)
    print(mensaje)


# HISTORIAL (RF-19)
def verHistorial(cliente):
    print("\n------ MIS RESERVAS ------")
    reservas = listarReservasCliente(cliente)

    if len(reservas) == 0:
        print("No tiene reservas registradas.")
        return

    for r in reservas:
        p = r.getPaquete()
        print("--------------------------------")
        print("Reserva N°:", r.getId())
        print("Fecha de reserva:", r.getFechaReserva().strftime("%d-%m-%Y %H:%M"))
        print("Paquete:", p.getNombre())
        print("Viaje:", p.getFechaInicio().strftime("%d-%m-%Y"),
              "al", p.getFechaFin().strftime("%d-%m-%Y"))
        print("Pasajeros:", r.getCantidadPasajeros())
        print("Total (IVA incluido):", formatoPesos(r.getTotal()))
        print("Estado:", NOMBRES_ESTADO[r.getEstado()])


# MENÚ DEL CLIENTE
# Recibe el objeto Cliente que inició sesión.
def menuCliente(cliente):
    while True:
        print(f"\n------ MENÚ CLIENTE ({cliente.getNombre()}) ------")
        print("1. Ver o reservar paquetes")
        print("2. Ver historial o solicitar cancelación")
        print("3. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            verYReservar(cliente)
        elif opcion == "2":
            verHistorial(cliente)      # la cancelación se agrega en el Paso 17
        elif opcion == "3":
            # CERRAR SESIÓN (RF-03)
            print("Sesión cerrada.")
            break
        else:
            print("Opción no válida.")