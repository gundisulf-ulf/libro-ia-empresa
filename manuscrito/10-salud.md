# Capítulo 10. IA en el sector de la salud

La salud es el sector en el que la IA promete más beneficio y en el que un error cuesta más. Entre 2024 y 2026 el foco se ha desplazado: además del diagnóstico por imagen, que ya tiene una larga trayectoria regulada, han llegado los asistentes que redactan la nota clínica mientras el profesional atiende al paciente, los modelos que predicen la estructura de proteínas y aceleran el descubrimiento de fármacos, y los agentes que ayudan a gestionar citas, camas y listas de espera. Este capítulo recorre esas aplicaciones con una idea constante: en salud, la IA es un producto sanitario o una herramienta de apoyo, nunca el responsable de la decisión clínica.

## Objetivos de aprendizaje

- Describir las principales aplicaciones de la IA en diagnóstico, tratamiento, investigación y gestión sanitaria.
- Explicar el marco regulatorio europeo: productos sanitarios, Reglamento de IA y Espacio Europeo de Datos Sanitarios.
- Evaluar los riesgos clínicos, éticos y de privacidad del uso de IA en salud.
- Analizar críticamente casos de éxito y de fracaso del sector.

## 10.1 Diagnóstico y detección

El análisis de imágenes médicas (radiografía, mamografía, tomografía, dermatología, anatomía patológica digital, retinografía) es la aplicación más madura. Cientos de algoritmos de este tipo tienen autorización como productos sanitarios en Europa y en Estados Unidos, donde la FDA publica una lista pública de dispositivos con IA autorizados.

El valor real depende de cómo se integra el algoritmo en el flujo clínico:

- Como **segundo lector**, que revisa lo que ya ha visto el profesional.
- Como **priorizador**, que ordena la lista de trabajo para que los casos urgentes se vean antes.
- Como **filtro**, que descarta casos claramente normales. Es el uso con más ahorro y también con más riesgo.

Un algoritmo que funciona bien en el hospital donde se entrenó puede funcionar peor con otro equipo de imagen u otra población. Por eso la validación local antes del uso clínico es imprescindible.

## 10.2 Documentación clínica y asistentes del profesional

La aplicación de IA generativa que más rápido se ha extendido en hospitales y centros de salud es la **documentación ambiental**: el sistema escucha la consulta (con consentimiento), transcribe y genera un borrador de la nota clínica, del informe o de la carta de derivación. El profesional revisa y firma. El beneficio principal no es económico, sino de tiempo y de atención: menos horas delante de la pantalla y más mirando al paciente.

Otros usos en expansión son los asistentes que resumen la historia clínica, responden preguntas sobre guías de práctica clínica citando la fuente o preparan respuestas a los mensajes de los pacientes para que el profesional las revise.

Riesgos específicos: omisiones o errores en la nota que el profesional no detecta por exceso de confianza, tratamiento de datos de salud (categoría especial en el RGPD) y dependencia de un proveedor externo.

## 10.3 Medicina de precisión y apoyo al tratamiento

La IA ayuda a seleccionar tratamientos según el perfil genético y molecular del paciente, sobre todo en oncología, y a calcular dosis o detectar interacciones. Conviene recordar un caso aleccionador: los primeros sistemas comerciales de recomendación oncológica, muy publicitados hacia 2015, se abandonaron porque sus recomendaciones no se generalizaban bien fuera de los centros que los habían entrenado. La lección sigue vigente: la evidencia clínica, no la promesa tecnológica, debe guiar la adopción.

## 10.4 Descubrimiento de fármacos

Los modelos de predicción de la estructura de proteínas, cuyo desarrollo mereció el Premio Nobel de Química de 2024, han cambiado la investigación biomédica. Junto con los modelos generativos de moléculas, permiten proponer candidatos, estimar su afinidad y su toxicidad y diseñar mejor los ensayos. El sector ha vivido además una fuerte consolidación: varias empresas pioneras de descubrimiento con IA se han fusionado o han salido de bolsa, y las grandes farmacéuticas han firmado acuerdos con los desarrolladores de modelos. Los primeros fármacos diseñados con ayuda de IA están en ensayos clínicos; ninguno debe considerarse un éxito hasta superar las fases finales.

## 10.5 Gestión sanitaria y experiencia del paciente

En la gestión, la IA se aplica a la previsión de ingresos y altas, la planificación de camas y quirófanos, la gestión de listas de espera, la codificación clínica y la detección de fraude en reclamaciones. En la relación con el paciente, a recordatorios, citas, seguimiento remoto de enfermedades crónicas con dispositivos conectados y triaje digital.

El triaje por chatbot merece una advertencia. Algunas empresas de telemedicina que prometían «consultar a una IA en lugar de a un médico» quebraron o se reorientaron entre 2023 y 2024, entre dudas sobre la seguridad de sus recomendaciones. Los asistentes generales también responden preguntas de salud; su uso informativo es útil, pero no sustituye a la valoración clínica, y la empresa que los despliega debe dejarlo claro.

## 10.6 Marco regulatorio y ética

Tres normas europeas se superponen:

- El **Reglamento de Productos Sanitarios** (UE 2017/745) y el de diagnóstico in vitro (UE 2017/746) se aplican al software con finalidad médica.
- El **Reglamento de IA** considera de alto riesgo los sistemas de IA que son productos sanitarios sujetos a evaluación por terceros (anexo I). Tras la modificación de 2026, esas obligaciones se aplican desde el 2 de agosto de 2028.
- El **Reglamento del Espacio Europeo de Datos Sanitarios** (UE 2025/327) regula el acceso del paciente a sus datos y el uso secundario de datos de salud para investigación e innovación, con aplicación escalonada en los próximos años.

A ello se suma el RGPD. La Organización Mundial de la Salud ha publicado orientaciones sobre ética y gobernanza de la IA en salud, incluida la de los modelos multimodales de gran tamaño, que resumen los principios: proteger la autonomía, promover el bienestar y la seguridad, garantizar la transparencia y la explicabilidad, fomentar la responsabilidad, asegurar la equidad y promover una IA sostenible.

## Caso práctico: la nota clínica que nadie leyó

*Caso ilustrativo elaborado con fines docentes.*

Un centro de atención primaria implanta un sistema de documentación ambiental. A los tres meses, los médicos dedican un 40 % menos de tiempo a redactar notas y la satisfacción del personal mejora mucho. En una auditoría se descubre que el 6 % de las notas contienen un dato incorrecto (una dosis, un antecedente o un lado del cuerpo) y que la mayoría se firmó sin cambios.

**Preguntas:**

1. ¿Quién es responsable de los errores: el proveedor, el centro o el profesional que firma?
2. Diseña tres controles que reduzcan los errores sin perder el ahorro de tiempo.
3. ¿Qué información debería recibir el paciente sobre el uso del sistema?
4. ¿Es este sistema un producto sanitario? Razona tu respuesta.

## Ideas clave

- El diagnóstico por imagen es la aplicación más madura y está regulada como producto sanitario.
- La documentación clínica ambiental es la aplicación generativa de adopción más rápida.
- La validación local y la evidencia clínica son imprescindibles antes del uso real.
- En salud se superponen el Reglamento de Productos Sanitarios, el de IA, el EEDS y el RGPD.
- La decisión clínica sigue siendo del profesional.

## Actividades

1. Busca en la lista de dispositivos con IA de la FDA tres algoritmos de radiología y compara para qué están autorizados.
2. Redacta un consentimiento informado de una página para el uso de documentación ambiental.
3. Analiza los principios de la OMS y aplícalos a un chatbot de citas de un hospital.
4. Debate: ¿deberían los pacientes poder negarse a que se use IA en su atención?
