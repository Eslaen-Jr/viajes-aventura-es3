# ---------------------------------------------------------------------
# Validador.py
# Clase de apoyo que valida los datos que escribe el usuario antes de
# usarlos (RF-23). Cada método recibe el texto tal como se ingresó y:
#   - si es válido, lo devuelve limpio y convertido al tipo correcto;
#   - si no es válido, devuelve None.
# Ningún método lanza errores, así el programa nunca se cae por un
# dato mal escrito (RNF-08).
# ---------------------------------------------------------------------

# re: librería estándar de expresiones regulares (patrones para revisar texto).
import re
# datetime: librería estándar para trabajar con fechas.
from datetime import datetime


class Validador:

    # Patrón de un correo: algo@dominio.extension
    #   ^ y $              -> el patrón debe cubrir el texto completo
    #   [\w.+-]+           -> una o más letras, números, _ . + o -
    #   @                  -> una arroba obligatoria
    #   [\w-]+             -> nombre del dominio (ej.: gmail)
    #   (\.[\w-]+)+        -> uno o más ".algo" (ej.: .com, .cl, .inacap.cl)
    PATRON_CORREO = r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$"

    # Patrón de un teléfono: un "+" opcional y entre 8 y 15 dígitos.
    # Ejemplos válidos: 912345678, +56912345678
    PATRON_TELEFONO = r"^\+?\d{8,15}$"

    @staticmethod
    def validarTexto(texto, largoMaximo):
        # strip() quita los espacios al inicio y al final ("  Ana " -> "Ana").
        texto = texto.strip()
        # No puede quedar vacío ni superar el largo de la columna en la BD
        # (ej.: nombre VARCHAR(50) -> largoMaximo = 50).
        if texto == "" or len(texto) > largoMaximo:
            return None
        return texto

    @staticmethod
    def validarCorreo(texto):
        # Se guarda en minúsculas para que "Ana@Mail.cl" y "ana@mail.cl"
        # se reconozcan como el mismo correo (RN-06).
        correo = texto.strip().lower()
        # 100 = largo de la columna correo VARCHAR(100).
        if len(correo) > 100:
            return None
        # re.match revisa si el texto cumple el patrón; devuelve None si no.
        if re.match(Validador.PATRON_CORREO, correo) is None:
            return None
        return correo

    @staticmethod
    def validarTelefono(texto):
        # Se quitan los espacios internos para aceptar "+56 9 1234 5678".
        telefono = texto.strip().replace(" ", "")
        if re.match(Validador.PATRON_TELEFONO, telefono) is None:
            return None
        return telefono

    @staticmethod
    def validarEntero(texto, minimo, maximo):
        try:
            # int() convierte el texto a número entero; si el texto no es
            # un número (ej.: "abc" o "2.5"), lanza ValueError.
            numero = int(texto.strip())
        except ValueError:
            return None
        # Se revisa que esté dentro del rango permitido
        # (ej.: cupos entre 1 y 500, opción de menú entre 1 y 5).
        if numero < minimo or numero > maximo:
            return None
        return numero

    @staticmethod
    def validarDecimal(texto, minimo):
        try:
            # Se acepta coma o punto decimal ("1500,5" o "1500.5"),
            # porque en Chile se usa la coma.
            numero = float(texto.strip().replace(",", "."))
        except ValueError:
            return None
        # Se rechazan valores menores al mínimo (ej.: costos negativos)
        # y valores especiales como "inf" o "nan", que float() acepta.
        if numero < minimo or numero != numero or numero == float("inf"):
            return None
        return numero

    @staticmethod
    def validarFecha(texto):
        try:
            # strptime convierte el texto a fecha según el formato indicado:
            # %d = día, %m = mes, %Y = año con 4 dígitos -> "24-12-2026".
            # Si la fecha no existe (ej.: 31-02-2026) lanza ValueError.
            # .date() se queda solo con la fecha, sin la hora.
            return datetime.strptime(texto.strip(), "%d-%m-%Y").date()
        except ValueError:
            return None