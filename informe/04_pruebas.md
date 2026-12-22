# 4. Pruebas del Sistema — "Viajes Aventura"

> Historia HT-04. Las pruebas funcionales se hicieron a mano desde los menús. Las no funcionales se hicieron con scripts preparados con apoyo de IA (Claude) sobre la base de datos real, dentro de transacciones que se deshicieron al final para no dejar datos de prueba.
> Equipo: Windows 11, Python 3.12.5 y MariaDB 10.11.19 (XAMPP). Fecha: 21 y 22 de diciembre de 2026.

## 4.1 Pruebas funcionales (manuales)

| Qué se probó | Requerimientos | Resultado |
|---|---|---|
| Registrar un cliente e iniciar sesión; cada rol ve su propio menú | RF-01, RF-02, RF-04 | ✅ |
| Registrar administradores; rechazar un correo repetido | RF-05 | ✅ |
| Registrar, listar, modificar y eliminar destinos | RF-06 a RF-09 | ✅ |
| Eliminar un destino incluido en un paquete: se rechaza | RF-08, RN-02 | ✅ |
| Crear, listar y modificar un paquete; el costo se recalcula al cambiar sus destinos | RF-10 a RF-12, RF-14, RF-15, RN-05 | ✅ |
| Fecha de inicio pasada, o de término anterior a la de inicio: se rechazan | RN-03 | ✅ |
| Reservar más pasajeros que cupos: se rechaza | RF-17, RN-01 | ✅ |
| Reservar 2 pasajeros: subtotal $1.600.000, IVA $304.000, total $1.904.000; los cupos bajan de 50 a 48 | RF-17, RF-18, RN-08 | ✅ |
| Eliminar un paquete con reservas: se rechaza | RF-16, RN-04 | ✅ |
| Solicitar la cancelación, rechazarla, volver a solicitarla y aprobarla; los cupos vuelven solo al aprobar | RF-20, RF-24, RN-07 | ✅ |
| Listar las reservas, con filtros; exportar el historial a JSON | RF-21, RF-22 | ✅ |

## 4.2 Pruebas no funcionales

| RNF | Prueba | Resultado |
|---|---|---|
| RNF-01 | Todos los usuarios de la BD tienen un hash de 64 caracteres y un salt distinto. La misma contraseña con dos salts da hashes distintos. | ✅ |
| RNF-02 | Tres inicios de sesión fallidos seguidos: aparece "Acceso bloqueado" y el programa termina. | ✅ |
| RNF-03 | `' OR '1'='1`, `' OR 1=1 -- ` y `'; DROP TABLE reservas; -- ` en el inicio de sesión: ninguno da acceso ni cambia datos. Guardado como nombre de destino, el texto queda como texto. | ✅ |
| RNF-04 | Búsqueda de contraseñas en los archivos `.py`: no hay ninguna. `.env` está excluido del repositorio. | ✅ |
| RNF-05 | Todas las contraseñas se piden con `getpass`. | ✅ |
| RNF-06 | `1234`, sin mayúscula, sin minúscula o sin número: rechazadas. Una que cumple todo: aceptada. | ✅ |
| RNF-07 | El historial filtra por el cliente de la sesión, y el JSON exportado no incluye correo, hash ni salt. | ✅ |
| RNF-08 | Sin conexión a la BD (simulada con un puerto cerrado): el sistema avisa y sigue funcionando. Las opciones inválidas del menú tampoco lo cierran. | ✅ |
| RNF-09 | Se provocó una falla después de cambiar el estado de una reserva y antes de devolver los cupos: se deshizo todo. | ✅ (ver 4.3) |
| RNF-10 | Con 1.000 destinos, 1.000 paquetes y 1.000 reservas. Listar destinos: 0,01 s; paquetes: 0,33 s; reservas: 0,35 s. Modificar y eliminar: menos de 0,01 s. Iniciar sesión: 0,27 s. Registrar no se midió. | ✅ (parcial) |
| RNF-11 | Una persona que no conoce el sistema completa una reserva en menos de 3 minutos. | ⏳ Pendiente |
| RNF-12 | Destinos y paquetes piden confirmación antes de eliminarse; las reservas, antes de cancelarse. | ✅ |
| RNF-13 | Código separado en `model/`, `view/` y `controller/`, con una clase por archivo. | ✅ |
| RNF-14 | Instalar y ejecutar en otro equipo siguiendo el README. | ⏳ Pendiente |

## 4.3 Hallazgo: la base de datos no trabaja en modo estricto

Al probar el RNF-09 se intentó dejar los cupos con un número más grande que el máximo de la columna. Se esperaba un error, pero MariaDB **no lo entregó**. La causa es que la instalación de XAMPP usada no tiene activo `STRICT_TRANS_TABLES`, así que ajusta los valores fuera de rango en vez de rechazarlos.

- **Riesgo:** bajo, porque `Validador` revisa los datos antes de llegar a la BD. Pero la BD deja de ser una segunda barrera para textos muy largos o números fuera de rango.
- **Comprobación:** con el modo estricto activado, la misma prueba entrega el error y el sistema deshace la operación completa.
- **Mejora propuesta:** pedir el modo estricto al abrir la conexión, en `ConexionBDD()`.
