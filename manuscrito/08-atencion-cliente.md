# Capítulo 8. IA en la atención al cliente

La atención al cliente fue una de las primeras funciones transformadas por la IA generativa y sigue siendo una de las que muestran resultados más medibles. En 2024 hablábamos de chatbots que respondían preguntas frecuentes. En 2026 hablamos de agentes que consultan el pedido, tramitan la devolución, actualizan el CRM y pasan el caso a una persona cuando detectan frustración o un asunto delicado. Este capítulo explica qué ha cambiado, cómo diseñar un servicio híbrido entre personas y agentes y qué obligaciones legales conlleva.

## Objetivos de aprendizaje

- Describir la evolución de los chatbots de reglas a los agentes de atención con capacidad de actuar.
- Diseñar un modelo de servicio híbrido con traspaso a personas bien definido.
- Explicar el análisis de la voz del cliente con modelos de lenguaje.
- Identificar las métricas y los modelos de precio de la atención con IA.
- Aplicar las obligaciones de transparencia del Reglamento Europeo de IA y la normativa de consumo.

## 8.1 De los chatbots a los agentes de atención

Podemos distinguir tres generaciones:

| Generación | Cómo funciona | Limitación principal |
| --- | --- | --- |
| Chatbots de reglas (hasta 2022) | Árboles de decisión y palabras clave | Solo resuelven lo previsto; frustran al cliente fuera del guion |
| Asistentes generativos (2023-2024) | Un modelo de lenguaje responde con la base de conocimiento (RAG) | Informan, pero no actúan; riesgo de respuestas inventadas |
| Agentes de atención (2025-2026) | El modelo razona, consulta sistemas y ejecuta acciones con permisos | Exigen gobierno de permisos, trazabilidad y pruebas continuas |

Un agente de atención combina tres elementos: **conocimiento** (políticas, catálogo, historial del cliente), **herramientas** (consultar un pedido, emitir un reembolso, cambiar una cita) y **procedimientos** (qué puede hacer solo, qué necesita aprobación y cuándo debe pasar el caso a una persona). Protocolos abiertos como MCP facilitan conectar el agente con los sistemas de la empresa sin desarrollos a medida para cada integración.

## 8.2 El modelo híbrido: personas y agentes

La pregunta no es si la IA sustituye al equipo de atención, sino cómo se reparten el trabajo. Un diseño razonable:

- **El agente resuelve** consultas repetitivas y transacciones sencillas: estado de pedidos, cambios de dirección, devoluciones dentro de la política.
- **El agente asiste** a la persona en casos complejos: resume el historial, propone una respuesta, busca en la documentación y redacta la nota de cierre.
- **La persona decide** en reclamaciones, excepciones a la política, clientes vulnerables y situaciones con carga emocional.

El punto crítico es el **traspaso** (*handover*). Debe activarse cuando el cliente lo pide, cuando el agente no tiene confianza suficiente, cuando detecta frustración reiterada o cuando el asunto supera sus permisos. Y debe ser limpio: la persona recibe el contexto completo y el cliente no tiene que repetir su problema.

En España, la Ley 10/2025, de 26 de diciembre, de servicios de atención a la clientela, reconoce a las personas consumidoras el derecho a ser atendidas por una persona cuando lo soliciten, además de fijar plazos máximos de espera y de resolución. Cualquier diseño debe garantizar ese derecho. Conviene revisar el texto vigente y su desarrollo reglamentario antes de implantar un servicio.

## 8.3 La voz del cliente

Los modelos de lenguaje han transformado el análisis de opiniones. Las herramientas de análisis de sentimiento de 2020, basadas en diccionarios o en modelos entrenados para una sola tarea, han quedado superadas: un modelo general puede leer miles de conversaciones, reseñas y encuestas y extraer temas, causas de queja, intención de abandono y sugerencias, con citas literales que respaldan cada conclusión.

Buenas prácticas:

- Analizar **todas** las interacciones, no una muestra, y cruzar los temas con datos de negocio (abandono, devoluciones, ventas).
- Pedir siempre ejemplos literales para comprobar que el tema detectado existe.
- Anonimizar los datos personales antes de enviarlos a un servicio externo y revisar el contrato de tratamiento de datos.

## 8.4 Métricas y modelos de precio

Las métricas clásicas (tiempo de primera respuesta, tiempo de resolución, satisfacción CSAT, NPS, esfuerzo del cliente CES) siguen siendo válidas. La IA añade otras:

- **Tasa de resolución autónoma**: casos resueltos por el agente sin intervención humana y sin que el cliente vuelva a contactar por lo mismo.
- **Calidad del traspaso**: porcentaje de casos traspasados en los que la persona no tuvo que pedir información de nuevo.
- **Tasa de error o de acciones revertidas**: reembolsos indebidos, información incorrecta, promesas que no se pueden cumplir.

Varios proveedores han adoptado un **precio por resultado**: se paga por conversación resuelta, no por licencia de agente humano. Esto alinea incentivos, pero obliga a definir con precisión qué cuenta como «resuelto» y a auditarlo. Una conversación cerrada porque el cliente se rindió no es una conversación resuelta.

## 8.5 Voz y omnicanalidad

Los agentes de voz con modelos en tiempo real mantienen conversaciones telefónicas con latencias de menos de un segundo, interrupciones naturales y cambio de idioma. Esto permite automatizar parte del centro de llamadas, pero también eleva el riesgo de suplantación: los mismos modelos sirven para clonar voces. Las empresas deben reforzar la verificación de identidad y no basarla solo en la voz. El capítulo 12 trata este riesgo con más detalle.

La omnicanalidad real implica que el agente conozca la conversación previa del cliente con independencia del canal (chat, correo, WhatsApp, teléfono, redes sociales).

## 8.6 Transparencia y derechos del cliente

Desde el 2 de agosto de 2026 se aplica el artículo 50 del Reglamento Europeo de IA: quien despliega un sistema de IA que interactúa con personas debe informarles de que están hablando con una IA, salvo que resulte evidente. Además:

- El **RGPD** exige base jurídica para tratar los datos de las conversaciones y limita las decisiones exclusivamente automatizadas con efectos significativos (por ejemplo, denegar un reembolso o una reclamación).
- La **normativa de consumo** hace a la empresa responsable de lo que su agente promete. Hay precedentes judiciales en los que una empresa tuvo que cumplir la política inventada por su chatbot.
- Los contenidos generados que se presentan como información deben ser verificables con la base de conocimiento oficial.

## Caso práctico: el agente que regalaba reembolsos

*Caso ilustrativo elaborado con fines docentes.*

Una cadena de electrónica implanta un agente de atención con permiso para emitir reembolsos de hasta 100 euros. En tres semanas, la tasa de resolución autónoma pasa del 30 % al 62 % y la satisfacción sube. Pero el departamento financiero detecta que los reembolsos han crecido un 40 %. Al revisar las conversaciones descubren que algunos clientes han aprendido a insistir hasta que el agente cede, y que el agente aplica de forma generosa una política de devoluciones antigua que seguía en la base de conocimiento.

**Preguntas:**

1. ¿Qué fallos de diseño (conocimiento, permisos, procedimientos, métricas) explican el problema?
2. Propón tres controles que mantengan la tasa de resolución sin disparar los reembolsos.
3. ¿Qué criterios de traspaso a una persona añadirías?
4. ¿Cómo comunicarías el cambio a los clientes que ya se acostumbraron al nuevo servicio?

## Ideas clave

- Los agentes de atención no solo responden: actúan sobre los sistemas, y eso exige gobierno de permisos.
- El traspaso a una persona es una pieza central del diseño, no un recurso de emergencia.
- La voz del cliente puede analizarse ya sobre el 100 % de las interacciones.
- La tasa de resolución autónoma solo vale si se mide junto con la calidad y los errores.
- Informar de que se habla con una IA es obligatorio en la UE desde agosto de 2026.

## Actividades

1. Elige un servicio de atención que uses y clasifica diez motivos de contacto según los tres niveles del apartado 8.2.
2. Redacta los criterios de traspaso a una persona para un agente de atención de una aseguradora.
3. Define cómo medirías «conversación resuelta» en un contrato con precio por resultado.
4. Analiza con un asistente de IA cincuenta reseñas públicas de una empresa y verifica tres de los temas detectados con citas literales.
