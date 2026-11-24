import sys, zipfile, re, shutil
src, dst, size = sys.argv[1], sys.argv[2], (sys.argv[3] if len(sys.argv) > 3 else "6x9")
zin = zipfile.ZipFile(src); tmp = dst + ".tmp"; zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
SECT = ('<w:sectPr><w:footerReference w:type="default" r:id="rIdFtr1"/><w:pgSz w:w="8640" w:h="12960"/>'
        '<w:pgMar w:top="1080" w:right="900" w:bottom="1080" w:left="1080" w:header="540" w:footer="540" w:gutter="180"/>'
        '<w:pgNumType w:start="1"/></w:sectPr>')
FTR = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
       '<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
       '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')
for it in zin.infolist():
    d = zin.read(it.filename)
    if it.filename == "word/settings.xml":
        s = d.decode("utf8")
        if "updateFields" not in s:
            s = re.sub(r"(<w:settings[^>]*>)", r'\1<w:updateFields w:val="true"/>', s, 1)
        d = s.encode("utf8")
    elif it.filename == "word/document.xml":
        s = d.decode("utf8")
        s = re.sub(r"<w:sectPr\b.*?</w:sectPr>", "", s, flags=re.S)
        s = s.replace("</w:body>", SECT + "</w:body>")
        d = s.encode("utf8")
    elif it.filename == "word/_rels/document.xml.rels":
        s = d.decode("utf8").replace("</Relationships>",
            '<Relationship Id="rIdFtr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
        d = s.encode("utf8")
    elif it.filename == "[Content_Types].xml":
        s = d.decode("utf8").replace("</Types>",
            '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
        d = s.encode("utf8")
    zout.writestr(it, d)
zout.writestr("word/footer1.xml", FTR)
zout.close(); shutil.move(tmp, dst); print("post ok", dst)
