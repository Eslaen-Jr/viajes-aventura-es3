# ---------------------------------------------------------------------
# Seguridad.py
# Clase de apoyo que centraliza todo lo relacionado con contraseñas:
# crear el salt, calcular el hash, verificar una contraseña y revisar
# que sea suficientemente fuerte. Cubre RNF-01 (hash con salt) y
# RNF-06 (fortaleza de la contraseña).
# ---------------------------------------------------------------------

# hashlib: librería estándar de Python con algoritmos de hash (sha256, pbkdf2...).
import hashlib
# hmac: librería estándar; la usamos solo por su función compare_digest,
# que compara dos textos de forma segura (ver verificarPassword).
import hmac
# secrets: librería estándar para generar valores aleatorios seguros
# (pensada para claves y tokens, a diferencia de random, que es predecible).
import secrets


class Seguridad:

    # Constante de la clase: cuántas veces se repite el cálculo del hash.
    # Más repeticiones = más lento para un atacante que prueba millones de
    # contraseñas. 600.000 es lo que recomienda OWASP para PBKDF2-SHA256.
    ITERACIONES = 600000

    # @staticmethod indica que el método no usa datos de un objeto (no recibe self).
    # Por eso se llama directo desde la clase: Seguridad.generarSalt()
    @staticmethod
    def generarSalt():
        # Genera 16 bytes aleatorios y los devuelve como texto hexadecimal
        # (cada byte = 2 caracteres, total 32). Cabe exacto en la columna salt CHAR(32).
        # Cada usuario recibe un salt distinto, así dos contraseñas iguales
        # producen hashes distintos.
        return secrets.token_hex(16)

    @staticmethod
    def hashearPassword(clave, salt):
        # pbkdf2_hmac aplica SHA-256 muchas veces seguidas mezclando la clave con el salt.
        hashBytes = hashlib.pbkdf2_hmac(
            "sha256",                  # algoritmo de hash que se repite
            clave.encode("utf-8"),     # la contraseña convertida de texto a bytes
            bytes.fromhex(salt),       # el salt convertido de hexadecimal a bytes
            Seguridad.ITERACIONES      # cantidad de repeticiones (600.000)
        )
        # El resultado son 32 bytes; .hex() los pasa a 64 caracteres hexadecimales,
        # que es lo que se guarda en la columna password_hash CHAR(64).
        return hashBytes.hex()

    @staticmethod
    def verificarPassword(clave, hashGuardado, salt):
        # No se puede "deshacer" un hash para obtener la contraseña original.
        # Para verificar, se vuelve a calcular el hash de la clave ingresada
        # con el MISMO salt que se usó al registrarse, y se comparan los resultados.
        hashCalculado = Seguridad.hashearPassword(clave, salt)

        # compare_digest compara los dos textos tardando siempre el mismo tiempo.
        # Con "==" la comparación se detiene en el primer carácter distinto,
        # y midiendo cuánto demora un atacante podría deducir el hash poco a poco.
        # Devuelve True si coinciden y False si no.
        return hmac.compare_digest(hashCalculado, hashGuardado)

    @staticmethod
    def validarFortaleza(clave):
        # RNF-06: la contraseña debe tener mínimo 8 caracteres,
        # al menos una mayúscula, una minúscula y un número.

        # Si es muy corta, se rechaza de inmediato.
        if len(clave) < 8:
            return False

        # any(...) devuelve True si AL MENOS UN carácter cumple la condición.
        # "for c in clave" recorre la contraseña carácter por carácter.
        tieneMayuscula = any(c.isupper() for c in clave)   # ¿hay alguna mayúscula?
        tieneMinuscula = any(c.islower() for c in clave)   # ¿hay alguna minúscula?
        tieneNumero = any(c.isdigit() for c in clave)      # ¿hay algún dígito?

        # Es válida solo si cumple las tres condiciones a la vez.
        return tieneMayuscula and tieneMinuscula and tieneNumero