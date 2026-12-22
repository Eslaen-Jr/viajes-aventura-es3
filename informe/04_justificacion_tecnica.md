# 4. Justificación Técnica — Sistema "Viajes Aventura"

## 4.1 Tecnologías utilizadas

| Tecnología | Para qué se usa | Por qué se eligió |
|---|---|---|
| **Python 3.12** | Lenguaje del sistema | Lo exige el enunciado y permite aplicar la programación orientada a objetos. |
| **MySQL / MariaDB** (XAMPP y phpMyAdmin) | Persistencia de datos | Es el motor visto en clases. Ofrece claves foráneas, restricciones y transacciones, necesarias para las reglas de negocio. |
| **mysql-connector-python** | Conexión entre Python y la BD | Es el conector oficial de MySQL, está en PyPI y permite consultas parametrizadas. |
| **python-dotenv** | Leer la configuración desde `.env` | Mantiene la contraseña de la BD fuera del código (RNF-04). |
| **hashlib, hmac, secrets, getpass** | Contraseñas | Vienen en la biblioteca estándar de Python: no agregan dependencias externas. |
| **Git y GitHub** | Control de versiones | Guarda el historial y permite que el equipo revise y combine versiones. |

La interfaz es de **consola** porque es la usada en clases y permite dedicar el tiempo al modelo, la persistencia y la seguridad, que son el foco del proyecto.

## 4.2 Arquitectura en capas (MVC)

| Capa | Carpeta | Responsabilidad |
|---|---|---|
| **Modelo** | `model/` | Clases del dominio (`Usuario`, `Cliente`, `Administrador`, `Destino`, `PaqueteTuristico`, `Reserva`) y de apoyo (`Seguridad`, `Validador`, `ConexionBDD`). |
| **Vista** | `view/` | Menús de consola: piden datos y muestran resultados. No contienen SQL. |
| **Controlador** | `controller/` | Operaciones con la base de datos. Reciben y devuelven objetos, sin pedir datos ni imprimir. |

Esta separación permite cambiar una capa sin reescribir las otras. Por ejemplo, para pasar a una interfaz gráfica bastaría con reemplazar `view/`.

## 4.3 Principios de programación orientada a objetos

| Principio | Dónde se aplica |
|---|---|
| **Abstracción** | `Usuario` es una clase abstracta: no se puede crear un usuario genérico. |
| **Herencia** | `Cliente` y `Administrador` heredan los datos comunes de `Usuario`. |
| **Polimorfismo** | `getRol()` responde distinto en cada subclase, y con eso se decide qué menú abrir. |
| **Encapsulamiento** | Los atributos son privados. `setCostoBase()` y `setCupos()` rechazan valores negativos, y `Reserva` solo permite los cambios de estado válidos. |
| **Agregación** | `PaqueteTuristico` contiene objetos `Destino`, que siguen existiendo si el paquete se elimina. |
| **Asociación** | `Reserva` conoce al `Cliente` que la hizo y al `PaqueteTuristico` reservado. |

Ejemplo de encapsulamiento en `Reserva`: el objeto protege su propio estado.

```
def cancelar(self):
    # CANCELACION_SOLICITADA -> CANCELADA (la aprueba el administrador).
    if self.__estado != Reserva.CANCELACION_SOLICITADA:
        raise ValueError("La reserva no tiene una solicitud de cancelación pendiente.")
    self.__estado = Reserva.CANCELADA
```

## 4.4 Persistencia de datos

- **CRUD completo** de destinos y paquetes. Las reservas se crean, se consultan y cambian de estado, pero no se borran, para conservar el historial.
- **Transacciones.** Las operaciones que tocan más de una tabla se confirman juntas o se deshacen juntas: registrar un cliente, guardar un paquete con sus destinos, reservar y aprobar una cancelación.
- **Reglas también en la BD.** `UNIQUE`, `CHECK` y `ON DELETE RESTRICT` protegen los datos aunque fallara el código.
- **Modo estricto.** La conexión pide a la BD que rechace los valores fuera de rango en vez de ajustarlos (ver sección 6.3).

El punto más delicado es reservar: dos clientes podrían pedir los últimos cupos al mismo tiempo. Por eso los cupos se vuelven a revisar dentro del mismo `UPDATE` que los descuenta:

```
UPDATE paquetes
SET cupos = cupos - %s
WHERE id_paquete = %s
  AND cupos >= %s
  AND fecha_inicio > CURDATE()
```

Si ya no quedan cupos, no se modifica ninguna fila, la reserva no se guarda y se avisa al cliente.

## 4.5 Decisiones de diseño

| Decisión | Alternativa | Por qué se eligió |
|---|---|---|
| El costo del paquete se calcula, no se guarda | Guardarlo en la tabla | Nunca queda desactualizado si cambia el costo de un destino. |
| El total de la reserva sí se guarda | Calcularlo siempre | Es el precio acordado: no debe cambiar si después suben los costos o el IVA. |
| Cargo de servicio e IVA en `.env` | Escribirlos en el código | Se pueden cambiar sin modificar el programa. |
| Cancelación en dos pasos | Cancelación directa por el cliente | Una operación que afecta cupos y dinero la revisa el administrador. |
| Tabla `clientes` separada de `usuarios` | Una sola tabla | La BD garantiza que solo un cliente puede tener reservas. |

## 4.6 Código fuente

El código completo está en el repositorio del equipo: https://github.com/Eslaen-Jr/viajes-aventura-es3. El archivo `README.md` explica cómo instalarlo y ejecutarlo.

| Ruta | Contenido |
|---|---|
| `codigo/main.py` | Punto de entrada del sistema. |
| `codigo/crear_admin.py` | Crea el primer administrador al instalar. |
| `codigo/model/` | 9 archivos: clases del dominio y de apoyo. |
| `codigo/controller/` | 5 archivos: usuarios, destinos, paquetes, reservas y exportación. |
| `codigo/view/` | 7 archivos: menús y funciones de ingreso de datos. |
| `codigo/.env.example` | Plantilla de configuración, sin contraseñas. |
| `database/viajes_aventura.sql` | Script que crea la base de datos. |
