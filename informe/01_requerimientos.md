# 1. Levantamiento de Requerimientos — Sistema "Viajes Aventura"

> Criterios de la rúbrica cubiertos: 4.1.1.G.1, 4.1.1.G.2, 4.1.1.G.3 y 4.1.1.I.4.

## 1.1 Problemática del cliente

"Viajes Aventura" es una empresa nueva dedicada a planificar y vender servicios turísticos. Hoy no tiene un sistema informatizado. Del análisis del caso se identifican cinco problemas, que se codifican para poder rastrearlos:

| ID | Problema detectado | Consecuencia para el negocio |
|----|--------------------|------------------------------|
| **P1** | Falta de control de los destinos disponibles | No se sabe con certeza qué destinos se ofrecen, ni sus datos o costos actualizados |
| **P2** | Dificultades en la gestión de paquetes turísticos | Armar paquetes, fijar sus fechas y calcular su precio es lento y propenso a errores |
| **P3** | Problemas en el registro y seguimiento de reservas | Se pierden reservas, no hay historial y se puede vender más cupos de los que existen |
| **P4** | Riesgos en la gestión de datos sensibles de clientes | Datos personales y credenciales expuestos a accesos no autorizados o filtraciones |
| **P5** | Procesos manuales que afectan la eficiencia | Más tiempo por operación, más errores humanos e información dispersa |

## 1.2 Actores del sistema

| Actor | Descripción |
|-------|-------------|
| **Cliente** | Persona que se registra en el sistema, consulta paquetes y hace reservas. |
| **Administrador** | Personal de la agencia que gestiona destinos, paquetes y reservas. |
| **Sistema MySQL** | Actor secundario: almacena la información de forma persistente. |

## 1.3 Criterio de priorización (Alta / Media / Baja)

Cada requerimiento se clasifica en tres niveles de prioridad, según estos criterios:

| Prioridad | Criterio aplicado |
|-----------|-------------------|
| **Alta** | El sistema no cumple su objetivo sin él. Se asigna cuando: (a) el cliente lo pide explícitamente en el enunciado, **o** (b) otros requerimientos de prioridad Alta dependen de él, **o** (c) sin él queda una vulnerabilidad de seguridad crítica. Se construye en los primeros sprints. |
| **Media** | Aporta valor o seguridad adicional, pero el sistema puede operar sin él en una primera versión. Se construye después de los de prioridad Alta. |
| **Baja** | Mejora la experiencia, pero no es necesario. Se construye solo si queda tiempo. |

Lo que se deja fuera de esta versión se indica en la sección 1.7.

La columna **"Depende de"** indica el orden lógico de construcción, que luego se usa para ordenar el Product Backlog.

## 1.4 Requerimientos funcionales (RF)

Cada requerimiento tiene un identificador único y se redacta en voz activa con la estructura *"El sistema debe…"*. La columna **Origen** indica el problema (P1–P5) que justifica su existencia, y el **criterio de aceptación** indica cómo se comprueba que se cumple.

### Módulo 1: Usuarios y acceso

| ID | Nombre | Descripción | Prioridad | Depende de | Origen | Criterio de aceptación |
|----|--------|-------------|-----------|------------|--------|------------------------|
| **RF-01** | Registrar cliente | El sistema debe permitir que una persona se registre como cliente ingresando nombre, apellido, correo, teléfono y contraseña. | Alta | RF-23 | P3, P4 | El cliente queda guardado en la BD; un correo ya registrado es rechazado; la contraseña nunca se guarda en texto plano. |
| **RF-02** | Iniciar sesión | El sistema debe autenticar a los usuarios (clientes y administradores) mediante correo y contraseña. | Alta | RF-01 | P4 | Con credenciales correctas se ingresa al menú según el rol; con credenciales incorrectas se muestra un mensaje genérico ("Correo o contraseña incorrectos"). |
| **RF-03** | Cerrar sesión | El sistema debe permitir al usuario cerrar su sesión y volver al menú de acceso. | Media | RF-02 | P4 | Al cerrar sesión no se puede volver a operar sin autenticarse de nuevo. |
| **RF-04** | Controlar el acceso por rol | El sistema debe mostrar a cada usuario solo las opciones de su rol (Cliente o Administrador). | Alta | RF-02 | P4 | Un cliente no puede acceder a la gestión de destinos ni de paquetes. |
| **RF-05** | Registrar administrador | El sistema debe permitir que **solo un administrador autenticado** registre a otro administrador. Al instalar se crea un administrador inicial. | Media | RF-02, RF-04 | P4 | Desde el registro público no es posible crear cuentas de administrador. |

### Módulo 2: Gestión de destinos

| ID | Nombre | Descripción | Prioridad | Depende de | Origen | Criterio de aceptación |
|----|--------|-------------|-----------|------------|--------|------------------------|
| **RF-06** | Registrar destino | El sistema debe permitir al administrador registrar un destino con nombre, país, ciudad, descripción y costo base. | Alta | RF-04, RF-23 | P1, P5 | El destino queda guardado y aparece en el listado; no se aceptan campos vacíos ni costos negativos. |
| **RF-07** | Modificar destino | El sistema debe permitir al administrador modificar los datos de un destino existente. | Alta | RF-06 | P1 | Los cambios quedan guardados; si el ID no existe se informa "No se encontró el destino". |
| **RF-08** | Eliminar destino | El sistema debe permitir al administrador eliminar un destino existente. | Alta | RF-06 | P1 | El destino ya no aparece como disponible. Si forma parte de un paquete, el sistema lo impide (RN-02). |
| **RF-09** | Listar destinos | El sistema debe listar los destinos disponibles con todos sus datos. | Alta | RF-06 | P1, P5 | Se muestran todos los destinos activos; si no hay ninguno se informa "No hay destinos registrados". |

### Módulo 3: Gestión de paquetes turísticos

| ID | Nombre | Descripción | Prioridad | Depende de | Origen | Criterio de aceptación |
|----|--------|-------------|-----------|------------|--------|------------------------|
| **RF-10** | Crear paquete | El sistema debe permitir al administrador crear un paquete turístico **combinando uno o más destinos** existentes, con nombre y descripción. | Alta | RF-09 | P2, P5 | El paquete queda guardado junto con sus destinos asociados. No se puede crear un paquete sin destinos. |
| **RF-11** | Definir fechas, cupos y costos | El sistema debe permitir definir la fecha de inicio, la fecha de término, los cupos disponibles y los costos asociados del paquete. | Alta | RF-10 | P2 | Se rechaza una fecha de término anterior a la de inicio (RN-03) y cupos negativos o en cero. |
| **RF-12** | Calcular costo del paquete | El sistema debe calcular automáticamente el costo del paquete a partir de los destinos seleccionados (RN-05). | Alta | RF-10 | P2, P5 | El costo mostrado es igual a la suma de los costos base de sus destinos más el cargo de servicio. Se recalcula si cambian los destinos. |
| **RF-13** | Consultar disponibilidad | El sistema debe permitir consultar los paquetes disponibles, mostrando los cupos libres y las fechas. | Alta | RF-11 | P2, P3 | Solo aparecen como disponibles los paquetes con cupos > 0 y fecha de inicio futura. |
| **RF-14** | Listar paquetes | El sistema debe listar los paquetes con sus destinos, fechas, cupos y costo. | Alta | RF-10 | P2 | Se muestra cada paquete con el detalle de sus destinos. |
| **RF-15** | Modificar paquete | El sistema debe permitir al administrador modificar los datos y los destinos de un paquete. | Alta | RF-10 | P2 | Los cambios quedan guardados y el costo se recalcula (RF-12). |
| **RF-16** | Eliminar paquete | El sistema debe permitir al administrador eliminar un paquete. | Alta | RF-10 | P2 | Si el paquete tiene reservas registradas, el sistema lo impide (RN-04). |

### Módulo 4: Gestión de reservas

| ID | Nombre | Descripción | Prioridad | Depende de | Origen | Criterio de aceptación |
|----|--------|-------------|-----------|------------|--------|------------------------|
| **RF-17** | Realizar reserva | El sistema debe permitir que un cliente autenticado reserve un paquete disponible indicando la cantidad de pasajeros. | Alta | RF-02, RF-13 | P3, P5 | Antes de confirmar se muestran el subtotal (costo del paquete × pasajeros), el IVA y el total (RN-08). Al confirmar se descuentan los cupos. Si no hay cupos suficientes, la reserva se rechaza (RN-01). |
| **RF-18** | Almacenar reservas | El sistema debe guardar cada reserva en la base de datos con fecha, cliente, paquete, pasajeros, total y estado. | Alta | RF-17 | P3 | La reserva sigue disponible después de cerrar y volver a abrir el programa. |
| **RF-19** | Consultar historial de reservas | El sistema debe permitir que el cliente consulte el historial de **sus propias** reservas. | Alta | RF-18 | P3, P4 | El cliente ve solo sus reservas, nunca las de otros clientes. |
| **RF-20** | Solicitar cancelación de reserva | El sistema debe permitir que el cliente solicite la cancelación de una de **sus propias** reservas confirmadas. | Media | RF-19 | P3, P4 | La reserva pasa a "Cancelación solicitada" y los cupos no cambian; no se puede solicitar sobre reservas de otro cliente ni sobre reservas ya canceladas. |
| **RF-24** | Resolver solicitud de cancelación | El sistema debe permitir que el administrador liste las solicitudes de cancelación pendientes y apruebe o rechace cada una. | Media | RF-20, RF-04 | P3, P4 | Al aprobar, la reserva pasa a "Cancelada" y los cupos vuelven al paquete en una sola transacción (RN-07); al rechazar, la reserva vuelve a "Confirmada". |
| **RF-21** | Listar todas las reservas | El sistema debe permitir que el administrador liste todas las reservas, con la opción de filtrarlas por estado, por paquete o por cliente. | Media | RF-18, RF-04 | P3, P5 | El administrador ve las reservas de todos los clientes. |
| **RF-22** | Exportar historial a JSON | El sistema debe permitir exportar el historial de reservas en formato JSON. | Baja | RF-19 | P5 | Se genera un JSON válido **sin datos sensibles** (sin contraseñas ni hashes). |

### Módulo 5: Gestión del sistema

| ID | Nombre | Descripción | Prioridad | Depende de | Origen | Criterio de aceptación |
|----|--------|-------------|-----------|------------|--------|------------------------|
| **RF-23** | Validar datos ingresados | El sistema debe validar todo dato ingresado por el usuario (campos vacíos, formato de correo, números, rangos y fechas) antes de procesarlo. | Alta | — | P4, P5 | Si se ingresa un dato inválido, el sistema muestra un mensaje y lo vuelve a pedir, **sin cerrarse**. |

## 1.5 Requerimientos no funcionales (RNF)

Los requerimientos funcionales describen **qué** hace el sistema; los no funcionales, **cómo de bien** debe hacerlo. Cada RNF se redacta en una sola oración, de forma **medible y comprobable**, y sin atarlo a una tecnología específica. La forma de implementarlo (librerías, algoritmos, etc.) se detalla en la sección de diseño y justificación técnica.

| ID | Categoría | Requerimiento | Prioridad | Origen | Cómo se comprueba |
|----|-----------|---------------|-----------|--------|-------------------|
| **RNF-01** | Seguridad | Las contraseñas deben almacenarse protegidas con un algoritmo de hash con *salt*; nunca en texto legible. | Alta | P4 | En la BD no aparece ninguna contraseña legible, y dos usuarios con la misma contraseña tienen hashes distintos. |
| **RNF-02** | Seguridad | El sistema debe bloquear el inicio de sesión después de 3 intentos fallidos consecutivos. | Media | P4 | Al cuarto intento con una contraseña errónea, el sistema niega el acceso. |
| **RNF-03** | Seguridad | El sistema debe impedir ataques de inyección SQL en todos los campos que ingresa el usuario. | Alta | P4 | Ingresar `' OR '1'='1` como correo o contraseña no permite el acceso ni altera datos. |
| **RNF-04** | Seguridad | Las credenciales de conexión a la base de datos no deben estar escritas en el código fuente. | Alta | P4 | Revisando el código fuente no se encuentra ninguna contraseña de la BD. |
| **RNF-05** | Seguridad | La contraseña no debe mostrarse en pantalla mientras se escribe. | Media | P4 | Al escribir la contraseña no aparece ningún carácter en la consola. |
| **RNF-06** | Seguridad | Las contraseñas deben tener mínimo 8 caracteres, con al menos una mayúscula, una minúscula y un número. | Media | P4 | Al registrarse, una contraseña como "1234" es rechazada. |
| **RNF-07** | Privacidad | Cada cliente solo debe poder ver sus propios datos y reservas, y ninguna pantalla debe mostrar contraseñas. | Alta | P4 | Un cliente no puede ver reservas ajenas, y ningún listado muestra contraseñas ni hashes. |
| **RNF-08** | Confiabilidad | El sistema no debe cerrarse ante un dato inválido o un error de base de datos; debe mostrar un mensaje claro y continuar. | Alta | P5 | Ingresar letras en un campo numérico, o detener MySQL, muestra un aviso y el programa sigue funcionando. |
| **RNF-09** | Integridad de datos | Si una operación falla a la mitad, no deben quedar datos incompletos o inconsistentes en la base de datos. | Alta | P1, P2, P3 | Si una reserva falla, los cupos del paquete no se descuentan. |
| **RNF-10** | Rendimiento | Las operaciones de registrar, listar, modificar y eliminar deben responder en 2 segundos o menos, con hasta 1.000 registros. | Media | P5 | Medición con 1.000 registros de prueba en un equipo de laboratorio. |
| **RNF-11** | Usabilidad | Un usuario nuevo debe poder completar una reserva en menos de 3 minutos usando solo los menús del sistema. | Media | P5 | Prueba con un compañero que no conoce el sistema. |
| **RNF-12** | Usabilidad | El sistema debe pedir confirmación antes de eliminar cualquier registro. | Media | P5 | Al elegir "Eliminar", el sistema pregunta "¿Está seguro? (s/n)". |
| **RNF-13** | Mantenibilidad | El código debe organizarse en capas de modelo, vista y controlador, con una clase por archivo. | Alta | P5 | Cada clase del diagrama UML tiene su propio archivo en la capa que le corresponde. |
| **RNF-14** | Compatibilidad | El sistema debe funcionar en Windows 10 u 11 con Python 3.10 o superior y una base de datos MySQL o MariaDB. | Media | P5 | Se instala y ejecuta en un equipo del laboratorio siguiendo el README. |

## 1.6 Reglas de negocio (RN)

| ID | Regla |
|----|-------|
| **RN-01** | Una reserva no puede superar los cupos disponibles del paquete; los cupos nunca pueden ser negativos. |
| **RN-02** | No se puede eliminar un destino que forma parte de un paquete; primero hay que quitarlo del paquete. |
| **RN-03** | La fecha de término de un paquete debe ser igual o posterior a la de inicio, y la fecha de inicio debe ser futura al momento de crearlo. |
| **RN-04** | No se puede eliminar un paquete que tiene reservas registradas (en cualquier estado), para no perder el historial. |
| **RN-05** | Costo del paquete por persona = Σ costo base de sus destinos + cargo de servicio de la agencia (valor fijo configurable). Este costo es **neto**, es decir, sin IVA (ver RN-08). |
| **RN-06** | Cada correo electrónico corresponde a una sola cuenta. |
| **RN-07** | Una reserva se cancela en dos pasos: el cliente la solicita y el administrador la aprueba o rechaza. Los cupos se devuelven solo al aprobarse; mientras la solicitud está pendiente siguen ocupados. Estados posibles: Confirmada, Cancelación solicitada y Cancelada. |
| **RN-08** | Subtotal de la reserva = costo por persona × número de pasajeros. IVA = subtotal × tasa de IVA (19 %, valor configurable), redondeado al peso. **Total = subtotal + IVA.** Los tres montos se muestran desglosados antes de confirmar. Es una simplificación: no se consideran exenciones ni regímenes tributarios especiales del turismo. |

## 1.7 Fuera de alcance de esta versión

- Pagos en línea o con tarjeta.
- Interfaz gráfica o web (la versión es de consola).
- Envío de notificaciones o confirmaciones por correo.
- Recuperación de contraseña por correo electrónico.

Se excluyen para acotar el proyecto a las 2 semanas disponibles, y porque el enunciado no los pide.

## 1.8 Cobertura del enunciado (verificación de alineación)

Cada punto que pide el cliente en la guía tiene al menos un requerimiento que lo cubre:

| Requerimiento del enunciado | Cubierto por |
|-----------------------------|--------------|
| Registrar nuevos destinos turísticos | RF-06 |
| Modificar información de destinos | RF-07 |
| Eliminar destinos existentes | RF-08 |
| Listar destinos disponibles | RF-09 |
| Crear paquetes combinando múltiples destinos | RF-10 |
| Definir fechas y costos asociados | RF-11 |
| Consultar disponibilidad de paquetes | RF-13 |
| Calcular costos en base a destinos seleccionados | RF-12, RN-05, RN-08 |
| Permitir a los usuarios registrarse y autenticarse | RF-01, RF-02 |
| Realizar reservas de paquetes turísticos | RF-17 |
| Almacenar reservas en una base de datos | RF-18, RNF-09 |
| Consultar historial de reservas | RF-19 |
| Implementar autenticación de usuarios | RF-02, RF-04, RNF-01, RNF-02, RNF-05 |
| Validar datos ingresados por el usuario | RF-23, RNF-06, RNF-08 |
| Proteger credenciales y datos sensibles | RNF-01 a RNF-07 |

**Resultado:** los 15 puntos del enunciado están cubiertos (100 %).

## 1.9 Matriz Problema → Requerimientos

| Problema | Requerimientos que lo resuelven | Cómo lo resuelven |
|----------|--------------------------------|-------------------|
| **P1** Falta de control de destinos | RF-06, RF-07, RF-08, RF-09, RNF-09 | CRUD centralizado de destinos, guardado de forma persistente y con integridad referencial. |
| **P2** Gestión de paquetes difícil | RF-10 a RF-16, RN-03, RN-05 | Paquetes armados a partir de destinos registrados, con cálculo automático del costo y control de fechas y cupos. |
| **P3** Registro y seguimiento de reservas | RF-17 a RF-21, RF-24, RN-01, RN-04, RN-07, RN-08, RNF-09 | Reservas guardadas en MySQL, con historial, estados y control de cupos para no vender de más. |
| **P4** Riesgo en datos sensibles | RF-01 a RF-05, RF-19, RF-20, RF-23, RF-24, RNF-01 a RNF-07 | Autenticación con hash y salt, control de acceso por rol, consultas parametrizadas, credenciales fuera del código y validación de entradas. |
| **P5** Procesos manuales ineficientes | RF-09, RF-12, RF-13, RF-17, RF-21, RF-22, RNF-08, RNF-10 a RNF-14 | Automatización de listados, cálculo de costos, disponibilidad y reservas desde un único sistema estable y mantenible. |

**Conclusión:** ningún problema queda sin cubrir, y cada requerimiento tiene al menos un problema de origen. Es decir, no hay requerimientos "sueltos" que no respondan a una necesidad del cliente.

## 1.10 Resumen

| Tipo | Alta | Media | Baja | Total |
|------|------|-------|------|-------|
| Funcionales | 18 | 5 | 1 | **24** |
| No funcionales | 7 | 7 | 0 | **14** |
| Reglas de negocio | — | — | — | **8** |
