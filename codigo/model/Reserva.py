# ---------------------------------------------------------------------
# Reserva.py
# Reserva de un paquete hecha por un cliente (tabla "reservas").
# ASOCIACIÓN: la reserva conoce al objeto Cliente que la hizo y al
# objeto PaqueteTuristico reservado.
# ---------------------------------------------------------------------

import os
from dotenv import load_dotenv

# Se lee el .env para obtener la tasa de IVA (RN-08).
load_dotenv()

# Tasa de IVA: 0.19 equivale a 19 %. Si no está en el .env, se usa 0.19.
IVA = float(os.getenv("IVA", "0.19"))


class Reserva:

    # Estados posibles (RN-07). Son los mismos del ENUM de la BD.
    # Como constantes, se evita escribir mal un estado en el código.
    CONFIRMADA = "CONFIRMADA"
    CANCELACION_SOLICITADA = "CANCELACION_SOLICITADA"
    CANCELADA = "CANCELADA"

    # Constructor + Atributos
    def __init__(self, id, cliente, paquete, fechaReserva, cantidadPasajeros, estado):
        self.__id = id
        self.__cliente = cliente              # objeto Cliente
        self.__paquete = paquete              # objeto PaqueteTuristico
        self.__fechaReserva = fechaReserva    # None hasta que la BD la asigne
        # Estos dos pasan por su setter, que valida el dato.
        self.setCantidadPasajeros(cantidadPasajeros)
        self.setEstado(estado)
        # El total se calcula al crear la reserva. Si la reserva viene de la
        # BD, el controlador lo reemplaza por el total guardado (setTotal).
        self.__total = self.calcularTotal()

    # Getter
    def getId(self):
        return self.__id

    def getCliente(self):
        return self.__cliente

    def getPaquete(self):
        return self.__paquete

    def getFechaReserva(self):
        return self.__fechaReserva

    def getCantidadPasajeros(self):
        return self.__cantidadPasajeros

    def getTotal(self):
        return self.__total

    def getEstado(self):
        return self.__estado

    # Setter
    def setId(self, id):
        self.__id = id

    def setCliente(self, cliente):
        self.__cliente = cliente

    def setPaquete(self, paquete):
        self.__paquete = paquete

    def setFechaReserva(self, fechaReserva):
        self.__fechaReserva = fechaReserva

    def setCantidadPasajeros(self, cantidadPasajeros):
        # Una reserva necesita al menos un pasajero.
        if cantidadPasajeros <= 0:
            raise ValueError("La cantidad de pasajeros debe ser mayor que cero.")
        self.__cantidadPasajeros = cantidadPasajeros

    def setTotal(self, total):
        # float() convierte el Decimal que entrega la BD.
        self.__total = float(total)

    def setEstado(self, estado):
        # Solo se aceptan los tres estados definidos en la RN-07.
        if estado not in (Reserva.CONFIRMADA, Reserva.CANCELACION_SOLICITADA, Reserva.CANCELADA):
            raise ValueError("Estado de reserva no válido.")
        self.__estado = estado

    # ----- Cálculo de montos (RN-08) -----

    def calcularSubtotal(self):
        # Monto neto: costo por persona x cantidad de pasajeros.
        return self.__paquete.calcularCosto() * self.__cantidadPasajeros

    def calcularIva(self):
        # round() redondea al peso, porque en Chile no se usan centavos.
        return float(round(self.calcularSubtotal() * IVA))

    def calcularTotal(self):
        return self.calcularSubtotal() + self.calcularIva()

    # ----- Cambios de estado (RN-07) -----
    # Cada método revisa el estado actual y rechaza los cambios no permitidos.

    def solicitarCancelacion(self):
        # CONFIRMADA -> CANCELACION_SOLICITADA (la pide el cliente).
        if self.__estado != Reserva.CONFIRMADA:
            raise ValueError("Solo se puede solicitar la cancelación de una reserva confirmada.")
        self.__estado = Reserva.CANCELACION_SOLICITADA

    def cancelar(self):
        # CANCELACION_SOLICITADA -> CANCELADA (la aprueba el administrador).
        if self.__estado != Reserva.CANCELACION_SOLICITADA:
            raise ValueError("La reserva no tiene una solicitud de cancelación pendiente.")
        self.__estado = Reserva.CANCELADA

    def rechazarCancelacion(self):
        # CANCELACION_SOLICITADA -> CONFIRMADA (la rechaza el administrador).
        if self.__estado != Reserva.CANCELACION_SOLICITADA:
            raise ValueError("La reserva no tiene una solicitud de cancelación pendiente.")
        self.__estado = Reserva.CONFIRMADA