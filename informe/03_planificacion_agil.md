# 3. Planificación Ágil — Sistema "Viajes Aventura"

> Criterios de la rúbrica cubiertos: 4.1.3 (roles, Product Backlog, Sprint Backlog) y 4.1.3.I.12 (tiempos y entregables).
> Marco de trabajo: **Scrum**, adaptado a un equipo de 3 estudiantes y a un plazo de 2 semanas: desde la orientación del proyecto (**miércoles 9 de diciembre**) hasta la entrega del informe (**martes 22 de diciembre**).

---

## 3.1 Por qué Scrum

- **El plazo es corto y fijo** (2 semanas). Scrum divide el trabajo en iteraciones cortas (*sprints*), cada una con un entregable que funciona. Así, si algo se atrasa, lo que queda sin hacer son las historias de menor prioridad, no las críticas.
- **Los requerimientos ya están priorizados** (Alta, Media, Baja en la Fase 1). Esa prioridad se traslada directo al orden del Product Backlog.
- **El enunciado pide un Líder de Proyecto** que coordine, haga seguimiento y se comunique con el docente. Ese papel calza con el del *Scrum Master*.

## 3.2 Roles y responsabilidades

| Rol Scrum | Quién | Responsabilidades |
|-----------|-------|-------------------|
| **Líder de Proyecto / Scrum Master** | Karen Bejarano | Coordina las actividades del equipo; organiza y modera las reuniones (planificación, seguimiento diario, revisión y retrospectiva); supervisa que las tareas se cumplan a tiempo; elimina bloqueos; **mantiene la comunicación con el docente**; administra el repositorio de GitHub y la integración de las ramas. |
| **Product Owner** | Franchesca Calzadilla | Representa a la empresa "Viajes Aventura": mantiene y ordena el Product Backlog; decide qué entra en cada sprint; revisa que cada historia cumpla su criterio de aceptación antes de darla por terminada; es responsable del informe técnico. |
| **Equipo de desarrollo** | Karen Bejarano, Franchesca Calzadilla y Eslaen Martorell | Estiman las historias, programan, prueban y documentan. Además, cada uno tiene un **foco técnico**: Karen, integración y control de versiones; Franchesca, documentación y pruebas de aceptación; Eslaen, base de datos y seguridad. |
| **Interesado (stakeholder)** | Docente | Actúa como cliente: aclara dudas del enunciado y recibe los entregables. |

**Nota sobre la forma de trabajo del equipo:** el equipo acordó que **cada integrante desarrolla la solución completa** y luego se elige o combina la mejor versión. Por eso, en el Sprint Backlog, el "responsable" de una tarea es quien **revisa, compara e integra** esa parte en la versión final, no el único que la programa.

## 3.3 Ceremonias

| Ceremonia | Cuándo | Duración | Para qué |
|-----------|--------|----------|----------|
| **Sprint Planning** | Primer día de cada sprint | 30 min | Elegir las historias del sprint y dividirlas en tareas con responsable y estimación. |
| **Daily** | Todos los días, por WhatsApp o Discord | 15 min | Cada integrante responde: ¿qué hice?, ¿qué haré?, ¿qué me bloquea? |
| **Sprint Review** | Último día del sprint | 30 min | Mostrar lo terminado funcionando y revisar los criterios de aceptación. |
| **Retrospectiva** | Después de la revisión | 15 min | Acordar una mejora concreta para el sprint siguiente. |

**Herramientas:**
- **Tablero:** Trello, o GitHub Projects, con las columnas *Product Backlog → Por hacer (sprint) → En progreso → En revisión → Terminado*.
- **Código y documentación:** el repositorio de GitHub del equipo.

## 3.4 Definición de Terminado (*Definition of Done*)

Una historia está **terminada** solo si cumple todo esto:

1. Cumple el **criterio de aceptación** del requerimiento que implementa (Fase 1).
2. El código respeta el **diagrama de clases** y la estructura MVC (RNF-13).
3. Usa **consultas parametrizadas** y maneja los errores con `try/except` sin cerrar el programa (RNF-03, RNF-08).
4. Se **probó a mano** con un caso válido y al menos un caso inválido.
5. Si se usó IA, quedó anotado **qué se aceptó, qué se cambió y por qué** (para la sección de análisis de IA del informe).
6. Está subida al repositorio y otro integrante la **revisó**.

---

## 3.5 Product Backlog

### Criterios

- **Formato:** historias de usuario con la forma *"Como [rol], quiero [acción], para [beneficio]"*.
  - Las **historias técnicas (HT)** son trabajo que ningún usuario pide directamente, pero que las historias necesitan (por ejemplo, crear la base de datos).
  - Los ítems **DOC** son los entregables de documentación.
- **Prioridad:** se hereda de los requerimientos y se expresa en **MoSCoW**:
  - Alta → **Must** (imprescindible).
  - Media → **Should** (importante).
  - Baja → **Could** (deseable).
- **Estimación:** en **puntos de historia** (escala de Fibonacci: 1, 2, 3, 5, 8). Un punto equivale aproximadamente a una hora de trabajo de una persona. Las historias que tocan varias tablas o reglas de negocio valen más.
- **Orden:** prioridad primero y, dentro de la misma prioridad, dependencias. Por ejemplo, no se puede reservar sin paquetes, ni crear paquetes sin destinos.

### Historias de usuario

| ID | Historia de usuario | Requerimientos | Prioridad | Puntos | Sprint |
|----|---------------------|----------------|-----------|--------|--------|
| **HT-01** | Como equipo, quiero crear la base de datos con todas sus tablas y restricciones, para guardar la información de forma persistente. | MER (2.3), RN-01, RN-06 | Must | 3 | 2 |
| **HT-02** | Como equipo, quiero una conexión a MySQL con las credenciales en un archivo `.env` y consultas parametrizadas, para que el acceso a datos sea seguro. | RNF-03, RNF-04, RNF-08 | Must | 3 | 2 |
| **HT-03** | Como equipo, quiero una clase `Validador` reutilizable, para validar todos los datos ingresados de la misma forma. | RF-23, RNF-06 | Must | 3 | 2 |
| **HU-01** | Como visitante, quiero registrarme como cliente, para poder reservar paquetes. | RF-01, RNF-01, RNF-05, RNF-06 | Must | 5 | 2 |
| **HU-02** | Como usuario, quiero iniciar sesión con mi correo y contraseña, para acceder a mis opciones. | RF-02, RNF-01, RNF-02, RNF-05 | Must | 5 | 2 |
| **HU-03** | Como usuario, quiero ver solo las opciones de mi rol, para no acceder a funciones que no me corresponden. | RF-04 | Must | 3 | 2 |
| **HU-04** | Como usuario, quiero cerrar sesión, para que nadie más use mi cuenta. | RF-03 | Should | 1 | 2 |
| **HU-06** | Como administrador, quiero registrar destinos, para tener un catálogo con el cual armar paquetes. | RF-06 | Must | 3 | 2 |
| **HU-07** | Como administrador, quiero modificar un destino, para corregir o actualizar su información. | RF-07 | Must | 2 | 2 |
| **HU-08** | Como administrador, quiero eliminar un destino que no esté en ningún paquete, para mantener el catálogo al día. | RF-08, RN-02, RNF-12 | Must | 3 | 2 |
| **HU-09** | Como administrador, quiero listar los destinos, para revisar el catálogo. | RF-09 | Must | 1 | 2 |
| **HU-05** | Como administrador, quiero registrar a otro administrador, para delegar la gestión del sistema. | RF-05 | Should | 2 | 3 |
| **HU-10** | Como administrador, quiero crear un paquete combinando destinos, fechas y cupos, para ofrecerlo a los clientes con su costo calculado automáticamente. | RF-10, RF-11, RF-12, RN-03, RN-05 | Must | 8 | 3 |
| **HU-11** | Como administrador, quiero modificar un paquete y sus destinos, para ajustar la oferta. | RF-15 | Must | 5 | 3 |
| **HU-12** | Como administrador, quiero eliminar un paquete sin reservas, para retirar ofertas que ya no se venden. | RF-16, RN-04, RNF-12 | Must | 3 | 3 |
| **HU-13** | Como administrador, quiero listar los paquetes con sus destinos, fechas, cupos y costo, para controlar la oferta. | RF-14 | Must | 2 | 3 |
| **HU-14** | Como usuario, quiero consultar los paquetes disponibles, para saber cuáles tienen cupos y fechas vigentes. | RF-13 | Must | 3 | 3 |
| **HU-15** | Como cliente, quiero reservar un paquete indicando la cantidad de pasajeros, para asegurar mi viaje. | RF-17, RF-18, RN-01, RN-05, RN-08, RNF-09 | Must | 8 | 3 |
| **HU-16** | Como cliente, quiero ver el historial de mis reservas, para hacer seguimiento de mis viajes. | RF-19, RNF-07 | Must | 3 | 3 |
| **HU-17** | Como cliente, quiero solicitar la cancelación de una de mis reservas, para no viajar si cambian mis planes. | RF-20, RN-07 | Should | 3 | 4 |
| **HU-18** | Como administrador, quiero aprobar o rechazar las solicitudes de cancelación, para liberar cupos solo cuando corresponde. | RF-24, RN-07, RNF-09 | Should | 5 | 4 |
| **HU-19** | Como administrador, quiero listar todas las reservas, para controlar las ventas. | RF-21 | Should | 2 | 4 |
| **HU-20** | Como cliente, quiero exportar mi historial a JSON, para guardarlo o compartirlo. | RF-22 | Could | 2 | 4 |
| **HT-04** | Como equipo, quiero probar el sistema completo contra los criterios de aceptación y los RNF, para entregar una versión confiable. | RNF-01 a RNF-14 | Must | 3 | 4 |
| **DOC-01** | Como equipo, queremos documentar los requerimientos, para acordar qué se construye. | Fase 1 | Must | 5 | 1 |
| **DOC-02** | Como equipo, queremos modelar la solución con UML y BPMN, para diseñar antes de programar. | Fase 2 | Must | 8 | 1 |
| **DOC-03** | Como equipo, queremos planificar el proyecto con Scrum, para organizar el trabajo en el plazo. | Fase 3 | Must | 3 | 1 |
| **DOC-04** | Como equipo, queremos cerrar el informe técnico con la justificación técnica y el análisis del uso de IA, para entregarlo y preparar la defensa. | Informe final | Must | 5 | 4 |
| | | | **Total** | **102** | |

**Cobertura:** los 24 RF quedan cubiertos por al menos una historia. RF-23 se implementa como historia técnica (HT-03) porque es transversal a todas las demás. Los RNF se incorporan a través de HT-02, HT-04 y la Definición de Terminado.

---

## 3.6 Sprints

### Capacidad del equipo

- 3 integrantes × ~3,5 horas al día ≈ **10–11 puntos por día**.
- Los sprints se ajustan a esa capacidad. El último sprint queda más liviano para dejar margen a las correcciones y a preparar la defensa.

| Sprint | Fechas (plan original) | Objetivo del sprint | Puntos | Estado |
|--------|-------------------------|---------------------|--------|------------------|
| **Sprint 1** | mié 9 – dom 13 dic | **Análisis y diseño:** requerimientos, modelado y planificación aprobados por el equipo. | 16 | ✅ Terminado el 20 dic |
| **Sprint 2** | lun 14 – mié 16 dic | **Base segura y destinos:** BD creada, registro e inicio de sesión seguros, menús por rol y CRUD de destinos funcionando. | 32 | ✅ Terminado el 21 dic |
| **Sprint 3** | jue 17 – sáb 19 dic | **Paquetes y reservas:** CRUD de paquetes con cálculo de costo, consulta de disponibilidad, reservas e historial. | 34 | ✅ Terminado el 21 dic |
| **Sprint 4** | dom 20 – mar 22 dic | **Cancelación, pruebas y entrega:** flujo de cancelación en dos pasos, listados y exportación, pruebas finales e informe. | 20 | En curso: código terminado |
| | | | **102** | |

### Sprint Backlog — Sprint 1: Análisis y diseño (plan: 9–13 dic · real: 9–20 dic)

| Historia | Tarea | Responsable | Horas | Estado |
|----------|-------|-------------|-------|--------|
| DOC-01 | Analizar la problemática e identificar los problemas del cliente (P1–P5) | Eslaen | 1 | ✅ |
| DOC-01 | Redactar y priorizar los RF, RNF y reglas de negocio, con criterios de aceptación | Eslaen | 3 | ✅ |
| DOC-01 | Armar las matrices de cobertura (enunciado → RF y problema → RF) | Eslaen | 1 | ✅ |
| DOC-02 | Diagrama de casos de uso y especificación de los CU principales | Eslaen | 2 | ✅ |
| DOC-02 | Diagrama de clases | Eslaen | 2 | ✅ |
| DOC-02 | Modelo entidad-relación | Eslaen | 1 | ✅ |
| DOC-02 | BPMN único en Bizagi: versión base | Karen | 1 | ✅ |
| DOC-02 | BPMN: correcciones (versiones 7 y 8) y validación en Bizagi | Eslaen | 1 | ✅ |
| DOC-02 | Matriz de trazabilidad | Eslaen | 1 | ✅ |
| DOC-03 | Roles, Product Backlog, sprints y cronograma | Eslaen | 3 | ✅ |

**Entregable:** `informe/01_requerimientos.md`, `informe/02_modelado.md`, `informe/03_planificacion_agil.md` y la carpeta `informe/diagramas/`.

### Sprint Backlog — Sprint 2: Base segura y destinos (plan: 14–16 dic · replanificado: 20 dic · real: 20–21 dic)

| Historia | Tarea | Responsable | Horas | Estado |
|----------|-------|-------------|-------|--------|
| HT-01 | Escribir el script SQL (`database/viajes_aventura.sql`) a partir del MER, con PK, FK, UNIQUE y CHECK | Eslaen | 2 | ✅ |
| HT-01 | Cargar destinos de prueba y crear el primer administrador con `crear_admin.py` | Eslaen | 1 | ✅ |
| HT-02 | Función `ConexionBDD()` que lee las credenciales desde `.env`, y archivo `.env.example` | Eslaen | 1,5 | ✅ |
| HT-02 | Estructura de carpetas MVC y `.gitignore` (excluye `.env`) | Karen | 1,5 | ✅ |
| HT-03 | Clase `Validador` (texto, correo, teléfono, entero, decimal y fecha) y funciones de apoyo `view/Consola.py` | Franchesca | 3 | ✅ |
| HU-01 | Clases `Usuario` y `Cliente` (modelo) | Karen | 1 | ✅ |
| HU-01 | Clase `Seguridad`: hash con `pbkdf2_hmac` y *salt*, y validación de fortaleza de la contraseña | Eslaen | 2 | ✅ |
| HU-01 | `UsuarioController.registrarCliente()` en una transacción (`usuarios` + `clientes`) | Karen | 2 | ✅ |
| HU-02 | Inicio de sesión con `getpass` y bloqueo tras 3 intentos | Eslaen | 3 | ✅ |
| HU-02 | Pruebas: contraseña incorrecta, correo inexistente y bloqueo | Franchesca | 2 | ✅ |
| HU-03 / HU-04 | `MenuAcceso`, `MenuCliente` y `MenuAdmin` con derivación por rol y cierre de sesión | Karen | 4 | ✅ |
| HU-06 a HU-09 | Clase `Destino` y `DestinoController` (CRUD) | Franchesca | 5 | ✅ |
| HU-08 | Bloquear la eliminación de un destino que está en un paquete, y pedir confirmación | Franchesca | 1 | ✅ |
| HU-06 a HU-09 | Opciones de destinos en `MenuAdmin` y pruebas | Karen | 3 | ✅ |

**Entregable:** el programa permite registrarse, iniciar sesión según el rol y administrar destinos sobre MySQL. Además, el script SQL queda en el repositorio.

**Resultado de la Sprint Review:** todas las historias cumplen su criterio de aceptación. Además, se **adelantó HU-05** (registrar administrador, del Sprint 3), porque el controlador de usuarios ya lo permitía. La prueba de RN-02 (no eliminar un destino incluido en un paquete) queda para el Sprint 3, cuando existan los paquetes.

### Sprint Backlog — Sprint 3: Paquetes y reservas (plan: 17–19 dic · replanificado: 21 dic · real: 21 dic)

| Historia | Tarea | Responsable | Horas | Estado |
|----------|-------|-------------|-------|--------|
| HU-05 | Registro de administrador, disponible solo en `MenuAdmin` | Eslaen | 2 | ✅ (adelantada al Sprint 2) |
| HU-10 | Clase `PaqueteTuristico` con `agregarDestino()`, `calcularCosto()` y `estaDisponible()` | Karen | 3 | ✅ |
| HU-10 | `registrarPaquete()` en `PaqueteController`: insertar en `paquetes` y `paquete_destino` en una sola transacción | Eslaen | 3 | ✅ |
| HU-10 | Validar fechas (inicio futura, término ≥ inicio) y cupos > 0 | Franchesca | 2 | ✅ |
| HU-11 | Modificar los datos y los destinos del paquete, y recalcular el costo | Karen | 5 | ✅ |
| HU-12 | Eliminar un paquete solo si no tiene reservas, con confirmación | Eslaen | 3 | ✅ |
| HU-13 / HU-14 | Listado de paquetes (admin) y consulta de disponibilidad (cliente) | Franchesca | 5 | ✅ |
| HU-15 | Clase `Reserva` con `calcularSubtotal()`, `calcularIva()` y `calcularTotal()` | Karen | 2 | ✅ |
| HU-15 | `registrarReserva()` en `ReservaController`: verificar cupos, insertar la reserva y descontar cupos en una transacción | Eslaen | 4 | ✅ |
| HU-15 | Flujo de reserva en `MenuCliente`: elegir paquete, ver total y confirmar | Franchesca | 2 | ✅ |
| HU-16 | Historial filtrado por el cliente que inició sesión | Franchesca | 3 | ✅ |

**Entregable:** el ciclo comercial completo funciona: el administrador arma paquetes y el cliente los consulta, los reserva y revisa su historial.

**Resultado de la Sprint Review:** todas las historias cumplen su criterio de aceptación. Se comprobó también la RN-02, pendiente del Sprint 2, y la RN-04 (no eliminar un paquete con reservas). Durante el sprint el equipo detectó que faltaba definir el IVA y agregó la **RN-08**: la reserva muestra el subtotal, el IVA y el total.

### Sprint Backlog — Sprint 4: Cancelación, pruebas y entrega (plan: 20–22 dic · replanificado: 22 dic)

| Historia | Tarea | Responsable | Horas | Estado |
|----------|-------|-------------|-------|--------|
| HU-17 | `Reserva.solicitarCancelacion()` y la opción en el historial del cliente | Franchesca | 3 | ✅ |
| HU-18 | Listar las solicitudes pendientes; aprobar (cancelar y devolver cupos en una transacción) o rechazar | Eslaen | 5 | ✅ |
| HU-19 | Listado de todas las reservas, con filtros por estado, paquete o cliente | Karen | 2 | ✅ |
| HU-20 | Exportar el historial a JSON sin datos sensibles | Karen | 2 | ✅ |
| HT-04 | Probar todos los criterios de aceptación y RNF, y corregir errores | Franchesca | 3 | En curso: faltan RNF-11 y RNF-14 |
| DOC-04 | Justificación técnica, análisis del uso de IA, capturas y README de instalación | Karen | 3 | En curso: faltan las capturas |
| DOC-04 | Elegir o combinar las versiones de los integrantes y preparar la defensa individual | Todo el equipo | 2 | Pendiente |

**Entregable:** la versión final del código y el informe técnico, listos para entregar el martes 22 de diciembre.

---

## 3.7 Cronograma y entregables (plan original)

| Diciembre | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|-----------|---|----|----|----|----|----|----|----|----|----|----|----|----|----|
| **Sprint 1:** Análisis y diseño | ■ | ■ | ■ | ■ | ■ | | | | | | | | | |
| **Sprint 2:** Base segura y destinos | | | | | | ■ | ■ | ■ | | | | | | |
| **Sprint 3:** Paquetes y reservas | | | | | | | | | ■ | ■ | ■ | | | |
| **Sprint 4:** Cancelación, pruebas y entrega | | | | | | | | | | | | ■ | ■ | ■ |
| **Hitos** | | | | | ◆ H1 | | | ◆ H2 | | | ◆ H3 | | | ◆ H4 |

| Hito | Fecha | Entregable | Cómo se verifica |
|------|-------|------------|------------------|
| **H1** Diseño aprobado | dom 13 dic | Requerimientos, modelado (UML, MER y BPMN) y planificación | El equipo revisa la trazabilidad completa en la Sprint Review. |
| **H2** Acceso seguro | mié 16 dic | BD + registro, inicio de sesión, roles y CRUD de destinos | Demostración: registrar un cliente, iniciar sesión como administrador y como cliente, y probar el bloqueo tras 3 intentos. |
| **H3** Ciclo de reserva | sáb 19 dic | CRUD de paquetes + reservas + historial | Demostración: crear un paquete, reservarlo y ver cómo bajan los cupos. |
| **H4** Entrega final | mar 22 dic | Código final + informe técnico | Checklist de la Definición de Terminado y de la rúbrica. |

## 3.8 Replanificación al 20 de diciembre

**Qué pasó:** el Sprint 1 tomó más de lo planificado. Terminó el **20 de diciembre** en vez del 13, con 7 días de atraso. Las causas fueron:
- Se hicieron dos rondas de correcciones al BPMN (versiones 7 y 8) para cumplir las convenciones y dejarlo como un único proceso.
- Se rediseñó la cancelación de reservas en dos pasos (RN-07), lo que obligó a actualizar los requerimientos y todos los diagramas.

Como la fecha de entrega no se mueve, el equipo **adapta el plan** en vez de mantenerlo, tal como propone Scrum:

1. **Los sprints 2, 3 y 4 se comprimen a un día cada uno**, con el mismo contenido y el mismo orden:

   | Sprint | Fecha replanificada | Hito |
   |--------|---------------------|------|
   | Sprint 2: Base segura y destinos | dom 20 dic | H2 al cierre del día |
   | Sprint 3: Paquetes y reservas | lun 21 dic | H3 al cierre del día |
   | Sprint 4: Cancelación, pruebas y entrega | mar 22 dic | H4: entrega del informe |

2. **Se protege el alcance imprescindible.** Quedan 86 puntos: 71 *Must* y 15 *Should/Could* (HU-04, HU-05, HU-17, HU-18, HU-19 y HU-20). Dentro de cada día se terminan primero las historias *Must*. Si falta tiempo, se recortan en este orden: HU-20 (exportar a JSON), HU-19 y HU-05. El flujo de cancelación (HU-17 y HU-18) se mantiene, porque ya está modelado en todos los diagramas.
3. **Se aumenta la dedicación** de ~3,5 a ~8 horas diarias por integrante durante esos tres días, y se hace una Daily corta al inicio y otra al final de cada día.
4. **Se reutiliza el diseño:** el diagrama de clases, el MER y el BPMN ya están cerrados, así que la programación parte directamente de ellos, sin rediseño.

**Lección para la retrospectiva:** el diseño se debió dar por terminado con un límite de tiempo (*timebox*) y dejar las mejoras menores para un sprint posterior, en vez de bloquear el inicio de la programación.

## 3.9 Riesgos y cómo se mitigan

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| Un sprint se atrasa | No se alcanza a terminar todo | El backlog está ordenado por prioridad: se sacrifican primero las historias *Could* (HU-20) y *Should*, nunca las *Must*. |
| Las versiones individuales no son compatibles al combinarlas | Retrabajo al final | Todos siguen el mismo diagrama de clases y el mismo script SQL, y se integra al cierre de **cada** sprint, no solo al final. |
| Código generado por IA que no se entiende o es inseguro | Baja nota en la defensa y vulnerabilidades | Por la Definición de Terminado, todo código de IA se revisa, se prueba y se registra qué se cambió y por qué. |
| Problemas con XAMPP o MySQL en algún equipo | Un integrante no puede probar | El script SQL y el `.env.example` dejan la instalación documentada y repetible. |
