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

**Mini caso: Zillow Offers.** El portal inmobiliario estadounidense Zillow creó en 2018 un negocio de compra y reventa de viviendas basado en su modelo de valoración automática. El modelo estimaba el precio de cada casa, la empresa hacía una oferta inmediata al propietario y después la revendía. En 2021, en pleno cambio de ciclo del mercado, Zillow compró miles de viviendas por encima de lo que luego podía obtener por ellas. En noviembre de ese año anunció el cierre del negocio, una pérdida de unos 304 millones de dólares por el valor de su inventario en un solo trimestre y la reducción de aproximadamente un 25 % de su plantilla. Su consejero delegado lo resumió así: la imprevisibilidad de los precios de la vivienda superaba con mucho lo que habían previsto (Zillow Group, 2021).

El modelo no era malo; lo que falló fue usar una predicción con un margen de error considerable para tomar decisiones de alto importe, a gran volumen y en un mercado que cambiaba. Es la tercera pregunta del apartado: cuánto cuesta equivocarse en cada dirección.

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

La relación entre las personas y los algoritmos tiene además una asimetría curiosa. En una serie de cinco experimentos, Dietvorst, Simmons y Massey (2015) mostraron que las personas pierden la confianza en un algoritmo mucho más rápido que en un ser humano cuando lo ven cometer el mismo error, incluso cuando el algoritmo acierta más que la persona en conjunto. Lo llamaron **aversión a los algoritmos**. Es el reverso del sesgo de automatización: unos directivos confían demasiado en la máquina y otros la abandonan tras el primer fallo visible. Lo razonable es fijar de antemano con qué datos se evaluará el sistema y no juzgarlo por anécdotas.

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

## Referencias

Agrawal, A., Gans, J. y Goldfarb, A. (2018). *Prediction machines: The simple economics of artificial intelligence*. Harvard Business Review Press.

Dietvorst, B. J., Simmons, J. P. y Massey, C. (2015). Algorithm aversion: People erroneously avoid algorithms after seeing them err. *Journal of Experimental Psychology: General, 144*(1), 114-126. https://doi.org/10.1037/xge0000033

Zillow Group. (2021, 2 de noviembre). *Zillow Group reports third-quarter 2021 financial results* [Exhibit 99.1, Form 8-K]. U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1617640/000161764021000085/q32021991.htm
