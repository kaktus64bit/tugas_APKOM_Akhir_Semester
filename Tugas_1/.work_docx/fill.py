from zipfile import ZipFile
from copy import deepcopy
from pathlib import Path
from lxml import etree as E

src=Path(r'C:/Users/Kaktu/Downloads/Daftar Software Aplikasi Matematika (1).docx')
out=Path(r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx')
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ns={'w':W}
def q(s): return '{'+W+'}'+s
def el(s,**attrs):
    x=E.Element(q(s))
    for k,v in attrs.items(): x.set(q(k),str(v))
    return x
def paragraph(text,bold=False,size=24,center=False):
    p=el('p'); pp=el('pPr'); p.append(pp)
    pp.append(el('spacing',after=100,line=260,lineRule='auto'))
    if center: pp.append(el('jc',val='center'))
    r=el('r'); rp=el('rPr'); r.append(rp)
    rp.append(el('sz',val=size)); rp.append(el('color',val='000000'))
    if bold: rp.append(el('b'))
    for i,t in enumerate(text.split('\n')):
        if i:r.append(el('br'))
        tx=el('t'); tx.text=t; r.append(tx)
    p.append(r); return p
def celltext(c,text,bold=False,center=True):
    for child in list(c):
        if child.tag!=q('tcPr'):c.remove(child)
    c.append(paragraph(text,bold,22,center))

with ZipFile(src) as z:
    root=E.fromstring(z.read('word/document.xml')); body=root.find('w:body',ns)
    table=body.find('w:tbl',ns); rows=table.findall('w:tr',ns)
    # Keep the two original header rows, and clone the original record pattern.
    pattern=deepcopy(rows[2])
    for row in rows[2:]:table.remove(row)
    headers=['CAS\n(simbolik)','Analisis\nnumerik','Statistika','Geometri','Optimisasi','Kegunaan lain','Pembelajaran\nmatematika']
    for c,t in zip(rows[1].findall('w:tc',ns)[2:9],headers):celltext(c,t,True)
    celltext(rows[0].findall('w:tc',ns)[-1],'Pengalaman\npenggunaan',True)
    for row in rows[:2]:
        pr=row.find('w:trPr',ns)
        if pr is None: pr=el('trPr');row.insert(0,pr)
        pr.append(el('tblHeader'))
    data=[
      ['Komersial','1. MATLAB\nwww.mathworks.com','V*','V','V**','-','V**','Pemodelan dan visualisasi','V','Sudah tahu'],
      ['Gratis /\nsumber terbuka','2. Lean\nlean-lang.org','-','-','-','-','-','Pembuktian formal','V','Sudah tahu'],
      ['Gratis /\nsumber terbuka','3. NumPy\nnumpy.org','-','V','V\n(dasar)','-','-','Array dan matriks','V','Sudah tahu'],
      ['Gratis /\nsumber terbuka','4. SymPy\nsympy.org','V','V\n(terbatas)','-','V\n(analitik)','-','Aljabar dan kalkulus simbolik','V','Sudah tahu'],
      ['Freemium','5. Overleaf\noverleaf.com','-','-','-','-','-','Penulisan dokumen LaTeX','V\n(pendukung)','Sudah tahu'],
    ]
    for record in data:
        row=deepcopy(pattern)
        for i,(c,text) in enumerate(zip(row.findall('w:tc',ns),record)):
            cp=c.find('w:tcPr',ns)
            for m in cp.findall('w:vMerge',ns):cp.remove(m)
            celltext(c,text,False,i!=1)
        table.append(row)
    # Replace sample descriptions with descriptions of the user's five entries.
    for child in list(body):
        if child is not table and child.tag!=q('sectPr'):body.remove(child)
    body.insert(0,paragraph('Daftar Software Aplikasi Matematika dan Pendidikan Matematika',True,28,True))
    sect=body.find('w:sectPr',ns)
    def add(p):body.insert(list(body).index(sect),p)
    add(paragraph('Keterangan: V = memiliki kegunaan tersebut; - = bukan fungsi utama. Kategori pembelajaran menunjukkan pemanfaatan untuk belajar matematika.',size=22))
    add(paragraph('* CAS pada MATLAB memerlukan Symbolic Math Toolbox. ** Analisis statistika lanjutan dan optimisasi dapat memerlukan toolbox tambahan.',size=22))
    add(paragraph('NumPy dan SymPy merupakan pustaka Python. Overleaf menyediakan paket gratis dan berbayar; fungsinya mendukung penulisan matematika.',size=22))
    p=paragraph('Penjelasan Singkat Software',True,26)
    p.find('w:pPr',ns).append(el('pageBreakBefore'));add(p)
    texts=[
      ('1 MATLAB','MATLAB adalah perangkat lunak komersial dari MathWorks untuk komputasi numerik, pengolahan matriks, pemodelan, dan visualisasi data. Dalam pembelajaran matematika, MATLAB dapat digunakan untuk aljabar linear, metode numerik, dan eksplorasi grafik. Operasi simbolik, seperti turunan dan integral eksak, tersedia melalui Symbolic Math Toolbox.','https://www.mathworks.com/products/matlab.html'),
      ('2 Lean','Lean adalah bahasa pemrograman dan asisten pembuktian matematika yang gratis serta bersumber terbuka. Lean membantu pengguna menuliskan definisi, teorema, dan bukti secara formal, kemudian memeriksa kesahihan bukti tersebut. Perangkat ini berguna untuk mempelajari logika, teknik pembuktian, dan formalisasi matematika.','https://lean-lang.org/doc/reference/latest/'),
      ('3 NumPy','NumPy adalah pustaka Python gratis dan bersumber terbuka untuk komputasi numerik. NumPy menyediakan array multidimensi, operasi matriks, aljabar linear, fungsi matematika, serta statistika dasar. Dalam pembelajaran, NumPy dapat digunakan untuk melakukan eksperimen perhitungan dan mengolah data numerik.','https://numpy.org/'),
      ('4 SymPy','SymPy adalah pustaka Python gratis dan bersumber terbuka untuk matematika simbolik atau Computer Algebra System. Fungsinya meliputi penyederhanaan ekspresi, penyelesaian persamaan, diferensiasi, integrasi, dan geometri analitik. SymPy membantu pengguna mengeksplorasi aljabar dan kalkulus dengan mempertahankan bentuk simbolik atau hasil eksak.','https://www.sympy.org/'),
      ('5 Overleaf','Overleaf adalah editor LaTeX daring untuk menulis dan menyusun dokumen ilmiah secara kolaboratif. Overleaf dapat digunakan untuk membuat tugas, laporan, artikel, dan bahan ajar yang memuat rumus matematika. Layanan ini tersedia dalam paket gratis dan berbayar. Dalam daftar ini, Overleaf berperan sebagai perangkat pendukung penulisan matematika.','https://www.overleaf.com/about/features-overview'),
    ]
    for title,text,url in texts:
        p=paragraph(title,True);p.find('w:pPr',ns).append(el('keepNext'));add(p)
        add(paragraph(text));add(paragraph('Sumber: '+url,size=20))
    xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
    with ZipFile(out,'w') as dest:
        for info in z.infolist():dest.writestr(info,xml if info.filename=='word/document.xml' else z.read(info.filename))
with ZipFile(src) as a,ZipFile(out) as b:
    changed=[n for n in a.namelist() if a.read(n)!=b.read(n)]
    assert changed==['word/document.xml'],changed
print(out)
print('Only word/document.xml changed; all other package parts preserved.')
