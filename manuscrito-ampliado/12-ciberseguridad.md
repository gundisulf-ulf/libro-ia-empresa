# Capítulo 12. IA y ciberseguridad

La IA ha cambiado la ciberseguridad en las dos direcciones. Los defensores tienen asistentes que investigan alertas, resumen incidentes y escriben reglas de detección en minutos. Los atacantes tienen correos de suplantación sin faltas de ortografía en cualquier idioma, voces y vídeos clonados y herramientas que ayudan a encontrar vulnerabilidades. Y ha aparecido un tercer frente: los propios sistemas de IA de la empresa, especialmente los agentes, son una nueva superficie de ataque. Este capítulo trata los tres.

## Objetivos de aprendizaje

- Explicar cómo la IA apoya la detección, la investigación y la respuesta a incidentes.
- Identificar las amenazas que la IA amplifica: suplantación, fraude y ataques automatizados.
- Describir los riesgos específicos de los modelos de lenguaje y los agentes, como la inyección de instrucciones.
- Conocer el marco normativo europeo de ciberseguridad aplicable a la empresa.

## 12.1 IA para la defensa

Los usos defensivos más extendidos son:

- **Detección de anomalías**: modelos que aprenden el comportamiento normal de usuarios, equipos y redes y señalan desviaciones. Es una técnica consolidada desde hace una década.
- **Asistentes para el centro de operaciones de seguridad (SOC)**: resumen alertas, correlacionan eventos, explican un script sospechoso, proponen consultas y redactan el informe del incidente. Reducen el tiempo de investigación, sobre todo de los analistas con menos experiencia.
- **Agentes de triaje y respuesta**: investigan alertas de forma autónoma y proponen o ejecutan acciones de contención (aislar un equipo, bloquear una cuenta) según reglas aprobadas.
- **Gestión de vulnerabilidades**: priorizar qué parchear según el riesgo real y revisar código en busca de fallos antes de publicarlo.

La regla de oro es la misma que en otros capítulos: la autonomía del agente debe ser proporcional al impacto de la acción y reversible.

## 12.2 Amenazas amplificadas por la IA

- **Suplantación (phishing) personalizada**: mensajes adaptados a cada víctima, sin errores y en su idioma.
- **Fraude con voz y vídeo sintéticos**: llamadas que imitan al director financiero o videollamadas con participantes falsos para ordenar transferencias. Ya se han documentado fraudes de millones de euros con este método.
- **Automatización del ataque**: herramientas que ayudan a reconocer objetivos, adaptar código malicioso o encontrar vulnerabilidades.
- **Fraude de identidad digital**: documentos y rostros generados para abrir cuentas.

Contramedidas organizativas: procedimientos de verificación por un segundo canal para cualquier orden de pago o cambio de cuenta bancaria, palabras clave acordadas, formación periódica con ejemplos actuales y autenticación resistente a la suplantación (llaves de acceso o *passkeys*).

¿Hasta qué punto es eficaz la suplantación generada por IA? Heiding et al. (2024) lo midieron con 101 participantes que recibieron correos de *spear phishing*, es decir, mensajes personalizados para cada víctima. Con correos genéricos, el 12 % hizo clic en el enlace. Con correos escritos por expertos humanos, el 54 %. Con correos generados de forma totalmente automática por un modelo de lenguaje, que además buscó por sí mismo información sobre cada persona, también el 54 %. La IA igualó a los expertos, pero a una fracción del coste, lo que permite personalizar ataques a gran escala. Los mismos autores comprobaron que los modelos también sirven para detectar la intención maliciosa de los correos, lo que confirma la doble cara de esta tecnología.

## Caso real: el fraude de Arup

En enero de 2024, un empleado de la oficina de Hong Kong de Arup, la ingeniería británica conocida por proyectos como la Ópera de Sídney, recibió un mensaje que parecía del director financiero del grupo, con sede en Reino Unido, sobre una «transacción confidencial». Después participó en una videoconferencia en la que vio y oyó al director financiero y a otros compañeros. Todos eran recreaciones generadas con IA. Siguiendo sus instrucciones, hizo varias transferencias a cinco cuentas bancarias de Hong Kong por un total de 200 millones de dólares de Hong Kong, unos 25 millones de dólares estadounidenses, antes de descubrir el engaño (Noto, 2024).

Arup confirmó que se habían usado voces e imágenes falsas, notificó el caso a la policía de Hong Kong y no dio más detalles mientras se investigaba. El ataque no necesitó explotar ningún fallo técnico: se basó en la confianza de una persona.

El caso práctico de este capítulo está inspirado en este fraude. Sus lecciones principales son:

- **Ver y oír ya no es prueba de identidad.** Una videollamada con varias personas conocidas puede ser completamente sintética.
- **El control debe estar en el proceso, no en la percepción del empleado.** Las órdenes de pago fuera de lo habitual deben verificarse siempre por un segundo canal establecido de antemano.
- **La urgencia y la confidencialidad son señales de alarma**, precisamente porque impiden consultar a otros.

**Preguntas:**

1. ¿Qué control concreto habría detenido la primera transferencia?
2. ¿Por qué el atacante incluyó a varios «compañeros» en la videollamada y no solo al director financiero?
3. Redacta un aviso de una página para el departamento financiero de tu empresa a partir de este caso.

## 12.3 Seguridad de los sistemas de IA

Los sistemas de IA tienen vulnerabilidades propias. La fundación OWASP mantiene una lista de los diez riesgos principales de las aplicaciones con modelos de lenguaje y de los agentes. Destacan:

- **Inyección de instrucciones** (*prompt injection*): un texto malicioso, escondido en un correo, una web o un documento, hace que el modelo siga órdenes del atacante. Es especialmente grave en agentes que pueden leer contenido externo y además actuar.
- **Fuga de información**: el asistente revela datos a los que el usuario no debería acceder.
- **Exceso de permisos**: el agente tiene acceso a más sistemas o acciones de los necesarios.
- **Cadena de suministro**: modelos, complementos, conectores o servidores MCP de origen dudoso.
- **IA en la sombra**: empleados que usan herramientas no aprobadas con datos de la empresa.

Principios de diseño: mínimo privilegio, separación entre el contenido que el agente lee y las instrucciones que obedece, confirmación humana para acciones sensibles, registro de todas las acciones y pruebas de ataque (*red teaming*) antes del despliegue.

## 12.4 Marco normativo

| Norma | Ámbito | Aspecto clave |
| --- | --- | --- |
| Directiva NIS2 (UE 2022/2555) | Entidades esenciales e importantes de sectores críticos | Gestión de riesgos, notificación de incidentes y responsabilidad de la dirección |
| Reglamento DORA (UE 2022/2554) | Sector financiero | Resiliencia operativa digital y control de proveedores tecnológicos, aplicable desde enero de 2025 |
| Reglamento de Ciberresiliencia (UE 2024/2847) | Productos con elementos digitales | Seguridad desde el diseño; notificación de vulnerabilidades desde septiembre de 2026 y obligaciones plenas en diciembre de 2027 |
| Reglamento de IA (UE 2024/1689) | Sistemas de IA | Los sistemas de alto riesgo deben ser robustos y ciberseguros (art. 15) |

En España, el INCIBE y el CCN-CERT publican guías y avisos de referencia para empresas y administraciones.

## Caso práctico: la videollamada del director financiero

*Caso ilustrativo elaborado con fines docentes.*

Una empleada de tesorería de una empresa mediana recibe un correo del director financiero que convoca una videollamada urgente sobre una adquisición confidencial. En la llamada aparecen el director y otros dos directivos, con su voz y su imagen, que le piden tres transferencias a una cuenta extranjera. Lo hace. Todos los participantes eran sintéticos.

**Preguntas:**

1. ¿Qué controles organizativos habrían evitado el fraude?
2. ¿Qué responsabilidad tiene la empresa y cuál la empleada?
3. Diseña un protocolo de verificación de órdenes de pago aplicable a una pyme.
4. ¿Cómo integrarías este caso en la formación anual de seguridad?

## Ideas clave

- La IA acelera tanto la defensa como el ataque.
- Los asistentes y agentes del SOC reducen el tiempo de investigación, pero su autonomía debe ser limitada y reversible.
- La suplantación con voz y vídeo sintéticos exige verificar por un segundo canal.
- Los agentes de IA son una nueva superficie de ataque: la inyección de instrucciones es su riesgo principal.
- NIS2, DORA, el Reglamento de Ciberresiliencia y el de IA forman el marco europeo.

## Actividades

1. Analiza la lista de OWASP para aplicaciones con modelos de lenguaje y elige los tres riesgos más relevantes para un agente de atención al cliente.
2. Redacta una política breve sobre el uso de herramientas de IA no aprobadas.
3. Diseña un ejercicio de simulación de suplantación para el departamento financiero.
4. Debate: ¿debe un agente de seguridad poder aislar un servidor de producción sin aprobación humana?

## Referencias

Heiding, F., Lermen, S., Kao, A., Schneier, B. y Vishwanath, A. (2024). *Evaluating large language models' capability to launch fully automated spear phishing campaigns: Validated on human subjects* (arXiv:2412.00586). arXiv. https://arxiv.org/abs/2412.00586

Noto, G. (2024, 17 de mayo). Scammers siphon $25M from engineering firm Arup via AI deepfake 'CFO'. *CFO Dive*. https://www.cfodive.com/news/scammers-siphon-25m-engineering-firm-arup-deepfake-cfo-ai/716501/

OWASP GenAI Security Project. (2024). *OWASP Top 10 for LLM applications 2025*. https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/
