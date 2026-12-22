# 2. Modelado de la Solución — Sistema "Viajes Aventura"

> Criterios de la rúbrica cubiertos: 4.1.2.G.5 (BPMN), 4.1.2.G.6 (casos de uso), 4.1.2.G.7 (diagrama de clases) y 4.1.2.I.8 (trazabilidad).
> Los diagramas UML están en `informe/diagramas/` (archivos `.drawio`, que se abren y exportan a PNG en draw.io / diagrams.net). El BPMN está en `informe/diagramas/bizagi/` (archivo `.bpm` de Bizagi Modeler y su PNG).

---

## 2.1 Diagrama de casos de uso

### Actores

| Actor | Tipo | Descripción |
|-------|------|-------------|
| **Usuario** | Abstracto | Generalización de Cliente y Administrador: agrupa lo que ambos pueden hacer (iniciar y cerrar sesión, consultar disponibilidad). |
| **Visitante** | Principal | Persona que todavía no tiene cuenta; su única acción es registrarse como cliente. |
| **Cliente** | Principal | Hereda de Usuario. Consulta paquetes, hace reservas y revisa su historial. |
| **Administrador** | Principal | Hereda de Usuario. Gestiona destinos, paquetes, reservas y otros administradores. |

### Catálogo de casos de uso

| ID | Caso de uso | Actor(es) | Relaciones | RF que cubre |
|----|-------------|-----------|------------|--------------|
| CU-01 | Registrarse como cliente | Visitante | — | RF-01, RF-23 |
| CU-02 | Iniciar sesión | Usuario | — | RF-02, RF-04 |
| CU-03 | Cerrar sesión | Usuario | — | RF-03 |
| CU-04 | Registrar administrador | Administrador | — | RF-05 |
| CU-05 | Registrar destino | Administrador | — | RF-06 |
| CU-06 | Modificar destino | Administrador | — | RF-07 |
| CU-07 | Eliminar destino | Administrador | — | RF-08 |
| CU-08 | Listar destinos | Administrador | — | RF-09 |
| CU-09 | Crear paquete | Administrador | «include» CU-10 | RF-10, RF-11 |
| CU-10 | Calcular costo del paquete | (sistema) | incluido por CU-09 y CU-11 | RF-12 |
| CU-11 | Modificar paquete | Administrador | «include» CU-10 | RF-15 |
| CU-12 | Eliminar paquete | Administrador | — | RF-16 |
| CU-13 | Listar paquetes | Administrador | — | RF-14 |
| CU-14 | Consultar disponibilidad de paquetes | Usuario | incluido por CU-15 | RF-13 |
| CU-15 | Realizar reserva | Cliente | «include» CU-14 | RF-17, RF-18 |
| CU-16 | Consultar historial de reservas | Cliente | extendido por CU-17 y CU-18 | RF-19 |
| CU-17 | Exportar historial a JSON | Cliente | «extend» CU-16 | RF-22 |
| CU-18 | Solicitar cancelación de reserva | Cliente | «extend» CU-16 | RF-20 |
| CU-19 | Listar todas las reservas | Administrador | — | RF-21 |
| CU-20 | Resolver solicitud de cancelación | Administrador | — | RF-24 |

**Decisiones de modelado:**
- **Iniciar sesión no se modela como «include»** de cada caso de uso, sino como **precondición**: es la práctica recomendada en UML, porque el login ocurre una vez por sesión y no cada vez que se ejecuta una acción.
- **RF-23 (validar datos)** es transversal: no se dibuja como caso de uso propio, sino que forma parte del flujo de todos los casos de uso donde el usuario ingresa datos.
- **«include»** se usa cuando un caso de uso *siempre* ejecuta a otro (crear un paquete siempre calcula su costo). **«extend»** se usa cuando el comportamiento es *opcional* (al ver el historial, el cliente *puede* exportarlo o solicitar la cancelación de una reserva).
- **La cancelación se divide en dos casos de uso** (RN-07): el cliente *solicita* (CU-18) y el administrador *resuelve* aprobando o rechazando (CU-20). Así una operación que afecta cupos y dinero requiere la decisión de un rol con más permisos.

### Especificación de los casos de uso principales

#### CU-02 Iniciar sesión
| Campo | Detalle |
|-------|---------|
| Actor | Usuario (Cliente o Administrador) |
| Precondición | El usuario está registrado. |
| Flujo básico | 1. El usuario elige "Iniciar sesión". 2. Ingresa correo y contraseña (la contraseña no se muestra). 3. El sistema busca el correo en la BD. 4. El sistema calcula el hash de la contraseña con el salt guardado y lo compara con el hash almacenado. 5. Si coincide, muestra el menú según el rol (Cliente o Administrador). |
| Flujo alternativo | 3a/4a. El correo no existe o la contraseña no coincide: se muestra "Correo o contraseña incorrectos" y se suma un intento fallido. 4b. Al tercer intento fallido se bloquea el inicio de sesión (RNF-02). |
| Postcondición | El usuario queda autenticado con su rol. |

#### CU-09 Crear paquete
| Campo | Detalle |
|-------|---------|
| Actor | Administrador |
| Precondición | El administrador inició sesión y existe al menos un destino registrado. |
| Flujo básico | 1. El administrador elige "Crear paquete". 2. Ingresa nombre, descripción, fecha de inicio, fecha de término y cupos. 3. El sistema valida los datos (RN-03, cupos > 0). 4. El sistema lista los destinos disponibles. 5. El administrador selecciona uno o más destinos. 6. El sistema calcula el costo y lo muestra (CU-10). 7. El sistema guarda el paquete y sus destinos en una sola transacción. |
| Flujo alternativo | 3a. Datos inválidos: se informa el error y se vuelven a pedir. 5a. No se seleccionó ningún destino: el sistema no permite continuar. 7a. Error en la BD: se deshace la transacción y se informa. |
| Postcondición | El paquete queda guardado y disponible para reservas. |

#### CU-15 Realizar reserva
| Campo | Detalle |
|-------|---------|
| Actor | Cliente |
| Precondición | El cliente inició sesión. |
| Flujo básico | 1. El cliente elige "Reservar paquete". 2. El sistema muestra los paquetes disponibles (CU-14). 3. El cliente selecciona un paquete e ingresa la cantidad de pasajeros. 4. El sistema verifica que haya cupos suficientes (RN-01). 5. El sistema calcula el subtotal, el IVA y el total (RN-05, RN-08) y los muestra desglosados. 6. El cliente confirma. 7. El sistema guarda la reserva y descuenta los cupos en una sola transacción (RNF-09). 8. Muestra el número de la reserva. |
| Flujo alternativo | 2a. No hay paquetes disponibles: se informa y termina. 4a. No hay cupos suficientes: se informa y se vuelve al paso 3. 6a. El cliente no confirma: no se guarda nada. 7a. Error en la BD: se deshace la transacción (rollback) y se informa. |
| Postcondición | La reserva queda guardada con estado "CONFIRMADA" y los cupos del paquete se reducen. |

---

## 2.2 Diagrama de clases

### Clases del dominio (capa `model/`)

Siguiendo el estilo visto en clases, todos los atributos son **privados** (`__atributo`, signo `-` en UML) y se accede a ellos con getters y setters (`getNombre()`, `setNombre()`), que aparecen completos en el diagrama. El primer método de cada clase es su **constructor** (en Python, `__init__`).

| Clase | Atributos | Métodos principales | Principio POO |
|-------|-----------|---------------------|---------------|
| **Usuario** *(abstracta)* | -id, -nombre, -apellido, -correo, -passwordHash, -salt | +Usuario(...), getters/setters, +getRol() *(abstracto)* | **Abstracción**: no se puede crear un "Usuario" genérico. |
| **Cliente** | -telefono | +getRol() → "CLIENTE" | **Herencia** de Usuario, **polimorfismo** en getRol(). |
| **Administrador** | — | +getRol() → "ADMIN" | **Herencia** de Usuario, **polimorfismo** en getRol(). |
| **Destino** | -id, -nombre, -pais, -ciudad, -descripcion, -costoBase | +Destino(...), getters/setters | **Encapsulamiento**: el setter de costoBase rechaza valores negativos. |
| **PaqueteTuristico** | -id, -nombre, -descripcion, -fechaInicio, -fechaFin, -cupos, -destinos: list[Destino] | +agregarDestino(d), +quitarDestino(d), +calcularCosto(): float, +hayCupos(n): bool, +estaDisponible(): bool, +descontarCupos(n), +devolverCupos(n) | **Encapsulamiento**: los cupos solo cambian a través de métodos que impiden valores negativos. |
| **Reserva** | -id, -cliente: Cliente, -paquete: PaqueteTuristico, -fechaReserva, -cantidadPasajeros, -total, -estado | +calcularSubtotal(): float, +calcularIva(): float, +calcularTotal(): float, +solicitarCancelacion(), +cancelar(), +rechazarCancelacion() | **Encapsulamiento**: el estado cambia solo con esos métodos, que respetan las transiciones válidas (RN-07): Confirmada → Cancelación solicitada → Cancelada o de vuelta a Confirmada. |

### Relaciones

| Relación (verbo) | Tipo | Multiplicidad | Justificación |
|------------------|------|---------------|---------------|
| Cliente → Usuario | Herencia (generalización) | — | Cliente *es un* Usuario. |
| Administrador → Usuario | Herencia (generalización) | — | Administrador *es un* Usuario. |
| PaqueteTuristico ◇— Destino (*incluye*) | **Agregación** | 1..\* destinos en 0..\* paquetes | Un paquete se arma con destinos, pero un destino **existe por sí solo** aunque se elimine el paquete (por eso es agregación y no composición). |
| Cliente *realiza* Reserva | Asociación | 1 cliente : 0..\* reservas | Un cliente puede tener muchas reservas; cada reserva es de un solo cliente. |
| Reserva *corresponde a* PaqueteTuristico | Asociación | 1 paquete : 0..\* reservas | Un paquete puede reservarse muchas veces. |

### Clases de soporte

| Clase | Capa | Responsabilidad |
|-------|------|-----------------|
| **Seguridad** | `model/` | +generarSalt(), +hashearPassword(clave, salt), +verificarPassword(clave, hash, salt), +validarFortaleza(clave). Centraliza todo lo relacionado con contraseñas. |
| **Validador** | `model/` | +validarTexto(), +validarCorreo(), +validarTelefono(), +validarEntero(), +validarDecimal(), +validarFecha(). Implementa RF-23. Cada método devuelve el dato limpio y convertido, o `None` si es inválido. |
| **ConexionBDD** | `model/` | Abre la conexión a MySQL leyendo las credenciales desde el archivo `.env` (RNF-04). |
| **ExportadorController** | `controller/` | Convierte el historial de un cliente en un archivo JSON sin datos sensibles (RF-22). |
| **UsuarioController, DestinoController, PaqueteController, ReservaController** | `controller/` | Operaciones CRUD con la BD. Reciben y devuelven objetos del modelo (no imprimen nada), igual que en el código de clases. |
| **MenuAcceso, MenuAdmin, MenuCliente, MenuDestinos, MenuPaquetes, MenuReservas** | `view/` | Menús de consola: piden datos, llaman a los controladores y muestran resultados. |
| **Consola** | `view/` | Funciones de apoyo de la vista (+pedirTexto(), +pedirCorreo(), +pedirTelefono(), +pedirEntero(), +pedirDecimal(), +pedirFecha(), +pedirClaveNueva(), +confirmar()). Piden un dato y lo vuelven a pedir hasta que `Validador` lo acepte, así ningún menú repite ese bucle. |

---

## 2.3 Modelo de datos (MySQL)

| Tabla | Columnas | Claves y restricciones |
|-------|----------|------------------------|
| **usuarios** | id_usuario, nombre, apellido, correo, password_hash, salt, rol, fecha_registro | PK id_usuario · **UNIQUE correo** (RN-06) · rol ENUM('CLIENTE','ADMIN') |
| **clientes** | id_usuario, telefono | PK y FK id_usuario → usuarios ON DELETE CASCADE (relación 1 a 0..1) |
| **destinos** | id_destino, nombre, pais, ciudad, descripcion, costo_base | PK id_destino · CHECK costo_base >= 0 |
| **paquetes** | id_paquete, nombre, descripcion, fecha_inicio, fecha_fin, cupos | PK id_paquete · CHECK cupos >= 0 (RN-01) · CHECK fecha_fin >= fecha_inicio (RN-03) |
| **paquete_destino** | id_paquete, id_destino | PK compuesta · FK id_paquete ON DELETE CASCADE · **FK id_destino ON DELETE RESTRICT** (RN-02) |
| **reservas** | id_reserva, id_cliente, id_paquete, fecha_reserva, cantidad_pasajeros, total, estado | PK id_reserva · **FK id_cliente → clientes** ON DELETE RESTRICT · **FK id_paquete ON DELETE RESTRICT** (RN-04) · estado ENUM('CONFIRMADA','CANCELACION_SOLICITADA','CANCELADA') |

**Decisiones:**
- **Herencia en la BD:** los datos comunes de Cliente y Administrador van en `usuarios` (el login busca en un solo lugar, con la columna `rol`) y lo propio del cliente va en la subtabla `clientes` (patrón *tabla por subclase*). Así `reservas` apunta a `clientes` y **la BD garantiza que solo un cliente puede tener reservas**, no solo el código. Administrador no necesita subtabla porque no tiene atributos propios. Registrar un cliente son 2 INSERT dentro de una misma transacción (RNF-09).
- **Relación muchos a muchos:** paquete ↔ destino se resuelve con la tabla intermedia `paquete_destino`.
- **Las reglas de negocio se refuerzan en la BD** (CHECK, UNIQUE, RESTRICT), además de en el código. Si el programa fallara, la BD igual impide datos inválidos.
- **El costo del paquete no se guarda**, se calcula (`calcularCosto()`), así nunca queda desactualizado si cambia el costo de un destino. El **total de la reserva sí se guarda**, porque es el precio que pagó el cliente en ese momento, con IVA incluido (RN-08). El subtotal y el IVA no se guardan: se muestran al reservar.

---

## 2.4 Proceso de negocio (BPMN)

El proceso completo del sistema se modela en **un solo diagrama BPMN**, hecho en **Bizagi Modeler**:

- Archivo editable: `informe/diagramas/bizagi/BPMN-Viajes-Aventura-v8.bpm`
- Imagen para el informe: `informe/diagramas/bizagi/BPMN-Viajes-Aventura-v8.png`

La versión base la hizo una integrante del equipo. Sobre ella se aplicaron las correcciones documentadas en `GUIA_CAMBIOS_BPMN.md` (v7) y `GUIA_CAMBIOS_BPMN_v8.md` (v8). Bizagi valida la versión 8 **sin errores ni advertencias**.

### Estructura

- **Pool:** *Viajes Aventura - Gestión, reserva y cancelación*.
- **Carriles (lanes):**

  | Carril | Responsabilidad |
  |--------|-----------------|
  | **Usuario** | Acciones de la persona antes de que el sistema sepa su rol: registrarse e iniciar sesión. |
  | **Cliente** | Consultar paquetes, reservar, revisar su historial y solicitar cancelaciones. |
  | **Sistema** | Lo que hace el programa: validar, calcular, guardar y consultar la BD. |
  | **Administrador** | Gestionar destinos, paquetes y administradores, y resolver solicitudes de cancelación. |

- **Almacenes de datos:** *BD Viajes Aventura*, conectada a cada tarea que lee o escribe en MySQL.
- **Objetos de datos:** *Reserva* y *Solicitud de cancelación*.

### Grupos del proceso

**1. Acceso al sistema**
1. ⭘ Inicio único: *Usuario quiere usar el sistema*.
2. ◇ *¿Tiene cuenta?*
3. Si **no** tiene cuenta, se registra:
   1. *Registrarse* (nombre, apellido, correo, teléfono y contraseña).
   2. El sistema valida los datos con ◇ *¿Datos válidos?* (RF-23).
   3. ◇ *¿Correo ya registrado?* (RN-06).
   4. Si todo está bien, *Guardar cliente con contraseña protegida* (RNF-01). Si no, vuelve a *Registrarse*.
4. *Iniciar sesión* → *Validar credenciales* → ◇ *¿Credenciales válidas?*
   - Si **no** son válidas: ◇ *¿Menos de 3 intentos fallidos?* Sí → reintenta; No → ⭘ fin *Acceso bloqueado* (RNF-02).
5. ◇ *¿Rol?* deriva al menú del **Administrador** o al del **Cliente** (RF-04).

**2. Gestión del catálogo** (Administrador)
- ◇ *¿Qué desea gestionar?* tiene cuatro salidas: Destinos, Paquetes, Administradores y Cancelaciones.
- **Destinos y paquetes:**
  - *Registrar o modificar*: el administrador ingresa los datos, el sistema los valida y los guarda.
  - *Listar*.
  - *Eliminar*: el sistema revisa la regla de integridad (◇ *¿Destino incluido en algún paquete?* RN-02, ◇ *¿Paquete con reservas?* RN-04) y el administrador confirma (◇ *¿Confirma la eliminación?*, RNF-12). Puede terminar en *Eliminación rechazada*, *Eliminación cancelada* o *Destino/Paquete eliminado*.
- **Administradores:** *Ingresar datos del nuevo administrador* → ◇ *¿Datos válidos y correo disponible?* → *Guardar administrador con contraseña protegida* (RF-05).

**3. Consulta y reserva de paquete** (Cliente)
1. ◇ *¿Qué desea hacer?* tiene tres salidas: ver o reservar paquetes, ver el historial, o salir (⭘ *Sesión cerrada*, RF-03).
2. *Consultar paquetes* → el sistema lista los paquetes con costo y cupos → ◇ *¿Desea reservar?*
3. *Elegir paquete y cantidad de personas* → *Verificar destinos asociados y cupos disponibles* → ◇ *¿Tiene destinos y cupos suficientes?* (RN-01). Los cupos se revisan **antes** de mostrar el total.
4. *Calcular costo de la reserva*, con el IVA incluido (RN-05, RN-08) → *Revisar costo y confirmar reserva* → ◇ *¿Confirma la reserva?*
5. *Registrar reserva y descontar cupos*, en una sola transacción (RNF-09) → ⭘ *Reserva registrada*.

**4. Historial y cancelación de reserva**
1. *Consultar historial de reservas* → el sistema obtiene **solo** las reservas de ese cliente (RF-19).
2. ◇ *¿Solicita cancelación?* Si dice sí, *Cambiar estado a cancelación solicitada* (RF-20) → ⭘ *Solicitud enviada*.
3. Por el lado del administrador: *Listar solicitudes pendientes* → *Revisar solicitud de cancelación* → ◇ *¿Aprueba la cancelación?* (RF-24, RN-07).
   - Si la **aprueba**: *Cancelar reserva y liberar cupos* → ⭘ *Reserva cancelada*.
   - Si la **rechaza**: *Rechazar solicitud* → ⭘ *Reserva sigue confirmada*.

### Convenciones BPMN aplicadas

- **Un solo evento de inicio por proceso**, y un evento de fin en cada camino, nombrado como estado (*Reserva registrada*, *Acceso bloqueado*).
- **Tareas** nombradas con verbo en infinitivo más objeto (*Validar credenciales*).
- **Compuertas:**
  - Son exclusivas, se muestran con la X y se nombran como pregunta, con todas sus salidas etiquetadas.
  - Los reintentos vuelven por una **compuerta de unión**, nunca directo a una tarea.
- **Cada actividad va en el carril de quien la ejecuta.** Lo que decide una persona va en su carril, y lo que calcula o guarda el programa va en *Sistema*.
- **Los nombres no mencionan tecnología** (no dicen "bcrypt" ni "MySQL"). El BPMN describe el negocio, no la implementación.

---

## 2.5 Matriz de trazabilidad

Permite seguir cada requerimiento desde el problema del cliente hasta el código.

| RF | Problema | Caso de uso | Proceso BPMN | Clase / método | Tabla BD | Módulo de código |
|----|----------|-------------|--------------|----------------|----------|------------------|
| RF-01 Registrar cliente | P3, P4 | CU-01 | Acceso al sistema (registro) | Cliente, Seguridad.hashearPassword() | usuarios, clientes | UsuarioController, MenuAcceso |
| RF-02 Iniciar sesión | P4 | CU-02 | Acceso al sistema (login y bloqueo) | Seguridad.verificarPassword() | usuarios | UsuarioController, MenuAcceso |
| RF-03 Cerrar sesión | P4 | CU-03 | Consulta y reserva (Salir → Sesión cerrada) | — | — | MenuAdmin, MenuCliente |
| RF-04 Acceso por rol | P4 | CU-02 | Acceso al sistema (◇ ¿Rol?) | Usuario.getRol() (polimorfismo) | usuarios.rol | MenuAcceso |
| RF-05 Registrar admin | P4 | CU-04 | Gestión del catálogo (Administradores) | Administrador | usuarios | UsuarioController, MenuAdmin |
| RF-06 Registrar destino | P1, P5 | CU-05 | Gestión del catálogo (registrar destino) | Destino | destinos | DestinoController, MenuAdmin |
| RF-07 Modificar destino | P1 | CU-06 | Gestión del catálogo (modificar destino) | Destino | destinos | DestinoController, MenuAdmin |
| RF-08 Eliminar destino | P1 | CU-07 | Gestión del catálogo (eliminar destino) | Destino | destinos (RESTRICT) | DestinoController, MenuAdmin |
| RF-09 Listar destinos | P1, P5 | CU-08 | Gestión del catálogo (listar destinos) | Destino | destinos | DestinoController, MenuAdmin |
| RF-10 Crear paquete | P2, P5 | CU-09 | Gestión del catálogo (registrar paquete) | PaqueteTuristico.agregarDestino() | paquetes, paquete_destino | PaqueteController, MenuAdmin |
| RF-11 Fechas, cupos y costos | P2 | CU-09 | Gestión del catálogo (validar datos del paquete) | PaqueteTuristico | paquetes | PaqueteController, Validador |
| RF-12 Calcular costo | P2, P5 | CU-10 | Consulta y reserva (calcular costo) | PaqueteTuristico.calcularCosto() | (calculado) | PaqueteTuristico |
| RF-13 Consultar disponibilidad | P2, P3 | CU-14 | Consulta y reserva (verificar cupos) | PaqueteTuristico.estaDisponible() | paquetes | PaqueteController, MenuCliente |
| RF-14 Listar paquetes | P2 | CU-13 | Gestión del catálogo (listar paquetes) | PaqueteTuristico | paquetes, paquete_destino | PaqueteController, MenuAdmin |
| RF-15 Modificar paquete | P2 | CU-11 | Gestión del catálogo (modificar paquete) | PaqueteTuristico | paquetes, paquete_destino | PaqueteController, MenuAdmin |
| RF-16 Eliminar paquete | P2 | CU-12 | Gestión del catálogo (eliminar paquete) | PaqueteTuristico | paquetes (RESTRICT) | PaqueteController, MenuAdmin |
| RF-17 Realizar reserva | P3, P5 | CU-15 | Consulta y reserva | Reserva.calcularSubtotal(), calcularIva() y calcularTotal(), PaqueteTuristico.descontarCupos() | reservas, paquetes | ReservaController, MenuCliente |
| RF-18 Almacenar reservas | P3 | CU-15 | Consulta y reserva (registrar reserva) | Reserva | reservas | ReservaController |
| RF-19 Historial de reservas | P3, P4 | CU-16 | Historial y cancelación (obtener historial) | Reserva | reservas | ReservaController, MenuCliente |
| RF-20 Solicitar cancelación | P3, P4 | CU-18 | Historial y cancelación (solicitar) | Reserva.solicitarCancelacion() | reservas | ReservaController, MenuCliente |
| RF-21 Listar todas las reservas | P3, P5 | CU-19 | — | Reserva | reservas | ReservaController, MenuReservas |
| RF-24 Resolver solicitud de cancelación | P3, P4 | CU-20 | Historial y cancelación (aprobar o rechazar) | Reserva.cancelar(), Reserva.rechazarCancelacion(), PaqueteTuristico.devolverCupos() | reservas, paquetes | ReservaController, MenuReservas |
| RF-22 Exportar a JSON | P5 | CU-17 | — | Reserva | reservas | ExportadorController, MenuCliente |
| RF-23 Validar datos | P4, P5 | Todos los CU con ingreso de datos | Compuertas de validación (acceso y catálogo) | Validador, Seguridad.validarFortaleza() | (CHECK en BD) | Validador |

**Resultado:** los 24 RF tienen al menos un caso de uso, una clase y una tabla o módulo que los implementa. Ningún elemento de los diagramas queda sin un requerimiento que lo justifique. RF-21 (listar todas las reservas) y RF-22 (exportar a JSON) no aparecen en el BPMN porque son consultas puntuales del menú y no cambian el estado del proceso.
