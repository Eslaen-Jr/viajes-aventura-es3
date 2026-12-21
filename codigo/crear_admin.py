# ---------------------------------------------------------------------
# crear_admin.py
# Script de instalación: crea el PRIMER administrador del sistema.
# Se ejecuta una sola vez:  python crear_admin.py
# Después, los demás administradores se crean desde el menú (RF-05).
# ---------------------------------------------------------------------

# getpass: pide la contraseña sin mostrarla en pantalla (RNF-05).
from getpass import getpass

from model.Administrador import Administrador
from model.Seguridad import Seguridad
from model.Validador import Validador
from controller.UsuarioController import registrarAdministrador


print("------ CREAR PRIMER ADMINISTRADOR ------")

# Cada dato se pide hasta que sea válido. Validador devuelve None si no lo es.
while True:
    nombre = Validador.validarTexto(input("Nombre: "), 50)
    if nombre is not None:
        break
    print("Nombre inválido (no puede estar vacío ni superar 50 caracteres).")

while True:
    apellido = Validador.validarTexto(input("Apellido: "), 50)
    if apellido is not None:
        break
    print("Apellido inválido (no puede estar vacío ni superar 50 caracteres).")

while True:
    correo = Validador.validarCorreo(input("Correo: "))
    if correo is not None:
        break
    print("Correo inválido.")

while True:
    clave = getpass("Contraseña (no se verá al escribir): ")
    if not Seguridad.validarFortaleza(clave):
        print("Debe tener al menos 8 caracteres, una mayúscula, una minúscula y un número.")
        continue
    # Se pide dos veces para evitar errores de tipeo que no se pueden ver.
    if clave != getpass("Repita la contraseña: "):
        print("Las contraseñas no coinciden.")
        continue
    break

# Se protege la contraseña: nunca se guarda la clave real, solo su hash.
salt = Seguridad.generarSalt()
passwordHash = Seguridad.hashearPassword(clave, salt)

# id = None porque todavía no existe en la BD (lo asigna AUTO_INCREMENT).
admin = Administrador(None, nombre, apellido, correo, passwordHash, salt)

exito, mensaje = registrarAdministrador(admin)
print(mensaje)