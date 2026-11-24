# Capítulo 11. IA en la industria manufacturera

La fábrica fue el primer lugar donde la automatización cambió el trabajo, y hoy es donde la IA se encuentra con el mundo físico. A los usos ya consolidados, como el mantenimiento predictivo y la inspección por visión artificial, se han sumado entre 2024 y 2026 los asistentes industriales que permiten a un técnico consultar en lenguaje natural la documentación de una máquina o generar código de autómata, los gemelos digitales de planta completa y los primeros pilotos de robots humanoides en líneas reales. Este capítulo explica qué aporta cada tecnología y qué condiciones necesita para dar resultados.

## Objetivos de aprendizaje

- Explicar las aplicaciones de la IA en mantenimiento, calidad, planificación y diseño.
- Describir el papel de los gemelos digitales y de los asistentes industriales.
- Analizar la evolución de la robótica con IA, de los cobots a los humanoides.
- Identificar los requisitos de datos, conectividad y normativa en la fábrica.

## 11.1 Mantenimiento predictivo

Los sensores registran vibración, temperatura, consumo o presión, y los modelos aprenden qué patrones preceden a una avería. El objetivo es intervenir justo antes del fallo: ni demasiado pronto (mantenimiento innecesario) ni demasiado tarde (parada no planificada).

Condiciones para que funcione:

- Datos históricos con averías registradas y bien etiquetadas, algo que muchas plantas no tienen.
- Integración con el sistema de gestión de mantenimiento, para que la alerta se convierta en una orden de trabajo.
- Un coste de parada suficientemente alto para justificar la inversión.

La IA generativa añade una capa útil: el técnico puede preguntar al asistente por el historial de una máquina, recibir el procedimiento de reparación del manual y documentar la intervención por voz.

## 11.2 Control de calidad y visión artificial

Las cámaras y los modelos de visión inspeccionan cada pieza, detectan defectos superficiales, verifican montajes y miden dimensiones. Los modelos de visión de propósito general han reducido mucho el número de imágenes etiquetadas que hacen falta para entrenar un inspector nuevo, lo que acerca esta tecnología a las pymes. Un buen proyecto mide la tasa de falsos rechazos (piezas buenas descartadas) tanto como la de defectos no detectados.

## 11.3 Planificación de la producción y cadena de suministro

La optimización asigna pedidos a líneas, secuencia la producción y ajusta inventarios a la demanda prevista. La relación con la logística se trata en el capítulo 6. En la fábrica, la novedad es la planificación con agentes que consultan varias fuentes (pedidos, inventario, disponibilidad de máquinas, plazos de proveedores) y proponen un plan que el planificador valida.

## 11.4 Diseño generativo e ingeniería asistida

El diseño generativo propone geometrías que cumplen requisitos de resistencia, peso y fabricación, a menudo para fabricación aditiva. Los asistentes de ingeniería ayudan además a redactar especificaciones, revisar planos, generar código para autómatas programables y buscar en la documentación técnica. Todo código generado para un equipo industrial debe probarse en simulación antes de llegar a la máquina.

## 11.5 Gemelos digitales

Un gemelo digital es una réplica virtual de un producto, una máquina, una línea o una planta, alimentada con datos reales. Permite simular cambios de distribución, probar nuevas secuencias, entrenar robots en un entorno virtual antes de desplegarlos y formar al personal. Su valor crece con la calidad del modelo y de los datos que lo alimentan, y su coste también.

## 11.6 Robótica con IA

| Tipo | Uso típico | Estado en 2026 |
| --- | --- | --- |
| Robot industrial clásico | Soldadura, pintura, paletizado | Maduro; la IA mejora la programación y la visión |
| Robot colaborativo (cobot) | Tareas junto a personas: atornillar, alimentar máquinas, inspeccionar | Muy extendido, también en pymes |
| Robot móvil autónomo | Transporte interno de materiales | Muy extendido en logística y fábricas |
| Robot humanoide | Manipulación general en entornos diseñados para personas | Pilotos en fábricas de automoción y logística; productividad aún por demostrar |

Los modelos fundacionales para robótica, que combinan visión, lenguaje y acción, permiten enseñar tareas con demostraciones en lugar de programarlas paso a paso. Es un campo de inversión intensa; conviene distinguir entre demostraciones y despliegues productivos medidos.

### Qué dice la investigación sobre robots y empleo

Acemoglu y Restrepo (2020) estudiaron el efecto de los robots industriales en los mercados de trabajo locales de Estados Unidos entre 1990 y 2007. Según sus estimaciones, cada robot adicional por cada mil trabajadores redujo la tasa de empleo entre 0,18 y 0,34 puntos porcentuales y los salarios entre un 0,25 % y un 0,5 % en las zonas más expuestas. Los efectos se concentraron en trabajadores de fabricación con tareas rutinarias y sin estudios superiores.

El estudio no dice que la automatización destruya empleo en el conjunto de la economía, porque también genera productividad y nuevas actividades, pero sí que sus costes se reparten de forma desigual entre territorios y perfiles. Para una empresa industrial, esto refuerza la importancia de planificar la recualificación de la plantilla al mismo tiempo que la inversión en robótica.

## Caso real: robots humanoides en la planta de BMW en Spartanburg

BMW es uno de los primeros fabricantes que ha probado robots humanoides en producción real. En su planta de Spartanburg (Carolina del Sur, Estados Unidos), la mayor del grupo, un robot Figure 02 de la empresa Figure AI trabajó durante once meses en el taller de chapa. Su tarea era colocar piezas de chapa en el utillaje para que después se soldaran, un trabajo repetitivo y físicamente exigente. Según BMW, en diez meses de operación el robot contribuyó a la producción de más de 30.000 unidades del BMW X3 (BMW Group, 2026).

En junio de 2026, BMW anunció una segunda fase con el nuevo modelo Figure 03, esta vez en logística interna: el robot toma piezas sin ordenar de grandes contenedores y las coloca en los carros que abastecen la línea en la secuencia de montaje.

El caso permite separar la realidad del ruido mediático:

- **Las tareas elegidas son acotadas y repetitivas**, no trabajo general en la fábrica.
- **BMW no ha publicado métricas de productividad o coste** frente a un robot industrial clásico o a una persona. «Contribuir a producir 30.000 coches» describe la duración del piloto, no su rentabilidad.
- **El valor potencial del humanoide** está en usar puestos de trabajo diseñados para personas sin rediseñar la línea. Si compensa frente a la automatización tradicional es aún una pregunta abierta.

**Preguntas:**

1. ¿Por qué crees que BMW eligió estas dos tareas para probar humanoides?
2. ¿Qué métricas pedirías antes de decidir extender los humanoides a otras plantas?
3. Compara un humanoide con un robot colaborativo para la tarea de colocar piezas en el utillaje.

## 11.7 Datos, conectividad y normativa

La IA industrial necesita conectar el mundo de la operación (autómatas, sensores, sistemas de control) con el de la información (ERP, MES, nube), lo que plantea retos de ciberseguridad tratados en el capítulo 12. En la UE hay tres normas especialmente relevantes:

- El **Reglamento de Datos** (UE 2023/2854), aplicable desde el 12 de septiembre de 2025, da a los usuarios de productos conectados derecho a acceder a los datos que generan. Esto afecta tanto a los fabricantes de maquinaria como a las fábricas que la usan.
- El **Reglamento de Máquinas** (UE 2023/1230), aplicable desde el 20 de enero de 2027, exige considerar los riesgos de los componentes de seguridad con comportamiento autónomo o de aprendizaje.
- El **Reglamento de IA**, que trata como de alto riesgo los componentes de seguridad con IA de productos regulados.

## Caso práctico: el piloto que nunca escaló

*Caso ilustrativo elaborado con fines docentes.*

Un fabricante de componentes de automoción con tres plantas lanzó un piloto de mantenimiento predictivo en una prensa crítica. El modelo anticipó dos averías y evitó una parada de 30 horas. Dos años después, el sistema sigue funcionando solo en esa prensa. Las otras plantas tienen sensores distintos, los datos de mantenimiento se registran en papel y el proveedor cobra por máquina conectada.

**Preguntas:**

1. ¿Qué factores, además de la tecnología, impiden escalar el piloto?
2. Diseña un plan en tres fases para extenderlo a las tres plantas.
3. ¿Qué indicadores usarías para decidir en qué máquinas compensa?
4. ¿Cómo afecta el Reglamento de Datos a la negociación con el fabricante de las prensas?

## Ideas clave

- El mantenimiento predictivo y la visión artificial son las aplicaciones industriales más maduras.
- Los asistentes industriales acercan la documentación y la programación al técnico de planta.
- Los gemelos digitales permiten probar antes de cambiar la realidad.
- Los humanoides están en fase piloto; los cobots y los robots móviles ya son habituales.
- Escalar exige datos, integración y modelo de costes, no solo un buen piloto.

## Actividades

1. Identifica en una fábrica que conozcas tres procesos candidatos a mantenimiento predictivo y justifica el orden.
2. Diseña los indicadores de un proyecto de inspección por visión.
3. Pide a un asistente de IA que genere un programa sencillo para un autómata y lista las pruebas que harías antes de usarlo.
4. Debate: ¿qué tareas de una línea de montaje tiene sentido asignar a un humanoide y cuáles no?

## Referencias

Acemoglu, D. y Restrepo, P. (2020). Robots and jobs: Evidence from US labor markets. *Journal of Political Economy, 128*(6), 2188-2244. https://doi.org/10.1086/705716

BMW Group. (2026, 25 de junio). *BMW Group advances the use of physical AI in production with Figure 03 project in Spartanburg* [Nota de prensa]. https://newsroom.bmwgroup.com/global/bmw-group-advances-the-use-of-physical-ai-in-production-with-figure-03-project-in-spartanburg/

Reglamento (UE) 2023/2854 del Parlamento Europeo y del Consejo, de 13 de diciembre de 2023, sobre normas armonizadas para un acceso justo a los datos y su utilización (Reglamento de Datos). *Diario Oficial de la Unión Europea*, L, 22.12.2023.
