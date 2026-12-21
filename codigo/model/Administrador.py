# ---------------------------------------------------------------------
# Administrador.py
# Administrador de la agencia: es un Usuario que gestiona destinos,
# paquetes, otros administradores y solicitudes de cancelación.
# No tiene atributos propios, por eso en la BD no necesita subtabla:
# basta con la tabla "usuarios" con rol = 'ADMIN'.
# ---------------------------------------------------------------------

from model.Usuario import Usuario


# Administrador HEREDA de Usuario.
class Administrador(Usuario):

    # Constructor: no agrega atributos, solo pasa los datos al padre.
    def __init__(self, id, nombre, apellido, correo, passwordHash, salt):
        super().__init__(id, nombre, apellido, correo, passwordHash, salt)

    # POLIMORFISMO: su propia versión de getRol().
    def getRol(self):
        return "ADMIN"