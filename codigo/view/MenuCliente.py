# ---------------------------------------------------------------------
# MenuCliente.py
# Menú del cliente (grupos "Consulta y reserva" e "Historial y
# cancelación" del BPMN).
# ---------------------------------------------------------------------


# MENÚ DEL CLIENTE
# Recibe el objeto Cliente que inició sesión.
def menuCliente(cliente):
    while True:
        print(f"\n------ MENÚ CLIENTE ({cliente.getNombre()}) ------")
        print("1. Ver o reservar paquetes")
        print("2. Ver historial o solicitar cancelación")
        print("3. Cerrar sesión")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("Disponible en el próximo sprint.")      # Sprint 3
        elif opcion == "2":
            print("Disponible en el próximo sprint.")      # Sprint 3 y 4
        elif opcion == "3":
            # CERRAR SESIÓN (RF-03)
            print("Sesión cerrada.")
            break
        else:
            print("Opción no válida.")