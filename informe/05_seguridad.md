# 5. Acceso Seguro — Sistema "Viajes Aventura"

## 5.1 Protección de las contraseñas

La contraseña **nunca se guarda**. Se guarda el resultado de un hash y un valor aleatorio llamado *salt*:

1. Al registrarse, `secrets` genera un *salt* distinto para cada usuario.
2. `hashlib.pbkdf2_hmac` mezcla la contraseña con el *salt* y repite SHA-256 **600.000 veces**, la cantidad que recomienda OWASP para este algoritmo.
3. Al iniciar sesión se repite el cálculo con el mismo *salt* y se comparan los resultados con `hmac.compare_digest`.

| Alternativa | Problema |
|---|---|
| Guardar la contraseña en texto | Cualquiera que acceda a la BD las ve todas. |
| SHA-256 simple, sin *salt* | Dos contraseñas iguales dan el mismo hash, y es tan rápido que se pueden probar millones de claves por segundo. |
| **PBKDF2 con *salt* (elegida)** | Cada hash es único, y probar cada clave es cientos de miles de veces más costoso para un atacante. |

```
hashBytes = hashlib.pbkdf2_hmac(
    "sha256",                  # algoritmo de hash que se repite
    clave.encode("utf-8"),     # la contraseña convertida de texto a bytes
    bytes.fromhex(salt),       # el salt convertido de hexadecimal a bytes
    Seguridad.ITERACIONES      # cantidad de repeticiones (600.000)
)
```

## 5.2 Amenazas y medidas

| Amenaza | Medida aplicada | Dónde |
|---|---|---|
| Robo de la tabla de usuarios | Hash PBKDF2 con *salt* único | `Seguridad` |
| Inyección SQL | Consultas parametrizadas con `%s`: el dato nunca se une al texto de la consulta | Todos los controladores |
| Adivinar contraseñas | Bloqueo tras 3 intentos y contraseñas de 8 o más caracteres con mayúscula, minúscula y número | `MenuAcceso`, `Seguridad` |
| Descubrir qué correos están registrados | Mensaje genérico, y se calcula un hash aunque el correo no exista para que la respuesta demore parecido | `UsuarioController` |
| Ver la contraseña en pantalla | `getpass` no muestra lo que se escribe | `MenuAcceso`, `Consola` |
| Credenciales de la BD publicadas | Se leen desde `.env`, excluido del repositorio | `ConexionBDD`, `.gitignore` |
| Daño a la BD con la cuenta del sistema | El usuario `viajes_app` solo puede leer, insertar, modificar y eliminar datos: no puede borrar tablas | Script SQL |
| Que un cliente opere reservas ajenas | Las consultas filtran por el cliente de la sesión | `ReservaController` |
| Datos inválidos | Validación en el programa y restricciones en la BD | `Validador`, script SQL |
| Exponer datos al exportar | El JSON elige sus campos uno por uno, sin correo ni hash | `ExportadorController` |

## 5.3 Limitaciones conocidas y mejoras

Se evaluó también lo que el sistema **no** cubre todavía:

| Limitación | Riesgo | Mejora propuesta |
|---|---|---|
| El bloqueo tras 3 intentos dura solo esa ejecución: al abrir de nuevo el programa, el contador parte de cero | Medio | Guardar los intentos y la hora de bloqueo en la tabla `usuarios`. |
| El rol se controla al elegir el menú, no dentro de cada controlador | Bajo en consola; alto si se convirtiera en un servicio web | Que los controladores reciban al usuario y verifiquen su rol. |
| No se registra quién inició sesión ni quién aprobó una cancelación | Medio | Agregar una tabla de auditoría. |
| La conexión con la BD no exige cifrado | Bajo mientras la BD esté en el mismo equipo | Exigir TLS si la BD pasa a otro servidor. |
| PBKDF2 es seguro, pero usa poca memoria | Bajo | Evaluar Argon2id, que resiste mejor los ataques con tarjetas gráficas. |
