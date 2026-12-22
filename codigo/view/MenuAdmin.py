# ---------------------------------------------------------------------
# MenuAdmin.py
# Menú del administrador (grupo "Gestión del catálogo" del BPMN):
# destinos, paquetes, administradores y solicitudes de cancelación.
# ---------------------------------------------------------------------

from model.Administrador import Administrador
from model.Seguridad import Seguridad
from controller.UsuarioController import registrarAdministrador
from view.Consola import pedirTexto, pedirCorreo, pedirClaveNueva
from view.MenuDestinos import menuDestinos
from view.MenuPaquetes import menuPaquetes
from view.MenuReservas import resolverSolicitudes, listarTodas


# REGISTRAR ADMINISTRADOR (RF-05)
# Solo se puede llegar aquí con una sesión de administrador iniciada.
def registrarNuevoAdmin():
    print("\n------ REGISTRAR ADMINISTRADOR ------")
    nombre = pedirTexto("Nombre: ", 50)
    apellido = pedirTexto("Apellido: ", 50)
    correo = pedirCorreo("Correo: ")
    clave = pedirClaveNueva()

    salt = Seguridad.generarSalt()
    passwordHash = Seguridad.hashearPassword(clave, salt)

    nuevoAdmin = Administrador(None, nombre, apellido, correo, passwordHash, salt)
    exito, mensaje = registrarAdministrador(nuevoAdmin)
    print(mensaje)


# MENÚ DEL ADMINISTRADOR
# Recibe el objeto Administrador que inició sesión.
def menuAdmin(admin):
    while True:
        print(f"\n------ MENÚ ADMINISTRADOR ({admin.getNombre()}) ------")
        print("1. Gestionar destinos")
        print("2. Gestionar paquetes")
        print("3. Registrar administrador")
        print("4. Solicitudes de cancelación")
        print("5. Listar todas las reservas")
        print("6. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            menuDestinos()       # Paso 13
        elif opcion == "2":
            menuPaquetes()       # Sprint 3
        elif opcion == "3":
            registrarNuevoAdmin()
        elif opcion == "4":
            resolverSolicitudes()      # Sprint 4
        elif opcion == "5":
            listarTodas()              # Sprint 4
        elif opcion == "6":
            # CERRAR SESIÓN (RF-03): se sale del bucle y se vuelve al menú de acceso.
            print("Sesión cerrada.")
            break
        else:
            print("Opción no válida.")