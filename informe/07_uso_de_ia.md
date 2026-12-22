# 7. Uso Crítico de Inteligencia Artificial — Sistema "Viajes Aventura"

## 7.1 Cómo se usó

Se usó **Claude** (Anthropic) como apoyo en la documentación, el modelado, el código y las pruebas. El código base lo propuso la IA, y se trabajó **por pasos** para no aceptar un programa completo sin entenderlo:

1. Cada paso se pidió con su explicación y con comentarios en el código.
2. Se incorporó al proyecto archivo por archivo.
3. Se ejecutó y se probó con casos válidos e inválidos antes de pasar al siguiente.
4. Lo que no convencía se cuestionó, y se cambió o se mantuvo con una razón.

Las contraseñas y el archivo `.env` nunca se escribieron en la conversación.

## 7.2 Decisiones sobre lo que propuso la IA

| Tema | Qué propuso la IA | Análisis | Decisión |
|---|---|---|---|
| Hash de contraseñas | PBKDF2 con *salt* y 600.000 repeticiones, en vez del SHA-256 simple visto en clases | Sin *salt*, contraseñas iguales dan hashes iguales. PBKDF2 sigue usando SHA-256 y viene en la biblioteca estándar | **Aceptado** y probado: la clave correcta se verifica y la incorrecta se rechaza |
| Priorización | Clasificar los requerimientos con MoSCoW | El docente había validado la escala Alta, Media y Baja | **Modificado** en los requerimientos; MoSCoW quedó solo en el Product Backlog |
| Requerimientos no funcionales | Textos largos y atados a una tecnología | Eran difíciles de leer y de comprobar | **Modificado:** una oración medible y una forma de comprobarla para cada uno |
| Relación Administrador–Paquete | La agregó a los modelos cuando se le consultó, sin discutir si hacía falta | Ningún requerimiento pide saber quién creó cada paquete | **Descartado.** Desde entonces se le exigió explicar antes de modificar |
| Diagrama de clases | Usar nombres propios de Python, como `__init__` | UML debe entenderse sin conocer el lenguaje | **Modificado:** se usa el constructor con el nombre de la clase |
| Cancelación | Se compararon la cancelación directa y la de dos pasos | La cancelación afecta cupos y dinero | **Elegida** la de dos pasos (RN-07) |
| Costo de la reserva | La regla inicial no mencionaba el IVA | El equipo detectó la omisión al revisar el valor del paquete | **Corregido:** se agregó la RN-08 con el desglose |
| Confirmaciones (s/n) | Tomar como "no" cualquier respuesta distinta de "s" | Se cuestionó: ante un error de tipeo, lo seguro es no eliminar | **Aceptado** |
| Orden de los destinos | Ordenarlos por nombre y no por ID | Se cuestionó al ver los ID desordenados. Para el usuario es más fácil buscar por nombre | **Aceptado** |

## 7.3 Errores de la IA que se detectaron

| Error | Cómo se detectó | Corrección |
|---|---|---|
| La regla de costos omitía el IVA | Revisión del equipo | Regla RN-08, clase `Reserva` y diagrama actualizados |
| La planificación decía "filtro por estado" y el RF-21 pedía filtrar por paquete o cliente | Comparación del código con los requerimientos | El listado incluye los tres filtros |
| La conexión no consideraba que la BD ajustaba en silencio los valores fuera de rango | Prueba del RNF-09, que no falló cuando debía | Modo estricto en `ConexionBDD()` (sección 6.3) |

## 7.4 Conclusión

La IA aceleró el trabajo, pero sus propuestas no siempre eran completas ni calzaban con lo pedido. Los errores se encontraron **comparando con los requerimientos y probando**, no leyendo el código por encima. Por eso, el criterio usado fue no dar nada por terminado hasta entenderlo y verlo funcionar.
