# ---------------------------------------------------------------------
# ExportadorController.py
# Exporta el historial de reservas de un cliente a un archivo JSON (RF-22).
# JSON es un formato de texto con pares "clave": valor, que se puede abrir
# con cualquier editor y leer desde otros programas.
# ---------------------------------------------------------------------

import json
import os

# Carpeta de salida: codigo/exportaciones.
# __file__ es la ruta de este archivo; con dirname se sube dos niveles
# (controller -> codigo). Así funciona sin importar desde dónde se ejecute.
CARPETA_CODIGO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARPETA_EXPORTACIONES = os.path.join(CARPETA_CODIGO, "exportaciones")


# Convierte un objeto Reserva en un diccionario, que es lo que JSON entiende.
# Se eligen los campos uno por uno: así es imposible que se cuele un dato
# sensible como el hash o el salt (RF-22, RNF-07).
def reservaADiccionario(reserva):
    paquete = reserva.getPaquete()
    return {
        "numero_reserva": reserva.getId(),
        "fecha_reserva": reserva.getFechaReserva().strftime("%d-%m-%Y %H:%M"),
        "paquete": paquete.getNombre(),
        "destinos": [d.getNombre() for d in paquete.getDestinos()],
        "fecha_inicio": paquete.getFechaInicio().strftime("%d-%m-%Y"),
        "fecha_fin": paquete.getFechaFin().strftime("%d-%m-%Y"),
        "pasajeros": reserva.getCantidadPasajeros(),
        # int() quita el ".0": los montos están en pesos, sin centavos.
        "total_con_iva": int(reserva.getTotal()),
        "estado": reserva.getEstado()
    }


# EXPORTAR HISTORIAL (RF-22)
def exportarHistorial(cliente, reservas):
    datos = {
        "cliente": f"{cliente.getNombre()} {cliente.getApellido()}",
        "cantidad_reservas": len(reservas),
        "reservas": [reservaADiccionario(r) for r in reservas]
    }

    # El nombre usa el ID del cliente: cada uno tiene su propio archivo.
    # Si vuelve a exportar, el archivo se reemplaza por el más reciente.
    ruta = os.path.join(CARPETA_EXPORTACIONES, f"historial_cliente_{cliente.getId()}.json")

    try:
        # Crea la carpeta si todavía no existe.
        os.makedirs(CARPETA_EXPORTACIONES, exist_ok=True)

        # with cierra el archivo solo, incluso si ocurre un error.
        with open(ruta, "w", encoding="utf-8") as archivo:
            # ensure_ascii=False conserva tildes y eñes; indent=4 lo hace legible.
            json.dump(datos, archivo, ensure_ascii=False, indent=4)

        return (True, f"Historial exportado en: {ruta}")

    except OSError:
        # Por ejemplo: disco lleno, sin permisos o archivo en uso.
        return (False, "No se pudo crear el archivo.")