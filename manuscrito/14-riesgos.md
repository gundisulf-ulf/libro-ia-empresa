# Capítulo 14. IA en la gestión de riesgos

Gestionar riesgos consiste en anticipar lo que puede salir mal, estimar su probabilidad e impacto y decidir qué hacer. La IA ayuda en las tres tareas: detecta patrones de fraude que ninguna regla prevé, estima el riesgo de crédito con más variables y vigila miles de fuentes para avisar de un problema en un proveedor. Pero también es en sí misma un riesgo que hay que gestionar. Este capítulo cubre ambas caras: la IA como herramienta de gestión de riesgos y los riesgos de la IA.

## Objetivos de aprendizaje

- Explicar las aplicaciones de la IA en fraude, crédito, seguros, riesgos operativos y cumplimiento.
- Describir la gestión del riesgo de modelo y su aplicación a los modelos de IA.
- Aplicar marcos reconocidos de gestión de riesgos de IA, como el NIST AI RMF y la norma ISO/IEC 42001.
- Identificar los usos de alto riesgo del Reglamento Europeo de IA en este ámbito.

## 14.1 Fraude

La detección de fraude con aprendizaje automático es una de las aplicaciones más antiguas y rentables de la IA en banca, pagos, comercio electrónico y seguros. Los modelos puntúan cada operación en milisegundos y combinan datos de la transacción, del dispositivo y del comportamiento. Las novedades recientes son el uso de grafos para descubrir redes de fraude, el análisis de documentos y rostros para detectar identidades falsas y la lucha contra el fraude que usa IA generativa (capítulo 12).

El equilibrio clave es entre fraude no detectado y falsos positivos: cada operación legítima bloqueada es un cliente molesto.

## 14.2 Riesgo de crédito

Los modelos de *scoring* estiman la probabilidad de impago. El aprendizaje automático permite usar más variables y relaciones no lineales, lo que puede ampliar el acceso al crédito a personas con poco historial. Pero el riesgo de discriminación indirecta es real: variables aparentemente neutras, como el código postal, pueden actuar como sustitutos de características protegidas.

La evaluación de la solvencia de personas físicas es un uso de **alto riesgo** según el anexo III del Reglamento de IA, con obligaciones aplicables desde el 2 de diciembre de 2027 tras la modificación de 2026. Además, el RGPD da derecho a obtener intervención humana y una explicación en decisiones automatizadas de este tipo.

## 14.3 Seguros

La IA se usa en la suscripción (estimar el riesgo de cada asegurado), la tramitación de siniestros (clasificar, estimar daños a partir de fotos, acelerar pagos sencillos) y la detección de reclamaciones fraudulentas. La evaluación de riesgos y la fijación de precios en seguros de vida y salud de personas físicas también son usos de alto riesgo en el Reglamento de IA.

## 14.4 Riesgos operativos, de terceros y de cumplimiento

- **Vigilancia de proveedores**: agentes que revisan noticias, registros mercantiles, sanciones y datos financieros para alertar de problemas en la cadena de suministro.
- **Cumplimiento normativo**: revisión de contratos, comunicaciones y operaciones para detectar incumplimientos, blanqueo de capitales o abuso de mercado.
- **Riesgos climáticos y geopolíticos**: modelos que combinan datos meteorológicos, satelitales y económicos para estimar exposición.
- **Auditoría interna**: análisis del 100 % de las transacciones en lugar de muestras.

## 14.5 Gestionar el riesgo de los propios modelos

La banca tiene una larga tradición de **gestión del riesgo de modelo**: inventario de modelos, validación independiente, seguimiento del rendimiento y documentación. Esa disciplina es aplicable a cualquier sistema de IA. Para los modelos generativos y los agentes hay que añadir riesgos nuevos: respuestas inventadas, inyección de instrucciones, acciones no deseadas, dependencia de un proveedor y cambios de comportamiento cuando el proveedor actualiza el modelo.

Marcos de referencia:

| Marco | Qué aporta |
| --- | --- |
| NIST AI Risk Management Framework | Cuatro funciones (gobernar, mapear, medir, gestionar) y un perfil específico para IA generativa |
| ISO/IEC 42001 | Norma certificable de sistema de gestión de la IA, compatible con ISO 27001 |
| ISO/IEC 23894 | Guía de gestión de riesgos de la IA, basada en ISO 31000 |
| Reglamento Europeo de IA | Clasificación por niveles de riesgo y obligaciones para los sistemas de alto riesgo |

El capítulo 20 desarrolla cómo aplicar estos marcos al implantar la IA en una organización.

## Caso práctico: el modelo de crédito que aprendió el código postal

*Caso ilustrativo elaborado con fines docentes.*

Una entidad de crédito al consumo sustituye su *scoring* tradicional por un modelo de aprendizaje automático que reduce los impagos un 12 %. Un año después, una asociación de consumidores denuncia que la tasa de rechazo en tres barrios con alta población migrante se ha duplicado. El modelo no usa la nacionalidad, pero sí el código postal y el tipo de teléfono.

**Preguntas:**

1. ¿Es discriminatorio el modelo aunque no use la nacionalidad? Razona tu respuesta.
2. ¿Qué pruebas de equidad debería haber hecho la entidad antes del despliegue?
3. ¿Qué obligaciones del Reglamento de IA y del RGPD le aplican?
4. Propón cambios en el modelo y en el proceso.

## Ideas clave

- El fraude y el crédito son aplicaciones maduras y rentables de la IA en la gestión de riesgos.
- La solvencia de personas y los seguros de vida y salud son usos de alto riesgo en la UE.
- Las variables aparentemente neutras pueden causar discriminación indirecta.
- La gestión del riesgo de modelo es una disciplina aplicable a toda la IA.
- NIST AI RMF e ISO/IEC 42001 son las referencias más usadas para gestionar el riesgo de la IA.

## Actividades

1. Elabora un inventario de los sistemas de IA de una organización que conozcas y clasifícalos por nivel de riesgo.
2. Aplica las cuatro funciones del NIST AI RMF a un asistente generativo interno.
3. Diseña un tablero de seguimiento mensual de un modelo de fraude.
4. Debate: ¿debe un banco poder usar datos de redes sociales para conceder crédito?
