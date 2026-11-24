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

## 13.3 Diseño y prototipado

En **productos físicos**, el diseño generativo propone geometrías optimizadas (capítulo 11), y la simulación por ordenador sustituye muchos prototipos físicos. Los grandes proveedores de software de ingeniería han integrado asistentes que ayudan a configurar simulaciones e interpretar resultados.

En **productos digitales**, el cambio es mayor. Los asistentes y agentes de programación permiten crear prototipos funcionales a partir de una descripción en lenguaje natural, una práctica conocida informalmente como *vibe coding*. Esto acelera el aprendizaje con usuarios, pero un prototipo no es un producto: antes de ponerlo en producción hay que revisar la seguridad, la calidad del código, la accesibilidad y el tratamiento de datos.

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
