# Capítulo 9. IA en operaciones y procesos de negocio

Las operaciones son el conjunto de procesos con los que una empresa transforma recursos en productos y servicios: compras, administración, producción, calidad o gestión documental. Este capítulo se centra en la **automatización inteligente de procesos** y en la mejora de la eficiencia. Los temas específicos de la cadena de suministro se tratan en el capítulo 6, y los de la fábrica, en el capítulo 11.

## Objetivos de aprendizaje

- Distinguir entre automatización por reglas (RPA), automatización con IA y agentes.
- Aplicar un método para identificar qué tareas de un proceso conviene automatizar.
- Explicar el papel de la IA en la gestión documental, la calidad y la mejora continua.
- Valorar los requisitos de control y supervisión humana en la automatización.

## 9.1 De la automatización por reglas a los agentes

| Nivel | Qué hace | Limitación |
| --- | --- | --- |
| Automatización por reglas y RPA | Robots de software que repiten pasos fijos en las aplicaciones (copiar datos, generar informes) | Se rompe cuando cambia el formato o aparece un caso no previsto |
| Automatización con IA | Añade comprensión: leer documentos, clasificar correos, extraer datos de facturas | Resuelve tareas, no procesos completos |
| Agentes de IA | Reciben un objetivo, deciden los pasos, usan varias aplicaciones y piden confirmación cuando es necesario | Requieren permisos acotados, trazabilidad y supervisión |

Las plataformas de automatización han evolucionado en esta dirección. UiPath, que nació como herramienta de RPA, se presenta en 2026 como una plataforma que orquesta agentes, robots y personas. Herramientas como Microsoft Copilot Studio, n8n o Zapier permiten crear agentes y flujos sin programar, conectados a cientos de aplicaciones. Los grandes sistemas de gestión (ERP) también integran agentes, como SAP con Joule.

## 9.2 Cómo identificar qué automatizar

Un método práctico en cinco pasos:

1. **Mapear el proceso** de principio a fin: tareas, responsables, sistemas, volúmenes y tiempos.
2. **Clasificar cada tarea**: mantenerla humana (juicio, relación, responsabilidad), asistirla con IA (borradores, análisis), automatizarla con reglas (pasos fijos) o encargarla a un agente (pasos variables con objetivo claro).
3. **Estimar el valor** (tiempo ahorrado, errores evitados, rapidez de respuesta) y el **esfuerzo** (datos, integración, cambio organizativo).
4. **Definir controles**: qué acciones requieren aprobación, qué se registra y cómo se detectan errores.
5. **Pilotar** en un ámbito limitado, medir frente a la situación de partida y escalar solo si los resultados lo justifican.

El error más frecuente es automatizar un mal proceso. Antes de automatizar conviene simplificar: eliminar pasos innecesarios, aprobaciones redundantes y excepciones que nadie recuerda por qué existen.

## 9.3 Procesamiento inteligente de documentos

Facturas, albaranes, contratos, pedidos y formularios siguen siendo el combustible de muchas operaciones. Los modelos actuales leen documentos en distintos formatos e idiomas, extraen los datos relevantes y los validan frente a otros sistemas (por ejemplo, la factura frente al pedido). Servicios como Agentic Document Extraction, de LandingAI, devuelven además la ubicación de cada dato extraído en el documento original, lo que facilita la revisión y la auditoría.

**Mini caso: COIN en JPMorgan.** En 2017, JPMorgan Chase dio a conocer COIN (*Contract Intelligence*), un programa de aprendizaje automático que revisaba acuerdos de préstamo comercial en segundos. Según el banco, la tarea consumía hasta entonces unas 360.000 horas al año de trabajo de abogados y gestores de préstamos, y el sistema había ayudado a reducir los errores de interpretación en unos 12.000 contratos nuevos al año (Weiss, 2017). COIN es un ejemplo temprano de procesamiento inteligente de documentos: una tarea de alto volumen, muy estructurada y con un coste de error elevado, que es justo el perfil que el apartado 9.2 recomienda priorizar.

## 9.4 Calidad y mejora continua

La IA refuerza los métodos clásicos de mejora continua (Lean, Six Sigma) de tres formas:

- **Detección de anomalías** en tiempo real en procesos y transacciones.
- **Análisis de causa raíz** asistido: la IA cruza datos de distintas fuentes y propone hipótesis, que el equipo valida.
- **Análisis de texto** de incidencias, quejas e informes de calidad para encontrar patrones recurrentes.

La disciplina del método sigue siendo humana: formular bien el problema, validar las causas con datos y comprobar que las mejoras se mantienen.

## 9.5 Eficiencia y costes

La IA ayuda a identificar ineficiencias (tiempos de espera, retrabajos, consumos anómalos de energía) y a simular el efecto de cambios antes de aplicarlos. Pero también tiene costes propios que hay que gestionar: licencias, consumo de modelos por uso (*tokens*), integración, mantenimiento y formación. En la encuesta de McKinsey de 2026, uno de cada cinco encuestados afirma que los costes operativos de la IA, incluidos los tokens, ya limitan su uso. Un caso de negocio serio incluye ambos lados de la ecuación (capítulo 20).

## 9.6 Supervisión humana en la automatización

Cuanto más autónomo es el sistema, más importante es diseñar bien el control:

- **Mínimo privilegio**: el agente solo accede a los datos y acciones que necesita.
- **Confirmación humana** para acciones irreversibles o de alto impacto (pagos, envíos a clientes, cambios en datos maestros).
- **Registro de actividad** de todo lo que hace el sistema.
- **Indicadores de calidad** que alerten si aumentan los errores o las excepciones.
- **Responsable de negocio** del proceso automatizado, no solo del área de tecnología.

### Por qué la productividad tarda en llegar

Muchas empresas se sorprenden de que, tras invertir en automatización e IA, sus indicadores de productividad no mejoren o incluso empeoren durante un tiempo. Brynjolfsson, Rock y Syverson (2021) ofrecen una explicación: las tecnologías de propósito general, como la electricidad, la informática o la IA, solo dan fruto cuando se acompañan de **inversiones complementarias intangibles**: rediseñar procesos, formar a las personas, reorganizar equipos o crear nuevos datos. Esas inversiones cuestan dinero y tiempo, y apenas se reflejan en la contabilidad.

El resultado es una **curva en J**: al principio, la productividad medida cae o se estanca porque se invierte sin que se vea el retorno; más tarde, cuando los cambios maduran, crece más rápido de lo que las cifras oficiales permiten ver. Para un responsable de operaciones, la consecuencia práctica es presupuestar desde el principio esas inversiones complementarias y medir el proyecto en un horizonte realista, no a los tres meses del lanzamiento.

## Caso práctico: el alta de proveedores

*Caso ilustrativo elaborado con fines docentes.*

En una empresa industrial, dar de alta a un proveedor nuevo requiere recibir su documentación por correo, comprobar el CIF y la cuenta bancaria, verificar certificados de calidad, crearlo en el ERP y obtener dos aprobaciones. El proceso tarda una media de 12 días y genera el 15 % de las incidencias de pagos.

**Preguntas:**

1. Clasifica cada tarea según el método del apartado 9.2.
2. ¿Qué pasos podría hacer un agente y cuáles deberían seguir siendo humanos? Justifícalo.
3. Diseña los controles necesarios para evitar el fraude por cambio de cuenta bancaria.

## Ideas clave

- La automatización evoluciona de reglas fijas a agentes que persiguen objetivos.
- Antes de automatizar hay que simplificar el proceso.
- El procesamiento inteligente de documentos es uno de los usos de mayor retorno.
- La IA tiene costes propios que deben entrar en el caso de negocio.
- La autonomía exige controles: mínimo privilegio, confirmación humana y trazabilidad.

## Actividades

1. Mapea un proceso administrativo que conozcas y clasifica sus tareas.
2. Compara una herramienta de automatización sin código y una plataforma empresarial. ¿Para qué tipo de empresa es adecuada cada una?
3. Calcula el ahorro anual de automatizar la lectura de 2.000 facturas al mes, con supuestos explícitos.
4. Debate: ¿quién es responsable cuando un agente comete un error en un proceso?

## Referencias

Brynjolfsson, E., Rock, D. y Syverson, C. (2021). The productivity J-curve: How intangibles complement general purpose technologies. *American Economic Journal: Macroeconomics, 13*(1), 333-372. https://www.nber.org/papers/w25148

Weiss, D. C. (2017, 2 de marzo). JPMorgan Chase uses tech to save 360,000 hours of annual work by lawyers and loan officers. *ABA Journal*. https://www.abajournal.com/news/article/jpmorgan_chase_uses_tech_to_save_360000_hours_of_annual_work_by_lawyers_and
