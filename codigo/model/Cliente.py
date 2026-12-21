# ---------------------------------------------------------------------
# Cliente.py
# Cliente de la agencia: es un Usuario que además tiene teléfono y
# puede hacer reservas. Sus datos se guardan en las tablas
# "usuarios" (datos comunes) y "clientes" (teléfono).
# ---------------------------------------------------------------------

# Se importa la clase padre para poder heredar de ella.
from model.Usuario import Usuario


# Cliente(Usuario) significa: Cliente HEREDA de Usuario.
class Cliente(Usuario):

    # Constructor + Atributos
    def __init__(self, id, nombre, apellido, correo, passwordHash, salt, telefono):
        # super().__init__ llama al constructor del padre (Usuario) para que
        # guarde los atributos comunes. Así no se repite ese código aquí.
        super().__init__(id, nombre, apellido, correo, passwordHash, salt)
        # Atributo propio del cliente, también privado.
        self.__telefono = telefono

    # Getter
    def getTelefono(self):
        return self.__telefono

    # Setter
    def setTelefono(self, telefono):
        self.__telefono = telefono

    # POLIMORFISMO: misma firma que en Usuario, pero con respuesta propia.
    # El valor coincide con el ENUM de la columna "rol" en la BD.
    def getRol(self):
        return "CLIENTE"