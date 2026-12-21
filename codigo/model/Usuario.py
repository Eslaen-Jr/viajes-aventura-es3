# ---------------------------------------------------------------------
# Usuario.py
# Clase ABSTRACTA con los datos comunes de clientes y administradores.
# Corresponde a la tabla "usuarios" de la base de datos.
# No se puede crear un Usuario directamente: solo Cliente o Administrador.
# ---------------------------------------------------------------------

# ABC: clase base de Python para definir clases abstractas.
# abstractmethod: marca un método que las clases hijas DEBEN implementar.
from abc import ABC, abstractmethod


# Al heredar de ABC, Usuario pasa a ser una clase abstracta.
class Usuario(ABC):

    # Constructor + Atributos
    def __init__(self, id, nombre, apellido, correo, passwordHash, salt):
        # El doble guion bajo (__) hace que el atributo sea PRIVADO:
        # desde fuera de la clase solo se accede con los getters y setters.
        self.__id = id                      # id_usuario en la BD (None si aún no se guarda)
        self.__nombre = nombre
        self.__apellido = apellido
        self.__correo = correo
        self.__passwordHash = passwordHash  # hash de la contraseña, nunca la contraseña real
        self.__salt = salt                  # salt con que se calculó ese hash

    # Getter
    def getId(self):
        return self.__id

    def getNombre(self):
        return self.__nombre

    def getApellido(self):
        return self.__apellido

    def getCorreo(self):
        return self.__correo

    def getPasswordHash(self):
        return self.__passwordHash

    def getSalt(self):
        return self.__salt

    # Setter
    def setId(self, id):
        self.__id = id

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setApellido(self, apellido):
        self.__apellido = apellido

    def setCorreo(self, correo):
        self.__correo = correo

    def setPasswordHash(self, passwordHash):
        self.__passwordHash = passwordHash

    def setSalt(self, salt):
        self.__salt = salt

    # Método abstracto: aquí no tiene contenido (pass).
    # Cada clase hija está OBLIGADA a escribir su propia versión;
    # si no lo hace, Python no permite crear objetos de esa clase.
    @abstractmethod
    def getRol(self):
        pass