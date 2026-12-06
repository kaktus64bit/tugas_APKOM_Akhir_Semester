from zipfile import ZipFile
from copy import deepcopy
from pathlib import Path
from lxml import etree as E
path=Path(r'D:/GPT_Project/APKOM/Tugas_1/Daftar Software Aplikasi Matematika - Terisi.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
def q(s):return '{'+ns['w']+'}'+s
history={
'MATLAB':('MATLAB berawal dari kalkulator matriks interaktif yang ditulis Cleve Moler dalam Fortran untuk memudahkan mahasiswa menggunakan pustaka LINPACK dan EISPACK. Versi komersial PC-MATLAB hadir pada 1984. Perkembangannya kemudian mencakup grafik, bahasa pemrograman, dan berbagai toolbox untuk komputasi teknik.','https://www.mathworks.com/company/technical-articles/a-brief-history-of-matlab.html'),
'Graphmatica':('Graphmatica dikembangkan oleh Keith Hertzer sebagai perangkat untuk menggambar grafik persamaan matematika. Perkembangannya juga mencakup versi perangkat bergerak bernama iGraphmatica untuk iPhone dan iPad. Riwayat resmi versi iGraphmatica mencatat pembaruan sejak 2012, termasuk penambahan fitur dan perbaikan perhitungan grafik.','https://apps.apple.com/es/app/igraphmatica/id525600006'),
'GeoGebra':('GeoGebra dirintis oleh Markus Hohenwarter pada 2001 sebagai perangkat yang menghubungkan geometri dan aljabar. Nama GeoGebra mencerminkan perpaduan kedua bidang tersebut. Perangkat ini kemudian berkembang menjadi kumpulan alat matematika untuk pendidikan yang juga mencakup grafik, kalkulus, dan statistika.','https://www.geogebra.org/m/eYkEe6d2'),
'GNU Octave':('Gagasan Octave muncul sekitar 1988 sebagai perangkat pendamping buku perancangan reaktor kimia. Pengembangan penuh dimulai pada 1992 dengan kontribusi utama John W. Eaton. Rilis alfa pertama hadir pada 4 Januari 1993, diikuti versi 1.0 pada 17 Februari 1994. Nama Octave diambil dari nama insinyur kimia Octave Levenspiel.','https://octave.org/about'),
'Lean':('Proyek Lean dimulai oleh Leonardo de Moura di Microsoft Research pada 2013. Lean 0.1 dirilis resmi pada 16 Juni 2014. Proyek ini bertujuan menggabungkan pemeriksaan bukti yang dapat dipercaya dengan otomatisasi pembuktian, lalu berkembang melalui beberapa generasi menjadi bahasa pemrograman dan asisten pembuktian formal.','https://lean-lang.org/doc/reference/latest/Introduction/'),
'NumPy':('NumPy dibuat pada 2005 oleh Travis Oliphant dengan memanfaatkan pekerjaan terdahulu dalam pustaka Numeric dan Numarray. Penyatuan kemampuan kedua pustaka tersebut membantu membentuk dasar komputasi array dalam Python. Pengembangannya berlanjut secara terbuka melalui komunitas komputasi ilmiah Python.','https://numpy.org/about/'),
'SymPy':('SymPy dimulai oleh Ondřej Čertík pada 2006. Pengembangannya meningkat pada 2007 ketika proyek ini pertama kali mengikuti Google Summer of Code. Pada 2011, Aaron Meurer mengambil peran sebagai pengembang utama. Proyek ini kemudian terus dikembangkan oleh komunitas untuk memperluas komputasi simbolik dalam Python.','https://www.sympy.org/scipy-2016-tutorial/intro.pdf'),
'Overleaf':('Overleaf berawal dari proyek John Hammersley dan John Lees-Miller pada 2011 untuk mempermudah penulisan LaTeX secara kolaboratif. Pada masa awal, layanan ini dikenal sebagai writeLaTeX. Perkembangannya kemudian mencakup penggabungan dengan ShareLaTeX untuk menyatukan kemampuan kedua editor daring.','https://www.overleaf.com/blog/looking-back-on-10-years-with-overleaf-founders'),
'Desmos':('Desmos memperkenalkan versi beta perangkat pendidikan daringnya pada Mei 2011. Kalkulator grafik berbasis perambannya diumumkan pada 20 Juni 2011, dengan tujuan mempermudah akses terhadap alat grafik tanpa harus membawa kalkulator fisik. Pengembangan selanjutnya menambahkan berbagai kemampuan eksplorasi matematika interaktif.','https://blog.desmos.com/articles/new-project-revealed-the-desmos-graphing/'),
'Typst':('Typst dikembangkan oleh Laurenz Mädje dan Martin Haug sebagai sistem penyusunan dokumen berbasis markup. Setelah tahap pratinjau tertutup, beta publik diluncurkan pada 21 Maret 2023. Pada saat yang sama, kompiler Typst dibuka sebagai perangkat lunak sumber terbuka agar dapat digunakan dan dikembangkan oleh komunitas.','https://typst.app/blog/2023/beta-oss-launch/'),
'R':('R bermula sekitar 1990 dari pekerjaan Ross Ihaka dan Robert Gentleman di University of Auckland, Selandia Baru. Proyek ini awalnya merupakan pengembangan informal dengan keterlibatan mahasiswa. Seiring pertumbuhannya, pengembangan R melibatkan lebih banyak kontributor dan kemudian dikoordinasikan oleh R Core Team.','https://journal.r-project.org/articles/RJ-2009-014/'),
'Mathematica':('Stephen Wolfram dan timnya mulai mengembangkan Mathematica pada 1986. Mathematica 1.0 diluncurkan pada 23 Juni 1988 dengan lebih dari 600 fungsi bawaan. Pengembangannya sejak awal menekankan penyatuan komputasi simbolik, numerik, dan pemrograman dalam satu sistem.','https://blog.wolfram.com/2009/11/06/a-remarkable-year-ahead-for-mathematica/'),
'Gurobi Optimizer':('Gurobi Optimization didirikan pada Juli 2008 oleh Zonghao Gu, Edward Rothberg, dan Robert Bixby. Gurobi Optimizer versi 1.0 dirilis pada Mei 2009. Perkembangannya kemudian mencakup lisensi akademik gratis, layanan komputasi awan, dan kemampuan menjalankan algoritma secara terdistribusi.','https://assets.gurobi.com/pdfs/2015-INFORMS-Gurobi-workshop-presentation.pdf'),
'GNU GLPK':('GLPK dikembangkan oleh Andrew Makhorin untuk pemrograman linear. Arsip GNU mencatat versi 1.1.1 pada Desember 2000 dan rilis versi 2.0 pada 25 Januari 2001. Versi 2.0 menambahkan implementasi awal metode titik interior primal-dual, melengkapi metode simplex yang sudah tersedia.','https://lists.gnu.org/archive/html/info-gnu/2001-01/msg00008.html'),
}
with ZipFile(path) as z:parts=[(i,z.read(i.filename)) for i in z.infolist()]
root=E.fromstring(dict((i.filename,b) for i,b in parts)['word/document.xml'])
body=root.find('w:body',ns);original=[E.tostring(x) for x in body]
children=list(body)
heads=[(i,''.join(p.xpath('.//w:t/text()',namespaces=ns))) for i,p in enumerate(children) if p.tag==q('p') and ''.join(p.xpath('.//w:t/text()',namespaces=ns)) in history]
pattern=body.findall('w:p',ns)[4]
added=[]
for n,(i,name) in enumerate(heads):
    end=heads[n+1][0] if n+1<len(heads) else next(j for j,x in enumerate(children) if x.tag==q('sectPr'))
    anchor=children[end]
    text,url=history[name]
    p=deepcopy(pattern);rp=p.find('w:r/w:rPr',ns)
    rp=deepcopy(rp) if rp is not None else None
    for x in list(p):
        if x.tag!=q('pPr'):p.remove(x)
    r=E.SubElement(p,q('r'))
    if rp is not None:r.append(rp)
    E.SubElement(r,q('t')).text='Sejarah singkat: '+text+' Sumber sejarah: '+url
    body.insert(list(body).index(anchor),p);added.append(p)
assert len(added)==14
assert [E.tostring(x) for x in body if x not in added]==original
xml=E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(path,'w') as z:
    for i,b in parts:z.writestr(i,xml if i.filename=='word/document.xml' else b)
print('Added 14 history paragraphs with sources. All existing body elements and the entire table preserved unchanged.')
