# ---------------------------------------------------------------------
# ConexionBDD.py
# Abre la conexión a la base de datos MySQL. Las credenciales se leen
# desde el archivo .env, nunca se escriben en el código (RNF-04).
# ---------------------------------------------------------------------

# os: librería estándar; con os.getenv() leemos variables de entorno.
import os
# mysql.connector: conector oficial de MySQL para Python.
import mysql.connector
# load_dotenv: de la librería python-dotenv; lee el archivo .env.
from dotenv import load_dotenv

# Lee el archivo .env y deja sus valores disponibles como variables de entorno.
# Lo busca desde esta carpeta (model/) hacia arriba, y lo encuentra en codigo/.env.
load_dotenv()


def ConexionBDD():
    try:
        # Intenta conectarse con los datos del .env.
        # os.getenv("NOMBRE") devuelve el valor de esa línea del .env.
        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST"),          # servidor: localhost
            user=os.getenv("DB_USER"),          # usuario con permisos mínimos: viajes_app
            password=os.getenv("DB_PASSWORD"),  # contraseña (solo existe en el .env)
            database=os.getenv("DB_NAME"),      # base de datos: viajes_aventura
            # Modo estricto: la BD rechaza los datos inválidos en vez de ajustarlos.
            sql_mode="STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO"
        )

        # Si la conexión quedó abierta, se devuelve para que la usen los controladores.
        if conexion.is_connected():
            return conexion

    except mysql.connector.Error:
        # Si falla (MySQL apagado, clave incorrecta, etc.) el programa NO se cae (RNF-08).
        # Se muestra un mensaje claro, sin detalles técnicos que puedan revelar
        # información de la base de datos a un usuario o atacante.
        print("Error: no se pudo conectar a la base de datos. Verifique que MySQL esté encendido.")
        # None indica a quien llamó a la función que no hay conexión.
        return None