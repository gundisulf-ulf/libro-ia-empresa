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
