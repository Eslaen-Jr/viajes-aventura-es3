# ---------------------------------------------------------------------
# Destino.py
# Destino turístico (tabla "destinos"). Los paquetes se arman
# combinando uno o más destinos (agregación, ver PaqueteTuristico).
# ---------------------------------------------------------------------


class Destino:

    # Constructor + Atributos
    def __init__(self, id, nombre, pais, ciudad, descripcion, costoBase):
        self.__id = id
        self.__nombre = nombre
        self.__pais = pais
        self.__ciudad = ciudad
        self.__descripcion = descripcion
        # El costo NO se asigna directo: pasa por el setter, que lo valida.
        # Así ni siquiera el constructor puede crear un destino con costo negativo.
        self.setCostoBase(costoBase)

    # Getter
    def getId(self):
        return self.__id

    def getNombre(self):
        return self.__nombre

    def getPais(self):
        return self.__pais

    def getCiudad(self):
        return self.__ciudad

    def getDescripcion(self):
        return self.__descripcion

    def getCostoBase(self):
        return self.__costoBase

    # Setter
    def setId(self, id):
        self.__id = id

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setPais(self, pais):
        self.__pais = pais

    def setCiudad(self, ciudad):
        self.__ciudad = ciudad

    def setDescripcion(self, descripcion):
        self.__descripcion = descripcion

    def setCostoBase(self, costoBase):
        # ENCAPSULAMIENTO: el objeto protege su propio estado.
        # Si el costo es negativo, se rechaza lanzando un error en vez de guardarlo.
        if costoBase < 0:
            raise ValueError("El costo base no puede ser negativo.")
        # float() asegura el tipo, aunque desde la BD llegue como Decimal.
        self.__costoBase = float(costoBase)