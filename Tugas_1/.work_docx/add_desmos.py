from zipfile import ZipFile
from copy import deepcopy
from pathlib import Path
from lxml import etree as E

path=Path(r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(s):return '{'+ns['w']+'}'+s
def textnode(pattern,text):
    p=deepcopy(pattern)
    rp=p.find('w:r/w:rPr',ns)
    if rp is None:rp=p.find('w:pPr/w:rPr',ns)
    rp=deepcopy(rp) if rp is not None else None
    for x in list(p):
        if x.tag!=q('pPr'):p.remove(x)
    r=E.SubElement(p,q('r'))
    if rp is not None:r.append(rp)
    E.SubElement(r,q('t')).text=text
    return p
with ZipFile(path) as z:
    parts=[(i,z.read(i.filename)) for i in z.infolist()]
root=E.fromstring(dict((i.filename,b) for i,b in parts)['word/document.xml'])
body=root.find('w:body',ns);rows=body.find('w:tbl',ns).findall('w:tr',ns)
before=[E.tostring(r) for r in rows]
for cell,text in zip(rows[10].findall('w:tc',ns)[1:],['Desmos (https://www.desmos.com/)','','v','v','vv','','Grafik fungsi interaktif','vvv','Sudah tahu']):
    if text:
        p=cell.find('w:p',ns);cell.replace(p,textnode(p,text))
assert all(E.tostring(r)==before[i] for i,r in enumerate(rows) if i!=10)
ps=body.findall('w:p',ns)
heading=next(p for p in ps if ''.join(p.xpath('.//w:t/text()',namespaces=ns))=='Overleaf')
prose=ps[-1]
new=[textnode(heading,'Desmos'),textnode(prose,'Desmos adalah kumpulan alat matematika gratis dari Desmos Studio yang mencakup kalkulator grafik dan alat geometri. Desmos dapat digunakan untuk menggambar grafik fungsi, memplot titik, mengevaluasi fungsi, serta mengeksplorasi geometri melalui konstruksi dan transformasi. Grafik interaktif membantu pengguna memahami hubungan antara persamaan dan bentuk grafik, sehingga mendukung pembelajaran matematika. Situs resmi: https://www.desmos.com/.')]
sect=body.find('w:sectPr',ns)
for p in new:body.insert(list(body).index(sect),p)
xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(path,'w') as z:
    for i,b in parts:z.writestr(i,xml if i.filename=='word/document.xml' else b)
print('Desmos added to existing blank freeware row. All other rows and original content preserved.')
