# ---------------------------------------------------------------------
# MenuPaquetes.py
# Submenú del administrador para gestionar paquetes (RF-10 a RF-16).
# Sigue el flujo "¿Qué operación sobre paquetes?" del BPMN.
# ---------------------------------------------------------------------

from datetime import date

from model.PaqueteTuristico import PaqueteTuristico
from controller.DestinoController import listarDestinos
from controller.PaqueteController import (
    registrarPaquete,
    listarPaquetes,
    buscarPaquete,
    modificarPaquete,
    eliminarPaquete
)
from view.Consola import (
    pedirTexto, pedirEntero, pedirFecha,
    pedirTextoOMantener, pedirEnteroOMantener, pedirFechaOMantener, confirmar
)
from view.MenuDestinos import formatoPesos


# Muestra los datos de un paquete. Se reutiliza en el menú del cliente.
def mostrarPaquete(p):
    print("--------------------------------")
    print("ID:", p.getId())
    print("Nombre:", p.getNombre())
    print("Descripción:", p.getDescripcion())
    print("Fechas:", p.getFechaInicio().strftime("%d-%m-%Y"),
          "al", p.getFechaFin().strftime("%d-%m-%Y"))
    print("Cupos disponibles:", p.getCupos())
    # ", ".join(...) une los nombres de los destinos separados por coma.
    print("Destinos:", ", ".join(d.getNombre() for d in p.getDestinos()))
    # El costo no viene de la BD: lo calcula el objeto (RN-05).
    print("Costo por persona (sin IVA):", formatoPesos(p.calcularCosto()))


# Pide la fecha de término y revisa que no sea anterior a la de inicio (RN-03).
def pedirFechaFin(fechaInicio, valorActual=None):
    while True:
        if valorActual is None:
            fechaFin = pedirFecha("Fecha de término (DD-MM-AAAA): ")
        else:
            fechaFin = pedirFechaOMantener("Fecha de término", valorActual)
        if fechaFin >= fechaInicio:
            return fechaFin
        print("La fecha de término no puede ser anterior a la fecha de inicio.")


# Muestra los destinos y pide sus IDs separados por coma (ej.: 1,3,5).
# Devuelve una lista de objetos Destino con al menos uno (RF-10).
def pedirDestinos():
    destinos = listarDestinos()
    if len(destinos) == 0:
        print("No hay destinos registrados. Primero registre destinos.")
        return []

    print("\nDestinos disponibles:")
    for d in destinos:
        print(f"  {d.getId()}. {d.getNombre()} ({d.getCiudad()}, {d.getPais()}) - "
              f"{formatoPesos(d.getCostoBase())}")

    # Diccionario {id: Destino} para buscar rápido cada ID ingresado.
    porId = {d.getId(): d for d in destinos}

    while True:
        texto = input("IDs de los destinos separados por coma (ej.: 1,3): ")
        seleccion = []
        valido = True

        # split(",") separa el texto en partes: "1, 3" -> ["1", " 3"].
        for parte in texto.split(","):
            parte = parte.strip()
            # isdigit() revisa que la parte sean solo números.
            if not parte.isdigit() or int(parte) not in porId:
                print(f"ID inválido: '{parte}'.")
                valido = False
                break
            destino = porId[int(parte)]
            # Se evita repetir un destino si el usuario escribe el mismo ID dos veces.
            if destino not in seleccion:
                seleccion.append(destino)

        if valido and len(seleccion) > 0:
            return seleccion


# REGISTRAR (RF-10, RF-11, RF-12)
def registrar():
    print("\n------ CREAR PAQUETE ------")
    nombre = pedirTexto("Nombre: ", 100)
    descripcion = pedirTexto("Descripción: ", 255)

    # RN-03: la fecha de inicio debe ser futura al momento de crearlo.
    while True:
        fechaInicio = pedirFecha("Fecha de inicio (DD-MM-AAAA): ")
        if fechaInicio > date.today():
            break
        print("La fecha de inicio debe ser posterior a hoy.")

    fechaFin = pedirFechaFin(fechaInicio)
    # RF-11: no se aceptan cupos en cero ni negativos.
    cupos = pedirEntero("Cupos disponibles: ", 1, 500)

    destinos = pedirDestinos()
    if len(destinos) == 0:
        return

    paquete = PaqueteTuristico(None, nombre, descripcion, fechaInicio, fechaFin, cupos)
    for d in destinos:
        paquete.agregarDestino(d)

    # RF-12: el costo se calcula automáticamente al armar el paquete.
    print("Costo por persona calculado:", formatoPesos(paquete.calcularCosto()))

    exito, mensaje = registrarPaquete(paquete)
    print(mensaje)


# LISTAR (RF-14)
def listar():
    print("\n------ LISTADO DE PAQUETES ------")
    paquetes = listarPaquetes()

    if len(paquetes) == 0:
        print("No hay paquetes registrados.")
        return

    for p in paquetes:
        mostrarPaquete(p)
        print("Disponible para reservar:", "Sí" if p.estaDisponible() else "No")


# MODIFICAR (RF-15)
def modificar():
    print("\n------ MODIFICAR PAQUETE ------")
    idPaquete = pedirEntero("ID del paquete: ", 1, 2147483647)

    paquete = buscarPaquete(idPaquete)
    if paquete is None:
        print("No se encontró el paquete.")
        return

    print("Presione Enter para mantener el valor actual.")
    paquete.setNombre(pedirTextoOMantener("Nombre", 100, paquete.getNombre()))
    paquete.setDescripcion(pedirTextoOMantener("Descripción", 255, paquete.getDescripcion()))

    # RN-03: si se cambia la fecha de inicio, la nueva debe ser futura.
    inicioActual = paquete.getFechaInicio()
    while True:
        fechaInicio = pedirFechaOMantener("Fecha de inicio", inicioActual)
        if fechaInicio == inicioActual or fechaInicio > date.today():
            break
        print("La nueva fecha de inicio debe ser posterior a hoy.")
    paquete.setFechaInicio(fechaInicio)

    paquete.setFechaFin(pedirFechaFin(fechaInicio, paquete.getFechaFin()))
    paquete.setCupos(pedirEnteroOMantener("Cupos disponibles", 0, 500, paquete.getCupos()))

    # Destinos: se muestran los actuales y se ofrece cambiarlos.
    print("Destinos actuales:", ", ".join(d.getNombre() for d in paquete.getDestinos()))
    if confirmar("¿Desea cambiar los destinos?"):
        nuevos = pedirDestinos()
        if len(nuevos) > 0:
            paquete.setDestinos(nuevos)

    # RF-15: el costo se recalcula con los destinos actuales.
    print("Costo por persona:", formatoPesos(paquete.calcularCosto()))

    exito, mensaje = modificarPaquete(paquete)
    print(mensaje)


# ELIMINAR (RF-16)
def eliminar():
    print("\n------ ELIMINAR PAQUETE ------")
    idPaquete = pedirEntero("ID del paquete: ", 1, 2147483647)

    paquete = buscarPaquete(idPaquete)
    if paquete is None:
        print("No se encontró el paquete.")
        return

    mostrarPaquete(paquete)
    # Confirmación antes de eliminar (RNF-12).
    if not confirmar("¿Seguro que desea eliminar este paquete?"):
        print("Eliminación cancelada.")
        return

    exito, mensaje = eliminarPaquete(idPaquete)
    print(mensaje)


# SUBMENÚ DE PAQUETES
def menuPaquetes():
    while True:
        print("\n------ GESTIÓN DE PAQUETES ------")
        print("1. Crear paquete")
        print("2. Listar paquetes")
        print("3. Modificar paquete")
        print("4. Eliminar paquete")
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