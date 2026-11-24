# Capítulo 4. IA en la toma de decisiones empresariales

Decidir es la función esencial de la dirección. La IA no decide por los directivos, pero cambia la materia prima de sus decisiones: más datos, previsiones más frecuentes, escenarios simulados en minutos y la posibilidad de preguntar a los datos en lenguaje natural. Este capítulo analiza cómo aprovechar esas capacidades sin caer en sus trampas: la falsa precisión, la automatización de sesgos y la dependencia acrítica.

## Objetivos de aprendizaje

- Distinguir entre decisiones que la IA puede automatizar, apoyar o solo informar.
- Explicar el papel del análisis predictivo, la optimización y la simulación en la toma de decisiones.
- Describir la inteligencia de negocio conversacional y los agentes de análisis.
- Aplicar principios de supervisión humana, transparencia y responsabilidad en decisiones apoyadas por IA.

## 4.1 Qué decisiones puede asumir la IA

Una forma útil de clasificar las decisiones es por su **frecuencia** y su **impacto**:

| Tipo de decisión | Ejemplo | Papel de la IA |
| --- | --- | --- |
| Frecuente y de bajo impacto | Precio de un producto en una tienda online, aprobación de un gasto pequeño | Puede automatizarse con reglas y modelos, con revisión de excepciones |
| Frecuente y de impacto medio | Reposición de stock, priorización de clientes potenciales | La IA recomienda y la persona supervisa por muestreo o por umbrales |
| Poco frecuente y de alto impacto | Abrir un mercado, adquirir una empresa, cerrar una planta | La IA informa con análisis y escenarios; decide la dirección |
| Decisiones sobre personas | Contratación, crédito, promociones | Requieren supervisión humana significativa y, en la UE, a menudo son de alto riesgo |

Como explican Agrawal, Gans y Goldfarb en *Prediction Machines*, la IA abarata la **predicción**, pero el **juicio** (qué importa, qué riesgo se acepta, qué valores se priorizan) sigue siendo humano. Al abaratarse la predicción, el juicio se vuelve más valioso.

## 4.2 Análisis predictivo

El análisis predictivo usa datos históricos para estimar resultados futuros: demanda, abandono de clientes, impagos, averías. Sus técnicas van de la regresión clásica y los árboles de decisión a los modelos de aprendizaje profundo. Para un directivo, las preguntas clave no son técnicas:

- ¿Con qué datos se ha entrenado el modelo, y siguen representando la realidad actual?
- ¿Cuál es su margen de error, y cuánto cuesta equivocarse en cada dirección?
- ¿Qué decisión cambiaría con esta predicción? Si ninguna, la predicción no aporta valor.

## 4.3 Optimización y simulación

La **optimización** busca la mejor solución entre muchas posibles respetando restricciones: asignar personal a turnos, planificar la producción o repartir un presupuesto. La **simulación** permite probar decisiones en un modelo antes de aplicarlas a la realidad, desde una variación de precios hasta un gemelo digital de una fábrica. Los modelos de lenguaje facilitan ambas cosas porque permiten plantear el problema en lenguaje natural y traducirlo a un modelo formal, que luego debe revisarse.

## 4.4 Inteligencia de negocio conversacional

Las herramientas de inteligencia de negocio (BI) han incorporado asistentes y agentes que responden preguntas en lenguaje natural sobre los datos de la empresa, crean gráficos y redactan resúmenes. Es el caso de Copilot en Power BI, de los agentes de Tableau, de Looker con Gemini, de Spotter en ThoughtSpot o de Genie en Databricks.

Su valor depende de una condición: una **capa semántica** bien gobernada, es decir, definiciones únicas y documentadas de cada métrica («venta», «cliente activo», «margen»). Sin ella, dos personas que hacen la misma pregunta pueden obtener respuestas distintas. La democratización del análisis exige más gobierno de datos, no menos.

## 4.5 Asistentes y agentes para directivos

Los asistentes generativos sirven a la dirección para preparar reuniones, resumir informes extensos, contrastar argumentos o generar escenarios. Los agentes de análisis pueden ejecutar una investigación completa: buscar datos internos y externos, calcular, redactar un informe y citar sus fuentes. Usados con criterio, amplían la capacidad de análisis. Usados sin él, generan una ilusión de rigor: textos convincentes basados en datos que nadie ha comprobado.

## 4.6 Sesgos humanos y sesgos algorítmicos

La IA puede reducir algunos sesgos humanos (anclaje, exceso de confianza, efecto de la última experiencia) al aportar datos sistemáticos. Pero introduce otros:

- **Sesgo de automatización**: tendencia a aceptar la recomendación de la máquina sin cuestionarla.
- **Sesgo en los datos**: el modelo reproduce los patrones del pasado.
- **Falsa precisión**: una cifra con decimales no es más cierta por tenerlos.
- **Complacencia del asistente**: los modelos conversacionales tienden a dar la razón al usuario si este insiste.

Técnicas como el *pre-mortem* (imaginar que la decisión ha fracasado y explicar por qué), la búsqueda deliberada de argumentos en contra o la comparación de varias opciones con criterios ponderados ayudan a contrarrestar ambos tipos de sesgo.

## 4.7 Ética, transparencia y responsabilidad

Una decisión apoyada por IA sigue teniendo un responsable humano. Buenas prácticas:

- **Documentar** qué información y qué modelos se usaron.
- **Explicar** a los afectados los criterios principales, en especial en decisiones sobre personas, como exigen el RGPD y el Reglamento Europeo de IA.
- **Supervisar** de forma significativa: la persona que supervisa debe entender el sistema y tener autoridad real para no seguir su recomendación.
- **Revisar** periódicamente los resultados de las decisiones automatizadas.

## Caso práctico: ¿abrir una segunda tienda o crecer en línea?

*Caso ilustrativo elaborado con fines docentes.*

Una tienda de bicicletas de Sevilla factura 1,8 millones de euros, el 15 % en línea. El socio mayoritario quiere abrir una segunda tienda en Málaga. La socia responsable de la parte digital propone invertir lo mismo en la tienda en línea y en la logística. Han pedido a un asistente de IA que analice ambas opciones, y la respuesta recomienda claramente la tienda física, con cifras de rentabilidad muy precisas.

**Preguntas:**

1. ¿Qué preguntas harías sobre el origen de las cifras de la respuesta?
2. Construye una matriz de decisión con al menos cinco criterios ponderados.
3. Haz un pre-mortem de cada opción.

## Ideas clave

- La IA abarata la predicción; el juicio humano gana valor.
- La automatización es adecuada en decisiones frecuentes y de bajo impacto; en las de alto impacto, la IA informa.
- La BI conversacional exige una capa semántica gobernada.
- El sesgo de automatización y la falsa precisión son riesgos tan reales como los sesgos humanos.
- Toda decisión apoyada por IA necesita un responsable humano, documentación y supervisión significativa.

## Actividades

1. Clasifica diez decisiones de una empresa que conozcas según la tabla del apartado 4.1.
2. Formula la misma pregunta de negocio a dos asistentes de IA y compara sus respuestas y supuestos.
3. Diseña la capa semántica mínima (cinco métricas) de un cuadro de mando comercial.
4. Debate: ¿debería un consejo de administración documentar el uso de IA en sus decisiones?
