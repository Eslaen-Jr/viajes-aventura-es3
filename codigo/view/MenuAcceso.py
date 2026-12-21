# ---------------------------------------------------------------------
# MenuAcceso.py
# Primer menú del sistema (grupo "Acceso al sistema" del BPMN):
# registrarse como cliente, iniciar sesión o salir.
# Después de iniciar sesión, deriva al menú según el rol (RF-04).
# ---------------------------------------------------------------------

from getpass import getpass

from model.Cliente import Cliente
from model.Seguridad import Seguridad
from controller.UsuarioController import registrarCliente, iniciarSesion
from view.Consola import pedirTexto, pedirCorreo, pedirTelefono, pedirClaveNueva
from view.MenuCliente import menuCliente
from view.MenuAdmin import menuAdmin

# Cantidad máxima de intentos fallidos seguidos antes de bloquear (RNF-02).
MAX_INTENTOS = 3


# REGISTRO DE CLIENTE (RF-01)
def registrarse():
    print("\n------ REGISTRO DE CLIENTE ------")

    # Los largos coinciden con las columnas de la BD (VARCHAR(50), etc.).
    nombre = pedirTexto("Nombre: ", 50)
    apellido = pedirTexto("Apellido: ", 50)
    correo = pedirCorreo("Correo: ")
    telefono = pedirTelefono("Teléfono: ")
    clave = pedirClaveNueva()

    # Nunca se guarda la contraseña real: solo su hash y el salt (RNF-01).
    salt = Seguridad.generarSalt()
    passwordHash = Seguridad.hashearPassword(clave, salt)

    cliente = Cliente(None, nombre, apellido, correo, passwordHash, salt, telefono)

    # El controlador devuelve (exito, mensaje); la vista solo muestra el mensaje.
    exito, mensaje = registrarCliente(cliente)
    print(mensaje)


# MENÚ DE ACCESO
def menuAcceso():
    # Contador de intentos fallidos seguidos en esta ejecución.
    intentosFallidos = 0

    while True:
        print("\n====== VIAJES AVENTURA ======")
        print("1. Registrarse como cliente")
        print("2. Iniciar sesión")
        print("3. Salir")

        opcion = input("Seleccione una opción: ").strip()

        # REGISTRARSE
        if opcion == "1":
            registrarse()

        # INICIAR SESIÓN
        elif opcion == "2":
            print("\n------ INICIO DE SESIÓN ------")
            correo = input("Correo: ").strip().lower()
            clave = getpass("Contraseña: ")   # no se muestra al escribir (RNF-05)

            usuario = iniciarSesion(correo, clave)

            if usuario is None:
                intentosFallidos += 1
                # Mensaje genérico: no revela si falló el correo o la contraseña.
                print("Correo o contraseña incorrectos.")

                # Al tercer intento fallido se bloquea el acceso (RNF-02),
                # igual que el evento de fin "Acceso bloqueado" del BPMN.
                if intentosFallidos >= MAX_INTENTOS:
                    print("Acceso bloqueado: demasiados intentos fallidos.")
                    break
                print(f"Intentos restantes: {MAX_INTENTOS - intentosFallidos}")

            else:
                # Inicio de sesión correcto: se reinicia el contador.
                intentosFallidos = 0
                print(f"\nBienvenido/a, {usuario.getNombre()}.")

                # POLIMORFISMO: no importa qué clase sea el objeto,
                # getRol() responde según su tipo y define qué menú se abre.
                if usuario.getRol() == "ADMIN":
                    menuAdmin(usuario)
                else:
                    menuCliente(usuario)
                # Al volver de esos menús, la sesión ya se cerró (RF-03).

        # SALIR
        elif opcion == "3":
            print("Gracias por usar Viajes Aventura.")
            break

        else:
            print("Opción no válida.")