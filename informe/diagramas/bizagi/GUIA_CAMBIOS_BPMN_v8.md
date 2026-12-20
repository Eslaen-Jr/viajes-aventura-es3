# Guía de cambios al BPMN — versión 8

Continuación de `GUIA_CAMBIOS_BPMN.md`. Parte de **`BPMN-Viajes-Aventura-v7.bpm`**, que ya tiene aplicados los 8 cambios de esa guía.

## Antes de empezar

- No modificar la v7. Guardar una copia como **`BPMN-Viajes-Aventura-v8.bpm`** en esta misma carpeta y trabajar solo sobre ella.
- Las convenciones son las mismas de la guía anterior:
  - Tareas con verbo en infinitivo.
  - Compuertas exclusivas nombradas como pregunta, con todas sus salidas etiquetadas.
  - Eventos de fin nombrados como estado.
  - Cada elemento en el carril de quien hace la acción.
  - Ninguna línea atraviesa una figura.

---

## Cambio 9. Un solo evento de inicio y un solo login

**Por qué:** Bizagi avisa *"Solo un Evento de Inicio Simple es permitido por proceso"*. Además, el programa real tiene un único login que deriva al menú según el rol del usuario. Hoy el diagrama tiene dos inicios y dos logins, cada uno con su propio bloqueo por intentos.

**Resultado esperado.** El proceso empieza con un único inicio. Este lleva al registro (si hace falta) y a un único login con bloqueo, y luego una compuerta "¿Rol?" deriva al menú del Administrador o al del Cliente.

### 9.1 Nuevo carril "Usuario"

Agregar un carril nuevo llamado **"Usuario"** como **primer carril** del pool, arriba de Cliente. Allí van las acciones que hace la persona antes de que el sistema sepa si es cliente o administrador.

Orden final de los carriles: **Usuario, Cliente, Sistema, Administrador.**

### 9.2 Eliminar el acceso propio del Administrador

Borrar estos elementos del acceso del Administrador, con todos sus flujos:

- El evento de inicio **"Administrador quiere gestionar"**.
- La compuerta de unión que está antes de *Iniciar sesión*, en el carril Administrador.
- La tarea **"Iniciar sesión"** del carril **Administrador**.
- La tarea **"Validar credenciales y rol de administrador"**.
- Las compuertas **"¿Credenciales válidas?"** y **"¿Menos de 3 intentos fallidos?"** que pertenecen a ese login. Es el que está junto al grupo *Gestión del catálogo*.
- El fin **"Acceso bloqueado"** de ese mismo login.
- El almacén de datos asociado a *Validar credenciales y rol de administrador*.

**No borrar** la compuerta **"¿Qué desea gestionar?"** ni nada de lo que viene después en el carril Administrador.

### 9.3 Convertir el acceso del Cliente en el acceso común

1. **Renombrar el inicio:** el evento *"Cliente quiere reservar"* pasa a llamarse **"Usuario quiere usar el sistema"**.
2. **Mover al carril Usuario** estos elementos, que hoy están en el carril Cliente:
   - El inicio *Usuario quiere usar el sistema*.
   - *¿Tiene cuenta?*
   - La compuerta de unión anterior a *Registrarse (…)*.
   - *Registrarse (nombre, apellido, correo, teléfono y contraseña)*.
   - La compuerta de unión anterior a *Iniciar sesión*.
   - *Iniciar sesión*.
3. **Mantener en el carril Sistema** estos elementos, sin cambios:
   - *Validar datos del registro*, *¿Datos válidos?*, *¿Correo ya registrado?* y *Guardar cliente con contraseña protegida*.
   - *Validar credenciales*, *¿Credenciales válidas?*, *¿Menos de 3 intentos fallidos?* y *Acceso bloqueado*.
4. **Agregar la compuerta de rol:**
   1. Agregar en el carril **Sistema** una compuerta exclusiva **"¿Rol?"**.
   2. Borrar el flujo *¿Credenciales válidas?* →Sí→ *¿Qué desea hacer?*.
   3. Crear el flujo *¿Credenciales válidas?* →**Sí**→ *¿Rol?*.
   4. Crear sus dos salidas:
      - **Administrador** → *¿Qué desea gestionar?*, en el carril Administrador.
      - **Cliente** → *¿Qué desea hacer?*, en el carril Cliente.

### 9.4 Reorganizar y agrupar

1. **Reordenar de izquierda a derecha:**
   1. El acceso común (inicio, registro, login, *¿Rol?*).
   2. *Gestión del catálogo*, en el carril Administrador.
   3. *Registro y reserva de paquete*, solo la parte de consulta y reserva.
   4. *Historial y cancelación de reserva*.

   Mover los elementos y los grupos para respetar ese orden, sin que se crucen líneas con figuras.
2. **Agrupar el acceso:** crear un grupo **"Acceso al sistema"** que cubra el inicio, el registro, el login, el bloqueo y *¿Rol?*.
3. **Renombrar el grupo de reserva:** *"Registro y reserva de paquete"* pasa a llamarse **"Consulta y reserva de paquete"**, porque el registro ahora está en el grupo de acceso.

---

## Cambio 10. Mostrar la X en todas las compuertas exclusivas

**Por qué:** hoy se mezclan dos estilos. Las compuertas nuevas muestran la X y las del original son rombos vacíos, y el estándar pide un solo estilo por diagrama.

Activar la marca X (marcador visible) en **todas** las compuertas exclusivas, incluidas las de unión, con el mismo formato que ya tienen las compuertas nuevas de la v7.

**Esto incluye** *"¿Aprueba la cancelación?"* y las demás compuertas del flujo de cancelación. Es solo un cambio visual: no se modifica ningún flujo, nombre ni elemento de la cancelación.

---

## Cambio 11. Separar la etiqueta "Cancelaciones"

**Por qué:** la etiqueta *"Cancelaciones"* que sale de *¿Qué desea gestionar?* queda encima de las líneas *"Paquetes"* y *"Administradores"*. Así no se distingue a qué salida pertenece.

1. Separar las salidas de *¿Qué desea gestionar?*. Cada una sale por un costado o punto distinto de la compuerta, o se desvía apenas sale.
2. Ubicar cada etiqueta (*Destinos*, *Paquetes*, *Administradores*, *Cancelaciones*) pegada a su propia línea, sin tocar las otras.

---

## NO modificar

- **La lógica del flujo de cancelación:** la solicitud del cliente y la aprobación o rechazo del administrador. Solo se le aplica el cambio visual del Cambio 10.
- **Todo lo aplicado en la v7** que no se nombre en esta guía.

## Al terminar

1. **Validar el diagrama en Bizagi.** Ya no debería aparecer el aviso de los eventos de inicio. Si aparece otro aviso, corregirlo o informarlo.
2. **Revisar que:**
   - Haya **un solo** evento de inicio.
   - Haya **un solo** *Iniciar sesión* y **un solo** *Acceso bloqueado*.
   - Todas las compuertas muestren la X.
   - Ninguna etiqueta quede encima de otra línea.
   - Ningún flujo quede sin origen o sin destino.
3. **Guardar** `BPMN-Viajes-Aventura-v8.bpm`.
4. **Exportar** `BPMN-Viajes-Aventura-v8.png` en esta misma carpeta.
5. **Informar** qué se aplicó y si algo no se pudo hacer, explicando el motivo.

## Resumen

| # | Cambio | Motivo |
|---|---|---|
| 9 | Un solo inicio, un solo login y compuerta "¿Rol?", con el nuevo carril Usuario | Aviso de Bizagi, RF-04 (acceso por rol), fidelidad al programa |
| 10 | X visible en todas las compuertas exclusivas | Consistencia de notación BPMN |
| 11 | Separar la etiqueta "Cancelaciones" | Legibilidad |
