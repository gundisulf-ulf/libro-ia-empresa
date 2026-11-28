# Aplicaciones de la IA en la Empresa (edición 2026)

Repositorio **privado** con las fuentes del libro: el texto en Markdown, los asistentes de IA de cada capítulo y los scripts que generan el Word final. Sirve para guardar el historial de versiones; los archivos .docx y .zip no se suben porque se generan a partir de estas fuentes.

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `manuscrito/` | Edición base: un archivo Markdown por capítulo (01 a 20). |
| `manuscrito-ampliado/` | Edición ampliada para Amazon KDP: cada capítulo con un caso real, estudios citados y referencias APA 7. |
| `asistentes/` | Los 40 asistentes del libro en formato `SKILL.md`, agrupados por capítulo, con su `README.md` índice. |
| `build/` | Scripts de montaje y la plantilla de estilos de Word (`reference.docx`). |

Contenido de `build/`:

- `build_book.py`: une el manuscrito con los recuadros de asistentes, herramientas y recursos, y genera un único Markdown.
- `asistentes.py`, `herramientas.py`, `recursos.py`: datos de los asistentes, de las herramientas comprobadas y de los recursos de cada capítulo.
- `build_skills.py`: regenera la carpeta `asistentes/` a partir de `asistentes.py`.
- `post.py`: ajusta el Word final (tamaño 6×9 pulgadas, márgenes, número de página en el pie y actualización del índice al abrir).
- `formato_ampliado.py`: tipografía de la edición ampliada (cuerpo 10 pt, apartados 14 pt, subapartados 12 pt, encabezados de tabla 12 pt en negrita y celdas 10 pt).
- `reference.docx`: plantilla de estilos que usa pandoc.

## Cómo reconstruir el libro

Requisitos: Python 3 y [pandoc](https://pandoc.org).

Edición ampliada (formato KDP 6×9):

```bash
python3 build/build_book.py manuscrito-ampliado salida/libro-ampliado.md
pandoc salida/libro-ampliado.md --toc --toc-depth=2 \
  --reference-doc build/reference.docx -o salida/tmp.docx
python3 build/post.py salida/tmp.docx salida/tmp2.docx
python3 build/formato_ampliado.py salida/tmp2.docx salida/Aplicaciones-IA-Empresa-2026-ampliado.docx
```

Edición base: igual, cambiando `manuscrito-ampliado` por `manuscrito` y sin el paso `formato_ampliado.py`.

Asistentes:

```bash
python3 build/build_skills.py asistentes
```

Al abrir el Word, acepta actualizar los campos para que se rellene el índice.

## Notas

- El Word original (BETA2, enero de 2025) no se incluye en el repositorio.
- La carpeta `salida/` está en `.gitignore`: lo que se genere ahí no se sube.
