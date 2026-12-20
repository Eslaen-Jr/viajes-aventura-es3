# Guía de cambios al BPMN en Bizagi Modeler

Instrucciones para corregir el BPMN único del proyecto **Viajes Aventura** directamente en **Bizagi Modeler**.
Están escritas para que las siga una persona o un asistente (por ejemplo Claude con acceso al computador).

## Contexto

- **Archivo original:** `BPMN-Viajes-Aventura-completo.bpm`, en esta misma carpeta. Lo hizo una compañera del equipo.
- **Estructura actual:**
  - Un pool, *Viajes Aventura - Gestión, reserva y cancelación*.
  - Tres carriles: **Cliente**, **Sistema** y **Administrador**.
  - Tres grupos: *Gestión del catálogo*, *Registro y reserva de paquete* e *Historial y cancelación de reserva*.
- **Objetivo:** ajustarlo a los requerimientos del proyecto sin rehacerlo, cuidando las convenciones BPMN.

## Antes de empezar

1. **No modificar el original.** Abrir `BPMN-Viajes-Aventura-completo.bpm` y guardar una copia con *Archivo → Guardar como* en esta misma carpeta, con el nombre **`BPMN-Viajes-Aventura-v7.bpm`**. Trabajar solo sobre la copia.
2. **Convenciones para todo elemento nuevo:**
   - Las tareas se nombran con un verbo en infinitivo más un objeto, por ejemplo "Validar credenciales".
   - Las compuertas son **exclusivas** (rombo con X), se nombran como pregunta, por ejemplo "¿Correo ya registrado?", y cada flujo de salida lleva su etiqueta (Sí/No u otra opción).
   - Los eventos de fin se nombran como un estado, por ejemplo "Acceso bloqueado".
   - Cada elemento va en el carril de quien hace la acción: lo que decide o escribe la persona va en Cliente o Administrador, y lo que calcula, valida o guarda el programa va en Sistema.
   - Las líneas no deben cruzar figuras. Si hace falta espacio, mover hacia la derecha los elementos que siguen.
3. **Textos:** escribir los nombres **exactamente** como aparecen en esta guía, con tildes y signos ¿?.

---

## Cambio 1. Quitar menciones a la tecnología

En un BPMN se describe el negocio, no la implementación. Además, el proyecto usa `hashlib` y no bcrypt. Renombrar estos elementos:

| Nombre actual | Nombre nuevo | Carril |
|---|---|---|
| Guardar usuario (contraseña con hash bcrypt) | Guardar cliente con contraseña protegida | Sistema |
| Validar credenciales con bcrypt | Validar credenciales | Sistema |
| Registrarse (nombre, apellido, correo y contraseña) | Registrarse (nombre, apellido, correo, teléfono y contraseña) | Cliente |

---

## Cambio 2. Correo único al registrarse (regla RN-06)

En el grupo *Registro y reserva de paquete*, el flujo actual es: *¿Datos válidos?* →Sí→ *Guardar cliente…*

1. Insertar una compuerta exclusiva **"¿Correo ya registrado?"** en el carril **Sistema**, entre *¿Datos válidos?* (salida Sí) y *Guardar cliente con contraseña protegida*.
2. Conectar sus salidas:
   - **No** → *Guardar cliente con contraseña protegida*.
   - **Sí** → volver a *Registrarse (…)*, pasando por la compuerta de unión del Cambio 4.

---

## Cambio 3. Bloqueo tras 3 intentos fallidos (RNF-02)

Este cambio se hace **dos veces**: en el login del Cliente y en el del Administrador.

Hoy la salida **No** de *¿Credenciales válidas?* vuelve directo a *Iniciar sesión*, sin límite de intentos. Para cada login:

1. Borrar el flujo **No** que va de *¿Credenciales válidas?* a *Iniciar sesión*.
2. Agregar una compuerta exclusiva **"¿Menos de 3 intentos fallidos?"** en el carril **Sistema**, debajo de *¿Credenciales válidas?*.
3. Conectar *¿Credenciales válidas?* →**No**→ *¿Menos de 3 intentos fallidos?*.
4. Conectar las salidas de la nueva compuerta:
   - **Sí** → volver a *Iniciar sesión*, pasando por la compuerta de unión del Cambio 4.
   - **No** → nuevo **evento de fin** "Acceso bloqueado", en el carril **Sistema**.

---

## Cambio 4. Compuertas de unión en los reintentos

Cuando un flujo vuelve hacia atrás, no debe entrar directo a una tarea que ya tiene otra entrada. Debe pasar por una **compuerta exclusiva de unión**, sin nombre, puesta justo antes de esa tarea.

Agregar una compuerta de unión antes de cada una de estas tareas:

| Tarea | Flujos que deben entrar a la compuerta de unión |
|---|---|
| *Iniciar sesión* (carril Administrador) | el flujo desde el inicio y el reintento del Cambio 3 |
| *Iniciar sesión* (carril Cliente) | el flujo desde *¿Tiene cuenta?* (Sí), el flujo desde *Guardar cliente…* y el reintento del Cambio 3 |
| *Registrarse (…)* | el flujo desde *¿Tiene cuenta?* (No), *¿Datos válidos?* (No) y *¿Correo ya registrado?* (Sí) |
| *Ingresar datos del destino* | el flujo desde *¿Qué operación sobre destinos?* y *¿Datos válidos?* (No) |
| *Ingresar datos del paquete (destinos, fechas y cupos)* | el flujo desde *¿Qué operación sobre paquetes?* y *¿Datos válidos?* (No) |

En todos los casos, la compuerta de unión tiene **una sola salida**, que va a la tarea.

---

## Cambio 5. Revisar cupos ANTES de confirmar la reserva

**Problema:** hoy el cliente acepta el total y recién después el sistema verifica si hay cupos.

**Flujo actual:**
*Elegir paquete y cantidad de personas* → *Calcular costo de la reserva* → *Revisar costo y confirmar reserva* → *¿Confirma la reserva?* →Sí→ *Verificar destinos asociados y cupos disponibles* → *¿Tiene destinos y cupos suficientes?* →Sí→ *Registrar reserva y descontar cupos*

**Flujo nuevo:**
*Elegir paquete y cantidad de personas* → *Verificar destinos asociados y cupos disponibles* → *¿Tiene destinos y cupos suficientes?* →Sí→ *Calcular costo de la reserva* → *Revisar costo y confirmar reserva* → *¿Confirma la reserva?* →Sí→ *Registrar reserva y descontar cupos*

**Pasos:**
1. Borrar estos flujos:
   - *Elegir paquete…* → *Calcular costo…*
   - *¿Confirma la reserva?* →Sí→ *Verificar destinos…*
   - *¿Tiene destinos y cupos suficientes?* →Sí→ *Registrar reserva…*
2. Mover *Verificar destinos asociados y cupos disponibles* y *¿Tiene destinos y cupos suficientes?* para que queden justo después de *Elegir paquete…*. Siguen en el carril **Sistema**.
3. Crear estos flujos:
   - *Elegir paquete…* → *Verificar destinos asociados y cupos disponibles*
   - *¿Tiene destinos y cupos suficientes?* →**Sí**→ *Calcular costo de la reserva*
   - *¿Confirma la reserva?* →**Sí**→ *Registrar reserva y descontar cupos*
4. Dejar como están estas salidas, que terminan en el evento de fin *Reserva no realizada*:
   - *¿Tiene destinos y cupos suficientes?* →**No**
   - *¿Confirma la reserva?* →**No**
5. Revisar que no queden flujos sueltos y que las líneas no se crucen.

---

## Cambio 6. Eliminar destino con control (RN-02 y RNF-12)

Hoy *Eliminar destino* termina directo en *Destino eliminado*. Debe quedar así:

1. Renombrar la tarea *Eliminar destino* (carril Administrador) como **"Seleccionar destino a eliminar"**.
2. Borrar el flujo *Seleccionar destino a eliminar* → *Destino eliminado*.
3. Agregar en el carril **Sistema** una compuerta **"¿Destino incluido en algún paquete?"**.
   - **Sí** → nuevo evento de fin **"Eliminación rechazada"**, en el carril Sistema.
   - **No** → nueva compuerta **"¿Confirma la eliminación?"**, en el carril **Administrador**.
4. Conectar las salidas de *¿Confirma la eliminación?*:
   - **No** → nuevo evento de fin **"Eliminación cancelada"**, en el carril Administrador.
   - **Sí** → nueva tarea **"Eliminar destino"**, en el carril **Sistema**. Desde ella, un flujo a *Destino eliminado*. Mover ese fin al carril Sistema.
5. Conectar la nueva tarea *Eliminar destino* con el almacén **BD Viajes Aventura** mediante una asociación de datos punteada, igual que las demás.

## Cambio 7. Eliminar paquete con control (RN-04 y RNF-12)

Es igual al Cambio 6, pero con el paquete:

1. Renombrar *Eliminar paquete* (carril Administrador) como **"Seleccionar paquete a eliminar"**.
2. Agregar en el carril **Sistema** la compuerta **"¿Paquete con reservas?"**.
   - **Sí** → fin **"Eliminación rechazada"**.
   - **No** → compuerta **"¿Confirma la eliminación?"**, en el carril Administrador.
3. En *¿Confirma la eliminación?*:
   - **No** → fin **"Eliminación cancelada"**.
   - **Sí** → tarea **"Eliminar paquete"**, en el carril Sistema → fin *Paquete eliminado*.
4. Conectar la tarea *Eliminar paquete* al almacén **BD Viajes Aventura**.

---

## Cambio 8. Registrar administrador (RF-05)

En la compuerta *¿Qué desea gestionar?* (carril Administrador) agregar una cuarta salida:

1. Agregar la salida **"Administradores"** → nueva tarea **"Ingresar datos del nuevo administrador"**, en el carril **Administrador**.
2. Continuar con la tarea **"Validar datos del administrador"**, en el carril **Sistema**.
3. Agregar la compuerta **"¿Datos válidos y correo disponible?"**, en el carril Sistema.
   - **No** → volver a *Ingresar datos del nuevo administrador*, pasando por una compuerta de unión (Cambio 4).
   - **Sí** → tarea **"Guardar administrador con contraseña protegida"**, en el carril Sistema, conectada al almacén BD Viajes Aventura → nuevo fin **"Administrador registrado"**.
4. Si el grupo *Gestión del catálogo* no alcanza a cubrir estos elementos, agrandarlo o dejarlos fuera del grupo. Siempre deben quedar dentro del pool.

---

## NO modificar todavía

- **El flujo de cancelación**, con estos elementos:
  - *Solicita cancelación*
  - *Cambiar estado a cancelación solicitada*
  - *Listar solicitudes pendientes*
  - *¿Aprueba la cancelación?*

  El equipo aún no decide si la cancelación será en dos pasos (como está) o directa. Dejarlo tal cual.
- **Los dos eventos de inicio** (*Administrador quiere gestionar* y *Cliente quiere reservar*): se mantienen.

---

## Al terminar

1. **Revisar que se cumpla todo esto:**
   - Cada compuerta tiene sus salidas etiquetadas.
   - Ningún flujo queda sin origen o sin destino.
   - Todo camino termina en un evento de fin.
   - Ninguna línea atraviesa una figura.
   - Si Bizagi ofrece una opción para validar el diagrama, ejecutarla y corregir lo que marque.
2. **Guardar** `BPMN-Viajes-Aventura-v7.bpm`.
3. **Exportar como imagen** con *Exportar → Imagen PNG*, con el nombre **`BPMN-Viajes-Aventura-v7.png`** y en esta misma carpeta.
4. **Informar** qué cambios se aplicaron y si alguno no se pudo hacer, explicando el motivo.

## Resumen de cambios

| # | Cambio | Requerimiento que respalda |
|---|---|---|
| 1 | Quitar "bcrypt" de los nombres | Convención BPMN (independiente de la tecnología) |
| 2 | Compuerta "¿Correo ya registrado?" | RN-06 |
| 3 | Bloqueo tras 3 intentos (cliente y admin) | RNF-02 |
| 4 | Compuertas de unión en los reintentos | Convención BPMN |
| 5 | Verificar cupos antes de confirmar | RF-13, RF-17 |
| 6 | Control al eliminar destino | RN-02, RNF-12 |
| 7 | Control al eliminar paquete | RN-04, RNF-12 |
| 8 | Registrar administrador | RF-05 |
