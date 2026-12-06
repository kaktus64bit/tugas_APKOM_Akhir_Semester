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
fill(rows[4],['Gurobi Optimizer (https://www.gurobi.com/)','','v','','','vvv','','v','Baru tahu'])
row=deepcopy(rows[-1]);fill(row,['GNU GLPK (https://www.gnu.org/software/glpk/)','','v','','','vvv','','v','Baru tahu']);table.append(row)
assert all(E.tostring(row)==before[i] for i,row in enumerate(rows) if i!=4)
ps=body.findall('w:p',ns)
heading=next(p for p in ps if ''.join(p.xpath('.//w:t/text()',namespaces=ns))=='Desmos')
prose=ps[-1]
for name,description in [
    ('Gurobi Optimizer','Gurobi Optimizer adalah perangkat lunak komersial dari Gurobi Optimization untuk menyelesaikan masalah optimisasi matematika. Gurobi dapat digunakan untuk menentukan keputusan terbaik dengan batasan tertentu, misalnya meminimalkan biaya produksi, menyusun jadwal, atau mengalokasikan sumber daya. Gurobi menyediakan lisensi akademik gratis bagi pengguna yang memenuhi persyaratan. Situs resmi: https://www.gurobi.com/.'),
    ('GNU GLPK','GNU GLPK (GNU Linear Programming Kit) adalah perangkat lunak gratis dan bersumber terbuka untuk menyelesaikan masalah pemrograman linear dan pemrograman bilangan bulat campuran. GLPK dapat membantu mencari solusi optimal pada masalah perencanaan produksi, transportasi, dan pembagian sumber daya. GLPK juga dapat digunakan untuk mempelajari pemodelan optimisasi dan riset operasi. Situs resmi: https://www.gnu.org/software/glpk/.'),
]:
    for pattern,t in [(heading,name),(prose,description)]:body.insert(list(body).index(body.find('w:sectPr',ns)),para(pattern,t))
xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(path,'w') as z:
    for i,b in parts:z.writestr(i,xml if i.filename=='word/document.xml' else b)
print('Added Gurobi and GNU GLPK with experience Baru tahu. All previous records and descriptions preserved.')
