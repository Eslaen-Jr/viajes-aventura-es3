# ---------------------------------------------------------------------
# DestinoController.py
# CRUD de destinos en la base de datos (RF-06 a RF-09).
# Recibe y devuelve objetos Destino; no pide datos ni imprime.
# ---------------------------------------------------------------------

import mysql.connector
from mysql.connector import errorcode

from model.ConexionBDD import ConexionBDD
from model.Destino import Destino


# Convierte una fila de la BD (diccionario) en un objeto Destino.
# Se usa en listar y buscar, así no se repite este código.
def filaADestino(fila):
    return Destino(fila["id_destino"], fila["nombre"], fila["pais"],
                   fila["ciudad"], fila["descripcion"], fila["costo_base"])


# REGISTRAR DESTINO (RF-06)
def registrarDestino(destino):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # Consulta parametrizada con %s: protege contra inyección SQL (RNF-03).
        sql = """
            INSERT INTO destinos (nombre, pais, ciudad, descripcion, costo_base)
            VALUES (%s, %s, %s, %s, %s)
        """
        valores = (
            destino.getNombre(),
            destino.getPais(),
            destino.getCiudad(),
            destino.getDescripcion(),
            destino.getCostoBase()
        )
        cursor.execute(sql, valores)
        conexion.commit()

        # El objeto queda con el id que generó la BD.
        destino.setId(cursor.lastrowid)
        return (True, f"Destino registrado con ID {destino.getId()}.")

    except mysql.connector.Error:
        conexion.rollback()
        return (False, "No se pudo registrar el destino.")

    finally:
        cursor.close()
        conexion.close()


# LISTAR DESTINOS (RF-09)
# Devuelve una lista de objetos Destino (vacía si no hay o si hay error).
def listarDestinos():

    conexion = ConexionBDD()

    if conexion is None:
        return []

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM destinos ORDER BY nombre"
        cursor.execute(sql)
        filas = cursor.fetchall()

        # Lista por comprensión: convierte cada fila en un objeto Destino.
        return [filaADestino(fila) for fila in filas]

    except mysql.connector.Error:
        return []

    finally:
        cursor.close()
        conexion.close()


# BUSCAR DESTINO POR ID
# Devuelve el objeto Destino, o None si no existe.
def buscarDestino(idDestino):

    conexion = ConexionBDD()

    if conexion is None:
        return None

    cursor = conexion.cursor(dictionary=True)

    try:
        sql = "SELECT * FROM destinos WHERE id_destino = %s"
        cursor.execute(sql, (idDestino,))
        fila = cursor.fetchone()

        if fila is None:
            return None
        return filaADestino(fila)

    except mysql.connector.Error:
        return None

    finally:
        cursor.close()
        conexion.close()


# MODIFICAR DESTINO (RF-07)
# Recibe el objeto Destino con sus datos ya cambiados (y su id).
def modificarDestino(destino):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        sql = """
            UPDATE destinos
            SET nombre = %s,
                pais = %s,
                ciudad = %s,
                descripcion = %s,
                costo_base = %s
            WHERE id_destino = %s
        """
        valores = (
            destino.getNombre(),
            destino.getPais(),
            destino.getCiudad(),
            destino.getDescripcion(),
            destino.getCostoBase(),
            destino.getId()
        )
        cursor.execute(sql, valores)
        conexion.commit()
        return (True, "Destino modificado correctamente.")

    except mysql.connector.Error:
        conexion.rollback()
        return (False, "No se pudo modificar el destino.")

    finally:
        cursor.close()
        conexion.close()


# ELIMINAR DESTINO (RF-08)
def eliminarDestino(idDestino):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        sql = "DELETE FROM destinos WHERE id_destino = %s"
        cursor.execute(sql, (idDestino,))
        conexion.commit()

        # rowcount = cantidad de filas afectadas. Si es 0, el id no existía.
        if cursor.rowcount > 0:
            return (True, "Destino eliminado correctamente.")
        return (False, "No se encontró el destino.")

    except mysql.connector.Error as error:
        conexion.rollback()
        # Error 1451: la fila está referenciada por otra tabla. La FK de
        # paquete_destino tiene ON DELETE RESTRICT, así que la BD impide
        # borrar un destino que forma parte de un paquete (RN-02).
        if error.errno == errorcode.ER_ROW_IS_REFERENCED_2:
            return (False, "No se puede eliminar: el destino forma parte de un paquete. "
                           "Primero quítelo del paquete.")
        return (False, "No se pudo eliminar el destino.")

    finally:
        cursor.close()
        conexion.close()