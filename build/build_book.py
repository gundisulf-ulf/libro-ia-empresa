"""Monta el libro completo en Markdown a partir del manuscrito, los asistentes, las herramientas y los recursos."""
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asistentes import A
from herramientas import H
from recursos import R

MS = sys.argv[1]       # carpeta del manuscrito
OUT = sys.argv[2]      # archivo .md de salida
REPO = "https://github.com/gundisulf-ulf/libro-ia-empresa/tree/main/asistentes"
FECHA = "21-11-2026"

PARTES = {1: "Parte I. Fundamentos", 3: "Parte II. La IA en las funciones de la empresa",
          10: "Parte III. La IA en los sectores", 20: "Parte IV. Implantación"}

def asistentes(cap):
    L = [a for a in A if a["cap"] == cap]
    if not L:
        return ""
    t = ["## Asistentes de IA para este capítulo", "",
         "Estos asistentes permiten practicar lo explicado en el capítulo. Se descargan del repositorio del libro y se instalan en Claude, Gemini, ChatGPT o Microsoft Copilot siguiendo el Apéndice A.", ""]
    for a in L:
        d = a["descripcion"].split(" Úsalo")[0]
        t += [f"> **{a['nombre']}**  ", f"> {d}  ", f"> Descarga: <{REPO}/capitulo-{cap:02d}/{a['slug']}>", ""]
    return "\n".join(t)

def herramientas(cap):
    L = [h for h in H if h[0] == cap]
    t = [f"## Herramientas actuales (comprobadas el {FECHA})", ""]
    if not L:
        if cap == 2:
            t.append("Los asistentes generales para empresa se recogen en el capítulo 1. El Apéndice B reúne todas las herramientas del libro.")
        else:
            t.append("Las herramientas de cada función y sector se recogen en sus capítulos y en el Apéndice B.")
        return "\n".join(t) + "\n"
    t += ["| Herramienta | Qué ofrece |", "| --- | --- |"]
    for _, n, u, d in L:
        t.append(f"| [{n}]({u}) | {d} |")
    t += ["", "*El mercado cambia muy deprisa: productos que se renombran, se fusionan o desaparecen. Las descripciones proceden de la información oficial de cada proveedor y no constituyen una recomendación.*", ""]
    return "\n".join(t)

def recursos(cap):
    L = [r for r in R if r[0] == cap]
    if not L:
        return ""
    t = ["## Recursos recomendados", ""]
    for _, tipo, tit, aut, an, u in L:
        s = f"- {aut} ({an}). *{tit}*. {tipo}."
        if u:
            s += f" [Enlace]({u})"
        t.append(s)
    return "\n".join(t) + "\n"

def shift(md):
    return re.sub(r"(?m)^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", md)

front = f"""---
title: "Aplicaciones de la IA en la Empresa"
subtitle: "Manual universitario. Edición actualizada a noviembre de 2026"
lang: es-ES
toc-title: "Índice"
---

# Presentación

Este manual explica cómo la inteligencia artificial transforma las funciones y los sectores de la empresa, con un enfoque práctico y riguroso pensado para estudiantes universitarios de grado y posgrado, y para profesionales que quieren actualizarse.

La edición de 2026 se ha reescrito por completo. La IA generativa ha pasado de los asistentes que responden a los agentes que actúan, el Reglamento Europeo de IA ya se aplica por fases y muchas herramientas citadas en la edición anterior han cambiado de nombre, se han integrado en otras o han desaparecido.

## Cómo usar este manual

Cada capítulo sigue la misma estructura:

- **Objetivos de aprendizaje**, que indican qué debe saber hacer el lector al terminar.
- **Desarrollo** en apartados numerados.
- **Caso práctico** con preguntas para trabajar en clase. Todos los casos son ilustrativos y se han elaborado con fines docentes.
- **Ideas clave** para repasar.
- **Actividades** individuales o en grupo.
- **Asistentes de IA** propios del libro para practicar, que sustituyen a los GPTs de la edición anterior.
- **Herramientas actuales**, con enlaces comprobados en la fecha indicada.
- **Recursos recomendados** para ampliar.

## Sobre los asistentes del libro

Los asistentes se publican en formato *skill* (un archivo SKILL.md por asistente), el formato abierto que aceptan hoy Claude, Gemini y ChatGPT, y que puede usarse también como instrucciones de un agente de Microsoft Copilot. Se descargan gratuitamente del repositorio del libro: <{REPO}>. El Apéndice A explica cómo instalarlos.

Los asistentes son material didáctico. Sus respuestas deben revisarse siempre y no sustituyen el asesoramiento profesional. No introduzcas datos personales ni confidenciales sin autorización de tu organización.

## Nota sobre la vigencia

Los datos, normas y herramientas se han comprobado el 21 de noviembre de 2026. En un campo que cambia cada mes, conviene contrastar cualquier cifra o fecha relevante con la fuente oficial antes de usarla.
"""

front = front.replace("\n## ", "\n### ")
body = [front]
for f in sorted(glob.glob(os.path.join(MS, "[0-9][0-9]-*.md"))):
    cap = int(os.path.basename(f)[:2])
    if cap in PARTES:
        body.append(f"# {PARTES[cap]}\n")
    md = open(f, encoding="utf8").read().rstrip() + "\n\n"
    md += "\n".join(x for x in (asistentes(cap), herramientas(cap), recursos(cap)) if x)
    body.append(shift(md))

apA = f"""# Apéndice A. Cómo instalar los asistentes del libro

Todos los asistentes están en el repositorio del libro en GitHub: <{REPO}>. Cada asistente tiene su propia carpeta, cuyo enlace figura en la tabla del final de este apéndice y en cada capítulo, con su archivo SKILL.md. Para descargarlo, abre el archivo SKILL.md en GitHub y pulsa el botón de descarga (*Download raw file*). Para descargar todos los asistentes a la vez, abre la página principal del repositorio y elige **Code > Download ZIP**. Ninguna plataforma permite hoy publicar un asistente con un enlace público abierto, por eso cada lector lo instala en su propia cuenta.

## Claude

1. Descarga el SKILL.md del asistente, guárdalo en una carpeta con el nombre del asistente y comprime esa carpeta en un archivo ZIP.
2. Activa la ejecución de código y la creación de archivos en la configuración de Claude (en Team y Enterprise lo controla el administrador).
3. Ve a **Customize > Skills**, pulsa **+**, después **Create skill** y elige **Upload a skill**.
4. Sube el ZIP. El asistente aparece con un interruptor para activarlo.
5. Escribe tu petición en el chat; Claude activa el asistente cuando la petición encaja con su descripción.

Alternativa: crea un Proyecto y pega el texto del SKILL.md en sus instrucciones.

## Gemini

1. En gemini.google.com, abre **Customize** en la barra lateral y la pestaña **Skills**.
2. Pulsa **Create**, elige **Upload** y selecciona el SKILL.md, la carpeta o el ZIP del asistente.
3. Revisa y pulsa **Create**.
4. Úsalo escribiendo `/` y el nombre del asistente, o deja que Gemini lo active.

Los Gems de la edición anterior se han sustituido por skills en noviembre de 2026.

## ChatGPT

1. En la barra lateral, abre **Plugins** y la pestaña **Skills**.
2. Pulsa **Create** y elige subir un archivo desde tu ordenador.
3. Sube el SKILL.md o el ZIP.

La disponibilidad depende del plan y de la configuración del espacio de trabajo. Alternativa para cualquier plan: crea un Proyecto y pega el texto del SKILL.md en sus instrucciones. OpenAI está retirando los GPTs personalizados; no conviene crear GPTs nuevos.

## Microsoft Copilot

1. En microsoft365.com/chat, entra en la opción de crear un agente (Agent Builder).
2. Usa el nombre y la descripción del encabezado del SKILL.md.
3. Pega el resto del archivo en las instrucciones del agente.
4. Pruébalo con una de las peticiones de ejemplo del final del archivo.

El acceso depende de las licencias de tu organización.

## Asistentes disponibles

| Cap. | Asistente | Carpeta |
| --- | --- | --- |
"""
for a in sorted(A, key=lambda a: a["cap"]):
    apA += f"| {a['cap']} | {a['nombre']} | [capitulo-{a['cap']:02d}/{a['slug']}]({REPO}/capitulo-{a['cap']:02d}/{a['slug']}) |\n"
body.append(apA.replace("\n## ", "\n### "))

apB = [f"# Apéndice B. Directorio de herramientas", "",
       f"Herramientas citadas en el libro, ordenadas por capítulo. Enlaces comprobados el {FECHA}.", ""]
cur = None
TIT = {}
for f in sorted(glob.glob(os.path.join(MS, "[0-9][0-9]-*.md"))):
    first = open(f, encoding="utf8").readline().strip().lstrip("# ")
    TIT[int(os.path.basename(f)[:2])] = first
for c, n, u, d in sorted(H, key=lambda h: h[0]):
    if c != cur:
        apB += ["", f"### {TIT.get(c, 'Capítulo ' + str(c))}", "", "| Herramienta | Enlace |", "| --- | --- |"]
        cur = c
    apB.append(f"| {n} | <{u}> |")
body.append("\n".join(apB) + "\n")

GLOS = [
("Agente de IA", "Sistema que usa un modelo de lenguaje para planificar y ejecutar tareas con herramientas (buscar, consultar sistemas, enviar mensajes), con cierta autonomía."),
("Alfabetización en IA", "Conocimientos y habilidades para usar la IA de forma informada y responsable; el artículo 4 del Reglamento de IA pide fomentarla."),
("Alucinación", "Respuesta de un modelo que parece plausible pero es falsa o inventada, como una cita o una cifra inexistente."),
("Aprendizaje automático", "Rama de la IA en la que los sistemas aprenden patrones a partir de datos en lugar de seguir reglas programadas."),
("Aprendizaje profundo", "Aprendizaje automático con redes neuronales de muchas capas; base de la visión artificial y de los modelos de lenguaje actuales."),
("Capa semántica", "Definiciones únicas y gobernadas de las métricas y entidades de negocio que usan los sistemas de análisis."),
("Contenido sintético", "Texto, imagen, audio o vídeo generado o manipulado por IA. Desde agosto de 2026 debe marcarse en la UE en los casos previstos."),
("Evaluaciones (evals)", "Conjuntos de pruebas que miden la calidad de un sistema de IA antes y después de cada cambio."),
("Gemelo digital", "Réplica virtual de un producto, proceso o instalación alimentada con datos reales, que permite simular cambios."),
("IA de uso general", "Modelo capaz de realizar muchas tareas distintas, como los grandes modelos de lenguaje; tiene obligaciones propias en el Reglamento de IA."),
("IA en la sombra", "Uso de herramientas de IA no aprobadas por la organización, a menudo con datos de la empresa."),
("IA generativa", "IA que crea contenido nuevo: texto, imágenes, audio, vídeo o código."),
("Inyección de instrucciones", "Ataque en el que un texto malicioso, oculto en un documento o una web, hace que el modelo siga órdenes del atacante."),
("Modelo de lenguaje (LLM)", "Modelo entrenado con grandes cantidades de texto que predice y genera lenguaje; base de los asistentes conversacionales."),
("MCP (Model Context Protocol)", "Protocolo abierto para conectar asistentes y agentes con datos y herramientas externas de forma estándar."),
("Optimización para motores generativos", "Prácticas para que la información de una empresa aparezca correctamente en las respuestas de los asistentes de IA."),
("Pre-mortem", "Técnica que imagina que una decisión ha fracasado para identificar sus causas antes de tomarla."),
("RAG (generación aumentada por recuperación)", "Técnica que busca información en documentos propios y la entrega al modelo para que responda basándose en ella."),
("Reglamento de IA", "Reglamento (UE) 2024/1689, que regula la IA en la UE según su nivel de riesgo; modificado en 2026."),
("Responsable del despliegue", "En el Reglamento de IA, la organización que usa un sistema de IA bajo su autoridad, distinta del proveedor que lo desarrolla."),
("Sesgo de automatización", "Tendencia a aceptar sin cuestionar lo que propone un sistema automático."),
("Sistema de alto riesgo", "Sistema de IA usado en ámbitos sensibles (empleo, crédito, educación, salud, justicia, entre otros) con obligaciones reforzadas."),
("Skill", "Paquete de instrucciones, y opcionalmente archivos, en formato SKILL.md, que enseña a un asistente a realizar una tarea concreta."),
("Supervisión humana significativa", "Supervisión por personas que entienden el sistema y tienen autoridad real para no seguir su recomendación."),
("Token", "Unidad de texto que procesan los modelos de lenguaje; el uso de los modelos se mide y factura a menudo en tokens."),
("Traspaso (handover)", "Paso de una conversación de un agente de IA a una persona, con el contexto completo."),
("Ventana de contexto", "Cantidad de información que un modelo puede tener en cuenta a la vez en una conversación."),
("Visión artificial", "IA que interpreta imágenes y vídeo: detectar defectos, reconocer objetos o leer documentos."),
("Anexo III", "Lista del Reglamento de IA con los ámbitos en los que un sistema se considera de alto riesgo, como empleo, educación, crédito, servicios esenciales o administración de justicia."),
("API", "Interfaz de programación que permite a un programa usar los servicios de otro, por ejemplo enviar una petición a un modelo de lenguaje y recibir su respuesta."),
("Ajuste fino (fine-tuning)", "Entrenamiento adicional de un modelo ya entrenado con datos propios para especializarlo en una tarea o un estilo."),
("Analítica predictiva", "Uso de datos históricos y modelos estadísticos o de aprendizaje automático para estimar lo que probablemente ocurrirá, como la demanda o el riesgo de impago."),
("Cuadro de mando", "Panel que reúne los indicadores clave de un proceso o un negocio para seguirlos de un vistazo."),
("Curva en J de la productividad", "Patrón por el que una tecnología de uso general reduce al principio la productividad medida, mientras se invierte en reorganización, y la aumenta después."),
("Deriva del modelo", "Pérdida de calidad de un modelo con el tiempo porque los datos reales cambian respecto a los datos con los que se entrenó."),
("Detector de texto generado por IA", "Herramienta que estima si un texto fue escrito por una IA; su fiabilidad es baja y produce falsos positivos."),
("Evaluación de impacto en derechos fundamentales", "Análisis que algunos responsables del despliegue de sistemas de alto riesgo deben hacer antes de usarlos, según el Reglamento de IA."),
("Frontera tecnológica irregular", "Idea de que la IA rinde muy bien en unas tareas y mal en otras de dificultad aparentemente similar, sin que el límite sea evidente."),
("Ingeniería de instrucciones (prompting)", "Práctica de redactar instrucciones claras, con contexto, ejemplos y formato de salida, para obtener mejores respuestas de un modelo."),
("Modelo multimodal", "Modelo capaz de trabajar con varios tipos de datos a la vez, como texto, imagen, audio o vídeo."),
("Modelo de razonamiento", "Modelo de lenguaje que dedica más cálculo a pensar paso a paso antes de responder, útil en problemas complejos."),
("Robot humanoide", "Robot con forma y movilidad similares a las humanas, diseñado para trabajar en entornos pensados para personas."),
("Sesgo algorítmico", "Error sistemático de un sistema que perjudica a determinados grupos, a menudo heredado de los datos de entrenamiento."),
("Teledetección", "Obtención de información sobre la superficie terrestre mediante satélites, aviones o drones, como el estado de un cultivo."),
("Ultrasuplantación (deepfake)", "Contenido de audio, imagen o vídeo generado por IA que imita de forma realista a una persona real."),
("Victoria rápida", "Proyecto de bajo coste y riesgo que aporta resultados visibles en poco tiempo y genera apoyo para iniciativas mayores."),
]
gl = ["# Glosario", ""]
for t, d in sorted(GLOS, key=lambda x: x[0].lower()):
    gl += [f"**{t}**", f": {d}", ""]
body.append("\n".join(gl))

import glob as _g
_refs = {}
for _f in sorted(_g.glob(os.path.join(MS, "*.md"))):
    _t = open(_f, encoding="utf8").read()
    if "## Referencias" in _t:
        for _r in _t.split("## Referencias", 1)[1].strip().split("\n\n"):
            _r = _r.strip()
            if _r and not _r.startswith("#"):
                _refs.setdefault(_r, None)
_bib = ["# Bibliografía general", "", "Esta lista reúne, en orden alfabético, las fuentes citadas en los capítulos. Todos los enlaces se comprobaron en noviembre de 2026.", ""]
for _r in sorted(_refs, key=lambda x: x.lower().lstrip("*")):
    _bib += [_r, ""]
body.append("\n".join(_bib))

def enlazar(md):
    """Convierte las URL sueltas en enlaces clicables (<url>), sin tocar las que ya son enlaces."""
    def f(m):
        u = m.group(0); cola = ""
        while u and u[-1] in ".,;:":
            cola = u[-1] + cola; u = u[:-1]
        return f"<{u}>{cola}"
    return re.sub(r"(?<![<(\[`])https?://[^\s<>)\]`|]+", f, md)

open(OUT, "w", encoding="utf8").write(enlazar("\n\n".join(body)))
print("ok", OUT)
