import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from asistentes import A, COMUN, LIBRO
A = sorted(A, key=lambda a: a["cap"])
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
idx = ["# Asistentes del libro *Aplicaciones de la IA en la Empresa* (edición 2026)", "",
"Asistentes de IA para practicar lo que explica cada capítulo del libro. Cada carpeta contiene un archivo `SKILL.md` en el formato abierto de *skills*, que usan Claude, ChatGPT (plugins) y Gemini. El mismo texto sirve como instrucciones para un Proyecto de ChatGPT o de Claude, o para un agente de Microsoft Copilot.", "",
"Para instalarlos en cada plataforma, consulta la *Guía para crear y publicar los asistentes del libro*.", "",
"| Cap. | Asistente | Para qué sirve | Carpeta |", "| --- | --- | --- | --- |"]
for a in A:
    d = os.path.join(out, f"capitulo-{a['cap']:02d}", a['slug'])
    os.makedirs(d, exist_ok=True)
    pasos = "\n".join(f"{i}. {p}" for i, p in enumerate(a['pasos'], 1))
    lim = "\n".join(f"- {l}" for l in a['limites'])
    ej = "\n".join(f"- \"{e}\"" for e in a['ejemplos'])
    md = f"""---
name: {a['slug']}
description: {a['descripcion']}
---

# {a['nombre']}

Asistente del libro *{LIBRO}*, capítulo {a['cap']}.

## Tu papel
{a['rol']}

## Cómo trabajas
{pasos}

## Formato de la respuesta
{a['salida']}

## Límites
{lim}

{COMUN}
## Al empezar
Preséntate en una frase, di para qué sirves y haz la primera pregunta del paso 1. Si el usuario lo pide, recomienda releer el capítulo {a['cap']} del libro.

## Ejemplos de peticiones
{ej}
"""
    open(os.path.join(d, "SKILL.md"), "w", encoding="utf8").write(md)
    idx.append(f"| {a['cap']} | {a['nombre']} | {a['descripcion'].split('. Úsalo')[0]} | `capitulo-{a['cap']:02d}/{a['slug']}` |")
idx += ["", "## Licencia y responsabilidad", "",
"Estos asistentes son material didáctico. Sus respuestas deben revisarse siempre por una persona y no sustituyen el asesoramiento profesional, legal, médico ni financiero. No introduzcas datos personales ni confidenciales sin autorización de tu organización.", "",
"Última revisión: noviembre de 2026."]
open(os.path.join(out, "README.md"), "w", encoding="utf8").write("\n".join(idx) + "\n")
print(len(A), "asistentes")
