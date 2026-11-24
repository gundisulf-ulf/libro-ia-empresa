# Capítulo 7. IA en finanzas y contabilidad

La función financiera combina tareas muy estructuradas (registro, conciliación, cierre) con decisiones de alto impacto (inversión, financiación, riesgo). La IA actúa en ambos extremos: automatiza la parte repetitiva y mejora el análisis. Al mismo tiempo, las finanzas son un ámbito muy regulado en el que la trazabilidad y la explicabilidad son obligatorias.

## Objetivos de aprendizaje

- Describir cómo la IA automatiza las cuentas a pagar y a cobrar, la conciliación y el cierre contable.
- Explicar el uso de la IA en la planificación financiera y el análisis.
- Analizar la detección de fraude con aprendizaje automático.
- Identificar los usos financieros de alto riesgo según el Reglamento Europeo de IA.

## 7.1 Automatización de procesos financieros

- **Cuentas a pagar.** Lectura automática de facturas, validación frente al pedido y al albarán, propuesta de contabilización y de pago. Plataformas como Vic.ai cubren este proceso de extremo a extremo.
- **Cuentas a cobrar.** Previsión del comportamiento de pago de cada cliente, priorización de reclamaciones y redacción de recordatorios personalizados.
- **Conciliación.** Emparejamiento automático de movimientos bancarios con facturas, incluso cuando las referencias no coinciden exactamente.
- **Gastos de empleados.** Lectura de tiques y control de políticas.

En las pymes, los programas de contabilidad en la nube incorporan asistentes de IA; es el caso de JAX en Xero. La automatización no elimina la responsabilidad del contable: cambia su trabajo hacia la revisión de excepciones, el control y el análisis.

## 7.2 Cierre contable y reporting

El cierre mensual es una secuencia de tareas con plazos estrictos. La IA ayuda a coordinarlo, a proponer asientos de periodificación, a detectar partidas inusuales y a redactar el primer borrador de los comentarios de gestión. Plataformas de planificación y reporting como Datarails integran consolidación, cierre y análisis. Los modelos de lenguaje son especialmente útiles para explicar variaciones («¿por qué ha subido el gasto en transporte un 18 %?») cruzando datos contables con información operativa.

## 7.3 Planificación y análisis financiero

La IA mejora las previsiones de ingresos, gastos y tesorería al incorporar más variables y actualizarlas con frecuencia. También facilita el **análisis de escenarios**: qué ocurre con la caja si las ventas caen un 10 % o si sube el tipo de interés. Los asistentes generativos permiten a los directivos consultar los datos financieros en lenguaje natural, siempre que estén conectados a datos fiables y gobernados.

## 7.4 Detección de fraude y prevención del blanqueo

El fraude es un problema de patrones, por eso el aprendizaje automático es la herramienta de referencia:

- **Detección de anomalías** en tiempo real en pagos y transacciones. Los proveedores de pagos lo integran en su servicio, como Stripe con Radar.
- **Análisis de redes** para descubrir relaciones ocultas entre cuentas, empresas y personas en investigaciones de blanqueo. Es la especialidad de plataformas como Quantexa.
- **Agentes de investigación** que preparan expedientes de alertas para los analistas. Feedzai, por ejemplo, ofrece uno para la banca.

El reto es equilibrar la detección con los **falsos positivos**, que bloquean a clientes legítimos y saturan a los equipos. Además, el fraude también usa IA: suplantaciones de voz y vídeo de directivos para ordenar transferencias (capítulo 12).

## 7.5 Crédito, seguros e inversión

- **Evaluación de solvencia.** El anexo III del Reglamento Europeo de IA considera de alto riesgo los sistemas que evalúan la solvencia de personas físicas o establecen su calificación crediticia (salvo la detección de fraude), así como los que evalúan riesgos y fijan precios en seguros de vida y salud. Las entidades deben garantizar supervisión humana, calidad de datos y explicabilidad. El uso de datos no tradicionales, como la actividad en redes sociales, plantea serios problemas de discriminación y privacidad.
- **Asesoramiento automatizado.** Los gestores automatizados de carteras (*robo-advisors*) recomiendan inversiones según el perfil del cliente, sujetos a la normativa de servicios de inversión.
- **Inversión y trading.** Los fondos usan modelos de IA para analizar información de mercado. Ningún modelo elimina el riesgo, y la IA no debe presentarse como garantía de rentabilidad.

## 7.6 Personalización en servicios financieros

Los bancos usan asistentes virtuales para consultas y operaciones; el de Bank of America, Erica, es uno de los ejemplos más citados. La IA permite ofrecer productos adecuados al momento vital del cliente. La normativa exige que esa personalización respete el interés del cliente y la transparencia sobre el uso de sus datos.

## Caso real: el asistente de los asesores de Morgan Stanley

Morgan Stanley fue una de las primeras entidades financieras en implantar la IA generativa a gran escala. En su división de gestión de patrimonios, los asesores financieros necesitaban consultar constantemente una enorme base documental: informes de análisis, políticas internas, procedimientos y productos. Encontrar la respuesta correcta llevaba tiempo, y a menudo el asesor optaba por preguntar a un compañero.

La entidad desarrolló con OpenAI dos herramientas internas (OpenAI, s. f.):

- **AI @ Morgan Stanley Assistant**, un asistente que responde preguntas de los asesores a partir de un repertorio de unos 100.000 documentos internos.
- **AI @ Morgan Stanley Debrief**, que, con el consentimiento del cliente, transcribe las reuniones, redacta las notas para el sistema de gestión de clientes y prepara un borrador del correo de seguimiento.

Según los datos publicados, más del 98 % de los equipos de asesores usan el asistente, y la proporción de documentos a los que los asesores acceden en la práctica pasó del 20 % al 80 %.

La clave del proyecto fue la **evaluación sistemática**. Antes de desplegar cada uso, la entidad construyó conjuntos de pruebas: los resúmenes los calificaban asesores y especialistas, y cada día se ejecutaba una batería de preguntas de ejemplo para detectar si una actualización del modelo empeoraba las respuestas. Además, se acordó que el proveedor no conservara los datos. En un sector regulado, esa disciplina es lo que permite pasar de un piloto a toda la red comercial.

**Mini caso: el estudio que se retiró.** En 2024 se difundió ampliamente un documento de trabajo de investigadores de la Universidad de Chicago según el cual GPT-4 predecía la dirección de los beneficios empresariales a partir de los estados financieros mejor que los analistas humanos. Medios y consultoras lo citaron como prueba de que la IA podía sustituir al analista. En febrero de 2025, uno de los autores retiró el trabajo después de que un coautor detectara incoherencias en los datos y los análisis al intentar replicarlo (Kim et al., 2025). El episodio es un buen recordatorio para cualquier directivo financiero: un documento de trabajo no es un resultado consolidado, y una conclusión llamativa necesita réplica antes de guiar decisiones.

**Preguntas:**

1. ¿Por qué crees que Morgan Stanley empezó por un asistente para los asesores y no por uno para los clientes?
2. Diseña cinco preguntas de prueba para evaluar un asistente que responde sobre la política de inversión de una entidad.
3. ¿Qué comprobaciones harías antes de citar un estudio académico en una presentación al comité de dirección?

## Caso práctico: el cierre que tarda 12 días

*Caso ilustrativo elaborado con fines docentes.*

Un grupo de distribución con cinco sociedades tarda 12 días hábiles en cerrar el mes. El equipo de contabilidad, de seis personas, dedica la primera semana a conciliar bancos e intercompañías y a perseguir facturas pendientes. La dirección quiere cerrar en cinco días.

**Preguntas:**

1. Diseña un calendario de cierre en cinco días indicando qué tareas automatizarías.
2. ¿Qué controles mantendrías para garantizar la fiabilidad de los estados financieros?
3. ¿Cómo cambia el perfil profesional del equipo tras la automatización?

## Ideas clave

- La IA automatiza la parte transaccional de las finanzas y desplaza el trabajo hacia el control y el análisis.
- Los modelos de lenguaje ayudan a explicar variaciones y a consultar datos en lenguaje natural.
- La detección de fraude combina anomalías, análisis de redes y agentes de investigación, con atención a los falsos positivos.
- La evaluación de crédito de personas y ciertos seguros son usos de alto riesgo en la UE.

## Actividades

1. Calcula los principales ratios financieros de una empresa real a partir de sus cuentas publicadas y pide a un asistente de IA que los interprete. Contrasta su interpretación.
2. Diseña el flujo de aprobación de facturas automatizado de una pyme con controles contra el fraude.
3. Analiza los riesgos de usar datos de redes sociales para conceder préstamos.
4. Debate: ¿puede un auditor confiar en un cierre contable hecho en gran parte por agentes?

## Referencias

Kim, A., Muhn, M. y Nikolaev, V. (2025). *Financial statement analysis with large language models* (arXiv:2407.17866v3) [Trabajo retirado]. arXiv. https://arxiv.org/abs/2407.17866

OpenAI. (s. f.). *Shaping the future of financial services: Morgan Stanley*. Recuperado el 24 de noviembre de 2026 de https://openai.com/index/morgan-stanley/
