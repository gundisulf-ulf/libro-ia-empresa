# Capítulo 1. Fundamentos de la inteligencia artificial

La inteligencia artificial (IA) ha pasado en pocos años de ser una tecnología de especialistas a convertirse en una herramienta de uso diario en oficinas, fábricas, hospitales y aulas. Desde la llegada de los grandes modelos de lenguaje a finales de 2022, cualquier profesional puede pedir a un sistema de IA que redacte un informe, analice una hoja de cálculo o resuma un contrato. En 2026 el siguiente paso ya está en marcha: los **agentes**, sistemas que no solo responden, sino que planifican y ejecutan tareas en otras aplicaciones. Este capítulo ofrece los conceptos imprescindibles para entender el resto del libro.

## Objetivos de aprendizaje

Al terminar este capítulo, el estudiante será capaz de:

- Definir la inteligencia artificial y distinguir sus principales enfoques: IA basada en reglas, aprendizaje automático, aprendizaje profundo e IA generativa.
- Explicar qué es un modelo de lenguaje y por qué puede producir errores verosímiles («alucinaciones»).
- Diferenciar un asistente conversacional de un agente de IA.
- Identificar los riesgos y principios éticos básicos que acompañan al uso de la IA en la empresa.

## 1.1 ¿Qué es la inteligencia artificial?

La inteligencia artificial es la disciplina que desarrolla sistemas capaces de realizar tareas que, hechas por una persona, requerirían inteligencia: reconocer patrones, comprender y producir lenguaje, razonar, planificar o tomar decisiones. El Reglamento Europeo de IA la define, de forma más operativa, como un sistema basado en máquinas que, a partir de la información que recibe, infiere cómo generar resultados (predicciones, contenidos, recomendaciones o decisiones) que pueden influir en entornos físicos o virtuales.

Esta definición tiene dos consecuencias prácticas para la empresa. La primera es que la IA no es un producto concreto, sino una capacidad que aparece integrada en herramientas muy distintas: el CRM, el programa de contabilidad o el sistema de cámaras de una fábrica. La segunda es que su resultado es siempre una **inferencia**: una estimación probable, no una certeza. Por eso todo uso empresarial de la IA necesita mecanismos de verificación y supervisión humana.

## 1.2 Tipos de inteligencia artificial

La clasificación más útil para un directivo no es la teórica (IA estrecha frente a IA general), sino la que distingue **cómo aprende el sistema** y **qué produce**.

| Enfoque | Cómo funciona | Ejemplo empresarial |
| --- | --- | --- |
| Sistemas basados en reglas | Siguen reglas escritas por expertos («si ocurre A, haz B») | Aprobación automática de gastos por debajo de un importe |
| Aprendizaje automático (*machine learning*) | Aprende patrones a partir de datos históricos para predecir o clasificar | Previsión de ventas, puntuación de clientes potenciales |
| Aprendizaje profundo (*deep learning*) | Redes neuronales con muchas capas que aprenden representaciones complejas | Reconocimiento de defectos en imágenes de una línea de producción |
| IA generativa | Modelos que generan contenido nuevo (texto, imagen, audio, código) | Redacción de propuestas comerciales, creatividades publicitarias |
| Agentes de IA | Modelos generativos que planifican pasos y usan herramientas para completar un objetivo | Un agente que recibe un pedido por correo, lo registra en el ERP y confirma al cliente |

La distinción entre **IA estrecha** (especializada en una tarea) e **IA general** (capaz de cualquier tarea intelectual humana) sigue siendo útil en el debate público. Todos los sistemas disponibles en 2026 son, en sentido estricto, sistemas especializados, aunque los grandes modelos de lenguaje cubren un abanico de tareas mucho más amplio que la IA de hace una década.

## 1.3 Aprendizaje automático: aprender de los datos

El aprendizaje automático es el núcleo de la IA moderna. En lugar de programar cada regla, se proporcionan ejemplos al sistema y este ajusta un modelo matemático que generaliza a casos nuevos. Hay tres modalidades principales:

- **Aprendizaje supervisado.** El modelo se entrena con datos etiquetados (por ejemplo, transacciones marcadas como fraudulentas o legítimas) y aprende a predecir la etiqueta en casos nuevos. Es la base de la previsión de demanda, el *scoring* de crédito o la detección de fraude.
- **Aprendizaje no supervisado.** El modelo busca estructura en datos sin etiquetar. La segmentación de clientes mediante técnicas de *clustering* es el ejemplo clásico.
- **Aprendizaje por refuerzo.** Un agente aprende por ensayo y error, recibiendo recompensas cuando acierta. Se usa en robótica, optimización de rutas y, desde 2023, en el ajuste de los modelos de lenguaje para que sigan instrucciones y razonen mejor.

La calidad de un modelo depende sobre todo de la calidad de sus datos. Datos incompletos, desactualizados o sesgados producen modelos que fallan o discriminan, por sofisticado que sea el algoritmo.

## 1.4 Del aprendizaje profundo a los modelos de lenguaje

El aprendizaje profundo utiliza redes neuronales artificiales con muchas capas. Su gran salto llegó en 2017 con la arquitectura **transformer**, que permitió entrenar modelos sobre cantidades enormes de texto. De ahí surgieron los **grandes modelos de lenguaje** (LLM, por sus siglas en inglés), entrenados para predecir la siguiente palabra de un texto y ajustados después para seguir instrucciones.

Conviene retener cinco ideas sobre estos modelos:

1. **Son modelos fundacionales.** Un mismo modelo sirve para redactar, resumir, traducir, clasificar, programar o analizar datos, sin entrenarlo de nuevo para cada tarea.
2. **Son multimodales.** Los modelos actuales procesan texto, imágenes, documentos, audio y, en muchos casos, vídeo.
3. **Pueden razonar por pasos.** Los modelos «de razonamiento» dedican más cálculo a pensar antes de responder, lo que mejora su rendimiento en problemas matemáticos, de planificación o de programación.
4. **Pueden equivocarse con aplomo.** Como generan el texto más probable, a veces producen datos, citas o cifras falsas con apariencia convincente. Este fenómeno se llama **alucinación** y obliga a verificar toda información relevante.
5. **Trabajan con un contexto limitado.** El modelo solo «sabe» lo que aprendió en su entrenamiento (hasta una fecha de corte) y lo que se le proporciona en la conversación. Por eso las empresas les conectan sus propios documentos y datos.

## 1.5 Conceptos clave de la IA generativa en la empresa

- **Prompt (instrucción).** Texto con el que se pide algo al modelo. Una buena instrucción indica el objetivo, el contexto, el formato de respuesta y las restricciones.
- **RAG (generación aumentada por recuperación).** Técnica que busca la información relevante en los documentos de la empresa y se la entrega al modelo para que responda basándose en ella. Reduce las alucinaciones y permite citar fuentes internas.
- **Ajuste fino (*fine-tuning*).** Reentrenamiento de un modelo con ejemplos propios para especializarlo. Es más costoso que el RAG y se reserva para casos concretos.
- **Token.** Unidad de texto con la que trabajan los modelos (aproximadamente, una parte de una palabra). El coste de uso de las API se calcula por tokens.
- **Skill (habilidad).** Paquete de instrucciones, y opcionalmente archivos, que enseña a un asistente a realizar una tarea concreta de forma repetible. En 2026 Claude, ChatGPT y Gemini adoptan este formato, que sustituye a los antiguos GPTs y Gems. Los asistentes que acompañan a este libro son skills.
- **MCP (Model Context Protocol).** Estándar abierto para conectar asistentes y agentes con aplicaciones y fuentes de datos externas. Desde diciembre de 2025 lo gestiona la Agentic AI Foundation, dentro de la Linux Foundation.

## 1.6 Asistentes y agentes

Un **asistente** responde a lo que el usuario le pide en cada momento. Un **agente** recibe un objetivo y decide por sí mismo una secuencia de pasos: consulta fuentes, usa herramientas (correo, hoja de cálculo, CRM), comprueba resultados y continúa hasta terminar o hasta necesitar la confirmación de una persona.

Los agentes amplían mucho el alcance de la automatización, pero también los riesgos: un error ya no es solo un texto equivocado, sino una acción ejecutada en un sistema real. Por eso los despliegues responsables de agentes limitan sus permisos al mínimo imprescindible, piden confirmación humana antes de acciones sensibles y registran todo lo que hacen.

## 1.7 Principios éticos y riesgos

La adopción de la IA plantea cuestiones que la empresa debe gestionar desde el principio:

- **Privacidad y protección de datos.** Introducir datos personales o confidenciales en herramientas no autorizadas puede vulnerar el RGPD y los secretos empresariales.
- **Sesgos y discriminación.** Los modelos reproducen los sesgos presentes en sus datos. El riesgo es máximo en decisiones sobre personas: contratación, crédito, seguros o acceso a servicios.
- **Transparencia y explicabilidad.** Las personas afectadas tienen derecho a saber cuándo interactúan con una IA y, en muchos casos, a una explicación de las decisiones que les afectan.
- **Fiabilidad.** Las alucinaciones obligan a verificar y a mantener a una persona responsable del resultado.
- **Seguridad.** Los sistemas de IA abren nuevas vías de ataque, como la inyección de instrucciones maliciosas a través de documentos o páginas web.
- **Propiedad intelectual.** Conviene revisar los términos de uso de cada herramienta y el origen de los contenidos generados.
- **Impacto en el empleo.** La IA transforma tareas y perfiles profesionales; la formación y la gestión del cambio son responsabilidad de la dirección.

En la Unión Europea, estos principios se concretan en el **Reglamento Europeo de IA** (Reglamento (UE) 2024/1689), que se estudia en los capítulos 2 y 20.

## 1.8 Hacia dónde va la IA

Las tendencias que más afectarán a la empresa en los próximos años son la generalización de los agentes en los programas de gestión, la integración de la IA en el trabajo diario (correo, documentos, reuniones), la reducción del coste por tarea y la creciente exigencia regulatoria. La pregunta para las organizaciones ya no es si usar IA, sino **para qué, con qué controles y cómo medir su valor**. A eso se dedica el resto del libro.

### Qué tareas quedan expuestas a la IA

Un estudio de investigadores de OpenAI y de la Universidad de Pensilvania estimó qué parte del trabajo podría verse afectada por los modelos de lenguaje (Eloundou et al., 2023). El método no mide empleos sustituidos, sino **exposición**: si una herramienta basada en un modelo de lenguaje podría reducir al menos a la mitad el tiempo de una tarea manteniendo la calidad. Clasificaron así las tareas de cientos de ocupaciones de Estados Unidos.

Según sus estimaciones, en torno al 80 % de los trabajadores tienen al menos un 10 % de sus tareas expuestas, y cerca del 19 % tienen expuesta al menos la mitad. Alrededor del 15 % de todas las tareas podrían hacerse mucho más rápido solo con el modelo. Si se añaden programas construidos sobre él, como los agentes, la cifra sube a entre el 47 % y el 56 %.

Dos matices importantes: la exposición es mayor en ocupaciones cualificadas y bien pagadas, al contrario que en anteriores olas de automatización, y estar expuesto no significa desaparecer, porque muchas tareas pasan de hacerse a supervisarse. Por eso este libro insiste en rediseñar procesos, no solo en sustituir tareas.

## Caso real: ChatGPT y la adopción más rápida de la historia

OpenAI lanzó ChatGPT el 30 de noviembre de 2022 como una «vista previa de investigación», sin campaña publicitaria. En enero de 2023 tenía ya unos 100 millones de usuarios activos mensuales, según un análisis del banco UBS basado en datos de tráfico web. Los analistas no recordaban un crecimiento así: TikTok había necesitado unos nueve meses para alcanzar esa cifra e Instagram, más de dos años (Hu, 2023).

La tecnología no era nueva. Los modelos GPT existían desde 2018 y las empresas podían usarlos a través de una API desde 2020. Lo que cambió fue la **interfaz**: una conversación en lenguaje natural, gratuita y sin instalar nada. Por primera vez, cualquier empleado podía probar la IA generativa sin pedir permiso a nadie.

Ese fue también el origen de un problema que aún persiste: la IA en la sombra. Antes de que las empresas tuvieran políticas, contratos o formación, sus empleados ya usaban asistentes con datos de clientes y documentos internos. Varias grandes empresas restringieron su uso en 2023 tras detectar que se habían introducido datos confidenciales. La lección para la dirección es que la adopción de la IA no empieza con una decisión de la empresa, sino con el uso que los empleados ya están haciendo. El capítulo 20 explica cómo gobernarlo.

**Preguntas:**

1. ¿Por qué una interfaz conversacional aceleró tanto la adopción de una tecnología que ya existía?
2. ¿Qué riesgos genera que los empleados adopten una herramienta antes que la empresa?
3. Compara la adopción de ChatGPT con la de otra tecnología empresarial que conozcas.

## Caso práctico: la primera semana con IA en una gestoría

*Caso ilustrativo elaborado con fines docentes.*

Una gestoría de 25 personas en Zaragoza decide probar un asistente de IA generativa. La primera semana, cada empleado lo usa a su manera: unos redactan correos a clientes, otros pegan nóminas para revisar errores y un tercero pide al asistente la normativa fiscal vigente para una consulta. El viernes, la socia directora detecta tres problemas: se han introducido datos personales de clientes en una cuenta gratuita, una respuesta fiscal citaba un artículo derogado y nadie sabe cuánto tiempo se ha ahorrado.

**Preguntas:**

1. ¿Qué conceptos de este capítulo explican cada uno de los tres problemas?
2. Propón tres reglas de uso para la segunda semana.
3. ¿Qué técnica de las vistas en el apartado 1.5 ayudaría a que el asistente responda con la normativa vigente de la gestoría?

## Ideas clave

- La IA genera inferencias probables, no certezas: siempre requiere verificación y supervisión humana.
- El aprendizaje automático aprende de datos; su calidad depende de la de esos datos.
- Los grandes modelos de lenguaje son fundacionales, multimodales y capaces de razonar, pero pueden alucinar.
- RAG, skills y MCP son las piezas con las que las empresas conectan la IA a su conocimiento y a sus sistemas.
- Los agentes ejecutan acciones, por lo que exigen permisos mínimos, confirmación humana y trazabilidad.

## Actividades

1. Explica con tus palabras la diferencia entre aprendizaje supervisado y no supervisado, con un ejemplo de tu sector.
2. Pide a un asistente de IA un dato estadístico concreto con su fuente. Verifica la fuente y describe el resultado.
3. Describe un proceso de tu entorno que podría hacer un agente. ¿Qué acciones deberían requerir confirmación humana?
4. Debate: ¿qué cambia para una empresa cuando pasa de usar asistentes a usar agentes?

## Referencias

Agrawal, A., Gans, J. y Goldfarb, A. (2018). *Prediction machines: The simple economics of artificial intelligence*. Harvard Business Review Press.

Eloundou, T., Manning, S., Mishkin, P. y Rock, D. (2023). *GPTs are GPTs: An early look at the labor market impact potential of large language models* (arXiv:2303.10130). arXiv. https://arxiv.org/abs/2303.10130

Hu, K. (2023, 2 de febrero). ChatGPT sets record for fastest-growing user base - analyst note. *Reuters*. https://www.thestar.com.my/tech/tech-news/2023/02/02/chatgpt-sets-record-for-fastest-growing-user-base---analyst-note
