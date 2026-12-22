# ---------------------------------------------------------------------
# Consola.py
# Funciones de apoyo para la vista: piden un dato por teclado y lo
# vuelven a pedir hasta que sea válido. Usan la clase Validador, así
# todas las pantallas validan igual (RF-24) y el programa nunca se cae
# por un dato mal escrito (RNF-08).
# ---------------------------------------------------------------------

# getpass: pide un texto sin mostrarlo en pantalla (RNF-05).
from getpass import getpass

from model.Validador import Validador
from model.Seguridad import Seguridad


def pedirTexto(mensaje, largoMaximo):
    # Repite hasta que el texto no esté vacío ni supere el largo permitido.
    while True:
        texto = Validador.validarTexto(input(mensaje), largoMaximo)
        if texto is not None:
            return texto
        print(f"Dato inválido: no puede estar vacío ni superar {largoMaximo} caracteres.")


def pedirCorreo(mensaje):
    while True:
        correo = Validador.validarCorreo(input(mensaje))
        if correo is not None:
            return correo
        print("Correo inválido. Ejemplo: nombre@correo.cl")


def pedirTelefono(mensaje):
    while True:
        telefono = Validador.validarTelefono(input(mensaje))
        if telefono is not None:
            return telefono
        print("Teléfono inválido. Debe tener entre 8 y 15 dígitos (puede empezar con +).")


def pedirEntero(mensaje, minimo, maximo):
    while True:
        numero = Validador.validarEntero(input(mensaje), minimo, maximo)
        if numero is not None:
            return numero
        print(f"Debe ingresar un número entero entre {minimo} y {maximo}.")


def pedirDecimal(mensaje, minimo):
    while True:
        numero = Validador.validarDecimal(input(mensaje), minimo)
        if numero is not None:
            return numero
        print(f"Debe ingresar un número mayor o igual a {minimo}.")


def pedirFecha(mensaje):
    while True:
        fecha = Validador.validarFecha(input(mensaje))
        if fecha is not None:
            return fecha
        print("Fecha inválida. Use el formato DD-MM-AAAA, por ejemplo 24-12-2026.")


def pedirClaveNueva():
    # Para registrar una contraseña: debe ser fuerte (RNF-06) y escribirse dos veces.
    while True:
        clave = getpass("Contraseña (no se verá al escribir): ")
        if not Seguridad.validarFortaleza(clave):
            print("Debe tener al menos 8 caracteres, una mayúscula, una minúscula y un número.")
            continue
        if clave != getpass("Repita la contraseña: "):
            print("Las contraseñas no coinciden.")
            continue
        return clave


def confirmar(mensaje):
    # Pide confirmación antes de una acción importante, como eliminar (RNF-12).
    # Devuelve True solo si el usuario responde "s".
    respuesta = input(mensaje + " (s/n): ").strip().lower()
    return respuesta == "s"


def pedirTextoOMantener(mensaje, largoMaximo, valorActual):
    # Para modificar: muestra el valor actual y, si el usuario solo
    # presiona Enter, lo mantiene. Si escribe algo, lo valida.
    while True:
        texto = input(f"{mensaje} [{valorActual}]: ")
        if texto.strip() == "":
            return valorActual
        texto = Validador.validarTexto(texto, largoMaximo)
        if texto is not None:
            return texto
        print(f"Dato inválido: no puede superar {largoMaximo} caracteres.")


def pedirDecimalOMantener(mensaje, minimo, valorActual):
    while True:
        texto = input(f"{mensaje} [{valorActual:.0f}]: ")
        if texto.strip() == "":
            return valorActual
        numero = Validador.validarDecimal(texto, minimo)
        if numero is not None:
            return numero
        print(f"Debe ingresar un número mayor o igual a {minimo}.")


def pedirEnteroOMantener(mensaje, minimo, maximo, valorActual):
    # Para modificar un número: Enter mantiene el valor actual.
    while True:
        texto = input(f"{mensaje} [{valorActual}]: ")
        if texto.strip() == "":
            return valorActual
        numero = Validador.validarEntero(texto, minimo, maximo)
        if numero is not None:
            return numero
        print(f"Debe ingresar un número entero entre {minimo} y {maximo}.")


def pedirFechaOMantener(mensaje, valorActual):
    # Para modificar una fecha: Enter mantiene la actual.
    # strftime da formato a la fecha: 2027-01-10 -> "10-01-2027".
    while True:
        texto = input(f"{mensaje} [{valorActual.strftime('%d-%m-%Y')}]: ")
        if texto.strip() == "":
            return valorActual
        fecha = Validador.validarFecha(texto)
        if fecha is not None:
            return fecha
        print("Fecha inválida. Use el formato DD-MM-AAAA, por ejemplo 24-12-2026.")