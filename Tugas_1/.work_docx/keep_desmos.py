from zipfile import ZipFile
from lxml import etree as E
p=r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx'
with ZipFile(p) as z:parts=[(i,z.read(i.filename)) for i in z.infolist()]
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
root=E.fromstring(dict((i.filename,b) for i,b in parts)['word/document.xml'])
h=next(p for p in root.findall('w:body/w:p',ns) if ''.join(p.xpath('.//w:t/text()',namespaces=ns))=='Desmos')
E.SubElement(h.find('w:pPr',ns),'{'+ns['w']+'}keepNext')
data=E.tostring(root,encoding='UTF-8',xml_declaration=True,standalone=True)
with ZipFile(p,'w') as z:
    for i,b in parts:z.writestr(i,data if i.filename=='word/document.xml' else b)
