"""Formato tipográfico de la edición ampliada.

Uso: python3 build/formato_ampliado.py entrada.docx salida.docx

- Cuerpo de texto a 10 pt (estilo por defecto y todos los párrafos de texto).
- Partes y apéndices (Título 1) 18 pt; capítulos (Título 2) 16 pt;
  apartados numerados (Título 3) 14 pt; subapartados (Título 4 y siguientes) 12 pt.
- Tablas: fila de encabezado 12 pt en negrita; texto de las celdas 10 pt.
"""
import sys, re, zipfile, shutil

TAM = {"Heading1": 36, "Heading2": 32, "Heading3": 28}
for n in range(4, 10):
    TAM[f"Heading{n}"] = 24
CUERPO = 20   # 10 pt (medios puntos)
CABECERA = 24 # 12 pt

def tam_estilo(styles, sid, val):
    m = re.search(r'<w:style [^>]*w:styleId="%s".*?</w:style>' % sid, styles, re.S)
    if not m:
        return styles
    st = m.group(0)
    sz = f'<w:sz w:val="{val}" /><w:szCs w:val="{val}" />'
    st2 = re.sub(r'<w:sz w:val="\d+"\s*/>', "", st)
    st2 = re.sub(r'<w:szCs w:val="\d+"\s*/>', "", st2)
    if "<w:rPr>" in st2:
        st2 = st2.replace("<w:rPr>", "<w:rPr>" + sz, 1)
    elif "<w:rPr/>" in st2 or "<w:rPr />" in st2:
        st2 = re.sub(r"<w:rPr\s*/>", "<w:rPr>" + sz + "</w:rPr>", st2, 1)
    else:
        st2 = st2.replace("</w:style>", "<w:rPr>" + sz + "</w:rPr></w:style>")
    return styles.replace(st, st2)

def estilos(s):
    dd = re.search(r"<w:rPrDefault>.*?</w:rPrDefault>", s, re.S).group(0)
    dd2 = re.sub(r'<w:sz w:val="\d+"\s*/>', f'<w:sz w:val="{CUERPO}" />', dd)
    dd2 = re.sub(r'<w:szCs w:val="\d+"\s*/>', f'<w:szCs w:val="{CUERPO}" />', dd2)
    s = s.replace(dd, dd2)
    for sid, v in TAM.items():
        s = tam_estilo(s, sid, v)
    s = tam_estilo(s, "VerbatimChar", 18)
    return s

RPR_CAB = f'<w:b /><w:bCs /><w:sz w:val="{CABECERA}" /><w:szCs w:val="{CABECERA}" />'

def negrita_fila(fila):
    def run(m):
        r = m.group(0)
        if "<w:rPr>" in r:
            r = re.sub(r"<w:(b|bCs|sz|szCs)( [^>]*)?\s*/>", "", r)
            return r.replace("<w:rPr>", "<w:rPr>" + RPR_CAB, 1)
        return re.sub(r"^<w:r( [^>]*)?>", lambda k: k.group(0) + "<w:rPr>" + RPR_CAB + "</w:rPr>", r, 1)
    return re.sub(r"<w:r(?: [^>]*)?>.*?</w:r>", run, fila, flags=re.S)

def documento(s):
    def fila(m):
        f = m.group(0)
        return negrita_fila(f) if "<w:tblHeader" in f else f
    return re.sub(r"<w:tr>.*?</w:tr>", fila, s, flags=re.S)

src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src); tmp = dst + ".tmp"; zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    d = zin.read(it.filename)
    if it.filename == "word/styles.xml":
        d = estilos(d.decode("utf8")).encode("utf8")
    elif it.filename == "word/document.xml":
        d = documento(d.decode("utf8")).encode("utf8")
    zout.writestr(it, d)
zout.close(); shutil.move(tmp, dst); print("formato ok", dst)
