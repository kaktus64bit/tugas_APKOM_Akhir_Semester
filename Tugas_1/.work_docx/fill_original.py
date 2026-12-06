from zipfile import ZipFile
from copy import deepcopy
from pathlib import Path
from lxml import etree as E

src=Path(r'C:/Users/Kaktu/Downloads/Daftar Software Aplikasi Matematika (1).docx')
out=Path(r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(s):return '{'+ns['w']+'}'+s
def fill(c,text):
    p=c.find('w:p',ns)
    # Reuse the existing paragraph and run formatting of each original slot.
    rp=p.find('w:r/w:rPr',ns)
    if rp is None:rp=p.find('w:pPr/w:rPr',ns)
    for child in list(p):
        if child.tag!=q('pPr'):p.remove(child)
    r=E.SubElement(p,q('r'))
    if rp is not None:r.append(deepcopy(rp))
    for i,line in enumerate(text.split('\n')):
        if i:E.SubElement(r,q('br'))
        E.SubElement(r,q('t')).text=line

with ZipFile(src) as z:
    root=E.fromstring(z.read('word/document.xml'));body=root.find('w:body',ns)
    table=body.find('w:tbl',ns);rows=table.findall('w:tr',ns)
    original_rows=[E.tostring(r) for r in rows]
    original_body=[E.tostring(x) for x in body if x is not table]
    records={
      9:['Overleaf (https://www.overleaf.com/)\nPaket gratis; tersedia paket premium','','','','','','Penulisan dokumen LaTeX','v','Sudah tahu'],
      14:['Lean (https://lean-lang.org/)','','','','','','Pembuktian formal','v','Sudah tahu'],
      15:['NumPy (https://numpy.org/)','','vvv','v','','','Array dan matriks','v','Sudah tahu'],
      16:['SymPy (https://www.sympy.org/)','vvv','v','','v','','Aljabar dan kalkulus simbolik','v','Sudah tahu'],
    }
    for index,record in records.items():
        for c,text in zip(rows[index].findall('w:tc',ns)[1:],record):
            if text:fill(c,text)
    assert all(E.tostring(row)==original_rows[i] for i,row in enumerate(rows) if i not in records)
    assert original_body==[E.tostring(x) for x in body if x is not table]
    # Append explanations using the document's existing heading and body patterns.
    paragraphs=body.findall('w:p',ns)
    heading=next(p for p in paragraphs if ''.join(p.itertext()).startswith('GeoGebra'))
    # Locate by text nodes rather than serialized XML whitespace.
    heading=next(p for p in paragraphs if ''.join(p.xpath('.//w:t/text()',namespaces=ns))=='GeoGebra')
    prose=paragraphs[4]
    def add(pattern,text):
        p=deepcopy(pattern)
        for child in list(p):
            if child.tag!=q('pPr'):p.remove(child)
        orig=pattern.find('w:r/w:rPr',ns)
        r=E.SubElement(p,q('r'))
        if orig is not None:r.append(deepcopy(orig))
        E.SubElement(r,q('t')).text=text
        body.insert(list(body).index(body.find('w:sectPr',ns)),p)
    for name,text in [
      ('Lean','Lean adalah bahasa pemrograman dan asisten pembuktian matematika yang gratis dan bersumber terbuka. Lean digunakan untuk menuliskan definisi, teorema, dan bukti secara formal serta memeriksa kesahihan bukti tersebut. Lean dapat mendukung pembelajaran logika dan teknik pembuktian matematika. Situs resmi: https://lean-lang.org/.'),
      ('NumPy','NumPy adalah pustaka Python gratis dan bersumber terbuka untuk komputasi numerik. NumPy menyediakan array multidimensi, operasi matriks, aljabar linear, fungsi matematika, dan statistika dasar. NumPy dapat digunakan untuk eksperimen perhitungan dan pengolahan data numerik. Situs resmi: https://numpy.org/.'),
      ('SymPy','SymPy adalah pustaka Python gratis dan bersumber terbuka untuk matematika simbolik atau Computer Algebra System. SymPy mendukung penyederhanaan ekspresi, penyelesaian persamaan, turunan, integral, serta geometri analitik. SymPy bermanfaat untuk mempelajari aljabar dan kalkulus dengan hasil simbolik atau eksak. Situs resmi: https://www.sympy.org/.'),
      ('Overleaf','Overleaf adalah editor LaTeX daring untuk menulis dokumen ilmiah secara kolaboratif, seperti tugas, laporan, artikel, dan bahan ajar yang memuat rumus matematika. Overleaf menyediakan paket gratis dan paket premium berbayar. Overleaf dicantumkan pada kelompok gratis karena paket gratisnya dapat digunakan; kegunaannya adalah mendukung penulisan matematika. Situs resmi: https://www.overleaf.com/.'),
    ]:add(heading,name);add(prose,text)
    data=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    with ZipFile(out,'w') as dest:
        for info in z.infolist():dest.writestr(info,data if info.filename=='word/document.xml' else z.read(info.filename))
with ZipFile(src) as a,ZipFile(out) as b:
    assert [n for n in a.namelist() if a.read(n)!=b.read(n)]==['word/document.xml']
print('Verified: original paragraphs, headings, examples, table layout and all other package parts preserved. Only four record slots filled and four descriptions appended.')
