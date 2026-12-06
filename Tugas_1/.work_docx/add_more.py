from zipfile import ZipFile
from copy import deepcopy
from pathlib import Path
from lxml import etree as E
path=Path(r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(s):return '{'+ns['w']+'}'+s
def para(pattern,text):
    p=deepcopy(pattern);rp=p.find('w:r/w:rPr',ns)
    if rp is None:rp=p.find('w:pPr/w:rPr',ns)
    rp=deepcopy(rp) if rp is not None else None
    for x in list(p):
        if x.tag!=q('pPr'):p.remove(x)
    r=E.SubElement(p,q('r'))
    if rp is not None:r.append(rp)
    E.SubElement(r,q('t')).text=text
    return p
def fill(row,values):
    for c,t in zip(row.findall('w:tc',ns)[1:],values):
        p=c.find('w:p',ns);c.replace(p,para(p,t))
with ZipFile(path) as z:parts=[(i,z.read(i.filename)) for i in z.infolist()]
root=E.fromstring(dict((i.filename,b) for i,b in parts)['word/document.xml'])
body=root.find('w:body',ns);table=body.find('w:tbl',ns);rows=table.findall('w:tr',ns)
before=[E.tostring(r) for r in rows]
fill(rows[3],['Mathematica (https://www.wolfram.com/mathematica/)','vvv','vvv','vv','vv','vv','Visualisasi dan pemodelan','vv','Sudah tahu'])
for values in [
    ['5. Typst (https://typst.app/)','','','','','','Penulisan dokumen matematika','v','Sudah tahu'],
    ['6. R (https://www.r-project.org/)','','vv','vvv','','','Grafik dan analisis data','vv','Sudah tahu'],
]:
    row=deepcopy(rows[-1]);fill(row,values);table.append(row)
assert all(E.tostring(row)==before[i] for i,row in enumerate(rows) if i!=3)
ps=body.findall('w:p',ns)
heading=next(p for p in ps if ''.join(p.xpath('.//w:t/text()',namespaces=ns))=='Desmos')
prose=ps[-1]
for name,description in [
    ('Typst','Typst adalah sistem penyusunan dokumen berbasis markup yang dapat digunakan untuk menulis rumus, laporan, artikel ilmiah, dan bahan ajar matematika. Kompiler Typst gratis dan bersumber terbuka, sedangkan layanan editor daringnya menyediakan paket gratis dan berbayar. Dalam pembelajaran matematika, Typst berfungsi sebagai perangkat pendukung penulisan dokumen. Situs resmi: https://typst.app/.'),
    ('R','R adalah bahasa dan lingkungan komputasi statistika serta grafik yang gratis dan bersumber terbuka di bawah lisensi GNU GPL. R menyediakan fasilitas pengolahan data, perhitungan numerik, analisis statistika, dan visualisasi. R dapat digunakan untuk mempelajari statistika, menganalisis data penelitian, serta membuat grafik. Situs resmi: https://www.r-project.org/.'),
    ('Mathematica','Mathematica adalah perangkat lunak komersial dari Wolfram untuk komputasi simbolik dan numerik. Mathematica mendukung manipulasi aljabar, penyelesaian persamaan, diferensiasi, integrasi, statistika, optimisasi, serta visualisasi dua dan tiga dimensi. Mathematica dapat membantu eksplorasi konsep matematika dan pemodelan masalah. Situs resmi: https://www.wolfram.com/mathematica/.'),
]:
    for pattern,t in [(heading,name),(prose,description)]:body.insert(list(body).index(body.find('w:sectPr',ns)),para(pattern,t))
xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(path,'w') as z:
    for i,b in parts:z.writestr(i,xml if i.filename=='word/document.xml' else b)
print('Added Mathematica in the empty commercial row; extended existing open-source group with Typst and R. GNU Octave retained once. All previous records preserved.')
