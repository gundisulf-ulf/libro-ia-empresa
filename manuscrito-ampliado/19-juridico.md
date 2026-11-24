# Capítulo 19. IA en el ámbito jurídico

El derecho es una profesión de textos: leyes, sentencias, contratos, escritos y dictámenes. Por eso la IA generativa lo ha afectado más que a casi ninguna otra. Los despachos y las asesorías jurídicas de empresa han adoptado asistentes que buscan jurisprudencia, revisan contratos y redactan borradores. Al mismo tiempo, los tribunales de varios países han sancionado a abogados por presentar escritos con citas de sentencias inexistentes inventadas por un asistente. Este capítulo explica qué puede hacer hoy la IA en el trabajo jurídico, cómo usarla con rigor y qué deben saber los directivos no juristas.

## Objetivos de aprendizaje

- Describir las aplicaciones de la IA en investigación jurídica, contratos, cumplimiento y litigación.
- Explicar el riesgo de las alucinaciones en el trabajo jurídico y cómo prevenirlo.
- Aplicar la IA en la asesoría jurídica interna de una empresa.
- Conocer los deberes profesionales y el marco normativo del uso de IA en justicia.

## 19.1 Investigación jurídica

Las grandes editoriales jurídicas han incorporado asistentes que responden preguntas sobre legislación y jurisprudencia a partir de sus propias bases de datos y citan cada fuente. Esta arquitectura, que limita al modelo a documentos verificados, reduce mucho las invenciones, pero no las elimina. Los asistentes generales, sin acceso a una base jurídica fiable, son útiles para entender un concepto o preparar un esquema, pero no deben usarse para citar.

En España, las fuentes oficiales gratuitas, como el BOE y el buscador de jurisprudencia del CENDOJ, siguen siendo la referencia para comprobar cualquier cita.

La magnitud del problema se ha medido. Dahl et al. (2024) preguntaron a varios modelos generales cuestiones concretas y verificables sobre sentencias de tribunales federales de Estados Unidos elegidas al azar. Los modelos se inventaban la respuesta entre el 69 % de las veces, en el caso de ChatGPT 3.5, y el 88 %, en el caso de Llama 2. Los modelos han mejorado desde entonces, pero el estudio explica por qué un asistente general no debe usarse como base de datos jurídica.

## 19.2 Contratos

El ciclo de vida del contrato es una de las áreas con mayor retorno:

- **Redacción**: borradores a partir de plantillas propias y de los términos negociados.
- **Revisión**: comparación con la política de la empresa (el *playbook*), detección de cláusulas inusuales o arriesgadas y propuesta de redacción alternativa.
- **Extracción**: obtener fechas de vencimiento, renovaciones automáticas, penalizaciones o cláusulas de cambio de control de cientos de contratos, por ejemplo en una auditoría de compra de empresa (*due diligence*).
- **Gestión**: alertas de vencimientos y obligaciones.

Las herramientas de revisión de contratos de la generación anterior, basadas en modelos entrenados para cada cláusula, se han integrado en plataformas más amplias o han sido sustituidas por modelos generales.

## 19.3 Cumplimiento normativo

La IA ayuda a vigilar cambios normativos y resumir su impacto, mantener el mapa de obligaciones de la empresa, revisar políticas internas, responder consultas de empleados sobre el código ético y preparar la documentación de cumplimiento, incluida la del propio Reglamento de IA (capítulo 20).

## 19.4 Litigación y resolución de conflictos

En litigación, la IA se usa para analizar grandes volúmenes de documentos en la fase de prueba, preparar cronologías, resumir expedientes, redactar borradores de escritos y estimar escenarios. En España, la Ley Orgánica 1/2025 de eficiencia del Servicio Público de Justicia ha reforzado los medios adecuados de solución de controversias, lo que abre espacio a herramientas de apoyo a la negociación y la mediación en línea.

Los servicios que prometían «un abogado robot» para el consumidor han tenido problemas: en Estados Unidos, la Comisión Federal de Comercio sancionó a uno de los más conocidos por publicidad engañosa sobre sus capacidades.

## 19.5 Alucinaciones y deberes profesionales

Desde 2023 se han documentado cientos de casos en tribunales de todo el mundo de escritos con citas inventadas por IA, con multas y sanciones disciplinarias. Reglas mínimas para cualquier uso jurídico:

1. **Verificar cada cita** en la fuente oficial antes de usarla.
2. **No subir datos confidenciales o del cliente** a herramientas no aprobadas; el secreto profesional sigue aplicándose.
3. **Supervisar** como se supervisaría a un pasante: la responsabilidad del escrito es de quien lo firma.
4. **Informar al cliente** cuando el uso de IA sea relevante para el encargo o el coste.

Los colegios profesionales y los consejos de la abogacía de varios países han publicado guías de uso de IA generativa. Conviene consultar la del colegio correspondiente.

## 19.6 IA en la administración de justicia

El Reglamento de IA considera de **alto riesgo** los sistemas destinados a ayudar a jueces y tribunales a investigar e interpretar hechos y aplicar la ley (anexo III), con obligaciones aplicables desde el 2 de diciembre de 2027. La decisión final debe seguir siendo humana. El Consejo de Europa ha aprobado además el primer convenio internacional vinculante sobre IA, derechos humanos, democracia y Estado de derecho.

## Caso real: Mata contra Avianca

Un pasajero demandó a la aerolínea Avianca ante un tribunal federal de Nueva York por una lesión sufrida en un vuelo. Sus abogados, Steven A. Schwartz y Peter LoDuca, del despacho Levidow, Levidow & Oberman, presentaron un escrito que citaba sentencias que no existían, generadas por ChatGPT. Cuando la defensa y el juez no pudieron encontrarlas, los abogados siguieron defendiendo las citas en un escrito posterior del 25 de abril de 2023.

El 22 de junio de 2023, el juez P. Kevin Castel impuso una multa de 5.000 dólares a los dos abogados y al despacho. Apreció mala fe por «evitación consciente» y por declaraciones falsas y engañosas al tribunal. Les obligó además a enviar una carta a cada uno de los jueces a los que se había atribuido falsamente alguna de las seis resoluciones inexistentes, con copia de la decisión y de la resolución inventada (Weiss, 2023). La demanda del pasajero fue desestimada por haber prescrito.

El caso se convirtió en el ejemplo de referencia en todo el mundo, y desde entonces se han documentado cientos de situaciones parecidas. Sus lecciones:

- **El error inicial fue usar un asistente general como buscador de jurisprudencia.**
- **El error grave fue no verificar y, después, defender lo no verificado.** La sanción se debió más a esa conducta que al uso de la herramienta.
- **La responsabilidad es de quien firma**, como recoge el apartado 19.5.

**Preguntas:**

1. ¿Qué control sencillo habría evitado el problema?
2. ¿Qué debería hacer un abogado que descubre que ha presentado una cita falsa?
3. Redacta la regla de uso de IA para la investigación jurídica de un despacho o de una asesoría interna.

## Caso práctico: la asesoría jurídica de una empresa mediana

*Caso ilustrativo elaborado con fines docentes.*

La asesoría jurídica interna de una empresa industrial con 800 empleados tiene tres abogados y revisa unos 600 contratos al año, la mayoría con proveedores. Los plazos de revisión son de dos semanas y las áreas de negocio se quejan. El director jurídico tiene presupuesto para una herramienta de IA y quiere reducir el plazo a tres días sin aumentar el riesgo.

**Preguntas:**

1. ¿Qué contratos o tareas automatizarías, cuáles asistirías y cuáles dejarías como están?
2. Diseña el *playbook* mínimo que necesita la herramienta para revisar contratos de proveedores.
3. ¿Qué criterios usarías para elegir la herramienta?
4. ¿Qué controles evitarían que una cláusula arriesgada se aprobara sin revisión humana?

## Ideas clave

- La IA ha transformado la investigación jurídica y el trabajo con contratos.
- Los asistentes que trabajan sobre bases jurídicas verificadas reducen, pero no eliminan, las invenciones.
- Cada cita debe comprobarse en la fuente oficial; la responsabilidad es de quien firma.
- La revisión de contratos con un *playbook* propio es la aplicación más rentable para la empresa.
- Los sistemas de apoyo a la justicia son de alto riesgo en el Reglamento de IA.

## Actividades

1. Pide a un asistente general tres sentencias sobre un tema y verifica cada una en el CENDOJ.
2. Redacta el *playbook* de cinco cláusulas clave para contratos de servicios.
3. Revisa con IA un contrato modelo y compara sus observaciones con las tuyas.
4. Debate: ¿debería obligarse a declarar el uso de IA en los escritos presentados ante un tribunal?

## Referencias

Dahl, M., Magesh, V., Suzgun, M. y Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis, 16*, 64. https://law.stanford.edu/publications/large-legal-fictions-profiling-legal-hallucinations-in-large-language-models

Weiss, D. C. (2023, 26 de junio). Lawyers who doubled down and defended ChatGPT's fake cases must pay $5K, judge says. *ABA Journal*. https://abajournal.com/web/article/lawyers-who-doubled-down-and-defended-chatgpts-fake-cases-must-pay-5k-judge-says
