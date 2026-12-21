# ---------------------------------------------------------------------
# UsuarioController.py
# Operaciones con la base de datos relacionadas a usuarios:
#   - registrar un cliente (RF-01)
#   - registrar un administrador (RF-05)
#   - iniciar sesión (RF-02, RF-04)
# No pide datos ni imprime: recibe objetos y devuelve resultados.
# La vista (menús) es la que muestra los mensajes.
# ---------------------------------------------------------------------

import mysql.connector
# errorcode: lista de códigos de error de MySQL con nombre, para
# reconocer errores específicos (ej.: correo duplicado).
from mysql.connector import errorcode

from model.ConexionBDD import ConexionBDD
from model.Seguridad import Seguridad
from model.Cliente import Cliente
from model.Administrador import Administrador


# REGISTRAR CLIENTE
# Recibe un objeto Cliente (con el hash y el salt ya calculados).
# Devuelve una tupla (exito, mensaje).
def registrarCliente(cliente):

    conexion = ConexionBDD()

    # Si no hay conexión, se informa sin que el programa se caiga (RNF-08).
    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        # Un cliente se guarda en DOS tablas: usuarios (datos comunes)
        # y clientes (teléfono). Ambos INSERT forman una sola TRANSACCIÓN:
        # mysql-connector no confirma nada hasta llamar a commit(), así
        # que si el segundo INSERT falla, el primero se deshace con
        # rollback() y no queda un usuario "a medias" (RNF-09).

        # 1) Datos comunes. Los %s son marcadores: el conector inserta los
        #    valores de forma segura, lo que impide la inyección SQL (RNF-03).
        sql = """
            INSERT INTO usuarios (nombre, apellido, correo, password_hash, salt, rol)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        valores = (
            cliente.getNombre(),
            cliente.getApellido(),
            cliente.getCorreo(),
            cliente.getPasswordHash(),
            cliente.getSalt(),
            cliente.getRol()          # polimorfismo: devuelve "CLIENTE"
        )
        cursor.execute(sql, valores)

        # lastrowid entrega el id_usuario que MySQL acaba de generar
        # (AUTO_INCREMENT). Se necesita para enlazar la fila de clientes.
        idUsuario = cursor.lastrowid

        # 2) Dato propio del cliente, con el mismo id.
        sql = "INSERT INTO clientes (id_usuario, telefono) VALUES (%s, %s)"
        cursor.execute(sql, (idUsuario, cliente.getTelefono()))

        # Si los dos INSERT funcionaron, se confirman juntos.
        conexion.commit()

        # El objeto queda con su id real de la BD.
        cliente.setId(idUsuario)
        return (True, "Cliente registrado correctamente.")

    except mysql.connector.Error as error:
        # Si algo falló, se deshace todo lo hecho en esta transacción.
        conexion.rollback()
        # Error 1062 = valor duplicado en una columna UNIQUE (RN-06).
        if error.errno == errorcode.ER_DUP_ENTRY:
            return (False, "El correo ya está registrado.")
        return (False, "No se pudo registrar el cliente.")

    finally:
        # finally se ejecuta SIEMPRE, haya error o no: se liberan recursos.
        cursor.close()
        conexion.close()


# REGISTRAR ADMINISTRADOR
# Igual que el cliente, pero solo usa la tabla usuarios
# (el administrador no tiene datos propios).
def registrarAdministrador(administrador):

    conexion = ConexionBDD()

    if conexion is None:
        return (False, "No hay conexión con la base de datos.")

    cursor = conexion.cursor()

    try:
        sql = """
            INSERT INTO usuarios (nombre, apellido, correo, password_hash, salt, rol)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        valores = (
            administrador.getNombre(),
            administrador.getApellido(),
            administrador.getCorreo(),
            administrador.getPasswordHash(),
            administrador.getSalt(),
            administrador.getRol()    # polimorfismo: devuelve "ADMIN"
        )
        cursor.execute(sql, valores)
        conexion.commit()

        administrador.setId(cursor.lastrowid)
        return (True, "Administrador registrado correctamente.")

    except mysql.connector.Error as error:
        conexion.rollback()
        if error.errno == errorcode.ER_DUP_ENTRY:
            return (False, "El correo ya está registrado.")
        return (False, "No se pudo registrar el administrador.")

    finally:
        cursor.close()
        conexion.close()


# INICIAR SESIÓN
# Recibe el correo y la contraseña escrita por el usuario.
# Devuelve un objeto Cliente o Administrador si las credenciales son
# correctas, o None si no lo son.
def iniciarSesion(correo, clave):

    conexion = ConexionBDD()

    if conexion is None:
        return None

    # dictionary=True: cada fila llega como diccionario,
    # ej.: fila["nombre"], en vez de fila[1].
    cursor = conexion.cursor(dictionary=True)

    try:
        # LEFT JOIN trae también el teléfono si el usuario es cliente;
        # si es administrador, telefono llega como None.
        sql = """
            SELECT u.id_usuario, u.nombre, u.apellido, u.correo,
                   u.password_hash, u.salt, u.rol, c.telefono
            FROM usuarios u
            LEFT JOIN clientes c ON c.id_usuario = u.id_usuario
            WHERE u.correo = %s
        """
        cursor.execute(sql, (correo,))
        # fetchone() devuelve una sola fila, o None si el correo no existe.
        fila = cursor.fetchone()

        if fila is None:
            # Aunque el correo no exista, se calcula un hash igual.
            # Así la respuesta tarda lo mismo que con un correo real, y un
            # atacante no puede descubrir qué correos están registrados
            # midiendo el tiempo de respuesta.
            Seguridad.hashearPassword(clave, Seguridad.generarSalt())
            return None

        # Se compara la contraseña escrita con el hash guardado (RNF-01).
        if not Seguridad.verificarPassword(clave, fila["password_hash"], fila["salt"]):
            return None

        # Credenciales correctas: se crea el objeto según su rol (RF-04).
        if fila["rol"] == "CLIENTE":
            return Cliente(fila["id_usuario"], fila["nombre"], fila["apellido"],
                           fila["correo"], fila["password_hash"], fila["salt"],
                           fila["telefono"])
        else:
            return Administrador(fila["id_usuario"], fila["nombre"], fila["apellido"],
                                 fila["correo"], fila["password_hash"], fila["salt"])

    except mysql.connector.Error:
        return None

    finally:
        cursor.close()
        conexion.close()