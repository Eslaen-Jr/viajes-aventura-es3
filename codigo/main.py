# ---------------------------------------------------------------------
# main.py
# Punto de entrada del sistema Viajes Aventura.
# Se ejecuta con:  python main.py
# ---------------------------------------------------------------------

from view.MenuAcceso import menuAcceso

# Este bloque se ejecuta solo cuando se corre "python main.py"
# directamente, y no cuando otro archivo importa main.
if __name__ == "__main__":
    menuAcceso()