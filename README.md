# Viajes Aventura — ES3 Programación Orientada a Objeto Seguro

Propuesta para el proyecto en equipo **Viajes Aventura** (Evaluación ES3, Unidad 4, INACAP): un sistema de consola en Python con MySQL que gestiona destinos, paquetes turísticos, usuarios con inicio de sesión seguro y reservas.

Este repositorio es para que el equipo revise la documentación y los diagramas, y decida qué combinar.

## Contenido

| Ruta | Qué es |
|---|---|
| [`informe/01_requerimientos.md`](informe/01_requerimientos.md) | Fase 1: problemas del cliente, actores, 24 requerimientos funcionales, 14 no funcionales, 8 reglas de negocio y matrices de cobertura. |
| [`informe/02_modelado.md`](informe/02_modelado.md) | Fase 2: casos de uso, clases, modelo de datos, BPMN y matriz de trazabilidad. |
| [`informe/03_planificacion_agil.md`](informe/03_planificacion_agil.md) | Fase 3: roles Scrum, Product Backlog (historias de usuario), 4 sprints con su Sprint Backlog, cronograma, hitos y riesgos. |
| [`informe/04_justificacion_tecnica.md`](informe/04_justificacion_tecnica.md) | Tecnologías, arquitectura, principios de POO, persistencia y decisiones de diseño. |
| [`informe/05_seguridad.md`](informe/05_seguridad.md) | Protección de contraseñas, amenazas y medidas, limitaciones y mejoras. |
| [`informe/06_pruebas.md`](informe/06_pruebas.md) | Pruebas funcionales y no funcionales, con sus resultados y pendientes. |
| [`informe/07_uso_de_ia.md`](informe/07_uso_de_ia.md) | Qué propuso la IA, qué se aceptó, cambió o descartó, y por qué. |
| `informe/diagramas/01_casos_de_uso.drawio` | Diagrama de casos de uso UML. |
| `informe/diagramas/02_clases.drawio` | Diagrama de clases UML. |
| `informe/diagramas/03_modelo_er.drawio` | Modelo entidad-relación de la base de datos. |
| `informe/diagramas/bizagi/BPMN-Viajes-Aventura-v8.bpm` (y `.png`) | **BPMN oficial**: un solo proceso, validado en Bizagi sin advertencias. |
| `informe/diagramas/bizagi/BPMN-Viajes-Aventura-completo.bpm` y `-v7.bpm` | Versión base de Jacky y versión intermedia. Se dejan como historial. |
| `informe/diagramas/bizagi/GUIA_CAMBIOS_BPMN*.md` | Cambios aplicados al BPMN de Jacky y su justificación. |
| `informe/diagramas/descartados/` | BPMN separados de una versión anterior. Ya no se usan. |
| `database/viajes_aventura.sql` | Script de la base de datos: tablas, restricciones, usuario de la aplicación y destinos de prueba. |
| `codigo/` | Sistema en Python (capas `model/`, `view/` y `controller/`). |

## Cómo ver los diagramas

- **`.drawio`:** se abren en [app.diagrams.net](https://app.diagrams.net) con *Archivo → Abrir desde → Dispositivo*, o en la app de escritorio de draw.io. Para el informe se exportan con *Archivo → Exportar como → PNG*.
- **`.bpm`:** se abren en **Bizagi Modeler**. El `.png` del mismo nombre permite verlo sin instalar nada.
- **`.md`:** GitHub los muestra formateados al hacer clic en ellos.

## Cómo instalar y ejecutar el sistema

Requisitos: Windows 10 u 11, **XAMPP** (MySQL/MariaDB y phpMyAdmin) y **Python 3.10 o superior**.

**1. Base de datos**
1. En el XAMPP Control Panel, presionar **Start** en Apache y en MySQL.
2. Entrar a http://localhost/phpmyadmin, abrir la pestaña **SQL** y ejecutar las 4 partes de `database/viajes_aventura.sql` en orden.
3. **Antes de ejecutar la Parte 3**, reemplazar `CAMBIAR_ESTA_CLAVE` por una contraseña propia para el usuario `viajes_app`.

**2. Entorno de Python** (en el Símbolo del sistema, CMD, dentro de la carpeta `codigo`)
```
py -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```
En PowerShell, el entorno se activa con `.\.venv\Scripts\Activate.ps1`.

**3. Credenciales**
- Copiar `codigo/.env.example` como `codigo/.env` y escribir en `DB_PASSWORD=` la contraseña elegida para `viajes_app`, sin espacios ni comillas.
- El archivo `.env` **no se sube a GitHub** (lo excluye el `.gitignore`).

**4. Primer administrador** (una sola vez)
```
python crear_admin.py
```

**5. Ejecutar el sistema**
```
python main.py
```

## Avance

- [x] Fase 1: Requerimientos
- [x] Fase 2: Modelado (UML, MER y BPMN)
- [x] Fase 3: Planificación ágil (Scrum, backlog y sprints)
- [x] Fase 4: Desarrollo en Python (MVC)
- [ ] Fase 5: Seguridad y pruebas
