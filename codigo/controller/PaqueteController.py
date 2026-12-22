# ---------------------------------------------------------------------
# PaqueteController.py
# CRUD de paquetes turísticos (RF-10, RF-11, RF-13 a RF-16).
# Un paquete se guarda en dos tablas: "paquetes" y "paquete_destino".
# Recibe y devuelve objetos PaqueteTuristico; no pide datos ni imprime.
# ---------------------------------------------------------------------

import mysql.connector
from mysql.connector import errorcode

from model.ConexionBDD import ConexionBDD
from model.PaqueteTuristico import PaqueteTuristico
from controller.DestinoController import filaADestino


# Convierte una fila de "paquetes" en un objeto PaqueteTuristico (sin destinos).
def filaAPaquete(fila):
    return PaqueteTuristico(fila["id_paquete"], fila["nombre"], fila["descripcion"],
                            fila["fecha_inicio"], fila["fecha_fin"], fila["cupos"])


# Carga en el objeto paquete los destinos que tiene asociados en la BD.
# Recibe un cursor ya abierto para reutilizar la misma conexión.
def cargarDestinos(cursor, paquete):
    # JOIN une destinos con la tabla intermedia para traer solo los de este paquete.
    sql = """
        SELECT d.*
        FROM destinos d
        JOIN paquete_destino pd ON pd.id_destino = d.id_destino
        WHERE pd.id_paquete = %s
        ORDER BY d.nombre
    """
    cursor.execute(sql, (paquete.getId(),))
    for fila in cursor.fetchall():
        paquete.agregarDestino(filaADestino(fila))


# Inserta una fila en paquete_destino por cada destino del paquete.
# Se usa al registrar y al modificar, dentro de la misma transacción.
def guardarDestinos(cursor, paquete):
    sql = "INSERT INTO paquete_destino (id_paquete, id_destino) VALUES (%s, %s)"
    for destino in paquete.getDestinos():
        cursor.execute(sql, (paquete.getId(), destino.getId()))


# REGISTRAR PAQUETE (RF-10, RF-11)
def registrarPaquete(paquete):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # TRANSACCIÓN (RNF-09): el paquete y sus destinos se guardan juntos.
        # Si falla cualquier INSERT, rollback() deshace todo.

        # 1) Datos del paquete.
        sql = """
            INSERT INTO paquetes (nombre, descripcion, fecha_inicio, fecha_fin, cupos)
            VALUES (%s, %s, %s, %s, %s)
        """
        valores = (
            paquete.getNombre(),
            paquete.getDescripcion(),
            paquete.getFechaInicio(),
            paquete.getFechaFin(),
            paquete.getCupos()
        )
        cursor.execute(sql, valores)
        paquete.setId(cursor.lastrowid)

        # 2) Relación con sus destinos.
        guardarDestinos(cursor, paquete)

        conexion.commit()
        return (True, f"Paquete registrado con ID {paquete.getId()}.")

    except mysql.connector.Error:
        conexion.rollback()
        # Si falló, el objeto vuelve a no tener id (no quedó guardado).
        paquete.setId(None)
        return (False, "No se pudo registrar el paquete.")

    finally:
        cursor.close()
        conexion.close()


# LISTAR PAQUETES (RF-14)
# Devuelve una lista de objetos PaqueteTuristico, cada uno con sus destinos.
def listarPaquetes():

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM paquetes ORDER BY fecha_inicio")
        paquetes = [filaAPaquete(fila) for fila in cursor.fetchall()]

        # A cada paquete se le cargan sus destinos.
        for paquete in paquetes:
            cargarDestinos(cursor, paquete)

        return paquetes

    except mysql.connector.Error:
        return []

    finally:
        cursor.close()
        conexion.close()


# LISTAR PAQUETES DISPONIBLES (RF-13)
# Reutiliza listarPaquetes() y deja solo los que el propio objeto
# considera disponibles (con cupos, fecha futura y destinos).
def listarPaquetesDisponibles():
    return [p for p in listarPaquetes() if p.estaDisponible()]


# BUSCAR PAQUETE POR ID
# Devuelve el objeto con sus destinos, o None si no existe.
def buscarPaquete(idPaquete):

    conexion = ConexionBDD()

    if conexion is None:
        return None

    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM paquetes WHERE id_paquete = %s", (idPaquete,))
        fila = cursor.fetchone()

        if fila is None:
            return None

        paquete = filaAPaquete(fila)
        cargarDestinos(cursor, paquete)
        return paquete

    except mysql.connector.Error:
        return None

    finally:
        cursor.close()
        conexion.close()


# MODIFICAR PAQUETE (RF-15)
def modificarPaquete(paquete):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # TRANSACCIÓN (RNF-09): datos y destinos se actualizan juntos.

        # 1) Datos del paquete.
        sql = """
            UPDATE paquetes
            SET nombre = %s,
                descripcion = %s,
                fecha_inicio = %s,
                fecha_fin = %s,
                cupos = %s
            WHERE id_paquete = %s
        """
        valores = (
            paquete.getNombre(),
            paquete.getDescripcion(),
            paquete.getFechaInicio(),
            paquete.getFechaFin(),
            paquete.getCupos(),
            paquete.getId()
        )
        cursor.execute(sql, valores)

        # 2) Destinos: se borran los anteriores y se insertan los actuales.
        #    Es más simple y seguro que comparar cuáles se agregaron o quitaron.
        cursor.execute("DELETE FROM paquete_destino WHERE id_paquete = %s", (paquete.getId(),))
        guardarDestinos(cursor, paquete)

        conexion.commit()
        return (True, "Paquete modificado correctamente.")

    except mysql.connector.Error:
        conexion.rollback()
        return (False, "No se pudo modificar el paquete.")

    finally:
        cursor.close()
        conexion.close()


# ELIMINAR PAQUETE (RF-16)
def eliminarPaquete(idPaquete):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # Sus filas de paquete_destino se borran solas (ON DELETE CASCADE).
        cursor.execute("DELETE FROM paquetes WHERE id_paquete = %s", (idPaquete,))
        conexion.commit()

        if cursor.rowcount > 0:
            return (True, "Paquete eliminado correctamente.")
        return (False, "No se encontró el paquete.")

    except mysql.connector.Error as error:
        conexion.rollback()
        # Error 1451: hay reservas que apuntan a este paquete. La FK de
        # reservas tiene ON DELETE RESTRICT, así que la BD lo impide (RN-04).
        if error.errno == errorcode.ER_ROW_IS_REFERENCED_2:
            return (False, "No se puede eliminar: el paquete tiene reservas registradas.")
        return (False, "No se pudo eliminar el paquete.")

    finally:
        cursor.close()
        conexion.close()