# ---------------------------------------------------------------------
# ReservaController.py
# Operaciones de reservas en la base de datos (RF-17, RF-18, RF-19).
# Recibe y devuelve objetos Reserva; no pide datos ni imprime.
# ---------------------------------------------------------------------

import mysql.connector

from model.ConexionBDD import ConexionBDD
from model.Reserva import Reserva
from controller.PaqueteController import filaAPaquete, cargarDestinos
from model.Cliente import Cliente


# REGISTRAR RESERVA (RF-17, RF-18)
def registrarReserva(reserva):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # TRANSACCIÓN (RNF-09): descontar cupos y guardar la reserva
        # ocurren juntos, o no ocurre ninguno.
        paquete = reserva.getPaquete()
        cantidad = reserva.getCantidadPasajeros()

        # 1) Descontar los cupos. El WHERE vuelve a revisar los cupos EN LA BD:
        #    si otro cliente reservó mientras este decidía, la condición no se
        #    cumple, no se modifica ninguna fila y no se vende de más (RN-01).
        sql = """
            UPDATE paquetes
            SET cupos = cupos - %s
            WHERE id_paquete = %s
              AND cupos >= %s
              AND fecha_inicio > CURDATE()
        """
        cursor.execute(sql, (cantidad, paquete.getId(), cantidad))

        # rowcount = filas modificadas. Si es 0, ya no se puede reservar.
        if cursor.rowcount == 0:
            conexion.rollback()
            return (False, "El paquete ya no tiene cupos suficientes o no está disponible.")

        # 2) Guardar la reserva. La fecha la asigna la BD (CURRENT_TIMESTAMP).
        sql = """
            INSERT INTO reservas (id_cliente, id_paquete, cantidad_pasajeros, total, estado)
            VALUES (%s, %s, %s, %s, %s)
        """
        valores = (
            reserva.getCliente().getId(),
            paquete.getId(),
            cantidad,
            reserva.getTotal(),       # total con IVA incluido (RN-08)
            reserva.getEstado()
        )
        cursor.execute(sql, valores)
        idReserva = cursor.lastrowid

        # Los dos cambios se confirman juntos.
        conexion.commit()

        # Los objetos quedan igual que la BD.
        reserva.setId(idReserva)
        paquete.descontarCupos(cantidad)
        return (True, f"Reserva registrada con ID {idReserva}.")

    except mysql.connector.Error:
        # Si algo falló, los cupos vuelven a su valor anterior.
        conexion.rollback()
        return (False, "No se pudo registrar la reserva.")

    finally:
        cursor.close()
        conexion.close()


# LISTAR RESERVAS DE UN CLIENTE (RF-19)
# Recibe el Cliente que inició sesión y devuelve una lista de objetos Reserva.
def listarReservasCliente(cliente):

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        # El WHERE filtra por el cliente de la sesión: cada uno ve
        # únicamente sus propias reservas (RNF-07).
        # El JOIN trae también los datos del paquete reservado.
        sql = """
            SELECT r.id_reserva, r.fecha_reserva, r.cantidad_pasajeros,
                   r.total, r.estado, p.*
            FROM reservas r
            JOIN paquetes p ON p.id_paquete = r.id_paquete
            WHERE r.id_cliente = %s
            ORDER BY r.fecha_reserva DESC
        """
        cursor.execute(sql, (cliente.getId(),))

        reservas = []
        for fila in cursor.fetchall():
            paquete = filaAPaquete(fila)
            cargarDestinos(cursor, paquete)

            reserva = Reserva(fila["id_reserva"], cliente, paquete,
                              fila["fecha_reserva"], fila["cantidad_pasajeros"],
                              fila["estado"])
            # Se usa el total GUARDADO, que es el precio acordado al reservar,
            # aunque después hayan cambiado los costos o el IVA.
            reserva.setTotal(fila["total"])
            reservas.append(reserva)

        return reservas

    except mysql.connector.Error:
        return []

    finally:
        cursor.close()
        conexion.close()





# LISTAR RESERVAS PARA EL ADMINISTRADOR (RF-21 y RF-22)
# Sin estado, trae todas. Con estado, solo las que están en ese estado,
# por ejemplo: listarReservas(Reserva.CANCELACION_SOLICITADA).
def listarReservas(estado=None):

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        # Se unen 4 tablas: la reserva, su paquete y los datos del cliente
        # (repartidos entre "usuarios" y "clientes").
        # AS cambia el nombre de una columna en el resultado: "nombre" existe
        # en usuarios y en paquetes, y sin AS una taparía a la otra.
        # No se piden password_hash ni salt: aquí no se necesitan.
        sql = """
            SELECT r.id_reserva, r.id_cliente, r.fecha_reserva,
                   r.cantidad_pasajeros, r.total, r.estado, p.*,
                   u.nombre AS nombre_cliente, u.apellido AS apellido_cliente,
                   u.correo AS correo_cliente, c.telefono AS telefono_cliente
            FROM reservas r
            JOIN paquetes p ON p.id_paquete = r.id_paquete
            JOIN clientes c ON c.id_usuario = r.id_cliente
            JOIN usuarios u ON u.id_usuario = c.id_usuario
            WHERE %s IS NULL OR r.estado = %s
            ORDER BY r.fecha_reserva
        """
        cursor.execute(sql, (estado, estado))

        reservas = []
        for fila in cursor.fetchall():
            cliente = Cliente(fila["id_cliente"], fila["nombre_cliente"],
                              fila["apellido_cliente"], fila["correo_cliente"],
                              None, None, fila["telefono_cliente"])
            paquete = filaAPaquete(fila)
            cargarDestinos(cursor, paquete)

            reserva = Reserva(fila["id_reserva"], cliente, paquete,
                              fila["fecha_reserva"], fila["cantidad_pasajeros"],
                              fila["estado"])
            reserva.setTotal(fila["total"])
            reservas.append(reserva)

        return reservas

    except mysql.connector.Error:
        return []

    finally:
        cursor.close()
        conexion.close()


# GUARDAR UN CAMBIO DE ESTADO
# Función de apoyo de las tres operaciones de más abajo.
# - reserva: objeto que YA tiene el estado nuevo.
# - estadoAnterior: el estado que debería tener todavía en la BD.
# - liberarCupos: True solo al aprobar una cancelación.
def guardarCambioEstado(reserva, estadoAnterior, liberarCupos, mensajeExito):

    conexion = ConexionBDD()

    if conexion is None:
        reserva.setEstado(estadoAnterior)
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # TRANSACCIÓN (RNF-09): el estado y los cupos cambian juntos.

        # 1) Cambiar el estado. El WHERE exige que:
        #    - la reserva sea de ese cliente (nadie toca reservas ajenas);
        #    - siga en el estado anterior. Así, si dos administradores aprueban
        #      a la vez, solo uno lo logra y los cupos no se devuelven dos veces.
        sql = """
            UPDATE reservas
            SET estado = %s
            WHERE id_reserva = %s
              AND id_cliente = %s
              AND estado = %s
        """
        valores = (reserva.getEstado(), reserva.getId(),
                   reserva.getCliente().getId(), estadoAnterior)
        cursor.execute(sql, valores)

        if cursor.rowcount == 0:
            conexion.rollback()
            reserva.setEstado(estadoAnterior)
            return (False, "La reserva cambió de estado. Vuelva a consultarla.")

        # 2) Devolver los cupos al paquete, solo si se aprobó (RN-07).
        paquete = reserva.getPaquete()
        cantidad = reserva.getCantidadPasajeros()
        if liberarCupos:
            cursor.execute("UPDATE paquetes SET cupos = cupos + %s WHERE id_paquete = %s",
                           (cantidad, paquete.getId()))

        conexion.commit()

        # El objeto paquete queda igual que la BD.
        if liberarCupos:
            paquete.devolverCupos(cantidad)
        return (True, mensajeExito)

    except mysql.connector.Error:
        # Se deshace en la BD y también en el objeto.
        conexion.rollback()
        reserva.setEstado(estadoAnterior)
        return (False, "No se pudo actualizar la reserva.")

    finally:
        cursor.close()
        conexion.close()


# SOLICITAR CANCELACIÓN (RF-20) - la usa el cliente
def solicitarCancelacion(reserva):
    estadoAnterior = reserva.getEstado()
    try:
        # El objeto valida la transición; si no corresponde, lanza ValueError.
        reserva.solicitarCancelacion()
    except ValueError as error:
        return (False, str(error))
    return guardarCambioEstado(reserva, estadoAnterior, False,
                               "Solicitud enviada. Un administrador la revisará.")


# APROBAR CANCELACIÓN (RF-21) - la usa el administrador
def aprobarCancelacion(reserva):
    estadoAnterior = reserva.getEstado()
    try:
        reserva.cancelar()
    except ValueError as error:
        return (False, str(error))
    return guardarCambioEstado(reserva, estadoAnterior, True,
                               "Reserva cancelada. Los cupos volvieron al paquete.")


# RECHAZAR CANCELACIÓN (RF-21) - la usa el administrador
def rechazarCancelacion(reserva):
    estadoAnterior = reserva.getEstado()
    try:
        reserva.rechazarCancelacion()
    except ValueError as error:
        return (False, str(error))
    return guardarCambioEstado(reserva, estadoAnterior, False,
                               "Solicitud rechazada. La reserva sigue confirmada.")