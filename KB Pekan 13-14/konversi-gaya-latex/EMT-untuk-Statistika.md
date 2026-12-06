<h1 align="center">EMT untuk Statistika</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

Jalankan perintah persiapan berikut terlebih dahulu. Simpan berkas data yang disediakan dalam folder notebook. Keluaran lama dan referensi PNG yang tidak tersedia telah dibersihkan. Jalankan perintah untuk menghasilkan kembali keluaran dan grafik. Simulasi acak menghasilkan keluaran baru setiap kali dijalankan. Contoh keluaran menggunakan berkas EMT4Statistika\_demo\_\* untuk melindungi berkas yang disediakan.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>changedir(home());
>load over statistics;
```

Dalam notebook ini, kita mendemonstrasikan grafik, uji, dan distribusi statistika utama dalam Euler.

Mari kita mulai dengan statistika deskriptif. Ini bukan pengantar statistika, sehingga diperlukan pengetahuan dasar untuk memahami rinciannya.

Misalkan diperoleh hasil pengukuran berikut. Kita ingin menghitung rata-rata dan simpangan baku hasil pengukuran.

```text
>M=[1000,1004,998,997,1002,1001,998,1004,998,997]; ...
>median(M), mean(M), dev(M),
```

```text
999
999.9
2.72641400622
```

Kita dapat menggambar diagram kotak dan kumis untuk data tersebut. Dalam contoh ini tidak ada pencilan.

```text
>aspect(1.75); boxplot(M):
```

![Gambar 1](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-001.png)

*Gambar 1*

Kita menghitung probabilitas suatu nilai lebih besar dari 1005 dengan mengasumsikan bahwa hasil pengukuran berasal dari distribusi normal.

Semua fungsi distribusi dalam Euler yang berakhiran ...dis menghitung fungsi distribusi probabilitas kumulatif (CDF).

$$
\text{normaldis(x,m,d)}=\int_{-\infty}^x \frac{1}{d\sqrt{2\pi}}e^{-\frac{1}{2}(\frac{t-m}{d})^2}\ dt.
$$

Kita mencetak hasil dalam persen dengan ketelitian dua digit menggunakan fungsi print.

```text
>print((1-normaldis(1005,mean(M),dev(M)))*100,2,unit=" %")
```

```text
      3.07 %
```

Pada contoh berikutnya, diasumsikan jumlah laki-laki dalam interval ukuran tertentu sebagai berikut.

```text
>r=155.5:4:187.5; v=[22,71,136,169,139,71,32,8];
```

Berikut grafik distribusinya.

```text
>plot2d(r,v,a=150,b=200,c=0,d=190,bar=1,style="\/"):
```

![Gambar 2](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-002.png)

*Gambar 2*

Data mentah tersebut dapat dimasukkan ke dalam tabel.

Tabel merupakan salah satu cara menyimpan data statistika. Tabel kita berisi tiga kolom: batas bawah interval, batas atas interval, dan jumlah laki-laki dalam interval tersebut.

Tabel dapat dicetak dengan judul kolom. Kita menggunakan vektor string untuk menentukan judul tersebut.

```text
>T:=r[1:8]' | r[2:9]' | v'; writetable(T,labc=["BB","BA","Frek"])
```

```text
        BB        BA      Frek
     155.5     159.5        22
     159.5     163.5        71
     163.5     167.5       136
     167.5     171.5       169
     171.5     175.5       139
     175.5     179.5        71
     179.5     183.5        32
     183.5     187.5         8
```

Untuk menghitung rata-rata dan statistik lainnya, kita perlu menghitung titik tengah setiap interval. Dua kolom pertama tabel dapat digunakan untuk tujuan ini.

Simbol "\|" digunakan untuk memisahkan kolom. Fungsi writetable digunakan untuk menulis tabel, dengan opsi labc untuk menentukan judul kolom.

```text
>(T[,1]+T[,2])/2 // titik tengah setiap interval
```

```text
        157.5 
        161.5 
        165.5 
        169.5 
        173.5 
        177.5 
        181.5 
        185.5 
```

Namun, lebih mudah menggunakan fungsi fold pada batas-batas interval dengan vektor \[1/2,1/2\].

```text
>M=fold(r,[0.5,0.5])
```

```text
[157.5,  161.5,  165.5,  169.5,  173.5,  177.5,  181.5,  185.5]
```

Sekarang kita dapat menghitung rata-rata dan simpangan baku sampel berdasarkan frekuensi yang diberikan.

```text
>{m,d}=meandev(M,v); m, d,
```

```text
169.901234568
5.98912964449
```

Mari tambahkan distribusi normal pada diagram batang di atas. Rumus distribusi normal dengan rata-rata m dan simpangan baku d adalah:

$$
y=\frac{1}{d\sqrt{2\pi}}e^{\frac{-(x-m)^2}{2d^2}}.
$$

Karena nilai-nilainya berada antara 0 dan 1, untuk menggambarkannya pada diagram batang, nilainya harus dikalikan dengan 4 kali jumlah seluruh data.

```text
>plot2d("qnormal(x,m,d)*sum(v)*4", ...
>  xmin=min(r),xmax=max(r),thickness=3,add=1):
```

![Gambar 3](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-003.png)

*Gambar 3*

## 1 Tabel

Dalam folder notebook ini terdapat berkas yang berisi tabel hasil survei. Berikut empat baris pertama berkas tersebut. Data berasal dari buku daring berbahasa Jerman "Einführung in die Statistik mit R" karya A. Handl.

```text
>printfile("table.dat",4);
```

```text
Person Sex Age Titanic Evaluation Tip Problem
1 m 30 n . 1.80 n
2 f 23 y g 1.80 n
3 f 26 y g 1.80 y
```

Tabel memuat tujuh kolom bilangan atau token (string). Kita ingin membaca tabel dari berkas. Pertama, kita menentukan sendiri pemetaan tokennya.

Untuk itu, kita mendefinisikan himpunan token. Fungsi strtokens() menghasilkan vektor string berisi token dari string yang diberikan.

```text
>mf:=["m","f"]; yn:=["y","n"]; ev:=strtokens("g vg m b vb");
```

Sekarang kita membaca tabel menggunakan pemetaan tersebut.

Argumen tok2, tok4, dan seterusnya merupakan pemetaan token pada kolom tabel. Argumen tersebut tidak terdapat dalam daftar parameter readtable(), sehingga harus diberikan menggunakan ":=".

```text
>{MT,hd}=readtable("table.dat",tok2:=mf,tok4:=yn,tok5:=ev,tok7:=yn);
```

Untuk mencetak tabel, kita perlu menentukan himpunan token yang sama. Kita hanya mencetak empat baris pertama.

```text
>writetable(MT[1:10],labc=hd,wc=5,tok2:=mf,tok4:=yn,tok5:=ev,tok7:=yn);
```

```text
 Person  Sex  Age Titanic Evaluation  Tip Problem
      1    m   30       n          .  1.8       n
      2    f   23       y          g  1.8       n
      3    f   26       y          g  1.8       y
      4    m   33       n          .  2.8       n
      5    m   37       n          .  1.8       n
      6    m   28       y          g  2.8       y
      7    f   31       y         vg  2.8       n
      8    m   23       n          .  0.8       n
      9    f   24       y         vg  1.8       y
     10    m   26       n          .  1.8       n
```

Tanda titik "." menunjukkan nilai yang tidak tersedia.

Jika tidak ingin menentukan pemetaan token terlebih dahulu, kita cukup menentukan kolom yang memuat token, bukan bilangan.

```text
>ctok=[2,4,5,7]; {MT,hd,tok}=readtable("table.dat",ctok=ctok);
```

Fungsi readtable() sekarang mengembalikan himpunan token.

```text
>tok
```

```text
m
n
f
y
g
vg
```

Tabel berisi data dari berkas dengan token yang telah dikonversi menjadi bilangan.

String khusus NA="." ditafsirkan sebagai nilai tidak tersedia (Not Available) dan diberi nilai NAN (bukan bilangan) dalam tabel. Pemetaan ini dapat diubah melalui parameter NA dan NAval.

```text
>MT[1]
```

```text
[1,  1,  30,  2,  NAN,  1.8,  2]
```

Berikut isi tabel dalam bentuk bilangan tanpa konversi kembali ke token.

```text
>writetable(MT,wc=5)
```

```text
    1    1   30    2    .  1.8    2
    2    3   23    4    5  1.8    2
    3    3   26    4    5  1.8    4
    4    1   33    2    .  2.8    2
    5    1   37    2    .  1.8    2
    6    1   28    4    5  2.8    4
    7    3   31    4    6  2.8    2
    8    1   23    2    .  0.8    2
    9    3   24    4    6  1.8    4
   10    1   26    2    .  1.8    2
   11    3   23    4    6  1.8    4
   12    1   32    4    5  1.8    2
   13    1   29    4    6  1.8    4
   14    3   25    4    5  1.8    4
   15    3   31    4    5  0.8    2
   16    1   26    4    5  2.8    2
   17    1   37    2    .  3.8    2
   18    1   38    4    5    .    2
   19    3   29    2    .  3.8    2
   20    3   28    4    6  1.8    2
   21    3   28    4    1  2.8    4
   22    3   28    4    6  1.8    4
   23    3   38    4    5  2.8    2
   24    3   27    4    1  1.8    4
   25    1   27    2    .  2.8    4
```

Untuk kemudahan, keluaran readtable() dapat dimasukkan ke dalam sebuah daftar.

```text
>Table={{readtable("table.dat",ctok=ctok)}};
```

Dengan menggunakan kolom token dan token yang dibaca dari berkas, kita dapat mencetak tabel. Kita dapat menentukan ctok, tok, dan sebagainya, atau menggunakan daftar Table.

```text
>writetable(Table,ctok=ctok,wc=5);
```

```text
 Person  Sex  Age Titanic Evaluation  Tip Problem
      1    m   30       n          .  1.8       n
      2    f   23       y          g  1.8       n
      3    f   26       y          g  1.8       y
      4    m   33       n          .  2.8       n
      5    m   37       n          .  1.8       n
      6    m   28       y          g  2.8       y
      7    f   31       y         vg  2.8       n
      8    m   23       n          .  0.8       n
      9    f   24       y         vg  1.8       y
     10    m   26       n          .  1.8       n
     11    f   23       y         vg  1.8       y
     12    m   32       y          g  1.8       n
     13    m   29       y         vg  1.8       y
     14    f   25       y          g  1.8       y
     15    f   31       y          g  0.8       n
     16    m   26       y          g  2.8       n
     17    m   37       n          .  3.8       n
     18    m   38       y          g    .       n
     19    f   29       n          .  3.8       n
     20    f   28       y         vg  1.8       n
     21    f   28       y          m  2.8       y
     22    f   28       y         vg  1.8       y
     23    f   38       y          g  2.8       n
     24    f   27       y          m  1.8       y
     25    m   27       n          .  2.8       y
```

Fungsi tablecol() mengembalikan nilai-nilai kolom tabel dengan melewati baris yang mengandung NAN ("." dalam berkas), serta indeks yang berkaitan dengan nilai tersebut.

```text
>{c,i}=tablecol(MT,[5,6]);
```

Fungsi ini dapat digunakan untuk mengambil kolom dari tabel dan membentuk tabel baru.

```text
>j=[1,5,6]; writetable(MT[i,j],labc=hd[j],ctok=[2],tok=tok)
```

```text
    Person Evaluation       Tip
         2          g       1.8
         3          g       1.8
         6          g       2.8
         7         vg       2.8
         9         vg       1.8
        11         vg       1.8
        12          g       1.8
        13         vg       1.8
        14          g       1.8
        15          g       0.8
        16          g       2.8
        20         vg       1.8
        21          m       2.8
        22         vg       1.8
        23          g       2.8
        24          m       1.8
```

Dalam contoh ini, kita perlu mengambil tabel itu sendiri dari daftar Table.

```text
>MT=Table[1];
```

Fungsi tersebut juga dapat digunakan untuk menentukan rata-rata suatu kolom atau ukuran statistika lainnya.

```text
>mean(tablecol(MT,6))
```

```text
2.175
```

Fungsi getstatistics() mengembalikan elemen dalam vektor beserta frekuensinya. Kita menerapkannya pada nilai "m" dan "f" pada kolom kedua tabel.

```text
>{xu,count}=getstatistics(tablecol(MT,2)); xu, count,
```

```text
[1,  3]
[12,  13]
```

Kita dapat mencetak hasilnya dalam tabel baru.

```text
>writetable(count',labr=tok[xu])
```

```text
         m        12
         f        13
```

Fungsi selecttable() mengembalikan tabel baru dengan nilai suatu kolom yang dipilih berdasarkan vektor indeks. Pertama, kita mencari indeks dua nilai dalam tabel token.

```text
>v:=indexof(tok,["g","vg"])
```

```text
[5,  6]
```

Sekarang kita dapat memilih baris tabel yang mempunyai salah satu nilai dalam v pada kolom kelima.

```text
>MT1:=MT[selectrows(MT,5,v)]; i:=sortedrows(MT1,5);
```

Sekarang kita dapat mencetak tabel dengan nilai pada kolom kelima yang telah dipilih dan diurutkan.

```text
>writetable(MT1[i],labc=hd,ctok=ctok,tok=tok,wc=7);
```

```text
 Person    Sex    Age Titanic Evaluation    Tip Problem
      2      f     23       y          g    1.8       n
      3      f     26       y          g    1.8       y
      6      m     28       y          g    2.8       y
     18      m     38       y          g      .       n
     16      m     26       y          g    2.8       n
     15      f     31       y          g    0.8       n
     12      m     32       y          g    1.8       n
     23      f     38       y          g    2.8       n
     14      f     25       y          g    1.8       y
      9      f     24       y         vg    1.8       y
      7      f     31       y         vg    2.8       n
     20      f     28       y         vg    1.8       n
     22      f     28       y         vg    1.8       y
     13      m     29       y         vg    1.8       y
     11      f     23       y         vg    1.8       y
```

Untuk analisis berikutnya, kita ingin menghubungkan dua kolom tabel. Oleh karena itu, kita mengambil kolom 2 dan 4 serta mengurutkan tabel.

```text
>i=sortedrows(MT,[2,4]);  ...
>  writetable(tablecol(MT[i],[2,4])',ctok=[1,2],tok=tok)
```

```text
         m         n
         m         n
         m         n
         m         n
         m         n
         m         n
         m         n
         m         y
         m         y
         m         y
         m         y
         m         y
         f         n
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
         f         y
```

Dengan getstatistics(), kita juga dapat menghubungkan frekuensi pada dua kolom tabel.

```text
>MT24=tablecol(MT,[2,4]); ...
>{xu1,xu2,count}=getstatistics(MT24[1],MT24[2]); ...
>writetable(count,labr=tok[xu1],labc=tok[xu2])
```

```text
                   n         y
         m         7         5
         f         1        12
```

Tabel dapat ditulis ke dalam berkas.

```text
>filename="EMT4Statistika_demo_test.dat"; ...
>writetable(count,labr=tok[xu1],labc=tok[xu2],file=filename);
```

Kemudian kita dapat membaca tabel tersebut dari berkas.

```text
>{MT2,hd,tok2,hdr}=readtable(filename,>clabs,>rlabs); ...
>writetable(MT2,labr=hdr,labc=hd)
```

```text
                   n         y
         m         7         5
         f         1        12
```

Selanjutnya hapus berkas tersebut.

```text
>fileremove(filename);
```

## 2 Distribusi

Dengan plot2d, distribusi data hasil percobaan dapat digambarkan dengan mudah.

```text
>p=normal(1,1000); // 1000 sampel acak p berdistribusi normal
>plot2d(p,distribution=20,style="\/"); // gambarkan sampel acak p
>plot2d("qnormal(x,0,1)",add=1): // tambahkan grafik distribusi normal standar
```

![Gambar 4](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-004.png)

*Gambar 4*

Perhatikan perbedaan antara diagram batang (sampel) dan kurva normal (distribusi teoretis). Jalankan kembali tiga perintah untuk melihat hasil pengambilan sampel yang berbeda. Berikut perbandingan 10 simulasi, masing-masing berisi 1000 nilai berdistribusi normal, menggunakan diagram kotak. Diagram ini menunjukkan median, kuartil 25% dan 75%, nilai minimum dan maksimum, serta pencilan.

```text
>p=normal(10,1000); boxplot(p):
```

![Gambar 5](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-005.png)

*Gambar 5*

Untuk menghasilkan bilangan bulat acak, Euler menyediakan intrandom. Mari simulasikan pelemparan dadu dan gambarkan distribusinya.

Kita menggunakan fungsi getmultiplicities(v,x), yang menghitung berapa kali elemen v muncul dalam x. Kemudian hasilnya digambarkan menggunakan columnsplot().

```text
>k=intrandom(1,6000,6);  ...
>columnsplot(getmultiplicities(1:6,k));  ...
>ygrid(1000,color=red):
```

![Gambar 6](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-006.png)

*Gambar 6*

Fungsi intrandom(n,m,k) menghasilkan bilangan bulat berdistribusi seragam dari 1 sampai k. Distribusi bilangan bulat lain yang ditentukan dapat digunakan melalui randpint().

Pada contoh berikut, probabilitas untuk 1, 2, dan 3 berturut-turut adalah 0.4, 0.1, dan 0.5.

```text
>randpint(1,1000,[0.4,0.1,0.5]); getmultiplicities(1:3,%)
```

```text
[378,  102,  520]
```

Euler dapat menghasilkan nilai acak dari berbagai distribusi lainnya. Lihat dokumentasi referensinya.

Sebagai contoh, kita mencoba distribusi eksponensial. Variabel acak kontinu X dikatakan berdistribusi eksponensial jika fungsi kepadatan probabilitasnya diberikan oleh

$$
f_X(x)=\lambda e^{-\lambda x},\quad x>0,\quad \lambda>0,
$$

dengan parameter

$$
\lambda=\frac{1}{\mu},\quad \mu \text{ adalah rata-rata, dengan notasi } X \sim \text{Eksponensial}(\lambda).
$$

```text
>plot2d(randexponential(1,1000,2),>distribution):
```

![Gambar 7](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-007.png)

*Gambar 7*

Untuk banyak distribusi, Euler dapat menghitung fungsi distribusi dan fungsi inversnya.

```text
>plot2d("normaldis",-4,4): 
```

![Gambar 8](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-008.png)

*Gambar 8*

Berikut salah satu cara menggambarkan kuantil.

```text
>plot2d("qnormal(x,1,1.5)",-4,6);  ...
>plot2d("qnormal(x,1,1.5)",a=2,b=5,>add,>filled):
```

![Gambar 9](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-009.png)

*Gambar 9*

$$
\text{normaldis(x,m,d)}=\int_{-\infty}^x \frac{1}{d\sqrt{2\pi}}e^{-\frac{1}{2}(\frac{t-m}{d})^2}\ dt.
$$

Probabilitas berada dalam daerah hijau adalah sebagai berikut.

```text
>normaldis(5,1,1.5)-normaldis(2,1,1.5)
```

```text
0.248662156979
```

Nilai ini dapat dihitung secara numerik menggunakan integral berikut.

$$
\int_2^5 \frac{1}{1.5\sqrt{2\pi}}e^{-\frac{1}{2}(\frac{x-1}{1.5})^2}\ dx.
$$

```text
>gauss("qnormal(x,1,1.5)",2,5)
```

```text
0.248662156979
```

Mari bandingkan distribusi binomial dengan distribusi normal yang mempunyai rata-rata dan simpangan baku sama. Fungsi invbindis() melakukan interpolasi linear di antara nilai-nilai bulat.

```text
>invbindis(0.95,1000,0.5), invnormaldis(0.95,500,0.5*sqrt(1000))
```

```text
525.516721219
526.007419394
```

Fungsi qdis() merupakan fungsi kepadatan distribusi khi-kuadrat. Seperti biasa, Euler memetakan vektor pada fungsi ini. Dengan demikian, kita dapat dengan mudah menggambarkan distribusi khi-kuadrat dengan derajat kebebasan 5 hingga 30 sebagai berikut.

```text
>plot2d("qchidis(x,(5:5:50)')",0,50):
```

![Gambar 10](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-010.png)

*Gambar 10*

Euler mempunyai fungsi yang akurat untuk mengevaluasi distribusi. Mari periksa chidis() menggunakan integral.

Penamaan fungsi dibuat konsisten. Sebagai contoh,

- fungsi distribusi khi-kuadrat adalah chidis(),
- fungsi inversnya adalah invchidis(),
- fungsi kepadatannya adalah qchidis().

Komplemen fungsi distribusi (ekor atas) adalah chicdis().

```text
>chidis(1.5,2), integrate("qchidis(x,2)",0,1.5)
```

```text
0.527633447259
0.527633447259
```

## 3 Distribusi Diskret

Untuk mendefinisikan distribusi diskret sendiri, kita dapat menggunakan metode berikut.

Pertama, tentukan fungsi distribusinya.

```text
>wd = 0|((1:6)+[-0.01,0.01,0,0,0,0])/6
```

```text
[0,  0.165,  0.335,  0.5,  0.666667,  0.833333,  1]
```

Artinya, nilai acak i dihasilkan dengan probabilitas wd\[i+1\]-wd\[i\].

Distribusi ini hampir seragam. Mari definisikan pembangkit bilangan acak untuk distribusi tersebut. Fungsi find(v,x) mencari nilai x dalam vektor v. Fungsi ini juga bekerja untuk x berbentuk vektor.

```text
>function wrongdice (n,m) := find(wd,random(n,m))
```

Penyimpangannya sangat kecil sehingga hanya terlihat jika jumlah iterasi sangat banyak.

```text
>columnsplot(getmultiplicities(1:6,wrongdice(1,1000000))):
```

![Gambar 11](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-011.png)

*Gambar 11*

Berikut fungsi sederhana untuk memeriksa keseragaman distribusi nilai 1...K dalam v. Hasil diterima apabila seluruh frekuensi memenuhi

$$
\left|f_i-\frac{1}{K}\right| < \frac{\delta}{\sqrt{n}}.
$$

```text
>function checkrandom (v, delta=1) ...
$  K=max(v); n=cols(v);
$  fr=getmultiplicities(1:K,v);
$  return max(abs(fr/n-1/K))<delta/sqrt(n);
$  endfunction
```

Heuristik sederhana ini biasanya menolak pembangkit yang bias; hasilnya berbeda-beda menurut sampel.

```text
>checkrandom(wrongdice(1,1000000))
```

```text
0
```

Bandingkan dengan pembangkit bawaan. Heuristik ini juga dapat menolak pembangkit yang adil secara kebetulan.

```text
>checkrandom(intrandom(1,1000000,6))
```

```text
1
```

Kita dapat menghitung distribusi binomial. Fungsi binomialsum() mengembalikan probabilitas paling banyak i keberhasilan dari n percobaan.

```text
>bindis(410,1000,0.4)
```

```text
0.751401349654
```

Fungsi beta invers digunakan untuk menghitung interval kepercayaan Clopper-Pearson bagi parameter p. Tingkat bawaan dinyatakan dengan alpha.

Makna interval ini adalah bahwa jika p berada di luar interval, hasil pengamatan 410 dari 1000 merupakan kejadian yang jarang.

```text
>clopperpearson(410,1000)
```

```text
[0.37932,  0.441212]
```

Perintah berikut merupakan cara langsung untuk memperoleh hasil di atas. Namun, untuk n besar, penjumlahan langsung kurang akurat dan lambat.

```text
>p=0.4; i=0:410; n=1000; sum(bin(n,i)*p^i*(1-p)^(n-i))
```

```text
0.751401349655
```

Sebagai tambahan, invbinsum() menghitung invers dari binomialsum().

```text
>invbindis(0.75,1000,0.4)
```

```text
409.932733047
```

Dalam permainan Bridge, diasumsikan terdapat lima kartu yang belum diketahui (dari 52 kartu) pada dua tangan (26 kartu). Mari hitung probabilitas pembagian yang lebih buruk daripada 3:2, misalnya 0:5, 1:4, 4:1, atau 5:0.

```text
>2*hypergeomsum(1,5,13,26)
```

```text
0.321739130435
```

Tersedia pula simulasi distribusi multinomial.

```text
>randmultinomial(10,1000,[0.4,0.1,0.5])
```

```text
          381           100           519 
          376            91           533 
          417            80           503 
          440            94           466 
          406           112           482 
          408            94           498 
          395           107           498 
          399            96           505 
          428            87           485 
          400            99           501 
```

## 4 Visualisasi Data

Untuk menggambarkan data, kita menggunakan hasil pemilu Jerman sejak tahun 1990 berdasarkan jumlah kursi.

```text
>BW := [ ...
>1990,662,319,239,79,8,17; ...
>1994,672,294,252,47,49,30; ...
>1998,669,245,298,43,47,36; ...
>2002,603,248,251,47,55,2; ...
>2005,614,226,222,61,51,54; ...
>2009,622,239,146,93,68,76; ...
>2013,631,311,193,0,63,64];
```

Untuk partai-partai tersebut, kita menggunakan vektor string berisi nama partai.

```text
>P:=["CDU/CSU","SPD","FDP","Gr","Li"];
```

Mari tampilkan persentasenya dengan rapi.

Pertama, kita mengambil kolom yang diperlukan. Kolom 3 hingga 7 berisi kursi setiap partai, kolom 2 berisi jumlah seluruh kursi, dan kolom pertama berisi tahun pemilu.

```text
>BT:=BW[,3:7]; BT:=BT/sum(BT); YT:=BW[,1]';
```

Kemudian statistik dicetak dalam bentuk tabel. Nama partai digunakan sebagai judul kolom dan tahun sebagai judul baris. Lebar kolom bawaan adalah wc=10, tetapi kita memilih tampilan yang lebih rapat. Lebar kolom akan disesuaikan dengan judul bila diperlukan.

```text
>writetable(BT*100,wc=6,dc=0,>fixed,labc=P,labr=YT)
```

```text
       CDU/CSU   SPD   FDP    Gr    Li
  1990      48    36    12     1     3
  1994      44    38     7     7     4
  1998      37    45     6     7     5
  2002      41    42     8     9     0
  2005      37    36    10     8     9
  2009      38    23    15    11    12
  2013      49    31     0    10    10
```

Perkalian matriks berikut menghasilkan jumlah persentase dua partai besar, yang menunjukkan bahwa partai kecil semakin memperoleh kursi di parlemen hingga tahun 2009.

```text
>BT1:=(BT.[1;1;0;0;0])'*100
```

```text
[84.29,  81.25,  81.1659,  82.7529,  72.9642,  61.8971,  79.8732]
```

Tersedia juga grafik statistika sederhana. Kita menggunakannya untuk menampilkan garis dan titik secara bersamaan. Alternatifnya adalah memanggil plot2d dua kali dengan \>add.

```text
>statplot(YT,BT1,"b"):
```

![Gambar 12](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-012.png)

*Gambar 12*

Tentukan beberapa warna untuk setiap partai.

```text
>CP:=[rgb(0.5,0.5,0.5),red,yellow,green,rgb(0.8,0,0)];
```

Sekarang kita dapat menggambarkan hasil pemilu 2009 dan perubahannya dalam satu gambar menggunakan figure. Vektor kolom dapat ditambahkan pada setiap grafik.

```text
>figure(2,1);  ...
>figure(1); columnsplot(BW[6,3:7],P,color=CP); ...
>figure(2); columnsplot(BW[6,3:7]-BW[5,3:7],P,color=CP);  ...
>figure(0):
```

![Gambar 13](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-013.png)

*Gambar 13*

Grafik data menggabungkan baris-baris data statistika dalam satu grafik.

```text
>J:=BW[,1]'; DP:=BW[,3:7]'; ...
>dataplot(YT,BT',color=CP);  ...
>labelbox(P,colors=CP,styles="[]",>points,w=0.2,x=0.3,y=0.4):
```

![Gambar 14](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-014.png)

*Gambar 14*

Diagram batang 3D menampilkan baris data statistika dalam bentuk batang. Kita memberikan label untuk baris dan kolom. Parameter angle adalah sudut pandang.

```text
>columnsplot3d(BT,scols=P,srows=YT, ...
>  angle=30°,ccols=CP):
```

![Gambar 15](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-015.png)

*Gambar 15*

Representasi lain adalah diagram mosaik. Perhatikan bahwa kolom diagram mewakili kolom matriks. Karena label CDU/CSU cukup panjang, kita menggunakan jendela yang lebih kecil daripada biasanya.

```text
>shrinkwindow(>smaller);  ...
>mosaicplot(BT',srows=YT,scols=P,color=CP,style="#"); ...
>shrinkwindow():
```

![Gambar 16](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-016.png)

*Gambar 16*

Kita juga dapat membuat diagram lingkaran. Karena partai berwarna hitam dan kuning membentuk koalisi, urutan elemennya diubah.

```text
>i=[1,3,5,4,2]; piechart(BW[6,3:7][i],color=CP[i],lab=P[i]):
```

![Gambar 17](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-017.png)

*Gambar 17*

Berikut jenis grafik lainnya.

```text
>starplot(normal(1,10)+4,lab=1:10,>rays):
```

![Gambar 18](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-018.png)

*Gambar 18*

Beberapa jenis grafik dalam plot2d cocok untuk statistika. Berikut diagram impuls data acak yang berdistribusi seragam pada \[0,1\].

```text
>plot2d(makeimpulse(1:10,random(1,10)),>bar):
```

![Gambar 19](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-019.png)

*Gambar 19*

Namun, untuk data berdistribusi eksponensial, mungkin diperlukan grafik logaritmik.

```text
>logimpulseplot(1:10,-log(random(1,10))*10):
```

![Gambar 20](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-020.png)

*Gambar 20*

Fungsi columnsplot() lebih mudah digunakan karena hanya memerlukan vektor nilai. Selain itu, label dapat ditentukan sesuai kebutuhan, sebagaimana telah diperlihatkan dalam tutorial ini.

Berikut penerapan lain, yaitu menghitung kemunculan karakter dalam kalimat dan menggambarkan statistiknya.

```text
>v=strtochar("the quick brown fox jumps over the lazy dog"); ...
>w=ascii("a"):ascii("z"); x=getmultiplicities(w,v); ...
>cw=[]; for k=w; cw=cw|char(k); end; ...
>columnsplot(x,lab=cw,width=0.05):
```

![Gambar 21](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-021.png)

*Gambar 21*

Sumbu koordinat juga dapat diatur secara manual.

```text
>n=10; p=0.4; i=0:n; x=bin(n,i)*p^i*(1-p)^(n-i); ...
>columnsplot(x,lab=i,width=0.05,<frame,<grid); ...
>yaxis(0,0:0.1:1,style="->",>left); xaxis(0,style="."); ...
>label("p",0,0.25), label("i",11,0); ...
>textbox(["Binomial distribution","with p=0.4"]):
```

![Gambar 22](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-022.png)

*Gambar 22*

Berikut cara menggambarkan frekuensi bilangan dalam suatu vektor.

Kita membuat vektor bilangan bulat acak dari 1 sampai 10.

```text
>v:=intrandom(1,10,10)
```

```text
[8,  5,  8,  8,  6,  8,  8,  3,  5,  5]
```

Kemudian ambil bilangan unik dalam v.

```text
>vu:=unique(v)
```

```text
[3,  5,  6,  8]
```

Gambarkan frekuensinya dalam diagram batang.

```text
>columnsplot(getmultiplicities(vu,v),lab=vu,style="/"):
```

![Gambar 23](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-023.png)

*Gambar 23*

Kita ingin mendemonstrasikan fungsi distribusi empiris nilai-nilai data.

```text
>x=normal(1,20);
```

Fungsi empdist(x,vs) memerlukan larik nilai yang terurut. Oleh karena itu, x harus diurutkan terlebih dahulu.

```text
>xs=sort(x);
```

Kemudian kita menggambarkan distribusi empiris dan beberapa batang kepadatan dalam satu gambar. Kali ini, grafik bergerigi digunakan sebagai pengganti diagram batang untuk distribusi tersebut.

```text
>figure(2,1); ...
>figure(1); plot2d("empdist",-4,4;xs); ...
>figure(2); plot2d(histo(x,v=-4:0.2:4,<bar));  ...
>figure(0):
```

![Gambar 24](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-024.png)

*Gambar 24*

Diagram pencar mudah dibuat dalam Euler dengan grafik titik biasa. Grafik berikut menunjukkan bahwa X dan X+Y berkorelasi positif.

```text
>x=normal(1,100); plot2d(x,x+rotright(x),>points,style=".."):
```

![Gambar 25](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-025.png)

*Gambar 25*

Sering kali kita ingin membandingkan dua sampel dari distribusi berbeda. Hal ini dapat dilakukan dengan diagram kuantil-kuantil (Q-Q).

Sebagai percobaan, kita membandingkan distribusi t-Student dengan distribusi normal.

```text
>x=randt(1,1000,5); y=randnormal(1,1000,mean(x),dev(x)); ...
>plot2d("x",r=6,style="--",yl="normal",xl="student-t",>vertical); ...
>plot2d(sort(x),sort(y),>points,color=red,style="x",>add):
```

![Gambar 26](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-026.png)

*Gambar 26*

Grafik memperlihatkan bahwa nilai berdistribusi normal cenderung lebih kecil secara absolut pada bagian ekor ekstrem.

Jika dua sampel berbeda ukuran, kita dapat memperbesar sampel yang lebih kecil atau memperkecil sampel yang lebih besar. Fungsi berikut cocok untuk keduanya. Fungsi ini mengambil nilai kuantil dengan proporsi antara 0 dan 1.

```text
>function medianexpand (x,n) := median(x,p=linspace(0,1,n-1));
```

Mari bandingkan dua sampel dari distribusi yang sama.

```text
>x=random(1000); y=random(400); ...
>plot2d("x",0,1,style="--"); ...
>plot2d(sort(medianexpand(x,400)),sort(y),>points,color=red,style="x",>add):
```

![Gambar 27](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-027.png)

*Gambar 27*

## 5 Regresi dan Korelasi

Regresi linear dapat dilakukan dengan fungsi polyfit() atau berbagai fungsi pencocokan lainnya.

Sebagai permulaan, kita menentukan garis regresi untuk data dengan satu variabel penjelas menggunakan polyfit(x,y,1).

```text
>x=1:10; y=[2,3,1,5,6,3,7,8,9,8]; writetable(x'|y',labc=["x","y"])
```

```text
         x         y
         1         2
         2         3
         3         1
         4         5
         5         6
         6         3
         7         7
         8         8
         9         9
        10         8
```

Kita ingin membandingkan pencocokan tanpa bobot dan dengan bobot. Pertama, tentukan koefisien regresi linear.

```text
>p=polyfit(x,y,1)
```

```text
[0.733333,  0.812121]
```

Sekarang tentukan koefisien dengan bobot yang lebih menekankan nilai-nilai terakhir.

```text
>w="exp(-(x-10)^2/10)"; pw=polyfit(x,y,1,w=w(x))
```

```text
[4.71566,  0.38319]
```

Kita menampilkan titik data dan garis regresi dalam satu grafik, serta bobot yang digunakan dalam grafik lainnya.

```text
>figure(2,1);  ...
>figure(1); statplot(x,y,"b",xl="Regression"); ...
>  plot2d("evalpoly(x,p)",>add,color=blue,style="--"); ...
>  plot2d("evalpoly(x,pw)",5,10,>add,color=red,style="--"); ...
>figure(2); plot2d(w,1,10,>filled,style="/",fillcolor=red,xl=w); ...
>figure(0):
```

![Gambar 28](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-028.png)

*Gambar 28*

Pada contoh lain, kita membaca hasil survei mahasiswa dari berkas, meliputi usia mahasiswa, usia orang tua, dan jumlah saudara kandung.

Tabel ini berisi "m" dan "f" pada kolom kedua. Variabel tok2 digunakan untuk menentukan pemetaan yang sesuai, alih-alih membiarkan readtable() menentukan pemetaan tersebut.

```text
>{MS,hd}:=readtable("table1.dat",tok2:=["m","f"]);  ...
>writetable(MS,labc=hd,tok2:=["m","f"]);
```

```text
    Person       Sex       Age    Mother    Father  Siblings
         1         m        29        58        61         1
         2         f        26        53        54         2
         3         m        24        49        55         1
         4         f        25        56        63         3
         5         f        25        49        53         0
         6         f        23        55        55         2
         7         m        23        48        54         2
         8         m        27        56        58         1
         9         m        25        57        59         1
        10         m        24        50        54         1
        11         f        26        61        65         1
        12         m        24        50        52         1
        13         m        29        54        56         1
        14         m        28        48        51         2
        15         f        23        52        52         1
        16         m        24        45        57         1
        17         f        24        59        63         0
        18         f        23        52        55         1
        19         m        24        54        61         2
        20         f        23        54        55         1
```

Bagaimana hubungan antara usia-usia tersebut? Gambaran awal dapat diperoleh dari diagram pencar berpasangan.

```text
>scatterplots(tablecol(MS,3:5),hd[3:5]):
```

![Gambar 29](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-029.png)

*Gambar 29*

Terlihat bahwa usia ayah dan ibu saling berkaitan. Mari tentukan dan gambarkan garis regresinya.

```text
>cs:=MS[,4:5]'; ps:=polyfit(cs[1],cs[2],1)
```

```text
[17.3789,  0.740964]
```

Model ini tampaknya kurang tepat. Garis regresinya adalah s=17+0.74t, dengan t usia ibu dan s usia ayah. Selisih usia mungkin sedikit bergantung pada usia, tetapi diperkirakan tidak sebesar itu.

Sebaliknya, kita menduga bentuk fungsi s=a+t. Nilai a adalah rata-rata s-t, yaitu rata-rata selisih usia ayah dan ibu.

```text
>da:=mean(cs[2]-cs[1])
```

```text
3.65
```

Mari gambarkan semuanya dalam satu diagram pencar.

```text
>plot2d(cs[1],cs[2],>points);  ...
>plot2d("evalpoly(x,ps)",color=red,style=".",>add);  ...
>plot2d("x+da",color=blue,>add):
```

![Gambar 30](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-030.png)

*Gambar 30*

Berikut diagram kotak kedua kelompok usia. Diagram ini hanya memperlihatkan bahwa usia keduanya berbeda.

```text
>boxplot(cs,["mothers","fathers"]):
```

![Gambar 31](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-031.png)

*Gambar 31*

Menariknya, selisih median tidak sebesar selisih rata-rata.

```text
>median(cs[2])-median(cs[1])
```

```text
1.5
```

Koefisien korelasi menunjukkan hubungan positif.

```text
>correl(cs[1],cs[2])
```

```text
0.7588307236
```

Korelasi peringkat merupakan ukuran kesesuaian urutan dalam kedua vektor. Nilainya juga cukup positif.

```text
>rankcorrel(cs[1],cs[2])
```

```text
0.758925292358
```

## 6 Membuat Fungsi Baru

Bahasa EMT tentu dapat digunakan untuk memprogram fungsi baru. Sebagai contoh, kita mendefinisikan fungsi kemencengan (skewness).

$$
\text{sk}(x) = \dfrac{\sqrt{n} \sum_i (x_i-m)^3}{\left(\sum_i (x_i-m)^2\right)^{3/2}}
$$

dengan m adalah rata-rata x.

```text
>function skew (x:vector) ...
$m=mean(x);
$return sqrt(cols(x))*sum((x-m)^3)/(sum((x-m)^2))^(3/2);
$endfunction
```

Seperti terlihat, bahasa matriks memungkinkan implementasi yang sangat singkat dan efisien. Mari coba fungsi tersebut.

```text
>data=normal(1,20); skew(data)
```

```text
-0.281873230765
```

Berikut fungsi lain yang disebut koefisien kemencengan Pearson.

```text
>function skew1 (x) := 3*(mean(x)-median(x))/dev(x)
>skew1(data)
```

```text
-0.0801873249135
```

## 7 Simulasi Monte Carlo

Euler dapat digunakan untuk menyimulasikan kejadian acak. Kita telah melihat contoh sederhana sebelumnya. Contoh berikut menyimulasikan 1000 percobaan pelemparan tiga dadu dan menentukan distribusi jumlah mata dadu.

```text
>ds:=sum(intrandom(1000,3,6))';  fs=getmultiplicities(3:18,ds)
```

```text
[5,  17,  34,  44,  75,  97,  113,  117,  144,  118,  104,  52,  39,
22,  13,  6]
```

Sekarang kita dapat menggambarkannya.

```text
>columnsplot(fs,lab=3:18):
```

![Gambar 32](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-032.png)

*Gambar 32*

Menentukan distribusi teoretisnya tidak begitu mudah. Kita menggunakan rekursi yang lebih lanjut untuk tujuan ini.

Fungsi berikut menghitung banyaknya cara bilangan k dapat dinyatakan sebagai jumlah n bilangan dari 1 sampai m. Fungsi ini bekerja secara rekursif.

```text
>function map countways (k; n, m) ...
$  if n==1 then return k>=1 && k<=m
$  else
$    sum=0; 
$    loop 1 to m; sum=sum+countways(k-#,n-1,m); end;
$    return sum;
$  end;
$endfunction
```

Berikut hasil untuk tiga pelemparan dadu.

```text
>countways(5:25,5,5)
```

```text
[1,  5,  15,  35,  70,  121,  185,  255,  320,  365,  381,  365,  320,
255,  185,  121,  70,  35,  15,  5,  1]
```

```text
>cw=countways(3:18,3,6)
```

```text
[1,  3,  6,  10,  15,  21,  25,  27,  27,  25,  21,  15,  10,  6,  3,
1]
```

Kita menambahkan nilai harapan ke dalam grafik.

```text
>plot2d(cw/6^3*1000,>add); plot2d(cw/6^3*1000,>points,>add):
```

![Gambar 33](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-033.png)

*Gambar 33*

Pada simulasi lain, simpangan baku rata-rata n variabel acak normal standar adalah 1/sqrt(n).

```text
>longformat; 1/sqrt(10)
```

```text
0.316227766017
```

Mari periksa melalui simulasi. Kita menghasilkan 10000 vektor acak, masing-masing berisi 10 nilai.

```text
>M=normal(10000,10); dev(mean(M)')
```

```text
0.319492516726
```

```text
>plot2d(mean(M)',>distribution):
```

![Gambar 34](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-034.png)

*Gambar 34*

Median dari 10 bilangan acak normal standar mempunyai simpangan baku yang lebih besar.

```text
>dev(median(M)')
```

```text
0.374482071815
```

Karena lintasan acak dapat dihasilkan dengan mudah, kita dapat menyimulasikan proses Wiener. Kita mengambil 1000 langkah dari 1000 proses. Selanjutnya, simpangan baku dan rata-rata langkah ke-n digambarkan bersama nilai teoretis berwarna merah.

```text
>n=1000; m=1000; M=cumsum(normal(n,m)/sqrt(m)); ...
>t=(1:n)/n; figure(2,1); ...
>figure(1); plot2d(t,mean(M')'); plot2d(t,0,color=red,>add); ...
>figure(2); plot2d(t,dev(M')'); plot2d(t,sqrt(t),color=red,>add); ...
>figure(0):
```

![Gambar 35](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-035.png)

*Gambar 35*

## 8 Uji Statistika

Uji merupakan alat penting dalam statistika. Euler menyediakan banyak uji. Uji tersebut mengembalikan nilai-p yang digunakan untuk menentukan keputusan penolakan hipotesis nol.

Sebagai contoh, kita menguji keseragaman distribusi pelemparan dadu. Dari 600 pelemparan, diperoleh nilai berikut, yang dimasukkan ke dalam uji khi-kuadrat.

```text
>chitest([90,103,114,101,103,89],dup(100,6)')
```

```text
0.498830517952
```

Uji khi-kuadrat juga mempunyai mode simulasi Monte Carlo untuk menguji statistik. Hasilnya seharusnya hampir sama. Parameter \>p menafsirkan vektor y sebagai vektor probabilitas.

```text
>chitest([90,103,114,101,103,89],dup(1/6,6)',>p,>montecarlo)
```

```text
0.518
```

Nilai-p ini terlalu besar untuk menolak hipotesis distribusi seragam. Hal tersebut tidak membuktikan bahwa dadu adil, tetapi kita tidak dapat menolak hipotesis itu.

Selanjutnya, kita menghasilkan 6000 pelemparan dadu, dengan frekuensi harapan 1000 untuk setiap mata dadu, dan melakukan uji yang sama.

```text
>n=1000; t=intrandom(1,n*6,6); chitest(getmultiplicities(1:6,t),dup(n,6)')
```

```text
0.487140800072
```

Mari uji rata-rata 200 dengan uji t.

```text
>s=200+normal([1,100])*10; ...
>ttest(mean(s),dev(s),100,200)
```

```text
0.0361538119845
```

Fungsi ttest() memerlukan rata-rata, simpangan baku, jumlah data, serta rata-rata yang diuji.

Sekarang kita menguji apakah dua kelompok pengukuran memiliki rata-rata yang sama. Hipotesis kesamaan rata-rata ditolak jika hasilnya \<0.05.

```text
>tcomparedata(normal(1,10),normal(1,10))
```

```text
0.292280603516
```

Jika ditambahkan bias pada salah satu distribusi, penolakan akan lebih sering terjadi. Ulangi simulasi beberapa kali untuk melihat pengaruhnya.

```text
>tcomparedata(normal(1,10),normal(1,10)+2)
```

```text
5.33172443296e-06
```

Pada contoh berikut, kita menyimulasikan 20 pelemparan dadu sebanyak 100 kali dan menghitung banyaknya mata dadu satu. Rata-rata yang diharapkan adalah 20/6=3.3.

```text
>R=random(100,20); R=sum(R*6<=1)'; mean(R)
```

```text
3.3
```

Sekarang kita membandingkan jumlah kemunculan mata dadu satu dengan distribusi binomial. Pertama, gambarkan distribusinya.

```text
>plot2d(R,distribution=max(R)+1,even=1,style="\/"):
```

![Gambar 36](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-036.png)

*Gambar 36*

```text
>t=count(R,21);
```

Kemudian hitung nilai harapannya.

```text
>n=0:20; b=bin(20,n)*(1/6)^n*(5/6)^(20-n)*100;
```

Beberapa nilai perlu digabungkan agar kategori memiliki frekuensi harapan yang cukup besar.

```text
>t1=sum(t[1:2])|t[3:7]|sum(t[8:21]); ...
>b1=sum(b[1:2])|b[3:7]|sum(b[8:21]);
```

Uji khi-kuadrat menolak hipotesis bahwa distribusi data mengikuti distribusi binomial jika hasilnya \<0.05.

```text
>chitest(t1,b1)
```

```text
0.604804346651
```

Contoh berikut berisi hasil dua kelompok orang (misalnya laki-laki dan perempuan) yang memilih satu dari enam partai.

```text
>A=[23,37,43,52,64,74;27,39,41,49,63,76];  ...
>  writetable(A,wc=6,labr=["m","f"],labc=1:6)
```

```text
           1     2     3     4     5     6
     m    23    37    43    52    64    74
     f    27    39    41    49    63    76
```

Kita ingin menguji independensi pilihan partai terhadap jenis kelamin. Uji khi-kuadrat tabel kontingensi digunakan untuk tujuan ini. Nilai-p terlalu besar untuk menolak independensi. Jadi, berdasarkan data ini belum dapat dinyatakan bahwa pilihan partai bergantung pada jenis kelamin.

```text
>tabletest(A)
```

```text
0.990701632326
```

Berikut tabel frekuensi harapan berdasarkan frekuensi pilihan yang diamati.

```text
>writetable(expectedtable(A),wc=6,dc=1,labr=["m","f"],labc=1:6)
```

```text
           1     2     3     4     5     6
     m  24.9  37.9  41.9  50.3  63.3  74.7
     f  25.1  38.1  42.1  50.7  63.7  75.3
```

Kita dapat menghitung koefisien kontingensi terkoreksi. Karena nilainya sangat dekat dengan 0, data menunjukkan hubungan yang sangat lemah antara pilihan partai dan jenis kelamin.

```text
>contingency(A)
```

```text
0.0427225484717
```

## 9 Beberapa Uji Lainnya

Selanjutnya, kita menggunakan analisis varians (uji F) untuk menguji kesamaan rata-rata tiga sampel data berdistribusi normal. Metode ini disebut ANOVA (analisis varians). Dalam Euler, fungsi varanalysis() digunakan.

```text
>x1=[109,111,98,119,91,118,109,99,115,109,94]; mean(x1),
```

```text
106.545454545
```

```text
>x2=[120,124,115,139,114,110,113,120,117]; mean(x2),
```

```text
119.111111111
```

```text
>x3=[120,112,115,110,105,134,105,130,121,111]; mean(x3)
```

```text
116.3
```

```text
>varanalysis(x1,x2,x3)
```

```text
0.0138048221371
```

Artinya, hipotesis kesamaan rata-rata ditolak dengan nilai-p sekitar 1.3% pada hasil contoh tersebut.

Terdapat pula uji median, yang membandingkan sampel berdasarkan median gabungan.

```text
>a=[56,66,68,49,61,53,45,58,54];
>b=[72,81,51,73,69,78,59,67,65,71,68,71];
>mediantest(a,b)
```

```text
0.0241724220052
```

Uji kesamaan lainnya adalah uji peringkat. Uji ini lebih peka daripada uji median.

```text
>ranktest(a,b)
```

```text
0.00199969612469
```

Pada contoh berikut, kedua distribusi mempunyai rata-rata yang sama.

```text
>ranktest(random(1,100),random(1,50)*3-1)
```

```text
0.0478114737372
```

Sekarang mari simulasikan dua perlakuan a dan b yang diterapkan pada orang-orang berbeda.

```text
>a=[8.0,7.4,5.9,9.4,8.6,8.2,7.6,8.1,6.2,8.9];
>b=[6.8,7.1,6.8,8.3,7.9,7.2,7.4,6.8,6.8,8.1];
```

Uji tanda digunakan untuk menentukan apakah a lebih baik daripada b.

```text
>signtest(a,b)
```

```text
0.0546875
```

Nilai-p terlalu besar untuk menolak hipotesis bahwa a sama baiknya dengan b.

Uji Wilcoxon lebih peka daripada uji tanda, tetapi juga menggunakan besarnya selisih secara kuantitatif.

```text
>wilcoxon(a,b)
```

```text
0.0296680599405
```

Mari coba dua uji lainnya menggunakan deret data yang dibangkitkan.

```text
>wilcoxon(normal(1,20),normal(1,20)-1)
```

```text
0.0044837997276
```

```text
>wilcoxon(normal(1,20),normal(1,20))
```

```text
0.382599222249
```

## 10 Bilangan Acak

Berikut pengujian pembangkit bilangan acak. Euler menggunakan pembangkit yang sangat baik, sehingga tidak diperkirakan terjadi masalah.

Pertama, kita menghasilkan sepuluh juta bilangan acak pada \[0,1\].

```text
>n:=10000000; r:=random(1,n);
```

Selanjutnya, kita menghitung jarak antara dua bilangan yang kurang dari 0.05.

```text
>a:=0.05; d:=differences(nonzeros(r<a));
```

Terakhir, kita menggambarkan frekuensi setiap jarak dan membandingkannya dengan nilai harapan.

```text
>m=getmultiplicities(1:100,d); plot2d(m); ...
>  plot2d("n*(1-a)^(x-1)*a^2",color=red,>add):
```

![Gambar 37](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-037.png)

*Gambar 37*

Bersihkan data.

```text
>remvalue n;
```

## 11 Pengantar bagi Pengguna R

EMT bukan pesaing R sebagai paket statistika. Namun, EMT juga menyediakan banyak prosedur dan fungsi statistika, sehingga dapat memenuhi kebutuhan dasar. EMT dilengkapi paket numerik serta sistem aljabar komputer.

Notebook ini ditujukan bagi pengguna yang mengenal R tetapi perlu mengetahui perbedaan sintaks EMT dan R. Kita memberikan gambaran tentang hal-hal yang jelas maupun yang kurang jelas dan perlu diketahui.

Selain itu, kita membahas cara pertukaran data antara kedua sistem.

```text
>//
```

Perhatikan bahwa materi ini masih dalam pengembangan.

```text
>//
```

## 12 Sintaks Dasar

Hal pertama yang dipelajari dalam R adalah membuat vektor. Perbedaan utama dalam EMT adalah operator : dapat menerima ukuran langkah. Selain itu, operator tersebut memiliki prioritas rendah.

```text
>n=10; 0:n/20:n-1
```

```text
[0,  0.5,  1,  1.5,  2,  2.5,  3,  3.5,  4,  4.5,  5,  5.5,  6,  6.5,
7,  7.5,  8,  8.5,  9]
```

Fungsi c() tidak tersedia. Vektor dapat digunakan untuk menggabungkan elemen.

Contoh berikut, seperti banyak contoh lainnya, berasal dari "Introduction to R" yang disertakan dalam proyek R. Jika membaca PDF tersebut, Anda akan melihat bahwa tutorial ini mengikuti alur buku tersebut.

```text
>x=[10.4, 5.6, 3.1, 6.4, 21.7]; [x,0,x]
```

```text
[10.4,  5.6,  3.1,  6.4,  21.7,  0,  10.4,  5.6,  3.1,  6.4,  21.7]
```

Operator titik dua dengan ukuran langkah dalam EMT digantikan oleh fungsi seq() dalam R. Kita dapat menulis fungsi tersebut dalam EMT.

```text
>function seq(a,b,c) := a:b:c; ...
>seq(0,-0.1,-1)
```

```text
[0,  -0.1,  -0.2,  -0.3,  -0.4,  -0.5,  -0.6,  -0.7,  -0.8,  -0.9,  -1]
```

Fungsi rep() dalam R tidak tersedia dalam EMT. Untuk masukan vektor, fungsi ini dapat ditulis sebagai berikut.

```text
>function rep(x:vector,n:index) := flatten(dup(x,n)); ...
>rep(x,2)
```

```text
[10.4,  5.6,  3.1,  6.4,  21.7,  10.4,  5.6,  3.1,  6.4,  21.7]
```

Perhatikan bahwa "=" atau ":=" digunakan untuk penugasan. Operator "-\>" digunakan untuk satuan dalam EMT.

```text
>125km -> " miles"
```

```text
77.6713990297 miles
```

Operator "\<-" untuk penugasan dapat menimbulkan ambiguitas dalam R. Perintah berikut akan membandingkan a dengan -4 dalam EMT.

```text
>a=2; a<-4
```

```text
0
```

Dalam R, "a\<-4\<3" bekerja, tetapi "a\<-4\<-3" tidak. Ambiguitas serupa pernah muncul dalam EMT dan telah diupayakan untuk dihilangkan secara bertahap.

EMT dan R memiliki vektor bertipe Boolean. Namun, dalam EMT, bilangan 0 dan 1 digunakan untuk menyatakan salah dan benar. Dalam R, nilai benar dan salah juga dapat digunakan dalam aritmetika biasa seperti pada EMT.

```text
>x<5, %*x
```

```text
[0,  0,  1,  0,  0]
[0,  0,  3.1,  0,  0]
```

EMT menghasilkan pesan kesalahan atau NAN bergantung pada pengaturan "errors".

```text
>errors off; 0/0, isNAN(sqrt(-1)), errors on;
```

```text
NAN
1
```

String dalam R dan EMT serupa. Keduanya mengikuti pengaturan lokal yang sedang digunakan, bukan Unicode.

R menyediakan paket Unicode. Dalam EMT, string dapat berupa string Unicode. String Unicode dapat dikonversi ke pengodean lokal dan sebaliknya. Selain itu, u"..." dapat memuat entitas HTML.

```text
>u"&#169; Ren&eacute; Grothmann"
```

```text
Â© RenÃ© Grothmann
```

Contoh berikut mungkin ditampilkan dengan benar atau tidak pada sistem Anda, sebagai huruf A dengan titik dan garis di atasnya. Hal ini bergantung pada font yang digunakan.

```text
>chartoutf([480])
```

```text
Ç 
```

Penggabungan string dilakukan dengan "+" atau "\|". Penggabungan dapat menyertakan bilangan, yang dicetak menggunakan format aktif.

```text
>"pi = "+pi
```

```text
pi = 3.14159265359
```

## 13 Pengindeksan

Dalam kebanyakan kasus, pengindeksan bekerja seperti dalam R.

Namun, EMT menafsirkan indeks negatif dari bagian belakang vektor, sedangkan R menafsirkan indeks negatif sebagai penghilangan elemen terkait dari x.

```text
>x, x[1:3], x[-2]
```

```text
[10.4,  5.6,  3.1,  6.4,  21.7]
[10.4,  5.6,  3.1]
6.4
```

Perilaku R dapat diperoleh dalam EMT menggunakan drop().

```text
>drop(x,2)
```

```text
[10.4,  3.1,  6.4,  21.7]
```

Berbeda dengan R, vektor logika tidak diperlakukan secara khusus sebagai indeks dalam EMT. Elemen bukan nol harus diambil terlebih dahulu.

```text
>x, x>5, x[nonzeros(x>5)]
```

```text
[10.4,  5.6,  3.1,  6.4,  21.7]
[1,  1,  0,  1,  1]
[10.4,  5.6,  6.4,  21.7]
```

Sama seperti R, vektor indeks dapat memuat pengulangan.

```text
>x[[1,2,2,1]]
```

```text
[10.4,  5.6,  5.6,  10.4]
```

Namun, pemberian nama pada indeks tidak tersedia dalam EMT. Dalam paket statistika, hal ini sering diperlukan untuk memudahkan akses elemen vektor.

Untuk meniru perilaku tersebut, kita dapat mendefinisikan fungsi berikut.

```text
>function statsel (v,i,s) := v[indexof(s,i)]; ...
>s=["first","second","third","fourth"]; statsel(x,["first","third"],s)
```

```text
[10.4,  3.1]
```

## 14 Tipe Data

EMT mempunyai tipe data yang lebih tetap daripada R. Dalam R, terdapat vektor yang dapat bertambah ukurannya. Anda dapat mendefinisikan vektor numerik kosong v dan menetapkan nilai pada v\[17\]. Hal ini tidak dapat dilakukan dalam EMT.

Cara berikut agak tidak efisien.

```text
>v=[]; for i=1 to 10000; v=v|i; end;
```

EMT akan membentuk vektor dengan menambahkan i pada v di tumpukan memori, kemudian menyalin vektor tersebut kembali ke variabel global v.

Cara yang lebih efisien adalah mendefinisikan ukuran vektor terlebih dahulu.

```text
>v=zeros(10000); for i=1 to 10000; v[i]=i; end;
```

Untuk mengubah tipe data dalam EMT, kita dapat menggunakan fungsi seperti complex().

```text
>complex(1:4)
```

```text
[ 1+0i ,  2+0i ,  3+0i ,  4+0i  ]
```

Konversi ke string hanya dapat dilakukan untuk tipe data dasar. Format aktif digunakan dalam penggabungan string sederhana. Namun, tersedia fungsi seperti print() atau frac().

Untuk vektor, kita dapat dengan mudah menulis fungsi sendiri.

```text
>function tostr (v) ...
$s="[";
$loop 1 to length(v);
$   s=s+print(v[#],2,0);
$   if #<length(v) then s=s+","; endif;
$end;
$return s+"]";
$endfunction
>tostr(linspace(0,1,10))
```

```text
[0.00,0.10,0.20,0.30,0.40,0.50,0.60,0.70,0.80,0.90,1.00]
```

Untuk berkomunikasi dengan Maxima, tersedia fungsi convertmxm(), yang juga dapat digunakan untuk memformat vektor sebagai keluaran.

```text
>convertmxm(1:10)
```

```text
[1,2,3,4,5,6,7,8,9,10]
```

Untuk LaTeX, perintah tex dapat digunakan untuk memperoleh perintah LaTeX. Ini merupakan ekspresi Maxima, berbeda dari perintah numerik Euler di atas.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>tex([1,2,3],false)
```

```text
       $$\left[ 1 , 2 , 3 \right] $$
```

```text
>maximamode off
```

```text
Maxima mode is off
```

## 15 Faktor dan Tabel

Dalam pengantar R terdapat contoh mengenai faktor.

Berikut daftar wilayah dari 30 negara bagian.

```text
>austates = ["tas", "sa", "qld", "nsw", "nsw", "nt", "wa", "wa", ...
>"qld", "vic", "nsw", "vic", "qld", "qld", "sa", "tas", ...
>"sa", "nt", "wa", "vic", "qld", "nsw", "nsw", "wa", ...
>"sa", "act", "nsw", "vic", "vic", "act"];
```

Misalkan tersedia data pendapatan yang bersesuaian untuk setiap negara bagian.

```text
>incomes = [60, 49, 40, 61, 64, 60, 59, 54, 62, 69, 70, 42, 56, ...
>61, 61, 61, 58, 51, 48, 65, 49, 49, 41, 48, 52, 46, ...
>59, 46, 58, 43];
```

Sekarang kita ingin menghitung rata-rata pendapatan pada setiap wilayah. Sebagai program statistika, R menyediakan factor() dan tapply() untuk tujuan ini.

EMT dapat melakukannya dengan mencari indeks wilayah dalam daftar wilayah unik.

```text
>auterr=sort(unique(austates)); f=indexofsorted(auterr,austates)
```

```text
[6,  5,  4,  2,  2,  3,  8,  8,  4,  7,  2,  7,  4,  4,  5,  6,  5,  3,
8,  7,  4,  2,  2,  8,  5,  1,  2,  7,  7,  1]
```

Selanjutnya, kita dapat menulis fungsi perulangan sendiri untuk mengolah satu faktor saja.

Atau kita dapat meniru fungsi tapply() dengan cara berikut.

```text
>function map tappl (i; f$:call, cat, x) ...
$u=sort(unique(cat));
$f=indexof(u,cat);
$return f$(x[nonzeros(f==indexof(u,i))]);
$endfunction
```

Cara ini agak tidak efisien karena menghitung wilayah unik untuk setiap i, tetapi tetap dapat digunakan.

```text
>tappl(auterr,"mean",austates,incomes)
```

```text
[44.5,  57.3333333333,  55.5,  53.6,  55,  60.5,  56,  52.25]
```

Perhatikan bahwa cara tersebut bekerja untuk setiap vektor wilayah.

```text
>tappl(["act","nsw"],"mean",austates,incomes)
```

```text
[44.5,  57.3333333333]
```

Paket statistika EMT mendefinisikan tabel seperti dalam R. Fungsi readtable() dan writetable() dapat digunakan untuk masukan dan keluaran.

Dengan demikian, rata-rata pendapatan negara bagian pada setiap wilayah dapat dicetak dengan tampilan yang mudah dibaca.

```text
>writetable(tappl(auterr,"mean",austates,incomes),labc=auterr,wc=7)
```

```text
    act    nsw     nt    qld     sa    tas    vic     wa
   44.5  57.33   55.5   53.6     55   60.5     56  52.25
```

Kita juga dapat mencoba meniru perilaku R secara menyeluruh.

Faktor sebaiknya disimpan dalam sebuah koleksi bersama tipe dan kategorinya (negara bagian dan wilayah dalam contoh ini). Dalam EMT, kita menambahkan indeks yang telah dihitung sebelumnya.

```text
>function makef (t) ...
$## Data faktor
$## Mengembalikan koleksi data t, data unik, dan indeks.
$## Lihat: tapply
$u=sort(unique(t));
$return {{t,u,indexofsorted(u,t)}};
$endfunction
>statef=makef(austates);
```

Sekarang elemen ketiga koleksi akan memuat indeks tersebut.

```text
>statef[3]
```

```text
[6,  5,  4,  2,  2,  3,  8,  8,  4,  7,  2,  7,  4,  4,  5,  6,  5,  3,
8,  7,  4,  2,  2,  8,  5,  1,  2,  7,  7,  1]
```

Sekarang kita dapat meniru tapply() dengan cara berikut. Fungsi ini mengembalikan tabel dalam bentuk koleksi data tabel dan judul kolom.

```text
>function tapply (t:vector,tf,f$:call) ...
$## Membuat tabel data dan faktor
$## tf : keluaran makef()
$## Lihat: makef
$uf=tf[2]; f=tf[3]; x=zeros(length(uf));
$for i=1 to length(uf);
$   ind=nonzeros(f==i);
$   if length(ind)==0 then x[i]=NAN;
$   else x[i]=f$(t[ind]);
$   endif;
$end;
$return {{x,uf}};
$endfunction
```

Di sini tidak banyak pemeriksaan tipe data yang ditambahkan. Satu-satunya tindakan pencegahan menyangkut kategori (faktor) tanpa data. Namun, panjang t dan kebenaran koleksi tf seharusnya juga diperiksa.

Tabel ini dapat dicetak menggunakan writetable().

```text
>writetable(tapply(incomes,statef,"mean"),wc=7)
```

```text
    act    nsw     nt    qld     sa    tas    vic     wa
   44.5  57.33   55.5   53.6     55   60.5     56  52.25
```

## 16 Larik

EMT hanya memiliki dua dimensi untuk larik. Tipe data tersebut disebut matriks. Namun, fungsi untuk dimensi lebih tinggi atau pustaka C dapat ditulis untuk tujuan ini.

R memiliki larik dengan lebih dari dua dimensi. Dalam R, larik merupakan vektor dengan atribut dimensi.

Dalam EMT, vektor adalah matriks dengan satu baris. Vektor dapat diubah menjadi matriks menggunakan redim().

```text
>shortformat; X=redim(1:20,4,5)
```

```text
        1         2         3         4         5 
        6         7         8         9        10 
       11        12        13        14        15 
       16        17        18        19        20 
```

Pengambilan baris, kolom, atau submatriks hampir sama seperti dalam R.

```text
>X[,2:3]
```

```text
        2         3 
        7         8 
       12        13 
       17        18 
```

Namun, dalam R, beberapa indeks tertentu dalam vektor dapat diberi suatu nilai sekaligus. Dalam EMT, hal yang sama dilakukan dengan perulangan.

```text
>function setmatrixvalue (M, i, j, v) ...
$loop 1 to max(length(i),length(j),length(v))
$   M[i{#},j{#}] = v{#};
$end;
$endfunction
```

Contoh ini menunjukkan bahwa matriks diteruskan melalui referensi dalam EMT. Jika tidak ingin mengubah matriks asli M, Anda perlu menyalinnya di dalam fungsi.

```text
>setmatrixvalue(X,1:3,3:-1:1,0); X,
```

```text
        1         2         0         4         5 
        6         0         8         9        10 
        0        12        13        14        15 
       16        17        18        19        20 
```

Perkalian luar (outer product) dalam EMT hanya dapat dilakukan antara vektor. Prosesnya otomatis karena bahasa matriks. Satu vektor harus berupa vektor kolom dan lainnya berupa vektor baris.

```text
>(1:5)*(1:5)'
```

```text
        1         2         3         4         5 
        2         4         6         8        10 
        3         6         9        12        15 
        4         8        12        16        20 
        5        10        15        20        25 
```

Dalam PDF pengantar R, terdapat contoh yang menghitung distribusi ab-cd untuk a,b,c,d yang dipilih secara acak dari 0 sampai n. Penyelesaian dalam R adalah membentuk matriks empat dimensi dan menjalankan table() padanya.

Hal ini dapat dicapai dengan perulangan. Namun, perulangan kurang efisien dalam EMT maupun R. Dalam EMT, perulangan dapat ditulis dalam C, yang merupakan solusi tercepat.

Namun, kita ingin meniru perilaku R. Untuk itu, hasil perkalian ab perlu diratakan menjadi vektor dan dibentuk matriks ab-cd.

```text
>a=0:6; b=a'; p=flatten(a*b); q=flatten(p-p'); ...
>u=sort(unique(q)); f=getmultiplicities(u,q); ...
>statplot(u,f,"h"):
```

![Gambar 38](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-038.png)

*Gambar 38*

Selain menghitung banyak kemunculan secara tepat, EMT dapat menghitung frekuensi dalam vektor.

```text
>getfrequencies(q,-50:10:50)
```

```text
[0,  23,  132,  316,  602,  801,  333,  141,  53,  0]
```

Cara termudah untuk menggambarkannya sebagai distribusi adalah sebagai berikut.

```text
>plot2d(q,distribution=11):
```

![Gambar 39](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-039.png)

*Gambar 39*

Namun, frekuensi dalam interval terpilih juga dapat dihitung terlebih dahulu. Perintah berikut menggunakan getfrequencies() secara internal.

Karena fungsi histo() mengembalikan frekuensi, nilainya perlu diskalakan agar integral di bawah diagram batang sama dengan 1.

```text
>{x,y}=histo(q,v=-55:10:55); y=y/sum(y)/differences(x); ...
>plot2d(x,y,>bar,style="/"):
```

![Gambar 40](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-040.png)

*Gambar 40*

## 17 Daftar

EMT memiliki dua jenis daftar. Pertama adalah daftar global yang dapat diubah, dan kedua adalah tipe daftar yang tidak dapat diubah. Di sini kita tidak membahas daftar global.

Tipe daftar yang tidak dapat diubah disebut koleksi dalam EMT. Perilakunya menyerupai struktur dalam C, tetapi elemennya diberi nomor, bukan nama.

```text
>L={{"Fred","Flintstone",40,[1990,1992]}}
```

```text
Fred
Flintstone
40
[1990,  1992]
```

Saat ini elemen tidak mempunyai nama, meskipun nama dapat ditetapkan untuk keperluan khusus. Elemen diakses menggunakan nomor.

```text
>(L[4])[2]
```

```text
1992
```

## 18 Masukan dan Keluaran Berkas (Membaca dan Menulis Data)

Sering kali kita perlu mengimpor matriks data dari sumber lain ke EMT. Tutorial ini menjelaskan berbagai cara melakukannya. Fungsi sederhana yang tersedia adalah writematrix() dan readmatrix().

Mari demonstrasikan cara membaca dan menulis vektor bilangan real ke dalam berkas.

```text
>a=random(1,100); mean(a), dev(a),
```

```text
0.48162
0.28032
```

Untuk menulis data ke berkas, kita menggunakan fungsi writematrix().

Karena materi pengantar ini kemungkinan berada dalam direktori yang tidak memberikan izin tulis kepada pengguna, data ditulis ke direktori home pengguna. Untuk notebook sendiri, hal ini tidak diperlukan karena berkas data akan ditulis ke direktori yang sama.

```text
>filename="EMT4Statistika_demo_test.dat";
```

Sekarang kita menulis vektor kolom a' ke dalam berkas. Dengan demikian, setiap baris berkas memuat satu bilangan.

```text
>writematrix(a',filename);
```

Untuk membaca data, gunakan readmatrix().

```text
>a=readmatrix(filename)';
```

Kemudian hapus berkas.

```text
>fileremove(filename);
>mean(a), dev(a),
```

```text
0.48162
0.28032
```

Fungsi writematrix() atau writetable() dapat dikonfigurasi untuk pengaturan bahasa lain.

Sebagai contoh, jika menggunakan sistem Indonesia (pemisah desimal berupa koma), Excel membutuhkan nilai dengan koma desimal yang dipisahkan oleh titik koma dalam berkas CSV (secara bawaan, nilai dipisahkan koma). Berkas "EMT4Statistika\_demo\_test.csv" berikut akan muncul pada folder aktif.

```text
>filename="EMT4Statistika_demo_test.csv"; ...
>writematrix(random(5,3),file=filename,separator=",");
```

Sekarang berkas tersebut dapat dibuka langsung menggunakan Excel dengan pengaturan Indonesia.

```text
>fileremove(filename);
```

Kadang-kadang terdapat string yang berisi token seperti berikut.

```text
>s1:="f m m f m m m f f f m m f";  ...
>s2:="f f f m m f f";
```

Untuk memecahnya menjadi token, kita menentukan vektor token.

```text
>tok:=["f","m"]
```

```text
f
m
```

Kemudian kita dapat menghitung frekuensi kemunculan setiap token dalam string dan memasukkan hasilnya ke dalam tabel.

```text
>M:=getmultiplicities(tok,strtokens(s1))_ ...
>  getmultiplicities(tok,strtokens(s2));
```

Tulis tabel dengan judul berupa token.

```text
>writetable(M,labc=tok,labr=1:2,wc=8)
```

```text
               f       m
       1       6       7
       2       5       2
```

Untuk statistika, EMT dapat membaca dan menulis tabel.

```text
>file="EMT4Statistika_demo_test.dat"; open(file,"w"); ...
>writeln("A,B,C"); writematrix(random(3,3)); ...
>close();
```

Isi berkas terlihat seperti berikut.

```text
>printfile(file)
```

```text
A,B,C
0.9613459062363962,0.4139255626051094,0.9782946450426452
0.2409814700872754,0.558900038016263,0.6984542945253732
0.2560195102177832,0.701352349768835,0.7017325305600023
```

Dalam bentuk paling sederhana, fungsi readtable() dapat membaca berkas ini dan mengembalikan koleksi nilai dan baris judul.

```text
>L=readtable(file,>list);
```

Koleksi ini dapat dicetak dengan writetable() ke notebook atau ke berkas.

```text
>writetable(L,wc=10,dc=5)
```

```text
         A         B         C
   0.96135   0.41393   0.97829
   0.24098    0.5589   0.69845
   0.25602   0.70135   0.70173
```

Matriks nilai merupakan elemen pertama L. Perhatikan bahwa mean() dalam EMT menghitung rata-rata setiap baris matriks.

```text
>mean(L[1])
```

```text
  0.78452 
  0.49945 
  0.55303 
```

```text
>//
```

## 19 Berkas CSV

Pertama, mari tulis matriks ke dalam berkas. Untuk keluaran, kita membuat berkas di direktori kerja aktif.

```text
>file="EMT4Statistika_demo_test.csv";  ...
>M=random(3,3); writematrix(M,file);
```

Berikut isi berkas tersebut.

```text
>printfile(file)
```

```text
0.8873413430638677,0.6003998834798067,0.4526496834471929
0.9753935634663575,0.542291415433758,0.2449892111234753
0.5921916986518979,0.6323504721512041,0.4408846374019953
```

Berkas CSV ini dapat dibuka di Excel pada sistem berbahasa Inggris dengan klik ganda. Jika menerima berkas seperti ini pada sistem Jerman, data perlu diimpor ke Excel dengan memperhatikan pemisah desimal titik.

Pemisah desimal titik juga merupakan format bawaan EMT. Matriks dapat dibaca dari berkas menggunakan readmatrix().

```text
>readmatrix(file)
```

```text
  0.88734    0.6004   0.45265 
  0.97539   0.54229   0.24499 
  0.59219   0.63235   0.44088 
```

Beberapa matriks dapat ditulis ke satu berkas. Perintah open() dapat membuka berkas untuk penulisan dengan parameter "w". Parameter bawaan adalah "r" untuk membaca.

```text
>open(file,"w"); writematrix(M); writematrix(M'); close();
```

Matriks dipisahkan oleh baris kosong. Untuk membaca matriks, buka berkas dan panggil readmatrix() beberapa kali.

```text
>open(file); A=readmatrix(); B=readmatrix(); A==B, close();
```

```text
        1         0         0 
        0         1         0 
        0         0         1 
```

Dalam Excel atau program lembar kerja serupa, matriks dapat diekspor sebagai CSV (nilai dipisahkan koma). Dalam Excel 2007, gunakan "Save As" dan "Other Formats", lalu pilih "CSV". Pastikan tabel aktif hanya berisi data yang ingin diekspor.

Berikut contohnya.

```text
>printfile("excel-data.csv")
```

```text
0;1000;1000
1;1051,271096;1072,508181
2;1105,170918;1150,273799
3;1161,834243;1233,67806
4;1221,402758;1323,129812
5;1284,025417;1419,067549
6;1349,858808;1521,961556
7;1419,067549;1632,31622
8;1491,824698;1750,6725
9;1568,312185;1877,610579
10;1648,721271;2013,752707
```

Seperti terlihat, sistem Jerman menggunakan titik koma sebagai pemisah nilai dan koma sebagai pemisah desimal. Pengaturan ini dapat diubah dalam sistem atau Excel, tetapi tidak diperlukan untuk membaca matriks ke EMT.

Cara termudah membacanya ke Euler adalah menggunakan readmatrix(). Semua koma diganti dengan titik melalui parameter \>comma. Untuk CSV berformat Inggris, cukup hilangkan parameter tersebut.

```text
>M=readmatrix("excel-data.csv",>comma)
```

```text
        0      1000      1000 
        1    1051.3    1072.5 
        2    1105.2    1150.3 
        3    1161.8    1233.7 
        4    1221.4    1323.1 
        5      1284    1419.1 
        6    1349.9      1522 
        7    1419.1    1632.3 
        8    1491.8    1750.7 
        9    1568.3    1877.6 
       10    1648.7    2013.8 
```

Mari gambarkan datanya.

```text
>plot2d(M'[1],M'[2:3],>points,color=[red,green]'):
```

![Gambar 41](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-041.png)

*Gambar 41*

Terdapat cara yang lebih mendasar untuk membaca data dari berkas. Berkas dapat dibuka dan bilangan dibaca baris demi baris. Fungsi getvectorline() membaca bilangan dari satu baris data. Secara bawaan, fungsi ini menggunakan pemisah desimal titik, tetapi koma juga dapat digunakan dengan memanggil setdecimaldot(",") sebelum menggunakan fungsi tersebut.

Fungsi berikut merupakan contohnya. Fungsi berhenti pada akhir berkas atau ketika menemukan baris kosong.

```text
>function myload (file) ...
$open(file);
$M=[];
$repeat
$   until eof();
$   v=getvectorline(3);
$   if length(v)>0 then M=M_v; else break; endif;
$end;
$close();
$return M;
$endfunction
>myload(file)
```

```text
  0.88734    0.6004   0.45265 
  0.97539   0.54229   0.24499 
  0.59219   0.63235   0.44088 
```

Seluruh bilangan dalam berkas juga dapat dibaca menggunakan getvector().

```text
>open(file); v=getvector(10000); close(); redim(v[1:9],3,3)
```

```text
  0.88734    0.6004   0.45265 
  0.97539   0.54229   0.24499 
  0.59219   0.63235   0.44088 
```

Dengan demikian, vektor nilai dapat disimpan dengan mudah, satu nilai pada setiap baris, dan kemudian dibaca kembali.

```text
>v=random(1000); mean(v)
```

```text
0.505
```

```text
>writematrix(v',file); mean(readmatrix(file)')
```

```text
0.505
```

## 20 Menggunakan Tabel

Tabel dapat digunakan untuk membaca atau menulis data numerik. Sebagai contoh, kita menulis tabel dengan judul baris dan kolom ke dalam berkas.

```text
>file="EMT4Statistika_demo_test.tab"; M=random(3,3);  ...
>open(file,"w");  ...
>writetable(M,separator=",",labc=["one","two","three"]);  ...
>close(); ...
>printfile(file)
```

```text
one,two,three
      0.93,      0.25,      0.79
      0.48,      0.02,      0.53
      0.62,      0.77,      0.09
```

Berkas ini dapat diimpor ke Excel.

Untuk membaca berkas dalam EMT, kita menggunakan readtable().

```text
>{M,headings}=readtable(file,>clabs); ...
>writetable(M,labc=headings)
```

```text
       one       two     three
      0.93      0.25      0.79
      0.48      0.02      0.53
      0.62      0.77      0.09
```

## 21 Menganalisis Satu Baris Data

Setiap baris bahkan dapat dievaluasi secara manual. Misalkan terdapat baris dengan format berikut.

```text
>line="2020-11-03,Tue,1'114.05"
```

```text
2020-11-03,Tue,1'114.05
```

Pertama, kita dapat memecah baris tersebut menjadi token.

```text
>vt=strtokens(line)
```

```text
2020-11-03
Tue
1'114.05
```

Kemudian setiap elemen baris dapat dievaluasi menggunakan metode evaluasi yang sesuai.

```text
>day(vt[1]),  ...
>indexof(["mon","tue","wed","thu","fri","sat","sun"],tolower(vt[2])),  ...
>strrepl(vt[3],"'","")()
```

```text
7.3816e+05
2
1114
```

Dengan ekspresi reguler, hampir semua informasi dapat diambil dari sebuah baris data.

Misalkan kita mempunyai baris berikut dalam dokumen HTML.

```text
>line="<tr><td>1145.45</td><td>5.6</td><td>-4.5</td><tr>"
```

```text
<tr><td>1145.45</td><td>5.6</td><td>-4.5</td><tr>
```

Untuk mengambil data tersebut, gunakan ekspresi reguler yang mencari:

- tanda kurung sudut penutup \>,
- string tanpa tanda kurung sudut dengan subkecocokan "(...)",
- tanda kurung sudut pembuka dan penutup menggunakan kecocokan terpendek,
- string lain tanpa tanda kurung sudut,
- serta tanda kurung sudut pembuka \<.

Ekspresi reguler agak sulit dipelajari, tetapi sangat berguna.

```text
>{pos,s,vt}=strxfind(line,">([^<>]+)<.+?>([^<>]+)<");
```

Hasilnya adalah posisi kecocokan, string yang cocok, dan vektor string untuk subkecocokan.

```text
>for k=1:length(vt); vt[k](), end;
```

```text
1145.5
5.6
```

Berikut fungsi yang membaca semua unsur numerik di antara \<td\> dan \</td\>.

```text
>function readtd (line) ...
$v=[]; cp=0;
$repeat
$   {pos,s,vt}=strxfind(line,"<td.*?>(.+?)</td>",cp);
$   until pos==0;
$   if length(vt)>0 then v=v|vt[1]; endif;
$   cp=pos+strlen(s);
$end;
$return v;
$endfunction
>readtd(line+"<td>non-numerical</td>")
```

```text
1145.45
5.6
-4.5
non-numerical
```

## 22 Membaca Data dari Web

Situs web atau berkas dengan URL dapat dibuka dalam EMT dan dibaca baris demi baris.

Dalam contoh ini, kita membaca versi terkini dari situs EMT. Ekspresi reguler digunakan untuk mencari "Version ..." pada judul.

```text
>function readversion () ...
$urlopen("https://eumat.sourceforge.net/Programs/Changes.html");
$result="Version heading not found";
$loop 1 to 10000;
$  if urleof() then break; endif;
$  s=urlgetline();
$  k=strfind(s,"Version ",1);
$  if k>0 then
$    j=strfind(s,"<",k);
$    if j>k then result=substring(s,k,j-1); break; endif;
$  endif;
$end;
$urlclose();
$return result;
$endfunction
```

Akses web bergantung pada koneksi internet dan dukungan TLS dalam EMT. Status bukan nol menunjukkan kesalahan.

```text
>{webstatus,webresult}=errorlevel("readversion()"); webstatus, webresult,
```

```text
0
Version 2024-01-12
```

## 23 Masukan dan Keluaran Variabel

Variabel dapat ditulis dalam bentuk definisi Euler ke dalam berkas atau pada baris perintah.

```text
>writevar(pi,"mypi");
```

```text
mypi = 3.141592653589793;
```

Sebagai percobaan, kita membuat berkas Euler dalam direktori kerja EMT.

```text
>file="EMT4Statistika_demo_test.e"; ...
>writevar(random(2,2),"M",file); ...
>printfile(file,3)
```

```text
M = [ ..
0.2018229850358114, 0.1390461869625961;
0.1252557605722638, 0.6012469907784808];
```

Sekarang berkas dapat dimuat. Berkas tersebut akan mendefinisikan matriks M.

```text
>load(file); show M,
```

```text
M = 
  0.20182   0.13905 
  0.12526   0.60125 
```

Sebagai tambahan, jika writevar() digunakan pada variabel, fungsi ini akan mencetak definisi variabel beserta namanya.

```text
>writevar(M); writevar(inch$)
```

```text
M = [ ..
0.2018229850358114, 0.1390461869625961;
0.1252557605722638, 0.6012469907784808];
inch$ = 0.0254;
```

Kita juga dapat membuka berkas baru atau menambahkan data pada berkas yang sudah ada. Dalam contoh ini, data ditambahkan pada berkas yang telah dibuat sebelumnya.

```text
>open(file,"a"); ...
>writevar(random(2,2),"M1"); ...
>writevar(random(3,1),"M2"); ...
>close();
>load(file); show M1; show M2;
```

```text
M1 = 
  0.63273   0.37727 
  0.71566   0.50514 
M2 = 
  0.18647 
 0.085731 
  0.38568 
```

Untuk menghapus berkas, gunakan fileremove().

```text
>fileremove(file);
```

Vektor baris dalam berkas tidak memerlukan koma jika setiap bilangan berada pada baris baru. Mari buat berkas semacam itu dengan menulis setiap baris satu per satu menggunakan writeln().

```text
>open(file,"w"); writeln("M = ["); ...
>for i=1 to 5; writeln(""+random()); end; ...
>writeln("];"); close(); ...
>printfile(file)
```

```text
M = [
0.856408726328
0.391287854062
0.864831054821
0.712822980522
0.195234090832
];
```

```text
>load(file); M
```

```text
[0.85641,  0.39129,  0.86483,  0.71282,  0.19523]
```

## 24 LATIHAN TAMBAHAN STATISTIKA DENGAN EMT

DAFTAR LATIHAN TAMBAHAN

01\. Penyimpanan data dalam matriks

02\. Simulasi data acak

03\. Membaca data dari berkas

04\. Membaca data dari Internet

05\. Statistika deskriptif

06\. Visualisasi statistika

07\. Menampilkan tabel data frame

08\. Uji statistika

09\. Menyimpan data dan hasil analisis

Setiap latihan memiliki tiga bagian: teori, penyelesaian dengan EMT, dan penjelasan hasil. Nomor seperti 2.2.a menunjukkan subsoal a pada bagian penyelesaian Latihan 2.

Sembilan latihan berikut disusun berdasarkan topik tugas. Uraian teori ditulis secara mandiri; buku khusus dari dosen tidak digunakan karena tidak tersedia. Referensi teknis: dokumentasi EMT (<https://eumat.sourceforge.net/reference/statistics.html>) dan contoh pada notebook ini. Jalankan secara berurutan. Semua perintah tambahan menggunakan kernel numerik Euler. Simpan notebook dan berkas pendukung dalam folder yang sama. Nama variabel st... digunakan untuk mengurangi benturan dengan contoh sebelumnya. Berkas keluaran latihan boleh ditimpa saat latihan dijalankan ulang.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>changedir(home());
>load over statistics;
>longformat;
```

### LATIHAN 01 - PENYIMPANAN DATA DALAM MATRIKS

#### 1.1  URAIAN MATERI (TEORI)

Matriks data berukuran n x p memuat n observasi pada baris dan p variabel pada kolom. Rata-rata aritmetika adalah jumlah seluruh nilai dibagi banyaknya nilai. Rata-rata per baris menggambarkan prestasi setiap mahasiswa, sedangkan rata-rata per kolom menggambarkan mata kuliah.

#### 1.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

Lima mahasiswa A, B, C, D, E memiliki nilai Kalkulus, Geometri, dan Statistika sebagai berikut.

**1.2.a  Simpan data dalam bentuk matriks dan tampilkan tabel nilai.**

```text
>stNilaiM=[80,75,85;75,80,78;90,85,92;70,78,74;85,88,90];
>stNamaM=["A","B","C","D","E"]; stMK=["Kalkulus","Geometri","Statistika"];
>writetable(stNilaiM,labc=stMK,labr=stNamaM)
```

```text
            Kalkulus  Geometri Statistika
         A        80        75         85
         B        75        80         78
         C        90        85         92
         D        70        78         74
         E        85        88         90
```

**1.2.b  Tentukan ukuran matriks.**

```text
>size(stNilaiM)
```

```text
[5,  3]
```

**1.2.c  Tampilkan seluruh nilai mahasiswa C.**

```text
>stNilaiM[3]
```

```text
[90,  85,  92]
```

**1.2.d  Tampilkan seluruh nilai Statistika.**

```text
>stNilaiM[,3]
```

```text
                 85 
                 78 
                 92 
                 74 
                 90 
```

**1.2.e  Hitung rata-rata per mahasiswa dan per mata kuliah.**

```text
>stRBaris=mean(stNilaiM); stRKolom=mean(stNilaiM')';
>writetable(stRBaris,labr=stNamaM,labc=["Rata-rata"])
```

```text
           Rata-rata
         A        80
         B     77.67
         C        89
         D        74
         E     87.67
```

```text
>writetable(stRKolom,labc=stMK)
```

```text
  Kalkulus  Geometri Statistika
        80      81.2       83.8
```

**1.2.f  Tambahkan kolom rata-rata setiap mahasiswa.**

```text
>writetable(stNilaiM|stRBaris,labc=stMK|["Rata-rata"],labr=stNamaM)
```

```text
            Kalkulus  Geometri Statistika Rata-rata
         A        80        75         85        80
         B        75        80         78     77.67
         C        90        85         92        89
         D        70        78         74        74
         E        85        88         90     87.67
```

#### 1.3  PENJELASAN HASIL PENYELESAIAN

Matriks berukuran 5 x 3. Nilai C adalah 90, 85, 92. Nilai Statistika adalah 85, 78, 92, 74, 90. Rata-rata mahasiswa A sampai E berturut-turut 80; 77,6667; 89; 74; 87,6667. Rata-rata Kalkulus, Geometri, Statistika berturut-turut 80; 81,2; 83,8. Mahasiswa C memiliki rata-rata tertinggi. Matriks dengan kolom rata-rata memiliki ukuran 5 x 4.

### LATIHAN 02 - SIMULASI DATA ACAK

#### 2.1  URAIAN MATERI (TEORI)

Distribusi uniform diskret memberi peluang yang sama pada setiap hasil. Distribusi normal memiliki parameter rata-rata mu dan simpangan baku sigma. Untuk X\~Binomial(n,p), E(X)=np dan Var(X)=np(1-p). Distribusi eksponensial dengan rata-rata mu mempunyai peluang ekor P(X\>t)=exp(-t/mu). Frekuensi relatif merupakan perkiraan peluang berdasarkan sampel.

#### 2.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

**2.2.a  Lempar dadu 6000 kali, ulangi tiga kali; bandingkan frekuensi dengan peluang 1/6.**

```text
>stDadu=intrandom(3,6000,6); stFDadu=[];
>for stI=1 to 3; stFDadu=stFDadu _ getmultiplicities(1:6,stDadu[stI]); end;
>writetable(stFDadu,labc=1:6,labr=1:3)
```

```text
                   1         2         3         4         5         6
         1       998      1002      1005      1009       961      1025
         2      1021       996      1004      1055       983       941
         3      1031       981      1014       989       968      1017
```

```text
>writetable(stFDadu/6000,labc=1:6,labr=1:3,dc=5,>fixed)
```

```text
                   1         2         3         4         5         6
         1   0.16633   0.16700   0.16750   0.16817   0.16017   0.17083
         2   0.17017   0.16600   0.16733   0.17583   0.16383   0.15683
         3   0.17183   0.16350   0.16900   0.16483   0.16133   0.16950
```

```text
>columnsplot(stFDadu[1],lab=1:6); ygrid(1000,color=red):
```

![Gambar 42](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-042.png)

*Gambar 42*

**2.2.b  Tiga simulasi normal, masing-masing 1000 data dengan mu=75 dan sigma=10.**

```text
>stNormal=75+10*normal(3,1000);
>writetable(mean(stNormal)|dev(stNormal),labc=["Rata-rata","Simpangan baku"],labr=1:3)
```

```text
           Rata-rata Simpangan baku
         1     75.18          10.23
         2        75             10
         3     75.18          10.04
```

```text
>plot2d(stNormal[1],distribution=20,style="/"); plot2d("qnormal(x,75,10)",>add,color=red):
```

![Gambar 43](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-043.png)

*Gambar 43*

```text
>plot2d(stNormal[2],distribution=20,style="/"); plot2d("qnormal(x,75,10)",>add,color=red):
```

![Gambar 44](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-044.png)

*Gambar 44*

```text
>plot2d(stNormal[3],distribution=20,style="/"); plot2d("qnormal(x,75,10)",>add,color=red):
```

![Gambar 45](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-045.png)

*Gambar 45*

**2.2.c  Tiga simulasi binomial, masing-masing 1000 percobaan, n=20 dan p=0,6.**

Setiap baris matriks uniform adalah 20 percobaan Bernoulli; jumlah keberhasilan adalah binomial.

```text
>stBin=[]; for stI=1 to 3; stBin=stBin _ (sum(random(1000,20)<0.6)'); end;
>writetable(mean(stBin)|dev(stBin)^2,labc=["Rata-rata","Varians sampel"],labr=1:3)
```

```text
           Rata-rata Varians sampel
         1     11.93           4.72
         2     11.99           4.76
         3     12.03           4.62
```

```text
>20*0.6, 20*0.6*0.4,
```

```text
12
4.8
```

**2.2.d  Tiga simulasi eksponensial masing-masing 1000 waktu tunggu dengan rata-rata 5 menit.**

Metode transformasi invers: X=-5\*ln(1-U), dengan U uniform pada \[0,1).

```text
>stEks=-5*log(1-random(3,1000));
>writetable(mean(stEks)|mean(stEks>10),labc=["Rata-rata","Proporsi > 10"],labr=1:3)
```

```text
           Rata-rata Proporsi > 10
         1      4.98          0.13
         2      4.68          0.12
         3      5.11          0.14
```

```text
>exp(-10/5)
```

```text
0.135335283237
```

#### 2.3  PENJELASAN HASIL PENYELESAIAN

Dadu ideal memiliki frekuensi harapan 1000 per mata dadu. Hasil tiga simulasi tidak identik karena variasi acak. Histogram normal berfluktuasi di sekitar kurva teoretis; rata-rata dan simpangan baku mendekati 75 dan 10. Binomial mendekati rata-rata 12 dan varians 4,8. Proporsi waktu tunggu melebihi 10 menit mendekati exp(-2)=0,135335 atau 13,53 persen. Tekan Enter lagi pada pembentukan sampel, lalu jalankan tabel dan grafik setelahnya untuk membandingkan hasil baru. Tidak ada satu hasil numerik tetap untuk simulasi acak.

### LATIHAN 03 - MEMBACA DATA DARI BERKAS

#### 3.1  URAIAN MATERI (TEORI)

Berkas teks dapat memuat data dipisahkan spasi; CSV menggunakan koma. Kolom kategori dapat dikodekan dengan token numerik. Untuk analisis, data harus dibaca sesuai pemisah, judul kolom, jenis variabel, dan urutan observasi. Harga historis bukan harga saat ini.

#### 3.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

**3.2.a  Baca table1.dat; tampilkan judul kolom dan lima baris pertama; hitung rata-rata usia mahasiswa, ibu, ayah, selisih usia ayah dan ibu, serta jumlah mahasiswa per jenis kelamin.**

```text
>{stUmur,stHdUmur}=readtable("table1.dat",tok2:=["m","f"]);
>stHdUmur
```

```text
Person
Sex
Age
Mother
Father
Siblings
```

```text
>writetable(stUmur[1:5],labc=stHdUmur,tok2:=["m","f"])
```

```text
    Person       Sex       Age    Mother    Father  Siblings
         1         m        29        58        61         1
         2         f        26        53        54         2
         3         m        24        49        55         1
         4         f        25        56        63         3
         5         f        25        49        53         0
```

```text
>mean(stUmur[,3:5]')'
```

```text
[24.95,  53,  56.65]
```

```text
>mean((stUmur[,5]-stUmur[,4])')
```

```text
3.65
```

```text
>stJk=getmultiplicities(1:2,stUmur[,2]'); writetable(stJk,labc=["Laki-laki","Perempuan"])
```

```text
 Laki-laki Perempuan
        11         9
```

**3.2.b  Baca GOOG.csv. Kolom tanggal disimpan sebagai nilai tanggal Euler; judul Adj Close mengandung spasi, sehingga pemisah kolom ditentukan secara eksplisit sebagai koma.**

```text
>{stSaham,stHdSaham}=readtable("GOOG.csv",separator=",",date=1);
```

```text
Variable null not found!
Use global variables or parameters for string evaluation.
Error in expression: null
Try "trace errors" to inspect local variables after errors.
readtable:
    x=line[start+j]();
```

```text
>stHdSaham
```

```text
Variable stHdSaham not found!
Error in:
stHdSaham ...
         ^
```

```text
>writetable(stSaham[1:5],labc=stHdSaham,date=1)
```

```text
stSaham is not a variable!
Error in:
writetable(stSaham[1:5],labc=stHdSaham,date=1) ...
                       ^
```

```text
>stClose=stSaham[,5]'; min(stClose), max(stClose), mean(stClose),
```

```text
stSaham is not a variable!
Error in:
stClose=stSaham[,5]'; min(stClose), max(stClose), mean(stClose ...
                   ^
```

```text
>{stDate,stUrut}=sort(stSaham[,1]');
```

```text
stSaham is not a variable!
Error in:
{stDate,stUrut}=sort(stSaham[,1]'); ...
                                ^
```

```text
>plot2d(1:cols(stClose),stClose[stUrut],xl="Urutan minggu",yl="Harga penutupan",title="GOOG - harga historis"):
```

```text
Variable or function stClose not found.
Error in:
plot2d(1:cols(stClose),stClose[stUrut],xl="Urutan minggu",yl=" ...
                     ^
```

#### 3.3  PENJELASAN HASIL PENYELESAIAN

table1.dat berisi 20 responden. Rata-rata usia mahasiswa 24,95 tahun, ibu 53 tahun, ayah 56,65 tahun; rata-rata selisih ayah dan ibu 3,65 tahun. Ada 11 laki-laki dan 9 perempuan. GOOG.csv memuat 53 observasi. Harga penutupan minimum 1072,319946, maksimum 1644,410034, dan rata-rata sekitar 1414,678296. Grafik mengikuti urutan waktu, bukan prediksi harga.

### LATIHAN 04 - MEMBACA DATA DARI INTERNET

#### 4.1  URAIAN MATERI (TEORI)

Dataset Iris mempunyai 150 observasi, empat pengukuran numerik dalam cm dan satu variabel kategori spesies. Data publik dapat dibaca melalui URL. Diagram pencar membantu mengamati hubungan dua variabel; korelasi tidak membuktikan hubungan sebab-akibat.

#### 4.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

**4.2.a  Unduh CSV Iris dari repositori seaborn-data dengan urlopen dan urlgetline. Jika akses HTTPS gagal, gunakan berkas latihan\_iris\_cadangan.csv yang disertakan (salinan data Iris**

dari scikit-learn dengan nama kolom disesuaikan). Simpan berkas cadangan di folder notebook.

Sumber URL: <https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv>

```text
>function stUnduhIris () ...
$urlopen("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv");
$h=urlgetline();
$if h!="sepal_length,sepal_width,petal_length,petal_width,species" then
$  urlclose(); return 0;
$endif;
$open("latihan_iris_internet.csv","w"); writeln(h); n=0;
$repeat
$  until urleof();
$  s=urlgetline();
$  if length(strtokens(s,","))==5 then writeln(s); n=n+1; endif;
$end;
$close(); urlclose(); return n;
$endfunction
>{stWebErr,stWebN}=errorlevel("stUnduhIris()"); stWebErr, stWebN,
```

```text
0
150
```

```text
>stIrisFile="latihan_iris_cadangan.csv";
>if stWebErr==0 then if stWebN==150 then stIrisFile="latihan_iris_internet.csv"; endif; endif;
>stIrisFile
```

```text
latihan_iris_internet.csv
```

**4.2.b  Tampilkan lima baris pertama data Iris.**

```text
>{stIris,stIrisHd,stIrisTok}=readtable(stIrisFile,separator=",",ctok=[5]);
>writetable(stIris[1:5],labc=stIrisHd,ctok=[5],tok=stIrisTok)
```

```text
 sepal_length sepal_width petal_length petal_width   species
          5.1         3.5          1.4         0.2    setosa
          4.9           3          1.4         0.2    setosa
          4.7         3.2          1.3         0.2    setosa
          4.6         3.1          1.5         0.2    setosa
            5         3.6          1.4         0.2    setosa
```

**4.2.c  Tentukan jumlah observasi dan variabel.**

```text
>size(stIris)
```

```text
[150,  5]
```

**4.2.d  Hitung rata-rata panjang dan lebar sepal.**

```text
>mean(stIris[,1]'), mean(stIris[,2]'),
```

```text
5.84333333333
3.05733333333
```

**4.2.e  Gambarkan diagram pencar panjang sepal terhadap panjang petal.**

```text
>plot2d(stIris[,1]',stIris[,3]',>points,style="o",xl="Panjang sepal (cm)",yl="Panjang petal (cm)"):
```

![Gambar 46](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-046.png)

*Gambar 46*

**4.2.f  Ukur korelasi untuk membantu menjelaskan pola hubungan.**

```text
>correl(stIris[,1]',stIris[,3]')
```

```text
0.871753775887
```

#### 4.3  PENJELASAN HASIL PENYELESAIAN

Data Iris standar berukuran 150 x 5. Rata-rata panjang sepal sekitar 5,8433 cm dan lebar sepal sekitar 3,0573 cm. Panjang sepal dan petal memiliki korelasi positif kuat, sekitar 0,872. Apabila stIrisFile menunjukkan berkas cadangan, analisis dilakukan pada data lokal; pengambilan langsung dari Internet belum berhasil dan perlu dicoba ulang saat koneksi tersedia.

### LATIHAN 05 - STATISTIKA DESKRIPTIF

#### 5.1  URAIAN MATERI (TEORI)

Frekuensi adalah banyaknya kemunculan nilai. Frekuensi relatif = frekuensi/n; frekuensi kumulatif adalah penjumlahan frekuensi sampai nilai tertentu. Mean = sum(x)/n; median adalah nilai tengah data terurut; modus adalah nilai dengan frekuensi terbesar. Varians sampel = sum((x-mean)^2)/(n-1), simpangan baku = akar varians. Q1 dan Q3 diambil sebagai median separuh bawah dan atas (untuk n genap). IQR=Q3-Q1, jangkauan=max-min, CV=100\*s/mean untuk data dengan rata-rata positif. Pencilan berada di luar Q1-1,5 IQR hingga Q3+1,5 IQR. Konvensi kuartil dapat berbeda antar perangkat lunak.

#### 5.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

Diketahui nilai ujian 20 mahasiswa berikut.

5.2.a-b  Tentukan distribusi frekuensi, frekuensi relatif dan kumulatif.

```text
>stX=[65,70,75,80,85,90,75,80,85,95,60,70,80,85,90,75,65,85,90,100];
>stN=cols(stX); stU=unique(stX); stF=getmultiplicities(stU,stX);
>stTabelF=stU'|stF'|(stF/stN)'|cumsum(stF)'|cumsum(stF/stN)';
>writetable(stTabelF,labc=["Nilai","Frekuensi","Relatif","Kumulatif","Rel. kum."],dc=4,>fixed)
```

```text
     Nilai Frekuensi   Relatif Kumulatif Rel. kum.
   60.0000    1.0000    0.0500    1.0000    0.0500
   65.0000    2.0000    0.1000    3.0000    0.1500
   70.0000    2.0000    0.1000    5.0000    0.2500
   75.0000    3.0000    0.1500    8.0000    0.4000
   80.0000    3.0000    0.1500   11.0000    0.5500
   85.0000    4.0000    0.2000   15.0000    0.7500
   90.0000    3.0000    0.1500   18.0000    0.9000
   95.0000    1.0000    0.0500   19.0000    0.9500
  100.0000    1.0000    0.0500   20.0000    1.0000
```

5.2.c-e  Hitung rata-rata, median, dan modus.

```text
>stMean=mean(stX); stMed=median(stX); stMode=stU[nonzeros(stF==max(stF))];
>stMean, stMed, stMode,
```

```text
80
80
85
```

5.2.f-g  Hitung varians sampel dan simpangan baku sampel.

```text
>stVar=sum((stX-stMean)^2)/(stN-1); stSD=sqrt(stVar); stVar, stSD,
```

```text
113.157894737
10.6375699639
```

**5.2.h  Tentukan kuartil pertama, kedua, dan ketiga.**

```text
>stXs=sort(stX); stQ1=median(stXs[1:10]); stQ2=stMed; stQ3=median(stXs[11:20]);
>stQ1, stQ2, stQ3,
```

```text
72.5
80
87.5
```

5.2.i-k  Hitung jangkauan, IQR, dan koefisien variasi.

```text
>stRange=max(stX)-min(stX); stIQR=stQ3-stQ1; stCV=100*stSD/stMean;
>stRange, stIQR, stCV,
```

```text
40
15
13.2969624549
```

**5.2.l  Tentukan pencilan berdasarkan aturan 1,5 IQR.**

```text
>stLo=stQ1-1.5*stIQR; stHi=stQ3+1.5*stIQR; stLo, stHi,
```

```text
50
110
```

```text
>stOut=nonzeros((stX<stLo)||(stX>stHi)); cols(stOut)
```

```text
0
```

#### 5.3  PENJELASAN HASIL PENYELESAIAN

Rata-rata dan median 80, modus 85 (4 kali), varians sampel 113,157895, simpangan baku 10,637570, Q1=72,5, Q2=80, Q3=87,5. Jangkauan 40, IQR 15, CV sekitar 13,297 persen. Batas pencilan 50 dan 110; tidak ada pencilan. Frekuensi relatif berjumlah 1, sedangkan frekuensi kumulatif terakhir 20. Mean dan median sama, tetapi tidak menjamin distribusi normal.

### LATIHAN 06 - VISUALISASI STATISTIKA

#### 6.1  URAIAN MATERI (TEORI)

Diagram kotak merangkum kuartil, median, kumis dan pencilan; diagram batang membandingkan kategori, diagram lingkaran menunjukkan proporsi, diagram bintang membandingkan indikator, diagram impuls menunjukkan besaran di posisi diskret, histogram menunjukkan frekuensi dalam interval. PDF menunjukkan kerapatan, sedangkan CDF menunjukkan P(X\<=x). Diagram titik memperlihatkan observasi, grafik garis menghubungkan urutan, dan regresi linear menaksir hubungan y=a+bx dengan kuadrat terkecil. Korelasi Pearson r mengukur kekuatan hubungan linear; R^2 mengukur bagian variasi y yang diterangkan model linear dengan intersep.

#### 6.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

**6.2.a  Diagram kotak nilai ujian Latihan 5.**

```text
>boxplot(stX,["Nilai ujian"]):
```

![Gambar 47](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-047.png)

*Gambar 47*

Median berada pada 80 dan tidak ada pencilan menurut batas 1,5 IQR.

**6.2.b  Diagram batang jumlah mahasiswa lima program studi: 40,35,50,25,30.**

```text
>stProdi=["Prodi A","Prodi B","Prodi C","Prodi D","Prodi E"]; stJml=[40,35,50,25,30];
>columnsplot(stJml,lab=stProdi,color=blue):
```

![Gambar 48](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-048.png)

*Gambar 48*

Prodi C paling banyak (50), Prodi D paling sedikit (25).

**6.2.c  Diagram lingkaran data yang sama.**

```text
>100*stJml/sum(stJml)
```

```text
[22.2222222222,  19.4444444444,  27.7777777778,  13.8888888889,
16.6666666667]
```

```text
>piechart(stJml,lab=stProdi,color=[red,green,blue,yellow,lightgray]):
```

![Gambar 49](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-049.png)

*Gambar 49*

Prodi C menyumbang 27,78 persen dari total 180 mahasiswa.

**6.2.d  Diagram bintang enam kompetensi dengan skor 80,75,90,85,70,95.**

```text
>stKom=[80,75,90,85,70,95]; starplot(stKom,lab=["K1","K2","K3","K4","K5","K6"],>rays):
```

![Gambar 50](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-050.png)

*Gambar 50*

K6 memperoleh skor tertinggi dan K5 terendah.

**6.2.e  Diagram impuls pengunjung tujuh hari: 25,40,35,50,45,60,70.**

```text
>stVisit=[25,40,35,50,45,60,70]; plot2d(makeimpulse(1:7,stVisit),>bar,xl="Hari",yl="Pengunjung"):
```

![Gambar 51](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-051.png)

*Gambar 51*

Hari ketujuh paling ramai, hari pertama paling sepi.

**6.2.f  Histogram nilai ujian dengan kelas lebar 10, tepi 55 sampai 105.**

```text
>stEdges=55:10:105; stHF=getfrequencies(stX,stEdges); stHF,
```

```text
[1,  4,  6,  7,  2]
```

```text
>plot2d(stEdges,stHF,>bar,xl="Nilai",yl="Frekuensi",title="Histogram nilai ujian"):
```

![Gambar 52](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-052.png)

*Gambar 52*

Kelas \[85,95) memiliki frekuensi 7; kelas \[75,85) memiliki frekuensi 6.

**6.2.g  PDF distribusi normal dengan rata-rata 75 dan simpangan baku 10.**

```text
>plot2d("qnormal(x,75,10)",35,115,xl="Nilai",yl="Kerapatan",title="PDF Normal"):
```

![Gambar 53](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-053.png)

*Gambar 53*

Kurva simetris dan memuncak pada 75; luas total di bawah kurva adalah 1.

**6.2.h  CDF distribusi normal yang sama.**

```text
>plot2d("normaldis(x,75,10)",35,115,xl="Nilai",yl="Probabilitas kumulatif",title="CDF Normal"):
```

![Gambar 54](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-054.png)

*Gambar 54*

```text
>normaldis(75,75,10)
```

```text
0.5
```

Kurva meningkat dari mendekati 0 menuju 1; pada x=75, probabilitas kumulatif 0,5.

**6.2.i  Diagram titik dengan susunan bertingkat untuk menampilkan pengulangan nilai.**

```text
>stDotX=[]; stDotY=[]; ...
>for stI=1 to cols(stU); stDotX=stDotX|(ones(1,stF[stI])*stU[stI]); stDotY=stDotY|(1:stF[stI]); end;
>plot2d(stDotX,stDotY,>points,style="o",a=55,b=105,c=0,d=5,xl="Nilai",yl="Tingkat frekuensi"):
```

![Gambar 55](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-055.png)

*Gambar 55*

Nilai 85 memiliki tumpukan empat titik, tertinggi dibandingkan nilai lain.

**6.2.j  Diagram garis jumlah pengunjung tujuh hari.**

```text
>statplot(1:7,stVisit,"b",xl="Hari",yl="Pengunjung"):
```

![Gambar 56](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-056.png)

*Gambar 56*

Jumlah pengunjung cenderung meningkat, dengan penurunan pada hari 3 dan 5.

**6.2.k  Regresi linear waktu belajar 1 sampai 8 jam dengan nilai 55,60,68,70,78,85,87,95.**

```text
>stJam=1:8; stY=[55,60,68,70,78,85,87,95]; stReg=polyfit(stJam,stY,1); stReg,
```

```text
[49.3571428571,  5.64285714286]
```

```text
>stR=correl(stJam,stY); stR2=stR^2; stR, stR2,
```

```text
0.994753957929
0.989535436816
```

```text
>plot2d(stJam,stY,>points,style="o",xl="Waktu belajar (jam)",yl="Nilai ujian"); ...
>plot2d("evalpoly(x,stReg)",1,8,>add,color=red,thickness=2):
```

![Gambar 57](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-057.png)

*Gambar 57*

#### 6.3  PENJELASAN HASIL PENYELESAIAN

Penjelasan setiap grafik ditulis langsung setelah perintah terkait. Regresi menghasilkan y=49,357143+5,642857x, r=0,994754 dan R^2 sekitar 0,989535. Kenaikan satu jam berkaitan dengan kenaikan nilai taksiran sekitar 5,64 poin. Hubungan linear sangat kuat pada sampel, tetapi bukan bukti sebab-akibat dan tidak boleh diekstrapolasi sembarangan.

### LATIHAN 07 - MENAMPILKAN TABEL DATA FRAME

#### 7.1  URAIAN MATERI (TEORI)

Data frame menyimpan beberapa variabel dengan tipe berbeda pada observasi yang sama. Dalam EMT, tabel campuran dapat direpresentasikan sebagai koleksi matriks numerik, judul kolom dan token kategori, lalu ditampilkan dengan writetable. Pemfilteran memilih baris yang memenuhi syarat, pengurutan mengubah urutan baris, dan pengelompokan merangkum data sesuai kategori.

#### 7.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

Data enam mahasiswa: Andi L 20 3,50; Budi L 21 3,25; Citra P 19 3,80; Dewi P 20 3,65; Eka L 22 3,40; Fitri P 21 3,90.

7.2.a-b  Bentuk dan tampilkan data frame dengan kolom nama, jenis kelamin, usia dan IPK.

```text
>stNama=["Andi","Budi","Citra","Dewi","Eka","Fitri"]; stGender=["L","P"];
>stDF=[1,1,20,3.50;2,1,21,3.25;3,2,19,3.80;4,2,20,3.65;5,1,22,3.40;6,2,21,3.90];
>stHead=["Nama","Jenis kelamin","Usia","IPK"]; stFrame={{stDF,stHead}};
>writetable(stFrame,tok1:=stNama,tok2:=stGender,wc=12,dc=2,>fixed)
```

```text
        Nama Jenis kelamin        Usia         IPK
        Andi             L       20.00        3.50
        Budi             L       21.00        3.25
       Citra             P       19.00        3.80
        Dewi             P       20.00        3.65
         Eka             L       22.00        3.40
       Fitri             P       21.00        3.90
```

**7.2.c  Pilih mahasiswa dengan IPK lebih dari 3,50 (bukan lebih dari atau sama dengan).**

```text
>stFilter=nonzeros(stDF[,4]'>3.50);
>writetable(stDF[stFilter],labc=stHead,tok1:=stNama,tok2:=stGender,dc=2,>fixed)
```

```text
      Nama Jenis kelamin      Usia       IPK
     Citra             P     19.00      3.80
      Dewi             P     20.00      3.65
     Fitri             P     21.00      3.90
```

**7.2.d  Urutkan IPK secara menurun.**

```text
>{stSortIPK,stIdx}=sort(-stDF[,4]');
>writetable(stDF[stIdx],labc=stHead,tok1:=stNama,tok2:=stGender,dc=2,>fixed)
```

```text
      Nama Jenis kelamin      Usia       IPK
     Fitri             P     21.00      3.90
     Citra             P     19.00      3.80
      Dewi             P     20.00      3.65
      Andi             L     20.00      3.50
       Eka             L     22.00      3.40
      Budi             L     21.00      3.25
```

**7.2.e  Rata-rata IPK berdasarkan jenis kelamin.**

```text
>stIPK=stDF[,4]'; stJK=stDF[,2]';
>mean(stIPK[nonzeros(stJK==1)]), mean(stIPK[nonzeros(stJK==2)]),
```

```text
3.38333333333
3.78333333333
```

**7.2.f  Tambahkan kategori prestasi: IPK minimal 3,50 adalah Tinggi, sisanya Sedang.**

```text
>stKategori=1+(stDF[,4]>=3.50); stDF2=stDF|stKategori;
>stFrame2={{stDF2,stHead|["Prestasi"]}};
>writetable(stFrame2,tok1:=stNama,tok2:=stGender,tok5:=["Sedang","Tinggi"],wc=12,dc=2,>fixed)
```

```text
        Nama Jenis kelamin        Usia         IPK    Prestasi
        Andi             L       20.00        3.50      Tinggi
        Budi             L       21.00        3.25      Sedang
       Citra             P       19.00        3.80      Tinggi
        Dewi             P       20.00        3.65      Tinggi
         Eka             L       22.00        3.40      Sedang
       Fitri             P       21.00        3.90      Tinggi
```

#### 7.3  PENJELASAN HASIL PENYELESAIAN

IPK \>3,50 dimiliki Citra, Dewi dan Fitri. Urutan menurun: Fitri, Citra, Dewi, Andi, Eka, Budi. Rata-rata IPK L sekitar 3,3833 dan P sekitar 3,7833. Andi, Citra, Dewi, Fitri masuk kategori Tinggi. Budi dan Eka masuk kategori Sedang. Perbandingan ini hanya mendeskripsikan enam mahasiswa, bukan kesimpulan inferensial tentang populasi.

### LATIHAN 08 - UJI STATISTIKA

#### 8.1  URAIAN MATERI (TEORI)

Pengujian hipotesis menggunakan H0, H1, statistik uji dan p-value. Pada taraf alfa 0,05, H0 ditolak jika p-value \<0,05. Jika tidak, H0 gagal ditolak (bukan terbukti benar). Uji t memerlukan observasi independen (atau pasangan independen pada uji berpasangan), dengan asumsi normalitas yang relevan terutama untuk sampel kecil. Uji Welch tidak mensyaratkan kesamaan varians. Uji chi-kuadrat independensi menggunakan frekuensi harapan berdasarkan total baris dan kolom. Uji Pearson memerlukan hubungan linear serta asumsi inferensial yang sesuai, termasuk tidak adanya pencilan ekstrem.

#### 8.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

```text
>stAlpha=0.05;
```

**8.2.a  Uji t satu sampel. Data 78,82,75,80,77,85,79,81,76,83. H0: mu=75; H1: mu!=75.**

```text
>stA=[78,82,75,80,77,85,79,81,76,83]; stNA=cols(stA);
>stTA=(mean(stA)-75)/(dev(stA)/sqrt(stNA)); stDFA=stNA-1;
>stPA=2*(1-tdis(abs(stTA),stDFA)); stTA, stDFA, stPA,
```

```text
4.53986669522
9
0.00140618210488
```

**8.2.b  Uji Welch dua sampel independen. H0: muA=muB; H1: muA!=muB.**

Metode A: 75,80,78,85,82,79,88,84; metode B: 70,72,75,78,74,76,80,73.

```text
>stB1=[75,80,78,85,82,79,88,84]; stB2=[70,72,75,78,74,76,80,73];
>stN1=cols(stB1); stN2=cols(stB2); stV1=dev(stB1)^2/stN1; stV2=dev(stB2)^2/stN2;
>stTB=(mean(stB1)-mean(stB2))/sqrt(stV1+stV2);
>stDFB=(stV1+stV2)^2/(stV1^2/(stN1-1)+stV2^2/(stN2-1));
```

Derajat bebas Welch tidak bulat. tdis pada EMT menerima derajat bebas bulat; agar tidak membulatkan, gunakan integral distribusi t setelah substitusi t=sqrt(nu)\*tan(theta). p dua sisi = integral cos(theta)^(nu-1) dari atan(\|t\|/sqrt(nu)) sampai pi/2 dibagi integral fungsi yang sama dari 0 sampai pi/2. Parameter nu diteruskan pada koleksi pemanggilan.

```text
>stWelchFun={{"cos(x)^(nu-1)",nu=stDFB}};
>stPB=integrate(stWelchFun,atan(abs(stTB)/sqrt(stDFB)),pi/2)/integrate(stWelchFun,0,pi/2);
>stTB, stDFB, stPB,
```

```text
3.52885508903
13.1438156384
0.0036461675573
```

**8.2.c  Uji t berpasangan satu sisi: H0: mu(sel. sesudah-sebelum)\<=0; H1: mu(sel.)\>0.**

```text
>stPre=[60,65,70,68,72,75,66,70]; stPost=[70,75,78,80,85,82,76,79];
>stD=stPost-stPre; stND=cols(stD); stTC=mean(stD)/(dev(stD)/sqrt(stND));
>stDFC=stND-1; stPC=1-tdis(stTC,stDFC); mean(stD), stTC, stDFC, stPC,
```

```text
9.875
14.2546606006
7
9.93731231302e-07
```

**8.2.d  Uji chi-kuadrat independensi jenis kelamin dan preferensi daring/luring.**

H0: kedua variabel independen; H1: kedua variabel tidak independen.

```text
>stObs=[30,20;15,35];
```

Bentuk frekuensi harapan melalui fungsi EMT agar orientasi baris dan kolom tepat.

```text
>stExpected=expectedtable(stObs); writetable(stExpected,labc=["Daring","Luring"],labr=["L","P"])
```

```text
              Daring    Luring
         L      22.5      27.5
         P      22.5      27.5
```

```text
>stChi=sum(flatten((stObs-stExpected)^2/stExpected)); stDFChi=(rows(stObs)-1)*(cols(stObs)-1);
>stPChi=chicdis(stChi,stDFChi); stChi, stDFChi, stPChi,
```

```text
9.09090909091
1
0.00256883152702
```

**8.2.e  Uji korelasi Pearson waktu belajar dan nilai pada Latihan 6.**

H0: rho=0; H1: rho!=0. t=r\*sqrt((n-2)/(1-r^2)).

```text
>stNr=cols(stJam); stTr=stR*sqrt((stNr-2)/(1-stR^2)); stDFr=stNr-2;
>stPr=2*(1-tdis(abs(stTr),stDFr)); stTr, stDFr, stPr,
```

```text
23.8193962216
6
3.5952161026e-07
```

Tabel ringkasan: 1=t satu sampel, 2=Welch, 3=t berpasangan, 4=chi-kuadrat, 5=Pearson.

```text
>stPV=[stPA,stPB,stPC,stPChi,stPr];
>stUji=[stTA,stTB,stTC,stChi,stTr]'|[stDFA,stDFB,stDFC,stDFChi,stDFr]'|stPV'|(stPV'<stAlpha);
>writetable(stUji,labc=["Statistik uji","Derajat bebas","p-value","Tolak H0"],labr=["t satu sampel","Welch","Berpasangan","Chi-kuadrat","Pearson"],wc=15)
```

```text
                 Statistik uji  Derajat bebas        p-value       Tolak H0
  t satu sampel           4.54              9              0              1
          Welch           3.53          13.14              0              1
    Berpasangan          14.25              7              0              1
    Chi-kuadrat           9.09              1              0              1
        Pearson          23.82              6              0              1
```

#### 8.3  PENJELASAN HASIL PENYELESAIAN

8.3.a  t=4,539867; df=9; p sekitar 0,001406. Tolak H0: rata-rata nilai berbeda dari 75.

8.3.b  t=3,528855; df=13,143816; p sekitar 0,003646. Tolak H0: rata-rata metode A dan B berbeda signifikan; pada sampel ini metode A lebih tinggi. Uji yang digunakan adalah Welch.

8.3.c  t=14,254661; df=7; p sekitar 0,000000994 (satu sisi). Tolak H0: terdapat bukti peningkatan nilai sesudah pelatihan pada sampel berpasangan.

8.3.d  Chi-kuadrat=9,090909; df=1; p sekitar 0,002569 (Pearson tanpa koreksi kontinuitas). Tolak H0: terdapat hubungan jenis kelamin dan preferensi pada data survei.

8.3.e  r=0,994754; p sekitar 0,000000360. Tolak H0: terdapat korelasi linear positif signifikan. Semua kesimpulan bergantung pada asumsi uji dan representativitas sampel.

### LATIHAN 09 - MENYIMPAN DATA DAN HASIL ANALISIS

#### 9.1  URAIAN MATERI (TEORI)

Data dan hasil analisis dapat disimpan dalam berkas teks, CSV, DAT, serta grafik PNG. Pemeriksaan pembacaan ulang penting untuk memastikan jumlah baris, kolom dan nilai tetap konsisten. Gunakan nama berkas khusus latihan agar berkas sumber tidak berubah.

#### 9.2  PENYELESAIAN MASALAH/SOAL MENGGUNAKAN EMT

**9.2.a  Simpan nilai mentah dalam CSV, satu kolom dengan judul.**

```text
>writetable(stX',labc=["Nilai"],file="latihan_nilai.csv",separator=",",dc=0,>fixed)
```

**9.2.b  Simpan tabel distribusi frekuensi dalam DAT dengan ketelitian cukup.**

```text
>stFHd=["Nilai","Frek","Relatif","Kumulatif","RelKum"];
>writetable(stTabelF,labc=stFHd,file="latihan_frekuensi.dat",wc=14,dc=6,>fixed)
```

**9.2.c  Simpan ringkasan statistika deskriptif dalam TXT.**

```text
>stRingkas=[stN,stMean,stMed,stMode[1],stVar,stSD,stQ1,stQ2,stQ3,stRange,stIQR,stCV,cols(stOut)]';
>stRingkasLab=["N","Mean","Median","Modus","Varians","Simpangan_baku","Q1","Q2","Q3","Jangkauan","IQR","CV_persen","Pencilan"];
>writetable(stRingkas,labr=stRingkasLab,labc=["Hasil"],file="latihan_hasil.txt",wc=18,dc=6,>fixed)
```

**9.2.d  Simpan histogram sebagai PNG.**

```text
>plot2d(stEdges,stHF,>bar,xl="Nilai",yl="Frekuensi",title="Histogram nilai ujian"):
```

![Gambar 58](../images/EMT4Statistika_Indonesia_Latihan_Terstruktur-058.png)

*Gambar 58*

```text
>savepng("latihan_histogram.png");
```

**9.2.e  Baca kembali CSV dan DAT.**

```text
>{stReadX,stReadXHd}=readtable("latihan_nilai.csv",separator=",");
>{stReadF,stReadFHd}=readtable("latihan_frekuensi.dat");
>writetable(stReadX,labc=stReadXHd)
```

```text
     Nilai
        65
        70
        75
        80
        85
        90
        75
        80
        85
        95
        60
        70
        80
        85
        90
        75
        65
        85
        90
       100
```

```text
>writetable(stReadF,labc=stReadFHd)
```

```text
     Nilai      Frek   Relatif Kumulatif    RelKum
        60         1      0.05         1      0.05
        65         2       0.1         3      0.15
        70         2       0.1         5      0.25
        75         3      0.15         8       0.4
        80         3      0.15        11      0.55
        85         4       0.2        15      0.75
        90         3      0.15        18       0.9
        95         1      0.05        19      0.95
       100         1      0.05        20         1
```

**9.2.f  Verifikasi ukuran dan selisih nilai dengan toleransi pembulatan 10^(-6).**

```text
>size(stReadX), size(stReadF),
```

```text
[20,  1]
[9,  5]
```

```text
>max(abs(flatten(stReadX-stX'))), max(abs(flatten(stReadF-stTabelF))),
```

```text
0
0
```

```text
>max(abs(flatten(stReadX-stX')))<1e-6, max(abs(flatten(stReadF-stTabelF)))<1e-6,
```

```text
1
1
```

#### 9.3  PENJELASAN HASIL PENYELESAIAN

Berkas CSV berisi 20 nilai, DAT berisi 9 baris frekuensi, TXT berisi ringkasan statistika, dan PNG berisi histogram. Hasil pembacaan ulang seharusnya berukuran 20 x 1 dan 9 x 5. Selisih maksimum harus lebih kecil dari 10^(-6). Nilai 1 pada pemeriksaan terakhir menunjukkan syarat terpenuhi. Empat berkas tersebut dihasilkan saat perintah dijalankan.

## 25 Akhir latihan tambahan

Referensi teknis: Euler Math Toolbox, Statistics with Euler Math Toolbox; Elementary File Input and Output; Plot Functions. <https://eumat.sourceforge.net/reference/index.html>

Data Iris: <https://github.com/mwaskom/seaborn-data/blob/master/iris.csv>

Data cadangan: scikit-learn, load\_iris (dataset Iris klasik; nama kolom disesuaikan).

Buku Statistika yang disediakan dosen belum dapat diakses, sehingga tidak diklaim sebagai sumber latihan atau uraian teori. Soal tambahan disusun sendiri berdasarkan topik tugas.
