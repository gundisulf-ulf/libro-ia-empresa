# Capítulo 13. IA en la innovación y el desarrollo de productos

La IA acelera cada fase del desarrollo de productos: encontrar oportunidades, generar y filtrar ideas, diseñar, prototipar, probar con usuarios y lanzar. En 2024 el cambio más visible era generar imágenes de conceptos. En 2026 un equipo pequeño puede pasar de una idea a un prototipo funcional de software en una tarde, simular cientos de variantes de una pieza o entrevistar a decenas de usuarios con un asistente que después sintetiza los hallazgos. La velocidad ya no es el cuello de botella; el criterio para decidir qué merece la pena construir, sí.

## Objetivos de aprendizaje

- Aplicar la IA en las fases del proceso de innovación, de la exploración al lanzamiento.
- Distinguir los usos de la IA en productos físicos y en productos digitales.
- Explicar el prototipado rápido con IA y el desarrollo asistido de software.
- Identificar los riesgos de propiedad intelectual, calidad y responsabilidad.

## 13.1 Exploración: tendencias y necesidades

Los asistentes de investigación pueden revisar en horas literatura científica, patentes, informes de mercado, reseñas de clientes y conversaciones en redes sociales para identificar necesidades no cubiertas y tendencias emergentes. Su aportación es la amplitud. El riesgo es confundir volumen con evidencia: un tema muy comentado no es necesariamente una necesidad por la que alguien pagará.

## 13.2 Ideación y selección

Los modelos de lenguaje generan muchas ideas rápidamente. Los estudios experimentales muestran que mejoran la productividad y la calidad media de las propuestas, pero tienden a reducir su diversidad: muchas personas que usan el mismo asistente acaban proponiendo ideas parecidas. Buenas prácticas:

- Generar primero ideas propias y usar la IA después para ampliarlas, combinarlas o criticarlas.
- Pedir explícitamente alternativas muy distintas entre sí.
- Usar la IA para evaluar ideas con criterios explícitos (deseabilidad, viabilidad, factibilidad), pero contrastar con datos reales de clientes.

El estudio de referencia sobre este efecto es el de Doshi y Hauser (2024). Pidieron a cientos de personas que escribieran relatos breves, unas sin ayuda y otras con ideas sugeridas por un modelo de lenguaje. Los relatos escritos con ayuda de la IA fueron valorados como más creativos y mejor escritos, sobre todo los de las personas menos creativas de partida. Pero los relatos del grupo con IA se parecían más entre sí. Los autores lo describen como un dilema social: cada persona sale ganando, pero el conjunto pierde diversidad. Para un equipo de innovación, eso significa que la IA ayuda a mejorar la calidad media de las ideas, pero puede empobrecer la cartera si todos la usan de la misma forma.

## 13.3 Diseño y prototipado

En **productos físicos**, el diseño generativo propone geometrías optimizadas (capítulo 11), y la simulación por ordenador sustituye muchos prototipos físicos. Los grandes proveedores de software de ingeniería han integrado asistentes que ayudan a configurar simulaciones e interpretar resultados.

En **productos digitales**, el cambio es mayor. Los asistentes y agentes de programación permiten crear prototipos funcionales a partir de una descripción en lenguaje natural, una práctica conocida informalmente como *vibe coding*. Esto acelera el aprendizaje con usuarios, pero un prototipo no es un producto: antes de ponerlo en producción hay que revisar la seguridad, la calidad del código, la accesibilidad y el tratamiento de datos.

La velocidad en el desarrollo de software también se ha medido. En un experimento controlado, Peng et al. (2023) pidieron a programadores que implementaran un servidor web en JavaScript lo más rápido posible. Quienes usaron GitHub Copilot terminaron un 55,8 % más rápido que el grupo de control. Es una tarea acotada y bien definida, justo el tipo de trabajo en el que la IA rinde más; en proyectos grandes, con código heredado y requisitos ambiguos, las ganancias suelen ser menores y más difíciles de medir.

## 13.4 Investigación con usuarios

La IA ayuda a preparar guías de entrevista, transcribir y sintetizar sesiones, agrupar hallazgos y redactar informes. Algunos proveedores ofrecen «usuarios sintéticos», es decir, perfiles simulados por un modelo de lenguaje. Son útiles para preparar una entrevista o detectar preguntas mal formuladas, pero no sustituyen a clientes reales: un modelo reproduce lo que es plausible, no lo que una persona concreta haría.

## 13.5 Productos con IA dentro

Cada vez más productos incorporan funciones de IA: un asistente dentro de una aplicación, recomendaciones personalizadas o un agente que actúa por el usuario. Diseñar estos productos plantea preguntas nuevas:

- **Coste variable**: cada uso consume capacidad de cómputo; el modelo de precios debe tenerlo en cuenta.
- **Calidad no determinista**: las respuestas varían; hacen falta conjuntos de pruebas (*evals*) que midan la calidad antes de cada cambio.
- **Dependencia del proveedor del modelo**: conviene poder cambiar de modelo sin rehacer el producto.
- **Cumplimiento**: obligaciones de transparencia del Reglamento de IA y, si el uso es de alto riesgo, requisitos adicionales.

## 13.6 Propiedad intelectual y responsabilidad

- En la mayoría de jurisdicciones, la protección por derecho de autor o patente exige una aportación humana significativa. Documentar qué hizo la persona y qué hizo la IA es una buena práctica.
- Los contenidos generados pueden parecerse a obras protegidas; hay que revisar antes de usar comercialmente.
- La Directiva de responsabilidad por productos defectuosos (UE 2024/2853), que los Estados deben aplicar desde diciembre de 2026, incluye expresamente el software y los sistemas de IA como productos.

## Caso real: Moderna y la IA en toda la organización

La farmacéutica Moderna, conocida por su vacuna de ARN mensajero contra la COVID-19, fue una de las primeras empresas en extender la IA generativa a todas sus áreas. Empezó a colaborar con OpenAI a principios de 2023 y, a los dos meses de implantar ChatGPT Enterprise, sus empleados habían creado 750 asistentes personalizados. Según los datos difundidos entonces, cada usuario mantenía de media 120 conversaciones a la semana y el 40 % de los usuarios había creado al menos un asistente (MobiHealthNews, s. f.).

Su consejero delegado, Stéphane Bancel, explicó el enfoque: revisar cada proceso de negocio, del jurídico a la investigación, la fabricación o el área comercial, y pensar cómo rediseñarlo con IA. No se trataba de un proyecto de innovación aislado, sino de un cambio en la forma de trabajar de toda la empresa.

El caso muestra que la innovación con IA no depende solo de un laboratorio o un equipo especializado. Cuando miles de empleados pueden crear sus propias herramientas, la innovación se distribuye. Pero también plantea las preguntas de los apartados 13.5 y 13.6: quién valida la calidad de cientos de asistentes, quién responde de sus errores y cómo se evita que cada departamento resuelva el mismo problema por separado.

**Preguntas:**

1. ¿Qué ventajas tiene que los empleados creen sus propios asistentes frente a un equipo central que los desarrolle?
2. ¿Cómo organizarías la revisión de 750 asistentes creados en dos meses?
3. ¿Qué indicadores usarías para saber si esta adopción masiva mejora la innovación de la empresa?

## Caso práctico: diez prototipos en un mes

*Caso ilustrativo elaborado con fines docentes.*

Una empresa de software de gestión para clínicas veterinarias crea un equipo de innovación de tres personas con agentes de programación. En un mes construyen diez prototipos funcionales. Los clientes muestran interés en cuatro. El director técnico se niega a integrar ninguno en el producto principal porque el código «no cumple los estándares» y nadie lo entiende del todo.

**Preguntas:**

1. ¿Qué ha funcionado y qué no en este enfoque?
2. Diseña el proceso que debería seguir un prototipo para convertirse en una función del producto.
3. ¿Qué métricas usarías para decidir qué prototipos continúan?
4. ¿Cómo afecta la nueva directiva de responsabilidad por productos a esta empresa?

## Ideas clave

- La IA acelera todas las fases de la innovación; el cuello de botella pasa a ser el criterio.
- La ideación con IA mejora la calidad media pero puede reducir la diversidad de ideas.
- Prototipar software es ahora muy rápido, pero un prototipo no es un producto.
- Los usuarios sintéticos ayudan a preparar, no a validar.
- Los productos con IA dentro necesitan evaluaciones continuas y un modelo de costes propio.

## Actividades

1. Genera veinte ideas para un producto con un asistente y analiza cuántas son realmente distintas.
2. Construye con un agente de programación el prototipo de una aplicación sencilla y lista lo que faltaría para publicarla.
3. Diseña un conjunto de diez pruebas para evaluar un asistente integrado en un producto.
4. Debate: ¿debería registrarse como inventor a quien formuló la pregunta a la IA?

## Referencias

Directiva (UE) 2024/2853 del Parlamento Europeo y del Consejo, de 23 de octubre de 2024, sobre responsabilidad por los daños causados por productos defectuosos. *Diario Oficial de la Unión Europea*, L, 18.11.2024.

Doshi, A. R. y Hauser, O. P. (2024). Generative AI enhances individual creativity but reduces the collective diversity of novel content. *Science Advances, 10*(28), eadn5290. https://pubmed.ncbi.nlm.nih.gov/38996021/

MobiHealthNews. (s. f.). *OpenAI expands partnership with Moderna for customizable GPTs*. Recuperado el 24 de noviembre de 2026 de https://mobihealthnews.com/news/openai-expands-partnership-moderna-customizable-gpts

Peng, S., Kalliamvakou, E., Cihon, P. y Demirer, M. (2023). *The impact of AI on developer productivity: Evidence from GitHub Copilot* (arXiv:2302.06590). arXiv. https://arxiv.org/abs/2302.06590
