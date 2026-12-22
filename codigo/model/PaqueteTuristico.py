# ---------------------------------------------------------------------
# PaqueteTuristico.py
# Paquete turístico (tabla "paquetes"), formado por uno o más destinos
# (tabla intermedia "paquete_destino").
# Relación de AGREGACIÓN: el paquete contiene destinos, pero los destinos
# existen por sí solos aunque el paquete se elimine.
# ---------------------------------------------------------------------

import os
# date: tipo de dato de Python para fechas (sin hora).
from datetime import date
from dotenv import load_dotenv

# Se lee el .env para obtener el cargo de servicio (RN-05).
load_dotenv()

# Cargo fijo de la agencia por persona. Si no está en el .env, vale 0.
CARGO_SERVICIO = float(os.getenv("CARGO_SERVICIO", "0"))


class PaqueteTuristico:

    # Constructor + Atributos
    def __init__(self, id, nombre, descripcion, fechaInicio, fechaFin, cupos):
        self.__id = id
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__fechaInicio = fechaInicio   # objeto date
        self.__fechaFin = fechaFin         # objeto date
        # Los cupos pasan por su setter, que impide valores negativos.
        self.setCupos(cupos)
        # Lista de objetos Destino; parte vacía y se llena con agregarDestino().
        self.__destinos = []

    # Getter
    def getId(self):
        return self.__id

    def getNombre(self):
        return self.__nombre

    def getDescripcion(self):
        return self.__descripcion

    def getFechaInicio(self):
        return self.__fechaInicio

    def getFechaFin(self):
        return self.__fechaFin

    def getCupos(self):
        return self.__cupos

    def getDestinos(self):
        return self.__destinos

    # Setter
    def setId(self, id):
        self.__id = id

    def setNombre(self, nombre):
        self.__nombre = nombre

    def setDescripcion(self, descripcion):
        self.__descripcion = descripcion

    def setFechaInicio(self, fechaInicio):
        self.__fechaInicio = fechaInicio

    def setFechaFin(self, fechaFin):
        self.__fechaFin = fechaFin

    def setCupos(self, cupos):
        # ENCAPSULAMIENTO (RN-01): los cupos nunca pueden ser negativos.
        if cupos < 0:
            raise ValueError("Los cupos no pueden ser negativos.")
        self.__cupos = cupos

    def setDestinos(self, destinos):
        self.__destinos = destinos

    # ----- Métodos propios del paquete -----

    def agregarDestino(self, destino):
        # Se compara por ID para no agregar el mismo destino dos veces.
        for d in self.__destinos:
            if d.getId() == destino.getId():
                return
        self.__destinos.append(destino)

    def quitarDestino(self, destino):
        # Se arma una lista nueva con todos los destinos menos el indicado.
        self.__destinos = [d for d in self.__destinos if d.getId() != destino.getId()]

    def calcularCosto(self):
        # RN-05: costo por persona = suma del costo base de cada destino
        # + cargo de servicio de la agencia.
        # sum(...) recorre la lista y suma el costo de cada destino.
        sumaDestinos = sum(d.getCostoBase() for d in self.__destinos)
        return sumaDestinos + CARGO_SERVICIO

    def hayCupos(self, cantidad):
        # ¿Alcanzan los cupos para esa cantidad de pasajeros? (RN-01)
        return cantidad <= self.__cupos

    def estaDisponible(self):
        # RF-13: un paquete está disponible si le quedan cupos,
        # si todavía no empieza (fecha de inicio futura)
        # y si tiene al menos un destino asociado.
        return (self.__cupos > 0
                and self.__fechaInicio > date.today()
                and len(self.__destinos) > 0)

    def descontarCupos(self, cantidad):
        # Al reservar se descuentan cupos, pero nunca más de los que hay.
        if not self.hayCupos(cantidad):
            raise ValueError("No hay cupos suficientes.")
        self.__cupos -= cantidad

    def devolverCupos(self, cantidad):
        # Al aprobar una cancelación, los cupos vuelven al paquete (RN-07).
        self.__cupos += cantidad