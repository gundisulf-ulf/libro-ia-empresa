# Capítulo 20. Cómo implantar la IA en la empresa

Los capítulos anteriores han mostrado qué puede hacer la IA en cada función y sector. Este último capítulo trata de cómo llevarlo a la práctica. Los datos de 2026 son claros: casi todas las organizaciones usan IA, pero solo una minoría obtiene un impacto apreciable en sus resultados. Según el informe de McKinsey de 2026, en torno al 6 % de las empresas encuestadas se comportan como «alto rendimiento» y lo que las distingue no es la tecnología que usan, sino cómo la gestionan: rediseñan procesos, tienen el apoyo visible de la dirección, invierten en las personas y miden el valor. Este capítulo ofrece un método para pasar de los pilotos al impacto.

## Objetivos de aprendizaje

- Diseñar una estrategia de IA alineada con los objetivos de negocio y priorizar casos de uso.
- Establecer un modelo de gobierno de la IA, con inventario, políticas y responsables.
- Elaborar un plan de cumplimiento del Reglamento Europeo de IA adaptado al tamaño de la empresa.
- Seleccionar herramientas y proveedores con criterios de seguridad, coste y dependencia.
- Construir un caso de negocio y un sistema de medición del valor.
- Planificar la gestión del cambio y la alfabetización en IA.

## 20.1 De la experimentación al impacto

Muchas organizaciones han recorrido tres etapas:

1. **Uso individual**: los empleados usan asistentes por su cuenta, a menudo sin aprobación (la «IA en la sombra»).
2. **Pilotos**: proyectos aislados que funcionan en pequeño, pero no escalan.
3. **Transformación**: la IA se integra en los procesos, que se rediseñan en torno a ella, con agentes que ejecutan tareas y personas que supervisan.

El salto de la segunda a la tercera etapa es el más difícil. Exige decidir qué procesos se rediseñan, quién es responsable de cada uno y cómo se mide el resultado.

Otros estudios llegan a conclusiones parecidas. El informe *The GenAI Divide: State of AI in Business 2025*, del proyecto NANDA del MIT, dirigido por Aditya Challapally, se basó en 150 entrevistas con directivos, una encuesta a 350 empleados y el análisis de 300 implantaciones públicas. Concluyó que solo en torno al 5 % de los pilotos de IA generativa lograba una aceleración rápida de los ingresos; la gran mayoría se estancaba sin un impacto apreciable en la cuenta de resultados. Comprar herramientas a proveedores especializados y trabajar con socios funcionaba en torno al 67 % de las veces, mientras que los desarrollos internos lo lograban con una frecuencia tres veces menor (Estrada, 2025). Las cifras deben leerse con cautela, porque el estudio es exploratorio, pero el mensaje coincide con el de McKinsey: el obstáculo no es el modelo, sino la integración en el trabajo real.

## 20.2 Estrategia y cartera de casos de uso

Una estrategia de IA útil cabe en pocas páginas y responde a cuatro preguntas: qué objetivos de negocio queremos mover, en qué procesos, con qué recursos y con qué límites.

Para priorizar casos de uso, una matriz sencilla cruza **valor** (ingresos, costes, calidad, riesgo, experiencia del cliente o del empleado) y **viabilidad** (datos disponibles, complejidad técnica, riesgo regulatorio, disposición del equipo). Conviene mantener una cartera equilibrada:

- **Victorias rápidas**: asistentes generales para toda la plantilla, con formación. Generan aprendizaje y apoyo.
- **Procesos clave**: dos o tres procesos con impacto económico relevante que se rediseñan a fondo.
- **Apuestas**: algún proyecto exploratorio con potencial de cambiar el modelo de negocio.

## 20.3 Gobierno de la IA

El gobierno de la IA no es un comité que dice que no, sino el conjunto de reglas que permite decir que sí con seguridad. Elementos mínimos:

| Elemento | Contenido |
| --- | --- |
| Responsable | Una persona de la dirección responde de la IA en la organización; en empresas grandes, apoyada por un comité con negocio, tecnología, legal, protección de datos, seguridad y personas |
| Inventario | Lista de todos los sistemas de IA en uso o en desarrollo, con su finalidad, proveedor, datos que usan, responsable y nivel de riesgo |
| Política de uso | Qué herramientas están aprobadas, qué datos pueden usarse en cada una, qué usos están prohibidos y cómo se declara el uso |
| Evaluación previa | Un procedimiento proporcionado al riesgo para aprobar nuevos usos |
| Seguimiento | Revisión periódica de resultados, incidentes y cambios de los proveedores |

Para organizaciones que quieran certificarse, la norma ISO/IEC 42001 ofrece un sistema de gestión de la IA compatible con las normas de calidad y seguridad de la información. El NIST AI RMF (capítulo 14) es una alternativa gratuita y flexible.

## 20.4 Plan de cumplimiento del Reglamento de IA

El calendario del Reglamento (UE) 2024/1689, modificado por el Reglamento (UE) 2026/1744, es el siguiente:

| Fecha | Qué se aplica |
| --- | --- |
| 2 de febrero de 2025 | Prácticas prohibidas (art. 5) y alfabetización en IA (art. 4, suavizado en 2026) |
| 2 de agosto de 2025 | Obligaciones de los modelos de IA de uso general y régimen de gobernanza y sanciones |
| 2 de agosto de 2026 | Obligaciones de transparencia (art. 50): informar de la interacción con IA y marcar contenido sintético |
| 2 de diciembre de 2027 | Sistemas de alto riesgo del anexo III (empleo, crédito, educación, servicios esenciales, etc.) |
| 2 de agosto de 2028 | Sistemas de alto riesgo integrados en productos regulados (anexo I) |

Pasos para una empresa usuaria (en la terminología del Reglamento, «responsable del despliegue»):

1. **Inventariar** los sistemas de IA y clasificarlos: prohibido, alto riesgo, con obligaciones de transparencia o riesgo mínimo.
2. **Eliminar** cualquier práctica prohibida, como el reconocimiento de emociones en el trabajo.
3. **Aplicar la transparencia**: avisos en chatbots y agentes, marcado de contenido sintético y de ultrasuplantaciones (*deepfakes*).
4. **Preparar el alto riesgo**: si se usa un sistema de alto riesgo, exigir al proveedor la documentación, asignar supervisión humana competente, conservar registros, informar a los trabajadores y, cuando proceda, hacer la evaluación de impacto en derechos fundamentales.
5. **Formar** a las personas que usan y supervisan los sistemas.

En España, la Agencia Española de Supervisión de la Inteligencia Artificial (AESIA) es la autoridad de referencia y publica guías prácticas. Recuerda que el RGPD, la normativa laboral y la de consumo se aplican a la vez.

## 20.5 Datos y seguridad

- **Clasificar la información** y decidir qué categorías pueden usarse en cada herramienta.
- **Contratar versiones empresariales**, con compromiso de no usar los datos para entrenar, controles de acceso, registros de auditoría y ubicación de los datos conocida.
- **Firmar el contrato de encargo de tratamiento** y revisar las transferencias internacionales.
- **Controlar los conectores y los agentes**: permisos mínimos, aprobación de servidores MCP y complementos, y registro de acciones (capítulo 12).
- **Preparar los datos propios**: la calidad, la documentación y una capa semántica gobernada (capítulo 4) son condiciones para que la IA aporte valor.

## 20.6 Selección de herramientas y proveedores

La decisión ya no es «construir o comprar», sino en qué combinación:

- **Asistentes generales empresariales** para toda la plantilla.
- **IA integrada en las aplicaciones** que ya se usan (CRM, ERP, ofimática, atención al cliente).
- **Agentes y desarrollos propios** sobre plataformas de modelos, para procesos diferenciales.

Criterios de selección:

| Criterio | Preguntas |
| --- | --- |
| Valor | ¿Resuelve un problema prioritario? ¿Lo hemos probado con nuestros datos? |
| Seguridad y cumplimiento | ¿Dónde están los datos? ¿Se usan para entrenar? ¿Qué certificaciones tiene? ¿Facilita la documentación del Reglamento? |
| Coste total | Licencias, consumo de tokens, integración, formación y mantenimiento |
| Dependencia | ¿Podemos cambiar de modelo o de proveedor? ¿Usa estándares abiertos como MCP o el formato de *skills*? |
| Madurez del proveedor | Solvencia, hoja de ruta, soporte en nuestro idioma |

El mercado cambia muy deprisa: productos que se renombran, se fusionan o desaparecen en meses. Los contratos cortos y la arquitectura abierta reducen el riesgo.

## 20.7 Caso de negocio y medición del valor

Un caso de negocio de IA debe estimar:

- **Beneficios**: horas ahorradas que se reasignan a tareas de valor (no horas teóricas), aumento de ingresos, reducción de errores, mejora de la satisfacción.
- **Costes**: licencias, consumo variable, integración, gobierno, formación y el tiempo del equipo.
- **Riesgos**: probabilidad e impacto de errores, incumplimientos o dependencia.

Y debe medirse después. Indicadores habituales: adopción (usuarios activos y frecuencia), productividad del proceso (tiempo de ciclo, volumen), calidad (errores, retrabajo), resultado de negocio (ingresos, costes, satisfacción) y riesgo (incidentes). El informe de McKinsey de 2026 señala que una de cada cinco organizaciones ya considera el coste de uso, incluidos los tokens, un límite para ampliar la IA: el coste variable debe vigilarse desde el principio.

## 20.8 Personas, cambio y alfabetización en IA

La adopción es sobre todo un reto humano. Claves:

- **Liderazgo visible**: la dirección usa la IA y explica para qué.
- **Formación por niveles**: alfabetización básica para todos; formación por función; formación avanzada para quienes diseñan procesos y supervisan sistemas.
- **Comunidades de práctica**: personas de referencia en cada área que comparten casos y asistentes útiles.
- **Diálogo social**: informar y consultar a la representación de los trabajadores sobre los sistemas que les afectan.
- **Reconocer el miedo**: hablar con franqueza del impacto en los puestos y del plan de recualificación.

Los asistentes que acompañan a este libro son un buen punto de partida para la formación práctica: cada uno resuelve una tarea concreta y puede adaptarse a la empresa.

## 20.9 Hoja de ruta de 90 días para una pyme

| Periodo | Acciones |
| --- | --- |
| Días 1-30 | Nombrar responsable; inventario rápido de usos actuales; política de uso de una página; elegir y contratar un asistente empresarial; formación básica para toda la plantilla |
| Días 31-60 | Seleccionar dos procesos prioritarios; medir la situación de partida; diseñar el nuevo proceso con IA; preparar datos y permisos; aplicar avisos de transparencia |
| Días 61-90 | Poner en marcha con supervisión; medir resultados; ajustar; decidir si se escala; planificar los siguientes procesos y el cumplimiento del alto riesgo si aplica |

## Caso real: el memorando de Shopify

El 7 de abril de 2025 circuló públicamente un memorando interno de Tobi Lütke, consejero delegado de Shopify, dirigido a toda la plantilla. Su frase central era: «El uso reflejo de la IA es ya una expectativa básica en Shopify». El memorando establecía, entre otras reglas, que los equipos deberían justificar por qué una tarea no puede hacerse con IA antes de pedir más recursos, y que la competencia en IA pasaría a formar parte de las evaluaciones del desempeño y de las decisiones de contratación. Lütke lo resumía así: «El estancamiento es un fracaso a cámara lenta» (Brohan, 2025).

El memorando se difundió ampliamente y otras empresas tecnológicas publicaron mensajes parecidos en los meses siguientes. Es un ejemplo extremo de **liderazgo visible** (apartado 20.8): la dirección no solo autoriza la IA, sino que la convierte en norma de trabajo.

Para analizarlo conviene separar lo transferible de lo específico:

- **Transferible**: un mensaje claro de la dirección, la expectativa de experimentar y la pregunta previa «¿puede ayudar la IA?» antes de crecer en recursos.
- **A adaptar**: incluir la IA en la evaluación del desempeño exige formación previa, criterios objetivos y, en España, informar y consultar a la representación de los trabajadores.
- **Riesgo**: un mandato sin gobierno puede multiplicar la IA en la sombra y los usos con datos no autorizados.

**Preguntas:**

1. ¿Qué partes del memorando aplicarías en una pyme española y cuáles no?
2. ¿Cómo medirías si la «expectativa básica» se cumple sin caer en contar el número de consultas?
3. Redacta el mensaje de una página que enviaría el consejero delegado de la distribuidora del caso siguiente.

## Caso práctico: la distribuidora que quería «hacer algo con IA»

*Caso ilustrativo elaborado con fines docentes.*

Una distribuidora de material eléctrico con 120 empleados y cuatro almacenes en Aragón y Cataluña ha visto que sus competidores anuncian proyectos de IA. El consejero delegado pide al director financiero «un plan de IA para el consejo de dentro de un mes». Hay empleados que ya usan asistentes gratuitos con datos de clientes, el ERP tiene quince años y el equipo de sistemas son dos personas.

**Preguntas:**

1. ¿Qué haría primero el director financiero y por qué?
2. Propón tres casos de uso priorizados con la matriz de valor y viabilidad.
3. Redacta los cinco puntos principales de la política de uso de IA.
4. ¿Qué obligaciones del Reglamento de IA afectan hoy a esta empresa y cuáles podrían afectarle en 2027?
5. Elabora el índice de la presentación al consejo.

## Ideas clave

- Lo que distingue a las empresas que obtienen valor de la IA es la gestión, no la tecnología.
- Una cartera equilibrada combina victorias rápidas, procesos clave y apuestas.
- El gobierno de la IA permite decir que sí con seguridad: responsable, inventario, política, evaluación y seguimiento.
- El calendario del Reglamento de IA ya está en marcha: transparencia desde agosto de 2026 y alto riesgo desde diciembre de 2027.
- El coste variable y la dependencia del proveedor deben gestionarse desde el principio.
- La formación y el diálogo con las personas son la condición de la adopción.

## Actividades

1. Elabora el inventario de sistemas de IA de una organización que conozcas y clasifícalos según el Reglamento.
2. Prioriza diez casos de uso con la matriz de valor y viabilidad.
3. Redacta la política de uso de IA de una pyme en una página.
4. Construye el caso de negocio de un agente de atención al cliente con beneficios, costes y riesgos.
5. Diseña el plan de formación en IA de una empresa de 200 personas.

## Referencias

Brohan, M. (2025, 8 de abril). Internal memo: Shopify CEO declares AI non-optional. *Digital Commerce 360*. https://www.digitalcommerce360.com/2025/04/08/internal-memo-shopify-ceo-declares-ai-non-optional/

Estrada, S. (2025, 18 de agosto). MIT report: 95% of generative AI pilots at companies are failing. *Fortune*. https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/
