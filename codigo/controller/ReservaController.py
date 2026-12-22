# ---------------------------------------------------------------------
# ReservaController.py
# Operaciones de reservas en la base de datos (RF-17, RF-18, RF-19).
# Recibe y devuelve objetos Reserva; no pide datos ni imprime.
# ---------------------------------------------------------------------

import mysql.connector

from model.ConexionBDD import ConexionBDD
from model.Reserva import Reserva
from controller.PaqueteController import filaAPaquete, cargarDestinos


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