from zipfile import ZipFile
from lxml import etree as E
p=r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx'
with ZipFile(p) as z:parts=[(i,z.read(i.filename)) for i in z.infolist()]
root=E.fromstring(dict((i.filename,b) for i,b in parts)['word/document.xml'])
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
for t in root.findall('.//w:t',ns):
    if t.text and (t.text.startswith('5. Typst') or t.text.startswith('6. R (')):t.text=t.text[3:]
xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(p,'w') as z:
    for i,b in parts:z.writestr(i,xml if i.filename=='word/document.xml' else b)
