<h1 align="center">Menggambar Grafik 2D dengan EMT</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

```text
>maximamode off
```

```text
Maxima mode is off
```

Notebook ini menjelaskan tentang cara menggambar berbagaikurva dan grafik 2D dengan software EMT. EMT menyediakan fungsi plot2d() untuk menggambar berbagai kurva dan grafik dua dimensi (2D). Catatan teknis: versi koreksi statis. Referensi gambar lama tidak disertakan karena berkas gambar Plot2D tidak tersedia; jalankan ulang perintah untuk menghasilkan gambar baru. Contoh interaktif dan animasi tetap dipertahankan; tekan Enter atau tombol yang diminta untuk melanjutkan.

## 1 Grafik Dasar

Terdapat fungsi-fungsi dasar untuk menggambar grafik. Koordinat layar selalu berkisar dari 0 hingga 1024 pada setiap sumbu, baik layar berbentuk persegi maupun tidak. Koordinat grafik dapat ditentukan dengan setplot(). Pemetaan antarkoordinat bergantung pada jendela grafik saat ini. Sebagai contoh, shrinkwindow() secara bawaan menyediakan ruang untuk label sumbu dan judul grafik.

Pada contoh ini, kita menggambar sejumlah garis acak dengan berbagai warna. Untuk rincian fungsi-fungsi tersebut, pelajari fungsi inti EMT.

```text
>clg; // bersihkan layar
>window(0,0,1024,1024); // gunakan seluruh jendela
>setplot(0,1,0,1); // atur koordinat grafik
>hold on; // mulai mode penimpaan grafik
>n=100; X=random(n,2); Y=random(n,2);  // hasilkan titik acak
>colors=rgb(random(n),random(n),random(n)); // hasilkan warna acak
>loop 1 to n; color(colors[#]); plot(X[#],Y[#]); end; // gambar grafik
>hold off; // akhiri mode penimpaan grafik
>insimg; // sisipkan ke notebook
```

![Gambar 1](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-001.png)

*Gambar 1*

```text
>reset;
```

Grafik perlu dipertahankan karena perintah plot() akan menghapus isi jendela grafik.

Untuk mengembalikan semua pengaturan, gunakan reset().

Untuk menampilkan gambar hasil plot di layar notebook, perintah plot2d() dapat diakhiri dengan titik dua (:). Cara lain adalah perintah plot2d() diakhiri dengan titik koma (;), kemudian menggunakan perintah insimg() untuk menampilkan gambar hasil plot.

Pada contoh lain, kita menggambar grafik sisipan di dalam grafik lain dengan mendefinisikan jendela grafik yang lebih kecil. Jendela ini tidak menyediakan ruang bagi label sumbu di luar jendela grafik, sehingga margin perlu ditambahkan sesuai kebutuhan. Simpan dan pulihkan jendela penuh, serta pertahankan grafik saat menggambar sisipan.

```text
>plot2d("x^3-x");
>xw=200; yw=100; ww=300; hw=300;
>ow=window();
>window(xw,yw,xw+ww,yw+hw);
>hold on;
>barclear(xw-50,yw-10,ww+60,ww+60);
>plot2d("x^4-x",grid=6):
```

![Gambar 2](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-002.png)

*Gambar 2*

```text
>hold off;
>window(ow);
```

Grafik dengan beberapa panel dapat dibuat dengan cara serupa, menggunakan fungsi figure().

### Rasio Aspek Grafik

Secara bawaan, jendela grafik berbentuk persegi. Hal ini dapat diubah dengan aspect(). Jangan lupa mengembalikan rasio aspek setelahnya. Pengaturan bawaan juga dapat diubah melalui menu "Set Aspect" menjadi rasio tertentu atau ukuran jendela grafik saat ini.

Rasio aspek juga dapat diubah untuk satu grafik. Ukuran daerah grafik dan jendelanya disesuaikan agar label memiliki ruang yang cukup.

```text
>aspect(2); // rasio panjang dan lebar 2:1
>plot2d(["sin(x)","cos(x)"],0,2pi):
```

![Gambar 3](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-003.png)

*Gambar 3*

```text
>aspect();
>reset;
```

Fungsi reset() mengembalikan pengaturan bawaan grafik, termasuk rasio aspek.

## 2 Grafik 2D dalam Euler

Euler Math Toolbox menyediakan grafik 2D untuk data dan fungsi. Fungsi plot2d() dapat menggambar fungsi maupun data.

Grafik juga dapat dibuat dalam Maxima dengan Gnuplot atau dalam Python dengan Matplotlib.

Euler dapat menggambar grafik 2D berupa

- ekspresi
- fungsi, variabel, atau kurva parametrik,
- vektor nilai x dan y,
- kumpulan titik pada bidang,
- kurva implisit dengan garis level atau daerah level,
- fungsi kompleks.

Format grafik mencakup berbagai jenis garis dan titik, grafik batang, serta grafik berarsir.

## 3 Plot Ekspresi atau Variabel

Satu ekspresi dalam x (misalnya "4\*x^2") atau nama fungsi (misalnya "f") menghasilkan grafik fungsi tersebut.

Berikut contoh dasar yang menggunakan rentang bawaan dan menyesuaikan rentang y agar grafik fungsi dapat ditampilkan.

Catatan: Jika baris perintah diakhiri tanda titik dua (:), grafik akan disisipkan ke jendela teks. Jika tidak, tekan TAB untuk melihat grafik apabila jendela grafik tertutup.

```text
>plot2d("x^2"):
```

![Gambar 4](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-004.png)

*Gambar 4*

```text
>aspect(1.5); plot2d("x^3-x"):
```

![Gambar 5](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-005.png)

*Gambar 5*

```text
>a:=5.6; plot2d("exp(-a*x^2)/a"); insimg(30); // menampilkan gambar hasil plot setinggi 30 baris
```

![Gambar 6](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-006.png)

*Gambar 6*

Dari beberapa contoh sebelumnya Anda dapat melihat bahwa aslinya gambar plot menggunakan sumbu X dengan rentang nilai dari -2 sampai dengan 2. Untuk mengubah rentang nilai X dan Y, Anda dapat menambahkan nilai-nilai batas X (dan Y) di belakang ekspresi yang digambar.

Rentang grafik diatur dengan parameter berikut.

- a,b: rentang x (bawaan -2,2)
- c,d: rentang y (bawaan: disesuaikan dengan nilai fungsi)
- r: alternatif berupa jari-jari di sekitar pusat grafik
- cx,cy: koordinat pusat grafik (bawaan 0,0)

```text
>plot2d("x^3-x",-1,2):
```

![Gambar 7](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-007.png)

*Gambar 7*

```text
>plot2d("sin(x)",-2*pi,2*pi): // plot sin(x) pada interval [-2pi, 2pi]
```

![Gambar 8](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-008.png)

*Gambar 8*

```text
>plot2d("cos(x)","sin(3*x)",xmin=0,xmax=2pi):
```

![Gambar 9](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-009.png)

*Gambar 9*

Sebagai alternatif tanda titik dua, perintah insimg(lines) menyisipkan grafik dengan tinggi sejumlah baris teks tertentu.

Pada pengaturan, grafik dapat ditampilkan

- di jendela terpisah yang dapat diubah ukurannya,
- di jendela notebook.

Format lain dapat diperoleh dengan perintah grafik tertentu.

Tekan tombol TAB untuk melihat grafik apabila tersembunyi.

Untuk membagi jendela menjadi beberapa grafik, gunakan figure(). Pada contoh ini, x^1 hingga x^4 digambar dalam empat bagian jendela. figure(0) mengembalikan jendela bawaan.

```text
>reset;
>figure(2,2); ...
>for n=1 to 4; figure(n); plot2d("x^"+n); end; ...
>figure(0):
```

![Gambar 10](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-010.png)

*Gambar 10*

Pada plot2d(), berbagai format kisi tersedia melalui grid=x. Sebagai gambaran, berbagai format kisi ditampilkan dalam satu gambar (lihat penjelasan figure()). Format grid=0 tidak disertakan karena tidak menampilkan kisi maupun bingkai.

```text
>figure(3,3); ...
>for k=1:9; figure(k); plot2d("x^3-x",-2,1,grid=k); end; ...
>figure(0):
```

![Gambar 11](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-011.png)

*Gambar 11*

Jika argumen plot2d() berupa ekspresi yang diikuti empat bilangan, bilangan tersebut menentukan rentang x dan y grafik.

Sebagai alternatif, a, b, c, dan d dapat diberikan sebagai parameter bernama seperti a=... dan seterusnya.

Pada contoh berikut, format kisi diubah, label ditambahkan, dan label sumbu y dibuat vertikal.

```text
>aspect(1.5); plot2d("sin(x)",0,2pi,-1.2,1.2,grid=3,xl="x",yl="sin(x)"):
```

![Gambar 12](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-012.png)

*Gambar 12*

```text
>plot2d("sin(x)+cos(2*x)",0,4pi):
```

![Gambar 13](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-013.png)

*Gambar 13*

Gambar yang disisipkan ke jendela teks disimpan dalam direktori yang sama dengan notebook, secara bawaan di subdirektori "images". Gambar tersebut juga digunakan ketika mengekspor HTML.

Pilih gambar dan salin ke papan klip dengan Ctrl-C. Grafik saat ini juga dapat diekspor melalui fungsi pada menu File.

Fungsi atau ekspresi pada plot2d dievaluasi secara adaptif. Untuk mempercepat proses, nonaktifkan evaluasi adaptif dengan \<adaptive dan tentukan jumlah subinterval melalui n=... Hal ini biasanya hanya diperlukan pada kasus tertentu.

```text
>plot2d("sign(x)*exp(-x^2)",-1,1,<adaptive,n=10000):
```

![Gambar 14](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-014.png)

*Gambar 14*

Catatan teknis: contoh ini sengaja menguji penanganan domain oleh plot2d.

```text
>plot2d("x^x",r=1.2,cx=1,cy=1):
```

![Gambar 15](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-015.png)

*Gambar 15*

Perhatikan bahwa dalam konteks grafik real ini, x^x tidak terdefinisi untuk x\<=0. Fungsi plot2d menangani kondisi ini dan mulai menggambar ketika fungsi terdefinisi. Hal ini berlaku pada fungsi yang menghasilkan NAN di luar domainnya.

```text
>plot2d("log(x)",-0.1,2):
```

![Gambar 16](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-016.png)

*Gambar 16*

Parameter square=true (atau \>square) menentukan rentang y secara otomatis agar jendela grafik memiliki skala persegi. Secara bawaan, Euler menggunakan ruang berbentuk persegi di dalam jendela grafik.

```text
>plot2d("x^3-x",>square):
```

![Gambar 17](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-017.png)

*Gambar 17*

```text
>plot2d(''integrate("sin(x)*exp(-x^2)",0,x)'',0,2): // gambar grafik integral
```

![Gambar 18](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-018.png)

*Gambar 18*

Jika label sumbu y memerlukan ruang tambahan, panggil shrinkwindow() dengan parameter smaller, atau berikan nilai positif pada "smaller" dalam plot2d().

```text
>plot2d("gamma(x)",1,10,yl="y-values",smaller=6,<vertical):
```

![Gambar 19](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-019.png)

*Gambar 19*

Ekspresi simbolik juga dapat digunakan karena disimpan sebagai ekspresi string sederhana.

```text
>x=linspace(0,2pi,1000); plot2d(sin(5x),cos(7x)):
```

![Gambar 20](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-020.png)

*Gambar 20*

Catatan teknis: bersihkan nilai simbolik sebelum mendefinisikan ekspresi baru.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,a);
>maximamode off
```

```text
Maxima mode is off
```

```text
>a:=5.6; expr &= exp(-a*x^2)/a; // definisikan ekspresi
>plot2d(expr,-2,2): // gambar dari -2 hingga 2
```

![Gambar 21](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-021.png)

*Gambar 21*

```text
>plot2d(expr,r=1,thickness=2): // gambar dalam persegi di sekitar (0,0)
```

![Gambar 22](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-022.png)

*Gambar 22*

```text
>plot2d(&diff(expr,x),>add,style="--",color=red): // tambahkan grafik lain
```

![Gambar 23](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-023.png)

*Gambar 23*

```text
>plot2d(&diff(expr,x,2),a=-2,b=2,c=-2,d=1): // gambar dalam persegi panjang
```

![Gambar 24](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-024.png)

*Gambar 24*

```text
>plot2d(&diff(expr,x),a=-2,b=2,>square): // pertahankan skala grafik persegi
```

![Gambar 25](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-025.png)

*Gambar 25*

```text
>plot2d("x^2",0,1,steps=1,color=red,n=10):
```

![Gambar 26](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-026.png)

*Gambar 26*

```text
>plot2d("x^2",>add,steps=2,color=blue,n=10):
```

![Gambar 27](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-027.png)

*Gambar 27*

## 4 Fungsi Satu Parameter

Fungsi utama untuk menggambar grafik pada bidang adalah plot2d(). Fungsi ini diimplementasikan dalam bahasa Euler di berkas "plot.e", yang dimuat saat program dimulai.

Berikut beberapa contoh penggunaan fungsi. Sebagaimana lazimnya di EMT, fungsi yang menerima fungsi atau ekspresi lain dapat diberi parameter tambahan selain x yang bukan variabel global, melalui parameter setelah titik koma atau koleksi pemanggilan (call collection).

```text
>function f(x,a) := x^2/a+a*x^2-x; // definisikan fungsi
>a=0.3; plot2d("f",0,1;a): // gambar untuk a=0.3
```

![Gambar 28](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-028.png)

*Gambar 28*

```text
>plot2d("f",0,1;0.4): // gambar untuk a=0.4
```

![Gambar 29](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-029.png)

*Gambar 29*

```text
>plot2d({{"f",0.2}},0,1): // gambar untuk a=0.2
```

![Gambar 30](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-030.png)

*Gambar 30*

```text
>plot2d({{"f(x,b)",b=0.1}},0,1): // gambar untuk a=0.1
```

![Gambar 31](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-031.png)

*Gambar 31*

```text
>function f(x) := x^3-x; ...
>plot2d("f",r=1):
```

![Gambar 32](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-032.png)

*Gambar 32*

Berikut ringkasan bentuk fungsi yang diterima.

- ekspresi atau ekspresi simbolik dalam x
- fungsi atau fungsi simbolik melalui nama seperti "f"
- fungsi simbolik langsung melalui nama f

Fungsi plot2d() juga menerima fungsi simbolik. Untuk fungsi simbolik, nama fungsi saja sudah cukup.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>maximamode off
```

```text
Maxima mode is off
```

```text
>function f(x) &= diff(x^x,x)
```

```text
                            x
                           x  (log(x) + 1)
```

Catatan teknis: turunan x^x memuat log(x), sehingga digunakan interval positif.

```text
>plot2d(f,0.01,2):
```

![Gambar 33](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-033.png)

*Gambar 33*

Untuk ekspresi atau ekspresi simbolik, nama variabel saja sudah cukup untuk menggambarnya.

```text
>expr &= sin(x)*exp(-x)
```

```text
                              - x
                             E    sin(x)
```

```text
>plot2d(expr,0,3pi):
```

![Gambar 34](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-034.png)

*Gambar 34*

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x);
>function f(x) &= x^x;
>plot2d(f,a=0.01,b=2,c=0,d=2,color=blue,thickness=2);
>plot2d(&diff(f(x),x),>add,color=red,style="-.-"):
```

![Gambar 35](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-035.png)

*Gambar 35*

Terdapat berbagai pilihan format garis.

- style="...". Pilih dari "-", "--", "-.", ".", ".-.", "-.-".
- color: lihat pilihan warna di bawah.
- thickness: nilai bawaan adalah 1.

Warna dapat dipilih dari warna bawaan atau dinyatakan sebagai warna RGB.

- 0..15: indeks warna bawaan.
- konstanta warna: white, black, red, green, blue, cyan, olive, lightgray, gray, darkgray, orange, lightgreen, turquoise, lightblue, lightorange, yellow
- rgb(red,green,blue): parameternya adalah bilangan real dalam \[0,1\].

```text
>plot2d("exp(-x^2)",r=2,color=red,thickness=3,style="--"):
```

![Gambar 36](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-036.png)

*Gambar 36*

Berikut tampilan warna bawaan EMT.

```text
>aspect(2); columnsplot(ones(1,16),lab=0:15,grid=0,color=0:15):
```

![Gambar 37](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-037.png)

*Gambar 37*

Namun, warna lain juga dapat digunakan.

```text
>columnsplot(ones(1,16),grid=0,color=rgb(0,0,linspace(0,1,15))):
```

![Gambar 38](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-038.png)

*Gambar 38*

## 5 Menggambar Beberapa Kurva pada bidang koordinat yang sama

Beberapa fungsi dapat digambar dalam satu jendela dengan berbagai cara. Salah satunya menggunakan \>add pada setiap pemanggilan plot2d setelah pemanggilan pertama. Fitur ini telah digunakan pada contoh sebelumnya.

```text
>aspect(); plot2d("cos(x)",r=2,grid=6); plot2d("x",style=".",>add):
```

![Gambar 39](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-039.png)

*Gambar 39*

```text
>aspect(1.5); plot2d("sin(x)",0,2pi); plot2d("cos(x)",color=blue,style="--",>add):
```

![Gambar 40](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-040.png)

*Gambar 40*

Salah satu kegunaan \>add adalah untuk menambahkan titik pada kurva.

```text
>plot2d("sin(x)",0,pi); plot2d(2,sin(2),>points,>add):
```

![Gambar 41](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-041.png)

*Gambar 41*

Tambahkan titik potong beserta labelnya (posisi "cl" berarti tengah kiri), kemudian sisipkan hasil ke notebook. Tambahkan pula judul grafik.

```text
>plot2d(["cos(x)","x"],r=1.1,cx=0.5,cy=0.5, ...
>  color=[black,blue],style=["-","."], ...
>  grid=1);
>x0=solve("cos(x)-x",1);  ...
>  plot2d(x0,x0,>points,>add,title="Intersection Demo");  ...
>  label("cos(x) = x",x0,x0,pos="cl",offset=20):
```

![Gambar 42](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-042.png)

*Gambar 42*

Pada demonstrasi berikut, kita menggambar fungsi sinc(x)=sin(x)/x serta ekspansi Taylor hingga orde 8 dan 16. Ekspansi tersebut dihitung dengan Maxima melalui ekspresi simbolik. Grafik dibuat melalui perintah beberapa baris dengan tiga pemanggilan plot2d(). Pemanggilan kedua dan ketiga menggunakan \>add sehingga menggunakan rentang sebelumnya.

Tambahkan kotak keterangan untuk menjelaskan fungsi-fungsi tersebut. Catatan teknis: tampilkan polinom Taylor secara simbolik tanpa memerlukan LaTeX.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>taylor(sin(x)/x,x,0,4)
```

```text
                              2    4
                             x    x
      /T/                1 - -- + --- + . . .
                             6    120
```

$$
\frac{x^4}{120}-\frac{x^2}{6}+1
$$

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("sinc(x)",0,4pi,color=green,thickness=2); ...
>  plot2d(&taylor(sin(x)/x,x,0,8),>add,color=blue,style="--"); ...
>  plot2d(&taylor(sin(x)/x,x,0,16),>add,color=red,style="-.-"); ...
>  labelbox(["sinc","T8","T16"],styles=["-","--","-.-"], ...
>    colors=[green,blue,red]):
```

![Gambar 43](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-043.png)

*Gambar 43*

Pada contoh berikut, kita membentuk polinomial Bernstein.

$$
B_i(x) = \binom{n}{i} x^i (1-x)^{n-i}
$$

```text
>plot2d("(1-x)^10",0,1); // gambar fungsi pertama
>for i=1 to 10; plot2d("bin(10,i)*x^i*(1-x)^(10-i)",>add); end;
>insimg;
```

![Gambar 44](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-044.png)

*Gambar 44*

Metode kedua menggunakan sepasang matriks nilai x dan nilai y berukuran sama.

Bentuk matriks nilai dengan satu polinomial Bernstein pada setiap baris. Untuk itu, gunakan vektor kolom i. Pelajari pengantar bahasa matriks untuk rincian lebih lanjut.

```text
>x=linspace(0,1,500);
>n=10; k=(0:n)'; // n adalah skalar, k adalah vektor kolom
>y=bin(n,k)*x^k*(1-x)^(n-k); // y merupakan matriks
>plot2d(x,y):
```

![Gambar 45](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-045.png)

*Gambar 45*

Perhatikan bahwa parameter color dapat berupa vektor. Setiap warna digunakan untuk setiap baris matriks.

```text
>x=linspace(0,1,200); y=x^(1:10)'; plot2d(x,y,color=1:10):
```

![Gambar 46](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-046.png)

*Gambar 46*

Metode lain menggunakan vektor ekspresi (string). Vektor warna, format garis, dan ketebalan yang sama panjangnya juga dapat digunakan.

```text
>plot2d(["sin(x)","cos(x)"],0,2pi,color=4:5): 
```

![Gambar 47](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-047.png)

*Gambar 47*

```text
>plot2d(["sin(x)","cos(x)"],0,2pi): // gambar vektor ekspresi
```

![Gambar 48](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-048.png)

*Gambar 48*

Vektor tersebut dapat diperoleh dari Maxima dengan makelist() dan mxm2str().

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,i);
>maximamode off
```

```text
Maxima mode is off
```

```text
>v &= makelist(binomial(10,i)*x^i*(1-x)^(10-i),i,0,10) // buat daftar
```

```text
               10            9              8  2             7  3
       [(1 - x)  , 10 (1 - x)  x, 45 (1 - x)  x , 120 (1 - x)  x , 
           6  4             5  5             4  6             3  7
210 (1 - x)  x , 252 (1 - x)  x , 210 (1 - x)  x , 120 (1 - x)  x , 
          2  8              9   10
45 (1 - x)  x , 10 (1 - x) x , x  ]
```

```text
>mxm2str(v) // peroleh vektor string dari vektor simbolik
```

```text
(1-x)^10
10*(1-x)^9*x
45*(1-x)^8*x^2
120*(1-x)^7*x^3
210*(1-x)^6*x^4
252*(1-x)^5*x^5
210*(1-x)^4*x^6
120*(1-x)^3*x^7
45*(1-x)^2*x^8
10*(1-x)*x^9
x^10
```

```text
>plot2d(mxm2str(v),0,1): // gambar fungsi-fungsi
```

![Gambar 49](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-049.png)

*Gambar 49*

Alternatif lain adalah menggunakan bahasa matriks Euler.

Jika suatu ekspresi menghasilkan matriks fungsi dengan satu fungsi pada setiap baris, semua fungsi tersebut digambar dalam satu grafik.

Gunakan vektor parameter berbentuk vektor kolom. Jika vektor warna ditambahkan, warnanya digunakan untuk setiap baris grafik.

```text
>n=(1:10)'; plot2d("x^n",0,1,color=1:10):
```

![Gambar 50](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-050.png)

*Gambar 50*

Ekspresi dan fungsi satu baris dapat mengakses variabel global.

Jika variabel global tidak dapat digunakan, gunakan fungsi dengan parameter tambahan, lalu berikan parameter tersebut setelah titik koma.

Pastikan semua parameter bernama ditempatkan pada akhir perintah plot2d. Pada contoh ini, a=5 diteruskan ke fungsi f yang digambar dari -10 hingga 10.

```text
>function f(x,a) := 1/a*exp(-x^2/a); ...
>plot2d("f",-10,10;5,thickness=2,title="a=5"):
```

![Gambar 51](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-051.png)

*Gambar 51*

Sebagai alternatif, gunakan koleksi yang berisi nama fungsi dan semua parameter tambahan. Daftar khusus ini disebut koleksi pemanggilan (call collection), dan merupakan cara yang dianjurkan untuk meneruskan argumen ke fungsi yang menjadi argumen fungsi lain.

Pada contoh berikut, gunakan perulangan untuk menggambar beberapa fungsi (lihat tutorial pemrograman tentang perulangan).

```text
>plot2d({{"f",1}},-10,10); ...
>for a=2:10; plot2d({{"f",a}},>add); end:
```

![Gambar 52](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-052.png)

*Gambar 52*

Hasil yang sama dapat diperoleh dengan bahasa matriks EMT. Setiap baris matriks f(x,a) merupakan satu fungsi. Warna juga dapat diatur untuk setiap baris matriks. Klik dua kali fungsi getspectral() untuk melihat penjelasannya.

```text
>x=-10:0.01:10; a=(1:10)'; plot2d(x,f(x,a),color=getspectral(a/10)):
```

![Gambar 53](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-053.png)

*Gambar 53*

### Label Teks

Elemen pelengkap grafik yang sederhana dapat berupa

- judul dengan title="..."
- label sumbu x dan y dengan xl="...", yl="..."
- label teks lain dengan label("...",x,y)

Perintah label menempatkan teks pada grafik saat ini di koordinat (x,y). Posisi relatif label dapat diberikan sebagai argumen.

```text
>plot2d("x^3-x",-1,2,title="y=x^3-x",yl="y",xl="x"):
```

![Gambar 54](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-054.png)

*Gambar 54*

```text
>expr := "log(x)/x"; ...
>  plot2d(expr,0.5,5,title="y="+expr,xl="x",yl="y"); ...
>  label("(1,0)",1,0); label("Max",E,expr(E),pos="lc"):
```

![Gambar 55](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-055.png)

*Gambar 55*

Fungsi labelbox() menampilkan fungsi dan teks keterangan. Fungsi ini menerima vektor string dan warna, masing-masing satu elemen untuk setiap fungsi.

```text
>function f(x) &= x^2*exp(-x^2);  ...
>plot2d(&f(x),a=-3,b=3,c=-1,d=1);  ...
>plot2d(&diff(f(x),x),>add,color=blue,style="--"); ...
>labelbox(["function","derivative"],styles=["-","--"], ...
>   colors=[black,blue],w=0.4):
```

![Gambar 56](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-056.png)

*Gambar 56*

Kotak keterangan secara bawaan berjangkar di kanan atas, tetapi \>left menempatkannya di kiri atas. Kotak dapat dipindahkan ke posisi yang diinginkan. Posisi jangkar adalah sudut kanan atas kotak, dan nilainya dinyatakan sebagai pecahan ukuran jendela grafik. Lebarnya ditentukan secara otomatis.

Kotak keterangan juga dapat digunakan pada grafik titik. Tambahkan parameter \>points atau vektor penanda, satu untuk setiap label.

Pada contoh berikut hanya terdapat satu fungsi, sehingga string dapat digunakan sebagai pengganti vektor string. Warna teks diatur menjadi hitam.

```text
>n=10; plot2d(0:n,bin(n,0:n),>addpoints); ...
>labelbox("Binomials",styles="[]",>points,x=0.1,y=0.1, ...
>tcolor=black,>left):
```

![Gambar 57](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-057.png)

*Gambar 57*

Format grafik ini juga tersedia pada statplot(). Seperti pada plot2d(), warna dapat ditentukan untuk setiap baris grafik. Terdapat grafik khusus lain untuk keperluan statistika (lihat tutorial statistika).

```text
>statplot(1:10,random(2,10),color=[red,blue]):
```

![Gambar 58](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-058.png)

*Gambar 58*

Fitur serupa tersedia melalui fungsi textbox().

Lebar bawaan ditentukan oleh lebar maksimum baris teks, tetapi pengguna juga dapat mengaturnya. Catatan teknis: contoh berikut memakai label teks biasa agar tidak memerlukan LaTeX. Perintah LaTeX asli (opsional; gunakan jika latex/dvipng sudah dikonfigurasi):

```text
>function f(x) &= exp(-x)*sin(2*pi*x); ...
>plot2d("f(x)",0,2pi); ...
>textbox(latex("\text{Example of a damped oscillation}\ f(x)=e^{-x}sin(2\pi x)"),w=0.85):
```

```text
>function f(x) &= exp(-x)*sin(2*pi*x); ...
>plot2d("f(x)",0,2pi); ...
>textbox("Example of a damped oscillation: f(x)=exp(-x)*sin(2*pi*x)",w=0.85):
```

![Gambar 59](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-059.png)

*Gambar 59*

Label teks, judul, kotak keterangan, dan teks lain dapat memuat string Unicode (lihat sintaks EMT untuk penjelasan lebih lanjut tentang string Unicode).

```text
>plot2d("x^3-x",title=u"x &rarr; x&sup3; - x"):
```

![Gambar 60](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-060.png)

*Gambar 60*

Label sumbu x dan y dapat dibuat vertikal, demikian pula sumbunya.

```text
>plot2d("sinc(x)",0,2pi,xl="x",yl=u"x &rarr; sinc(x)",>vertical):
```

![Gambar 61](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-061.png)

*Gambar 61*

### LaTeX

Rumus LaTeX juga dapat digambar apabila sistem LaTeX telah terpasang. MiKTeX direkomendasikan. Lokasi program "latex" dan "dvipng" harus tercantum dalam path sistem, atau LaTeX perlu dikonfigurasi pada menu pengaturan.

Perlu diperhatikan bahwa pemrosesan LaTeX relatif lambat. Jika LaTeX digunakan dalam grafik animasi, panggil latex() sekali sebelum perulangan dan gunakan hasilnya (gambar dalam matriks RGB).

Pada grafik berikut, LaTeX digunakan untuk label sumbu x dan y, label, kotak keterangan, serta judul grafik. Catatan teknis: contoh berikut memakai label teks biasa agar tidak memerlukan LaTeX. Perintah LaTeX asli (opsional; gunakan jika latex/dvipng sudah dikonfigurasi):

```text
>plot2d("exp(-x)*sin(x)/x",a=0,b=2pi,c=0,d=1,grid=6,color=blue, ...
>  title=latex("\text{Function $\Phi$}"), ...
>  xl=latex("\phi"),yl=latex("\Phi(\phi)")); ...
>textbox( ...
>  latex("\Phi(\phi) = e^{-\phi} \frac{\sin(\phi)}{\phi}"),x=0.8,y=0.5); ...
>label(latex("\Phi",color=blue),1,0.4):
```

sinc(0)=1; bentuk exp(-x)\*sinc(x) menghindari pembagian 0/0 di x=0.

```text
>plot2d("exp(-x)*sinc(x)",a=0,b=2pi,c=0,d=1,grid=6,color=blue, ...
>  title="Function Phi", ...
>  xl="phi",yl="Phi(phi)"); ...
>textbox("Phi(phi) = exp(-phi)*sinc(phi)",x=0.8,y=0.5); ...
>label("Phi",1,0.4,color=blue):
```

![Gambar 62](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-062.png)

*Gambar 62*

Sering kali kita menginginkan jarak tanda skala yang tidak seragam dan label teks pada sumbu x. Gunakan xaxis() dan yaxis() seperti yang akan dijelaskan kemudian.

Cara termudah ialah membuat grafik kosong dengan bingkai menggunakan grid=4, kemudian menambahkan kisi dengan ygrid() dan xgrid(). Pada contoh berikut, tiga string LaTeX digunakan sebagai label sumbu x melalui xtick(). Catatan teknis: contoh berikut memakai label teks biasa agar tidak memerlukan LaTeX. Perintah LaTeX asli (opsional; gunakan jika latex/dvipng sudah dikonfigurasi):

```text
>plot2d("sinc(x)",0,2pi,grid=4,<ticks); ...
>ygrid(-2:0.5:2,grid=6); ...
>xgrid([0:2]*pi,<ticks,grid=6);  ...
>xtick([0,pi,2pi],["0","\pi","2\pi"],>latex):
```

```text
>plot2d("sinc(x)",0,2pi,grid=4,<ticks); ...
>ygrid(-2:0.5:2,grid=6); ...
>xgrid([0:2]*pi,<ticks,grid=6);  ...
>xtick([0,pi,2pi],["0","pi","2*pi"]):
```

![Gambar 63](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-063.png)

*Gambar 63*

Fungsi juga dapat digunakan.

```text
>function map f(x) ...
$if x>0 then return x^4
$else return x^2
$endif
$endfunction
```

Parameter "map" memungkinkan fungsi menerima vektor. Untuk menggambar grafik, parameter ini tidak diperlukan. Namun, untuk menunjukkan manfaat vektorisasi, tambahkan beberapa titik penting pada x=-1, x=0, dan x=1.

Pada grafik berikut, kode LaTeX juga dimasukkan untuk dua label dan kotak teks. LaTeX hanya dapat digunakan jika pemasangannya telah dikonfigurasi dengan benar. Catatan teknis: contoh berikut memakai label teks biasa agar tidak memerlukan LaTeX. Perintah LaTeX asli (opsional; gunakan jika latex/dvipng sudah dikonfigurasi):

```text
>plot2d("f",-1,1,xl="x",yl="f(x)",grid=6);  ...
>plot2d([-1,0,1],f([-1,0,1]),>points,>add); ...
>label(latex("x^3"),0.72,f(0.72)); ...
>label(latex("x^2"),-0.52,f(-0.52),pos="ll"); ...
>textbox( ...
>  latex("f(x)=\begin{cases} x^3 & x>0 \\ x^2 & x \le 0\end{cases}"), ...
>  x=0.7,y=0.2):
```

$$
f(x)=\begin{cases}x^4 & x>0 \\ x^2 & x\leq 0\end{cases}
$$

```text
>plot2d("f",-1,1,xl="x",yl="f(x)",grid=6);  ...
>plot2d([-1,0,1],f([-1,0,1]),>points,>add); ...
>label("x^4",0.72,f(0.72)); ...
>label("x^2",-0.52,f(-0.52),pos="ll"); ...
>textbox("f(x)=x^4 for x>0; x^2 for x<=0", ...
>  x=0.7,y=0.2):
```

![Gambar 64](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-064.png)

*Gambar 64*

### Interaksi Pengguna

Saat menggambar fungsi atau ekspresi, parameter \>user memungkinkan pengguna memperbesar, memperkecil, dan menggeser grafik dengan tombol arah atau tetikus. Pengguna dapat

- memperbesar atau memperkecil dengan + atau -
- menggeser grafik dengan tombol arah
- memilih jendela grafik dengan tetikus
- mengembalikan tampilan dengan tombol spasi
- keluar dengan tombol Enter

Tombol spasi mengembalikan grafik ke jendela awal.

Untuk grafik data, penanda \>user hanya menunggu penekanan tombol.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d({{"x^3-a*x",a=1}},>user,title="Press any key!"):
```

![Gambar 65](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-065.png)

*Gambar 65*

```text
>plot2d("exp(x)*sin(x)",user=true, ...
>  title="+/- or cursor keys (return to exit)"):
```

![Gambar 66](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-066.png)

*Gambar 66*

Berikut demonstrasi interaksi pengguna yang lebih lanjut (lihat tutorial pemrograman untuk rinciannya).

Fungsi bawaan mousedrag() menunggu kejadian tetikus atau papan ketik. Fungsi ini melaporkan penekanan, pergerakan, atau pelepasan tombol tetikus serta penekanan tombol papan ketik. dragpoints() memanfaatkan hal tersebut agar pengguna dapat menggeser titik pada grafik.

Pertama, diperlukan fungsi untuk menggambar. Sebagai contoh, lakukan interpolasi polinomial melalui lima titik. Fungsi harus menggambar pada daerah grafik yang tetap.

```text
>function plotf(xp,yp,select) ...
$  d=interp(xp,yp);
$  plot2d("interpval(xp,d,x)";d,xp,r=2);
$  plot2d(xp,yp,>points,>add);
$  if select>0 then
$    plot2d(xp[select],yp[select],color=red,>points,>add);
$  endif;
$  title("Drag one point, or press space or return!");
$endfunction
```

Perhatikan parameter setelah titik koma dalam plot2d (d dan xp), yang diteruskan untuk evaluasi fungsi interp(). Tanpa cara tersebut, fungsi plotinterp() harus dibuat terlebih dahulu dengan mengakses nilai secara global.

Sekarang bentuk nilai acak dan izinkan pengguna menggeser titik-titiknya.

```text
>t=-1:0.5:1; dragpoints("plotf",t,random(size(t))-0.5):
```

![Gambar 67](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-067.png)

*Gambar 67*

Terdapat pula fungsi yang menggambar fungsi lain berdasarkan vektor parameter dan memungkinkan pengguna menyesuaikan parameter tersebut.

Pertama, diperlukan fungsi untuk menggambar grafik.

```text
>function plotf([a,b]) := plot2d("exp(a*x)*cos(2pi*b*x)",0,2pi;a,b);
```

Selanjutnya, diperlukan nama parameter, nilai awal, dan matriks rentang n x 2, serta judul opsional. Penggeser interaktif memungkinkan pengguna mengatur nilai. Fitur ini disediakan oleh dragvalues().

```text
>dragvalues("plotf",["a","b"],[-1,2],[[-2,2];[1,10]], ...
>  heading="Drag these values:",hcolor=black):
```

![Gambar 68](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-068.png)

*Gambar 68*

Nilai yang digeser dapat dibatasi pada bilangan bulat. Sebagai contoh, buat fungsi untuk menggambar polinomial Taylor berderajat n bagi fungsi kosinus.

```text
>function plotf(n) ...
$plot2d("cos(x)",0,2pi,>square,grid=6);
$plot2d(&"taylor(cos(x),x,0,@n)",color=blue,>add);
$textbox("Taylor polynomial of degree "+n,0.1,0.02,style="t",>left);
$endfunction
```

Kini derajat n dapat berubah dari 0 hingga 20 dalam 20 langkah. Hasil dragvalues() digunakan untuk menggambar grafik dengan n tersebut dan menyisipkannya ke notebook.

```text
>nd=dragvalues("plotf","degree",2,[0,20],20,y=0.8, ...
>   heading="Drag the value:"); ...
>plotf(nd):
```

![Gambar 69](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-069.png)

*Gambar 69*

Berikut demonstrasi sederhana fungsi tersebut. Pengguna dapat menggambar di atas jendela grafik dan meninggalkan jejak berupa titik-titik.

```text
>function dragtest ...
$  plot2d(none,r=1,title="Drag with the mouse, or press any key!");
$  start=0;
$  repeat
$    {flag,m,time}=mousedrag();
$    if flag==0 then return; endif;
$    if flag==2 then
$      hold on; mark(m[1],m[2]); hold off;
$    endif;
$  end
$endfunction
>dragtest // lihat hasilnya dan cobalah lakukan!
```

### Format Grafik 2D

Secara bawaan, EMT menghitung tanda skala sumbu secara otomatis dan menambahkan label pada setiap tanda. Hal ini dapat diubah dengan parameter grid. Format bawaan sumbu dan label dapat dimodifikasi. Label serta judul juga dapat ditambahkan secara manual. Untuk mengembalikan format bawaan, gunakan reset().

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>aspect();
>figure(3,4); ...
> figure(1); plot2d("x^3-x",grid=0); ... // tanpa kisi, bingkai, atau sumbu
> figure(2); plot2d("x^3-x",grid=1); ... // sumbu x dan y
> figure(3); plot2d("x^3-x",grid=2); ... // tanda skala bawaan
> figure(4); plot2d("x^3-x",grid=3); ... // sumbu x dan y dengan label di dalam
> figure(5); plot2d("x^3-x",grid=4); ... // tanpa tanda skala, hanya label
> figure(6); plot2d("x^3-x",grid=5); ... // pengaturan bawaan tanpa margin
> figure(7); plot2d("x^3-x",grid=6); ... // hanya sumbu
> figure(8); plot2d("x^3-x",grid=7); ... // hanya sumbu, tanda skala pada sumbu
> figure(9); plot2d("x^3-x",grid=8); ... // hanya sumbu, tanda skala lebih rapat pada sumbu
> figure(10); plot2d("x^3-x",grid=9); ... // pengaturan bawaan, tanda skala kecil di dalam
> figure(11); plot2d("x^3-x",grid=10); ...// tanpa tanda skala, hanya sumbu
> figure(0):
```

![Gambar 70](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-070.png)

*Gambar 70*

Parameter \<frame menonaktifkan bingkai dan framecolor=blue mengatur bingkai menjadi biru.

Jika ingin membuat tanda skala sendiri, gunakan style=0 dan tambahkan elemen lainnya kemudian.

```text
>aspect(1.5); 
>plot2d("x^3-x",grid=0); // gambar grafik
>frame; xgrid([-1,0,1]); ygrid(0): // tambahkan bingkai dan kisi
```

![Gambar 71](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-071.png)

*Gambar 71*

Untuk judul grafik dan label sumbu, lihat contoh berikut. Catatan teknis: contoh berikut memakai label teks biasa agar tidak memerlukan LaTeX. Perintah LaTeX asli (opsional; gunakan jika latex/dvipng sudah dikonfigurasi):

```text
>plot2d("exp(x)",-1,1);
>textcolor(black); // atur warna teks menjadi hitam
>title(latex("y=e^x")); // judul di atas grafik
>xlabel(latex("x")); // "x" untuk sumbu x
>ylabel(latex("y"),>vertical); // label "y" vertikal untuk sumbu y
>label(latex("(0,1)"),0,1,color=blue): // beri label titik
```

```text
>plot2d("exp(x)",-1,1);
>textcolor(black); // atur warna teks menjadi hitam
>title("y=exp(x)"); // judul di atas grafik
>xlabel("x"); // "x" untuk sumbu x
>ylabel("y",>vertical); // label "y" vertikal untuk sumbu y
>label("(0,1)",0,1,color=blue): // beri label titik
```

![Gambar 72](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-072.png)

*Gambar 72*

Sumbu dapat digambar secara terpisah dengan xaxis() dan yaxis().

```text
>plot2d("x^3-x",<grid,<frame);
>xaxis(0,xx=-2:1,style="->"); yaxis(0,yy=-5:5,style="->"):
```

![Gambar 73](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-073.png)

*Gambar 73*

Teks pada grafik dapat ditentukan dengan label(). Pada contoh berikut, "lc" berarti tengah bawah. Parameter tersebut menentukan posisi label relatif terhadap koordinat grafik.

```text
>function f(x) &= x^3-x
```

```text
                                 3
                                x  - x
```

```text
>plot2d(f,-1,1,>square);
>x0=fmin(f,0,1); // hitung titik minimum
>label("Rel. Min.",x0,f(x0),pos="lc"): // tambahkan label di titik tersebut
```

![Gambar 74](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-074.png)

*Gambar 74*

Kotak teks juga tersedia.

```text
>plot2d(&f(x),-1,1,-2,2); // fungsi
>plot2d(&diff(f(x),x),>add,style="--",color=red); // turunan
>labelbox(["f","f'"],["-","--"],[black,red]): // kotak keterangan
```

![Gambar 75](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-075.png)

*Gambar 75*

```text
>plot2d(["exp(x)","1+x"],color=[black,blue],style=["-","-.-"]):
```

![Gambar 76](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-076.png)

*Gambar 76*

```text
>gridstyle("->",color=gray,textcolor=gray,framecolor=gray);  ...
> plot2d("x^3-x",grid=1);   ...
> settitle("y=x^3-x",color=black); ...
> label("x",2,0,pos="bc",color=gray);  ...
> label("y",0,6,pos="cl",color=gray); ...
> reset():
```

![Gambar 77](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-077.png)

*Gambar 77*

Untuk pengaturan lebih lanjut, sumbu x dan sumbu y dapat dibuat secara manual.

Perintah fullwindow() memperluas jendela grafik karena ruang untuk label di luar jendela tidak lagi diperlukan. Gunakan shrinkwindow() atau reset() untuk mengembalikan pengaturan bawaan.

```text
>fullwindow; ...
> gridstyle(color=darkgray,textcolor=darkgray); ...
> plot2d(["2^x","1","2^(-x)"],a=-2,b=2,c=0,d=4,<grid,color=4:6,<frame); ...
> xaxis(0,-2:1,style="->"); xaxis(0,2,"x",<axis); ...
> yaxis(0,4,"y",style="->"); ...
> yaxis(-2,1:4,>left); ...
> yaxis(2,2^(-2:2),style=".",<left); ...
> labelbox(["2^x","1","2^-x"],colors=4:6,x=0.8,y=0.2); ...
> reset:
```

![Gambar 78](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-078.png)

*Gambar 78*

Berikut contoh lain yang menggunakan string Unicode dan sumbu di luar daerah grafik.

```text
>aspect(1.5); 
>plot2d(["sin(x)","cos(x)"],0,2pi,color=[red,green],<grid,<frame); ...
> xaxis(-1.1,(0:2)*pi,xt=["0",u"&pi;",u"2&pi;"],style="-",>ticks,>zero);  ...
> xgrid((0:0.5:2)*pi,<ticks); ...
> yaxis(-0.1*pi,-1:0.2:1,style="-",>zero,>grid); ...
> labelbox(["sin","cos"],colors=[red,green],x=0.5,y=0.2,>left); ...
> xlabel(u"&phi;"); ylabel(u"f(&phi;)"):
```

![Gambar 79](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-079.png)

*Gambar 79*

## 6 Menggambar Data 2D

Jika x dan y berupa vektor data, data tersebut digunakan sebagai koordinat x dan y suatu kurva. Parameter a, b, c, dan d, atau jari-jari r, dapat ditentukan; jika tidak, jendela grafik menyesuaikan data secara otomatis. Sebagai alternatif, \>square dapat digunakan untuk mempertahankan rasio skala persegi.

Menggambar ekspresi merupakan bentuk ringkas dari menggambar data. Grafik data memerlukan satu atau beberapa baris nilai x dan y. Dari rentang dan nilai x, plot2d menghitung data yang akan digambar, secara bawaan dengan evaluasi fungsi adaptif. Untuk grafik titik gunakan \>points, sedangkan untuk gabungan garis dan titik gunakan \>addpoints.

Data juga dapat dimasukkan secara langsung.

- Gunakan vektor baris untuk x dan y bagi satu fungsi.
- Matriks x dan y digambar baris demi baris.

Berikut contoh dengan satu baris nilai x dan y.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>x=-10:0.1:10; y=exp(-x^2)*x; plot2d(x,y):
```

![Gambar 80](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-080.png)

*Gambar 80*

Data juga dapat digambar sebagai titik dengan points=true. Grafik bekerja seperti segi banyak, tetapi hanya menggambar titik sudutnya.

- style="...": pilih dari "\[\]", "\<\>", "o", ".", "..", "+", "\*", "\[\]#", "\<\>#", "o#", "..#", "#", "\|".

Untuk menggambar kumpulan titik gunakan \>points. Jika color berupa vektor warna, setiap titik mendapat warna berbeda. Untuk matriks koordinat dan vektor kolom warna, warna diterapkan pada setiap baris matriks. Parameter \>addpoints menambahkan titik pada segmen garis dalam grafik data.

```text
>xdata=[1,1.5,2.5,3,4]; ydata=[3,3.1,2.8,2.9,2.7]; // data
>plot2d(xdata,ydata,a=0.5,b=4.5,c=2.5,d=3.5,style="."); // garis
>plot2d(xdata,ydata,>points,>add,style="o"): // tambahkan titik
```

![Gambar 81](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-081.png)

*Gambar 81*

```text
>p=polyfit(xdata,ydata,1); // peroleh garis regresi
>plot2d("polyval(p,x)",>add,color=red): // tambahkan grafik garis
```

![Gambar 82](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-082.png)

*Gambar 82*

## 7 Menggambar Daerah Yang Dibatasi Kurva

Grafik data pada dasarnya berupa segi banyak. Kurva atau kurva dengan daerah terisi juga dapat digambar.

- filled=true mengisi daerah grafik.
- style="...": pilih dari "#", "/", "\\", "\\/".
- fillcolor: lihat pilihan warna di atas.

Warna isian ditentukan oleh argumen "fillcolor", dan opsi \<outline mencegah penggambaran batas untuk semua format selain format bawaan.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>t=linspace(0,2pi,1000); // parameter kurva
>x=sin(t)*exp(t/pi); y=cos(t)*exp(t/pi); // x(t) dan y(t)
>figure(1,2); aspect(16/9)
>figure(1); plot2d(x,y,r=10); // gambar kurva
>figure(2); plot2d(x,y,r=10,>filled,style="/",fillcolor=red); // isi daerah kurva
>figure(0):
```

![Gambar 83](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-083.png)

*Gambar 83*

Pada contoh berikut, kita menggambar elips terisi dan dua segi enam terisi menggunakan kurva tertutup dengan enam titik serta format isian yang berbeda.

```text
>x=linspace(0,2pi,1000); plot2d(sin(x),cos(x)*0.5,r=1,>filled,style="/"):
```

![Gambar 84](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-084.png)

*Gambar 84*

```text
>t=linspace(0,2pi,6); ...
>plot2d(cos(t),sin(t),>filled,style="/",fillcolor=red,r=1.2):
```

![Gambar 85](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-085.png)

*Gambar 85*

```text
>t=linspace(0,2pi,6); plot2d(cos(t),sin(t),>filled,style="#"):
```

![Gambar 86](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-086.png)

*Gambar 86*

Contoh lain adalah segi tujuh yang dibentuk dari tujuh titik pada lingkaran satuan.

```text
>t=linspace(0,2pi,7);  ...
> plot2d(cos(t),sin(t),r=1,>filled,style="/",fillcolor=red):
```

![Gambar 87](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-087.png)

*Gambar 87*

Berikut himpunan titik dengan nilai maksimum empat kondisi linear kurang dari atau sama dengan 3, yaitu A\[k\].v\<=3 untuk semua baris A. Agar sudut terlihat jelas, gunakan n yang relatif besar.

```text
>A=[2,1;1,2;-1,0;0,-1];
>function f(x,y) := max([x,y].A');
>plot2d("f",r=4,level=[0;3],color=green,n=111):
```

![Gambar 88](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-088.png)

*Gambar 88*

Keunggulan bahasa matriks ialah kemudahan menghasilkan tabel nilai fungsi.

```text
>t=linspace(0,2pi,1000); x=cos(3*t); y=sin(4*t);
```

Sekarang tersedia vektor nilai x dan y. plot2d() dapat menggambarnya sebagai kurva yang menghubungkan titik-titik. Daerah grafik dapat diisi. Dalam kasus ini, aturan lilitan (winding rule) yang digunakan untuk pengisian menghasilkan tampilan yang baik.

```text
>plot2d(x,y,<grid,<frame,>filled):
```

![Gambar 89](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-089.png)

*Gambar 89*

Vektor interval digambar terhadap nilai x sebagai daerah terisi di antara batas bawah dan batas atas interval.

Cara ini berguna untuk menggambar galat perhitungan maupun galat statistik.

```text
>t=0:0.1:1; ...
> plot2d(t,interval(t-random(size(t)),t+random(size(t))),style="|");  ...
> plot2d(t,t,add=true):
```

![Gambar 90](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-090.png)

*Gambar 90*

Jika x adalah vektor terurut dan y adalah vektor interval, plot2d menggambar daerah interval yang terisi pada bidang. Format isiannya sama dengan format segi banyak.

```text
>t=-1:0.01:1; x=~t-0.01,t+0.01~; y=x^3-x;
>plot2d(t,y):
```

![Gambar 91](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-091.png)

*Gambar 91*

Daerah nilai suatu fungsi tertentu juga dapat diisi. Untuk itu, level harus berupa matriks 2 x n, dengan baris pertama berisi batas bawah dan baris kedua berisi batas atas.

```text
>expr := "2*x^2+x*y+3*y^4+y"; // definisikan ekspresi f(x,y)
>plot2d(expr,level=[0;1],style="-",color=blue): // 0 <= f(x,y) <= 1
```

![Gambar 92](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-092.png)

*Gambar 92*

Rentang nilai seperti berikut juga dapat diisi.

$$
-1 \le (x^2+y^2)^2-x^2+y^2 \le 0.
$$

```text
>plot2d("(x^2+y^2)^2-x^2+y^2",r=1.2,level=[-1;0],style="/"):
```

![Gambar 93](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-093.png)

*Gambar 93*

```text
>plot2d("cos(x)","sin(x)^3",xmin=0,xmax=2pi,>filled,style="/"):
```

![Gambar 94](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-094.png)

*Gambar 94*

## 8 Grafik Fungsi Parametrik

Nilai x tidak harus terurut. Pasangan (x,y) mendeskripsikan kurva. Jika x terurut, kurva tersebut merupakan grafik fungsi dalam konteks ini.

Pada contoh berikut, kita menggambar spiral.

$$
\gamma(t) = t \cdot (\cos(2\pi t),\sin(2\pi t))
$$

Agar kurva terlihat halus, gunakan banyak titik atau fungsi adaptive() untuk mengevaluasi ekspresi (lihat fungsi adaptive() untuk penjelasan lebih lanjut).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>t=linspace(0,1,1000); ...
>plot2d(t*cos(2*pi*t),t*sin(2*pi*t),r=1):
```

![Gambar 95](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-095.png)

*Gambar 95*

Sebagai alternatif, dua ekspresi dapat digunakan untuk kurva. Perintah berikut menggambar kurva yang sama seperti sebelumnya.

```text
>plot2d("x*cos(2*pi*x)","x*sin(2*pi*x)",xmin=0,xmax=1,r=1):
```

![Gambar 96](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-096.png)

*Gambar 96*

```text
>t=linspace(0,1,1000); r=exp(-t); x=r*cos(2pi*t); y=r*sin(2pi*t);
>plot2d(x,y,r=1):
```

![Gambar 97](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-097.png)

*Gambar 97*

Pada contoh selanjutnya, kita menggambar kurva

$$
\gamma(t) = (r(t) \cos(t), r(t) \sin(t))
$$

dengan

$$
r(t) = 1 + \dfrac{\sin(3t)}{2}.
$$

```text
>t=linspace(0,2pi,1000); r=1+sin(3*t)/2; x=r*cos(t); y=r*sin(t); ...
>plot2d(x,y,>filled,fillcolor=red,style="/",r=1.5):
```

![Gambar 98](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-098.png)

*Gambar 98*

## 9 Menggambar Grafik Bilangan Kompleks

Larik bilangan kompleks juga dapat digambar. Titik-titik kisi akan dihubungkan. Jika jumlah garis kisi (atau vektor garis kisi 1 x 2) ditentukan melalui argumen cgrid, hanya garis kisi tersebut yang terlihat.

Matriks bilangan kompleks secara otomatis digambar sebagai kisi pada bidang kompleks.

Pada contoh berikut, kita menggambar bayangan lingkaran satuan oleh fungsi eksponensial. Parameter cgrid menyembunyikan sebagian kurva kisi.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>aspect(); r=linspace(0,1,50); a=linspace(0,2pi,80)'; z=r*exp(I*a);...
>plot2d(z,a=-1.25,b=1.25,c=-1.25,d=1.25,cgrid=10):
```

![Gambar 99](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-099.png)

*Gambar 99*

```text
>aspect(1.25); r=linspace(0,1,50); a=linspace(0,2pi,200)'; z=r*exp(I*a);
>plot2d(exp(z),cgrid=[40,10]):
```

![Gambar 100](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-100.png)

*Gambar 100*

```text
>r=linspace(0,1,10); a=linspace(0,2pi,40)'; z=r*exp(I*a);
>plot2d(exp(z),>points,>add):
```

![Gambar 101](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-101.png)

*Gambar 101*

Vektor bilangan kompleks secara otomatis digambar sebagai kurva pada bidang kompleks dengan bagian real dan bagian imajiner.

Pada contoh ini, kita menggambar kurva kompleks yang merupakan jumlah dua eksponensial berputar.

$$
\gamma(t) = e^{it}+e^{4it}
$$

```text
>t=linspace(0,2pi,1000); ...
>plot2d(exp(I*t)+exp(4*I*t),r=2):
```

![Gambar 102](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-102.png)

*Gambar 102*

## 10 Grafik Statistika

Terdapat banyak fungsi khusus untuk grafik statistika. Salah satu grafik yang sering digunakan adalah grafik kolom.

Jumlah kumulatif nilai berdistribusi normal baku menghasilkan lintasan acak.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d(cumsum(randnormal(1,1000))):
```

![Gambar 103](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-103.png)

*Gambar 103*

Penggunaan dua baris menampilkan lintasan dalam dua dimensi.

```text
>X=cumsum(randnormal(2,1000)); plot2d(X[1],X[2]):
```

![Gambar 104](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-104.png)

*Gambar 104*

```text
>columnsplot(cumsum(random(10)),style="/",color=blue):
```

![Gambar 105](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-105.png)

*Gambar 105*

String juga dapat ditampilkan sebagai label.

```text
>months=["Jan","Feb","Mar","Apr","May","Jun", ...
>  "Jul","Aug","Sep","Oct","Nov","Dec"];
>values=[10,12,12,18,22,28,30,26,22,18,12,8];
>columnsplot(values,lab=months,color=red,style="-");
>title("Temperature"):
```

![Gambar 106](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-106.png)

*Gambar 106*

```text
>k=0:10;
>plot2d(k,bin(10,k),>bar):
```

![Gambar 107](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-107.png)

*Gambar 107*

```text
>plot2d(k,bin(10,k)); plot2d(k,bin(10,k),>points,>add):
```

![Gambar 108](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-108.png)

*Gambar 108*

```text
>plot2d(normal(1000),normal(1000),>points,grid=6,style=".."):
```

![Gambar 109](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-109.png)

*Gambar 109*

```text
>plot2d(normal(1,1000),>distribution,style="O"):
```

![Gambar 110](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-110.png)

*Gambar 110*

```text
>plot2d("qnormal",0,5;2.5,0.5,>filled):
```

![Gambar 111](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-111.png)

*Gambar 111*

Untuk menggambar distribusi statistik empiris, gunakan distribution=n pada plot2d.

```text
>w=randexponential(1,1000); // distribusi eksponensial
>plot2d(w,>distribution): // atau distribution=n dengan n interval
```

![Gambar 112](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-112.png)

*Gambar 112*

Distribusi juga dapat dihitung dari data, kemudian hasilnya digambar dengan \>bar pada plot3d, atau menggunakan grafik kolom.

```text
>w=normal(1000); // distribusi normal baku
>{x,y}=histo(w,10,v=[-6,-4,-2,-1,0,1,2,4,6]); // batas interval v
>plot2d(x,y,>bar):
```

![Gambar 113](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-113.png)

*Gambar 113*

Fungsi statplot() menentukan format melalui string sederhana.

```text
>statplot(1:10,cumsum(random(10)),"b"):
```

![Gambar 114](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-114.png)

*Gambar 114*

```text
>n=10; i=0:n; ...
>plot2d(i,bin(n,i)/2^n,a=0,b=10,c=0,d=0.3); ...
>plot2d(i,bin(n,i)/2^n,points=true,style="ow",add=true,color=blue):
```

![Gambar 115](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-115.png)

*Gambar 115*

Data juga dapat digambar sebagai batang. Dalam kasus ini, x harus terurut dan memiliki satu elemen lebih banyak daripada y. Batang membentang dari x\[i\] hingga x\[i+1\] dengan nilai y\[i\]. Jika ukuran x sama dengan y, x diperpanjang satu elemen menggunakan jarak terakhir.

Format isian dapat digunakan seperti sebelumnya.

```text
>n=10; k=bin(n,0:n); ...
>plot2d(-0.5:n+0.5,k,bar=true,fillcolor=lightgray):
```

![Gambar 116](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-116.png)

*Gambar 116*

Data grafik batang (bar=1) dan histogram (histogram=1) dapat diberikan langsung melalui xv dan yv, atau dihitung dari distribusi empiris xv menggunakan \>distribution (atau distribution=n). Histogram nilai xv dihitung otomatis dengan \>histogram. Jika \>even ditentukan, nilai xv dihitung dalam interval bilangan bulat.

```text
>plot2d(normal(10000),distribution=50):
```

![Gambar 117](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-117.png)

*Gambar 117*

```text
>k=0:10; m=bin(10,k); x=(0:11)-0.5; plot2d(x,m,>bar):
```

![Gambar 118](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-118.png)

*Gambar 118*

```text
>columnsplot(m,k):
```

![Gambar 119](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-119.png)

*Gambar 119*

```text
>plot2d(random(600)*6,histogram=6):
```

![Gambar 120](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-120.png)

*Gambar 120*

Untuk distribusi, parameter distribution=n menghitung nilai secara otomatis dan menampilkan distribusi relatif dengan n subinterval.

```text
>plot2d(normal(1,1000),distribution=10,style="\/"):
```

![Gambar 121](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-121.png)

*Gambar 121*

Parameter even=true menggunakan interval bilangan bulat.

```text
>plot2d(intrandom(1,1000,10),distribution=10,even=true):
```

![Gambar 122](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-122.png)

*Gambar 122*

Perhatikan bahwa terdapat banyak grafik statistika yang mungkin berguna. Lihat tutorial statistika.

```text
>columnsplot(getmultiplicities(1:6,intrandom(1,6000,6))):
```

![Gambar 123](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-123.png)

*Gambar 123*

```text
>plot2d(normal(1,1000),>distribution); ...
>  plot2d("qnormal(x)",color=red,thickness=2,>add):
```

![Gambar 124](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-124.png)

*Gambar 124*

Terdapat juga grafik khusus statistika. Diagram kotak menampilkan kuartil distribusi serta pencilan. Berdasarkan definisi yang digunakan, pencilan adalah data di luar batas 1,5 kali rentang 50% tengah distribusi.

```text
>M=normal(5,1000); boxplot(quartiles(M)):
```

![Gambar 125](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-125.png)

*Gambar 125*

## 11 Fungsi Implisit

Grafik implisit menampilkan garis level yang memenuhi f(x,y)=level, dengan "level" berupa satu nilai atau vektor nilai. Jika level="auto", terdapat nc garis level yang tersebar merata antara nilai minimum dan maksimum fungsi. Warna lebih gelap atau terang dapat ditambahkan dengan \>hue untuk menunjukkan nilai fungsi. Untuk fungsi implisit, xv harus berupa fungsi atau ekspresi dalam parameter x dan y, atau berupa matriks nilai.

Euler dapat menandai garis level

$$
f(x,y) = c
$$

dari sembarang fungsi.

Untuk menggambar himpunan f(x,y)=c bagi satu atau beberapa konstanta c, gunakan grafik implisit plot2d() pada bidang. Parameter bagi c adalah level=c, dengan c dapat berupa vektor nilai level. Skema warna pada latar belakang juga dapat menunjukkan nilai fungsi di setiap titik grafik. Parameter "n" menentukan kehalusan grafik.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>aspect(1.5); 
>plot2d("x^2+y^2-x*y-x",r=1.5,level=0,contourcolor=red):
```

![Gambar 126](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-126.png)

*Gambar 126*

```text
>expr := "2*x^2+x*y+3*y^4+y"; // definisikan ekspresi f(x,y)
>plot2d(expr,level=0): // penyelesaian f(x,y)=0
```

![Gambar 127](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-127.png)

*Gambar 127*

```text
>plot2d(expr,level=0:0.5:20,>hue,contourcolor=white,n=200): // tampilan yang baik
```

![Gambar 128](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-128.png)

*Gambar 128*

```text
>plot2d(expr,level=0:0.5:20,>hue,>spectral,n=200,grid=4): // tampilan yang lebih baik
```

![Gambar 129](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-129.png)

*Gambar 129*

Hal ini juga berlaku untuk grafik data. Namun, rentang untuk label sumbu harus ditentukan. Catatan teknis: batas a,b,c,d harus sesuai dengan rentang data x dan y.

```text
>x=-2:0.05:1; y=x'; z=expr(x,y);
>plot2d(z,level=0,a=-2,b=1,c=-2,d=1,>hue):
```

![Gambar 130](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-130.png)

*Gambar 130*

```text
>plot2d("x^3-y^2",>contour,>hue,>spectral):
```

![Gambar 131](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-131.png)

*Gambar 131*

```text
>plot2d("x^3-y^2",level=0,contourwidth=3,>add,contourcolor=red):
```

![Gambar 132](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-132.png)

*Gambar 132*

```text
>z=z+normal(size(z))*0.2;
>plot2d(z,level=0.5,a=-2,b=1,c=-2,d=1):
```

![Gambar 133](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-133.png)

*Gambar 133*

```text
>plot2d(expr,level=[0:0.2:5;0.05:0.2:5.05],color=lightgray):
```

![Gambar 134](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-134.png)

*Gambar 134*

```text
>plot2d("x^2+y^3+x*y",level=1,r=4,n=100):
```

![Gambar 135](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-135.png)

*Gambar 135*

```text
>plot2d("x^2+2*y^2-x*y",level=0:0.1:10,n=100,contourcolor=white,>hue):
```

![Gambar 136](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-136.png)

*Gambar 136*

Himpunan berikut juga dapat diisi

$$
a \le f(x,y) \le b
$$

menggunakan rentang level.

Daerah nilai suatu fungsi tertentu dapat diisi. Untuk itu, level harus berupa matriks 2 x n. Baris pertama memuat batas bawah dan baris kedua memuat batas atas.

```text
>plot2d(expr,level=[0;1],style="-",color=blue): // 0 <= f(x,y) <= 1
```

![Gambar 137](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-137.png)

*Gambar 137*

Grafik implisit juga dapat menunjukkan rentang level. Parameter level harus berupa matriks interval 2 x n, dengan baris pertama berisi awal dan baris kedua akhir tiap interval. Sebagai alternatif, vektor baris sederhana dapat digunakan untuk level, dan parameter dl memperluas nilai level menjadi interval.

```text
>plot2d("x^4+y^4",r=1.5,level=[0;1],color=blue,style="/"):
```

![Gambar 138](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-138.png)

*Gambar 138*

```text
>plot2d("x^2+y^3+x*y",level=[0,2,4;1,3,5],style="/",r=2,n=100):
```

![Gambar 139](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-139.png)

*Gambar 139*

```text
>plot2d("x^2+y^3+x*y",level=-10:20,r=2,style="-",dl=0.1,n=100):
```

![Gambar 140](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-140.png)

*Gambar 140*

```text
>plot2d("sin(x)*cos(y)",r=pi,>hue,>levels,n=100):
```

![Gambar 141](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-141.png)

*Gambar 141*

Daerah berikut juga dapat ditandai

$$
a \le f(x,y) \le b.
$$

Hal ini dilakukan dengan memberikan level yang memiliki dua baris.

```text
>plot2d("(x^2+y^2-1)^3-x^2*y^3",r=1.3, ...
>  style="#",color=red,<outline, ...
>  level=[-2;0],n=100):
```

```text
Illegal parameter after named parameter!
Error in:
... yle="#",color=red,<outline,   level=[-2;0],n=100): ...
                                                     ^
```

Level tertentu dapat ditentukan. Sebagai contoh, kita dapat menggambar penyelesaian persamaan seperti

$$
x^3-xy+x^2y^2=1
$$

```text
>plot2d("x^3-x*y+x^2*y^2",r=6,level=1,n=100):
```

![Gambar 142](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-142.png)

*Gambar 142*

```text
>function starplot1 (v, style="/", color=green, lab=none) ...
$  if !holding() then clg; endif;
$  w=window(); window(0,0,1024,1024);
$  h=holding(1);
$  r=max(abs(v))*1.2;
$  setplot(-r,r,-r,r);
$  n=cols(v); t=linspace(0,2pi,n);
$  v=v|v[1]; c=v*cos(t); s=v*sin(t);
$  cl=barcolor(color); st=barstyle(style);
$  loop 1 to n
$    polygon([0,c[#],c[#+1]],[0,s[#],s[#+1]],1);
$    if lab!=none then
$      rlab=v[#]+r*0.1;
$      {col,row}=toscreen(cos(t[#])*rlab,sin(t[#])*rlab);
$      ctext(""+lab[#],col,row-textheight()/2);
$    endif;
$  end;
$  barcolor(cl); barstyle(st);
$  holding(h);
$  window(w);
$endfunction
```

Tidak terdapat kisi atau tanda skala sumbu. Selain itu, seluruh jendela digunakan untuk grafik.

Panggil reset sebelum menguji grafik untuk mengembalikan pengaturan bawaan. Hal ini tidak diperlukan jika grafik dipastikan bekerja.

```text
>reset; starplot1(normal(1,10)+5,color=red,lab=1:10):
```

![Gambar 143](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-143.png)

*Gambar 143*

Terkadang kita ingin menggambar sesuatu yang tidak dapat dilakukan langsung oleh plot2d, tetapi hampir dapat dilakukan.

Pada fungsi berikut, dibuat grafik impuls berskala logaritmik. plot2d dapat membuat grafik logaritmik, tetapi tidak untuk batang impuls.

```text
>function logimpulseplot1 (x,y) ...
$  {x0,y0}=makeimpulse(x,log(y)/log(10));
$  plot2d(x0,y0,>bar,grid=0);
$  h=holding(1);
$  frame();
$  xgrid(ticks(x));
$  p=plot();
$  for i=-10 to 10;
$    if i<=p[4] and i>=p[3] then
$       ygrid(i,yt="10^"+i);
$    endif;
$  end;
$  holding(h);
$endfunction
```

Mari mengujinya dengan nilai berdistribusi eksponensial.

```text
>aspect(1.5); x=1:10; y=-log(random(size(x)))*200; ...
>logimpulseplot1(x,y):
```

![Gambar 144](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-144.png)

*Gambar 144*

Mari menganimasikan kurva 2D menggunakan grafik langsung. Perintah plot(x,y) menggambar kurva pada jendela grafik. setplot(a,b,c,d) menentukan jendela tersebut.

Fungsi wait(0) memaksa grafik tampil di jendela grafik. Jika tidak, penggambaran ulang berlangsung pada selang waktu yang lebih jarang.

```text
>function animliss (n,m) ...
$t=linspace(0,2pi,500);
$f=0;
$c=framecolor(0);
$l=linewidth(2);
$setplot(-1,1,-1,1);
$repeat
$  clg;
$  plot(sin(n*t),cos(m*t+f));
$  wait(0);
$  if testkey() then break; endif;
$  f=f+0.02;
$end;
$framecolor(c);
$linewidth(l);
$endfunction
```

Tekan sembarang tombol untuk menghentikan animasi ini.

```text
>animliss(2,3); // lihat hasilnya, jika sudah puas, tekan ENTER
```

## 12 Grafik Logaritmik

EMT menggunakan parameter "logplot" untuk skala logaritmik. Grafik logaritmik dapat dibuat dengan skala logaritmik pada y menggunakan logplot=1, pada x dan y menggunakan logplot=2, atau pada x menggunakan logplot=3.

- logplot=1: skala logaritmik y
- logplot=2: skala logaritmik x dan y
- logplot=3: skala logaritmik x

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("exp(x^3-x)*x^2",1,5,logplot=1):
```

![Gambar 145](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-145.png)

*Gambar 145*

```text
>plot2d("exp(x+sin(x))",0,100,logplot=1):
```

![Gambar 146](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-146.png)

*Gambar 146*

```text
>plot2d("exp(x+sin(x))",10,100,logplot=2):
```

![Gambar 147](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-147.png)

*Gambar 147*

```text
>plot2d("gamma(x)",1,10,logplot=1):
```

![Gambar 148](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-148.png)

*Gambar 148*

```text
>plot2d("log(x*(2+sin(x/100)))",10,1000,logplot=3):
```

![Gambar 149](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-149.png)

*Gambar 149*

Hal ini juga berlaku untuk grafik data.

```text
>x=10^(1:20); y=x^2-x;
>plot2d(x,y,logplot=2):
```

![Gambar 150](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-150.png)

*Gambar 150*

## 13 Rujukan Lengkap Fungsi plot2d()

  function plot2d (xv, yv, btest, a, b, c, d, xmin, xmax, r, n,  ..   logplot, grid, frame, framecolor, square, color, thickness, style, ..   auto, add, user, delta, points, addpoints, pointstyle, bar, histogram,  ..   distribution, even, steps, own, adaptive, hue, level, contour,  ..   nc, filled, fillcolor, outline, title, xl, yl, maps, contourcolor, ..   contourwidth, ticks, margin, clipping, cx, cy, insimg, spectral,  ..   cgrid, vertical, smaller, dl, niveau, levels)

Fungsi serbaguna untuk menggambar grafik pada bidang (grafik 2D). Fungsi ini dapat menggambar fungsi satu variabel, data, kurva pada bidang, grafik batang, kisi bilangan kompleks, dan grafik implisit fungsi dua variabel.

Parameter

x,y       : persamaan, fungsi, atau vektor data a,b,c,d   : daerah grafik (bawaan a=-2,b=2) r         : jika r ditentukan, maka a=cx-r, b=cx+r, c=cy-r, d=cy+r             r dapat berupa vektor \[rx,ry\] atau \[rx1,rx2,ry1,ry2\]. xmin,xmax : rentang parameter kurva auto      : menentukan rentang y secara otomatis (bawaan) square    : jika true, mempertahankan skala x-y yang sama n         : jumlah interval (bawaan: adaptif) grid      : 0 = tanpa kisi dan label,             1 = hanya sumbu,             2 = kisi normal (lihat jumlah garis kisi di bawah),             3 = sumbu di dalam,             4 = tanpa kisi,             5 = kisi penuh termasuk margin,             6 = tanda skala pada bingkai,             7 = hanya sumbu,             8 = hanya sumbu, dengan tanda skala kecil frame     : 0 = tanpa bingkai framecolor: warna bingkai dan kisi margin    : bilangan antara 0 dan 0.4 untuk margin di sekitar grafik color     : warna kurva. Jika berupa vektor warna, setiap warna digunakan             untuk setiap baris matriks grafik. Untuk grafik titik, gunakan             vektor kolom. Jika digunakan vektor baris atau matriks warna             penuh pada grafik titik, warna diterapkan pada setiap titik data. thickness : ketebalan garis kurva             Nilai dapat kurang dari 1 untuk garis yang sangat tipis. style     : format garis, penanda titik, dan isian.             Untuk titik, gunakan             "\[\]", "\<\>", ".", "..", "...",             "\*", "+", "\|", "-", "o"             "\[\]#", "\<\>#", "o#" (bentuk terisi)             "\[\]w", "\<\>w", "ow" (tidak transparan)             Untuk garis, gunakan             "-", "--", "-.", ".", ".-.", "-.-", "-\>"             Untuk segi banyak terisi atau grafik batang, gunakan             "#", "#O", "O", "/", "\\", "\\/",             "+", "\|", "-", "t" points    : menggambar titik tunggal, bukan segmen garis addpoints : jika true, menggambar segmen garis dan titik add       : menambahkan grafik ke grafik yang sudah ada user      : mengaktifkan interaksi pengguna untuk fungsi delta     : ukuran langkah untuk interaksi pengguna bar       : grafik batang (x adalah batas interval, y adalah nilai interval) histogram : menggambar frekuensi x dalam n subinterval distribution=n : menggambar distribusi x dengan n subinterval even      : menggunakan nilai bilangan bulat untuk histogram otomatis. steps     : menggambar fungsi sebagai fungsi tangga (steps=1,2) adaptive  : menggunakan grafik adaptif (n adalah jumlah langkah minimum) level     : menggambar garis level fungsi implisit dua variabel outline   : menggambar batas rentang level.

Jika nilai level berupa matriks 2 x n, rentang level digambar menggunakan warna dan format isian yang diberikan. Jika outline bernilai true, batas digambar dengan warna kontur. Dengan fitur ini, daerah f(x,y) di antara batas-batas tertentu dapat ditandai.

hue       : menambahkan rona warna pada grafik level untuk menunjukkan nilai fungsi contour   : menggunakan grafik level dengan level otomatis nc        : jumlah garis level otomatis title     : judul grafik (bawaan "") xl, yl    : label sumbu x dan y smaller   : jika \>0, tersedia lebih banyak ruang di sebelah kiri untuk label. vertical  :   Mengaktifkan atau menonaktifkan label vertikal. Pengaturan ini mengubah   variabel global verticallabels secara lokal untuk satu grafik. Nilai 1 hanya   membuat teks vertikal, sedangkan nilai 2 menggunakan label angka vertikal pada sumbu y. filled    : mengisi daerah grafik kurva fillcolor : warna isian batang dan kurva terisi outline   : batas segi banyak terisi logplot   : menentukan grafik logaritmik             1 = skala logaritmik pada y,             2 = skala logaritmik pada x dan y,             3 = skala logaritmik pada x own       :   String yang menunjuk ke prosedur grafik buatan sendiri. Dengan \>user,   interaksi pengguna sama seperti pada plot2d. Rentang diatur sebelum   setiap pemanggilan fungsi tersebut. maps      : memetakan ekspresi (0 lebih cepat); fungsi selalu dipetakan. contourcolor : warna garis kontur contourwidth : lebar garis kontur clipping  : mengaktifkan atau menonaktifkan pemotongan grafik pada batas (bawaan true) title     :   Digunakan untuk mendeskripsikan grafik. Judul muncul di atas grafik.   Label sumbu x dan y dapat ditambahkan dengan xl="string" atau yl="string".   Label lain dapat ditambahkan melalui fungsi label() atau labelbox().   Judul dapat berupa string Unicode atau gambar rumus LaTeX. cgrid     :   Menentukan jumlah garis kisi pada grafik kisi kompleks. Nilainya harus   merupakan pembagi ukuran matriks dikurangi 1 (jumlah subinterval).   cgrid dapat berupa vektor \[cx,cy\].

Ringkasan

Fungsi ini dapat menggambar

- ekspresi, koleksi pemanggilan, atau fungsi satu variabel,
- kurva parametrik,
- data x terhadap data y,
- fungsi implisit,
- grafik batang,
- kisi kompleks,
- segi banyak.

Jika fungsi atau ekspresi diberikan untuk xv, plot2d() menghitung nilai pada rentang yang ditentukan menggunakan fungsi atau ekspresi tersebut. Ekspresi harus menggunakan variabel x. Rentang ditentukan melalui parameter a dan b, kecuali rentang bawaan \[-2,2\] digunakan. Rentang y dihitung otomatis, kecuali c dan d ditentukan, atau diberikan jari-jari r yang menghasilkan rentang \[-r,r\] bagi x dan y. Untuk grafik fungsi, plot2d secara bawaan menggunakan evaluasi adaptif. Untuk mempercepat grafik fungsi rumit, nonaktifkan dengan \<adaptive dan bila perlu kurangi jumlah interval n. Secara bawaan, plot2d() juga menggunakan pemetaan, yaitu menghitung grafik elemen demi elemen. Jika ekspresi atau fungsi dapat menerima vektor x, pemetaan dapat dinonaktifkan dengan \<maps agar evaluasi lebih cepat.

Perhatikan bahwa grafik adaptif selalu dihitung elemen demi elemen. Jika fungsi atau ekspresi ditentukan untuk xv dan yv, plot2d() menghitung kurva dengan nilai xv sebagai koordinat x dan nilai yv sebagai koordinat y. Dalam hal ini, tentukan rentang parameter dengan xmin dan xmax. Ekspresi dalam string harus selalu menggunakan variabel parameter x.

```text
>maximamode off
```

```text
Maxima mode is off
```

## 14 LATIHAN TAMBAHAN — PLOT 2D DENGAN EULER MATH TOOLBOX

Bagian ini memuat 15 latihan dengan 62 subsoal sesuai topik tugas. Rumus ditulis sebagai teks LaTeX pada komentar, agar tidak bergantung pada pemasangan LaTeX. Setiap bagian memuat teori, soal dan perintah EMT, serta interpretasi matematis yang diharapkan. Keluaran dan gambar aktual harus diperoleh dengan menjalankan perintah. Sudut trigonometri dalam radian. Contoh interaktif memerlukan tindakan pengguna; akhiri interaksi sebelum melanjutkan. Soal disusun secara orisinal berdasarkan topik tugas dan pola perintah notebook, bukan kutipan buku yang tidak tersedia.

### LATIHAN 01 — GRAFIK FUNGSI DALAM BENTUK EKSPRESI LANGSUNG

#### 1.1 Uraian Materi (Teori)

Grafik fungsi satu variabel adalah himpunan titik (x,f(x)) pada domain fungsi. Pada EMT, ekspresi dalam tanda kutip dapat langsung diteruskan ke plot2d(). Titik potong sumbu-x memenuhi f(x)=0, sedangkan titik potong sumbu-y adalah (0,f(0)) jika terdefinisi. Ekstrem lokal dapat diselidiki melalui turunan pertama dan kedua. Asimtot adalah garis yang didekati kurva; diskontinuitas harus diperhatikan saat menentukan interval plot.

$$
G_f=\{(x,f(x))\mid x\in D_f\}.
$$

#### 1.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 1.2.a Fungsi polinomial

Gambarkan fungsi pada \[-3,3\]. Tentukan akar, titik potong sumbu-y, dan ekstrem lokal.

$$
f(x)=x^3-3x+2.
$$

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>factor(x^3-3*x+2)
```

```text
                                  2
                           (x - 1)  (x + 2)
```

```text
>solve(x^3-3*x+2=0,x)
```

```text
                           [x = - 2, x = 1]
```

```text
>solve(diff(x^3-3*x+2,x)=0,x)
```

```text
                           [x = - 1, x = 1]
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("x^3-3*x+2",-3,3,color=blue); ...
>plot2d([-2,1,0,-1],[0,0,2,4],>points,>add,color=red):
```

![Gambar 151](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-151.png)

*Gambar 151*

##### 1.2.b Fungsi rasional

Gambarkan pada \[-5,7\], dengan domain dipisah di x=2. Tentukan asimtot.

$$
f(x)=\frac{2x+1}{x-2}=2+\frac{5}{x-2}.
$$

```text
>p2x1=linspace(-5,1.99,700); p2x2=linspace(2.01,7,700);
>plot2d(p2x1,(2*p2x1+1)/(p2x1-2),a=-5,b=7,c=-15,d=15,color=blue); ...
>plot2d(p2x2,(2*p2x2+1)/(p2x2-2),>add,color=blue); ...
>plot2d([2,2],[-15,15],>add,color=red,style="--"); ...
>plot2d([-5,7],[2,2],>add,color=red,style="--"):
```

![Gambar 152](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-152.png)

*Gambar 152*

##### 1.2.c Fungsi trigonometri

Gambarkan pada \[-2\*pi,2\*pi\]. Tentukan amplitudo, periode, dan pergeseran vertikal.

$$
f(x)=2\sin(2x)+1.
$$

```text
>plot2d("2*sin(2*x)+1",-2*pi,2*pi,-1.5,3.5,color=blue):
```

![Gambar 153](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-153.png)

*Gambar 153*

##### 1.2.d Fungsi eksponensial

Gambarkan pada \[-3,3\]; jelaskan simetri, maksimum, dan limit.

$$
f(x)=e^{-x^2}.
$$

```text
>plot2d("exp(-x^2)",-3,3,color=blue):
```

![Gambar 154](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-154.png)

*Gambar 154*

##### 1.2.e Fungsi logaritma

Gambarkan pada domain real yang sesuai. Tentukan titik potong sumbu dan asimtot.

$$
f(x)=\ln(x+2).
$$

```text
>p2log1=linspace(-1.99,5,600);
>plot2d(p2log1,log(p2log1+2),a=-2.5,b=5,c=-5,d=3,color=blue); ...
>plot2d([-2,-2],[-5,3],>add,style="--",color=red); ...
>plot2d([-1,0],[0,log(2)],>points,>add,color=red):
```

![Gambar 155](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-155.png)

*Gambar 155*

#### 1.3 Penjelasan Hasil Penyelesaian

1.3.a Fungsi polinomial: Akar -2 dan 1 (akar ganda); titik potong sumbu-y (0,2). Maksimum lokal (-1,4) dan minimum lokal (1,0), karena turunan kedua 6x berbeda tanda pada kedua titik.

1.3.b Fungsi rasional: Asimtot vertikal x=2 dan horizontal y=2. Cabang kiri menuju minus tak hingga, cabang kanan menuju plus tak hingga ketika mendekati x=2. Rentang y dibatasi agar kedua cabang terlihat.

1.3.c Fungsi trigonometri: Amplitudo 2, periode pi, garis tengah y=1, dan range \[-1,3\].

1.3.d Fungsi eksponensial: Fungsi genap, maksimum (0,1), selalu positif, dan mendekati 0 saat x menuju plus atau minus tak hingga.

1.3.e Fungsi logaritma: Domain x\>-2, asimtot x=-2, titik potong sumbu-x (-1,0), sumbu-y (0,ln 2). Fungsi meningkat.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 02 — GRAFIK FUNGSI DALAM VARIABEL EKSPRESI

#### 2.1 Uraian Materi (Teori)

Rumus dapat disimpan sebagai string dengan := atau ekspresi simbolik dengan &=. Variabel ekspresi dapat dipakai berulang kali dalam plot2d(). Parameter mengubah bentuk tanpa harus menulis ulang struktur rumus. Turunan simbolik diperoleh melalui diff.

$$
(f'(x),f''(x))=\left(\frac{df}{dx},\frac{d^2f}{dx^2}\right).
$$

#### 2.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 2.2.a Ekspresi polinomial

Simpan ekspresi, gambarkan pada \[-3,3\], dan tentukan akar.

$$
p(x)=x^4-4x^2+3.
$$

```text
>p2expr := "x^4-4*x^2+3";
>plot2d(p2expr,-3,3,color=blue); ...
>plot2d([-sqrt(3),-1,1,sqrt(3)],[0,0,0,0],>points,>add,color=red):
```

![Gambar 156](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-156.png)

*Gambar 156*

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>factor(x^4-4*x^2+3)
```

```text
                                         2
                       (x - 1) (x + 1) (x  - 3)
```

```text
>solve(x^4-4*x^2+3=0,x)
```

```text
             [x = - 1, x = 1, x = - sqrt(3), x = sqrt(3)]
```

```text
>maximamode off
```

```text
Maxima mode is off
```

##### 2.2.b Ekspresi dengan parameter

Simpan rumus dan plot pada \[-4,4\] untuk (a,b)=(1,0.5),(1,2),(2,1),(3,1).

$$
f(x)=ae^{-bx^2}.
$$

```text
>p2a=1; p2b=0.5; p2gauss := "p2a*exp(-p2b*x^2)";
>plot2d(p2gauss,-4,4,0,3.3,title="a=1, b=0.5"):
```

![Gambar 157](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-157.png)

*Gambar 157*

```text
>p2b=2; plot2d(p2gauss,-4,4,0,3.3,title="a=1, b=2"):
```

![Gambar 158](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-158.png)

*Gambar 158*

```text
>p2a=2; p2b=1; plot2d(p2gauss,-4,4,0,3.3,title="a=2, b=1"):
```

![Gambar 159](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-159.png)

*Gambar 159*

```text
>p2a=3; plot2d(p2gauss,-4,4,0,3.3,title="a=3, b=1"):
```

![Gambar 160](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-160.png)

*Gambar 160*

##### 2.2.c Ekspresi simbolik dan turunannya

Simpan dengan &=, hitung dua turunan, dan gambar masing-masing pada \[0,6\].

$$
g(x)=x^2e^{-x}.
$$

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,p2g,p2dg,p2ddg);
>maximamode off
```

```text
Maxima mode is off
```

```text
>p2g &= x^2*exp(-x)
```

```text
                                2  - x
                               x  E
```

```text
>p2dg &= diff(p2g,x)
```

```text
                               - x    2  - x
                          2 x E    - x  E
```

```text
>p2ddg &= diff(p2g,x,2)
```

```text
                      2  - x        - x      - x
                     x  E    - 4 x E    + 2 E
```

```text
>plot2d(p2g,0,6,title="g(x)"):
```

![Gambar 161](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-161.png)

*Gambar 161*

```text
>plot2d(p2dg,0,6,title="g'(x)"):
```

![Gambar 162](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-162.png)

*Gambar 162*

```text
>plot2d(p2ddg,0,6,title="g''(x)"):
```

![Gambar 163](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-163.png)

*Gambar 163*

#### 2.3 Penjelasan Hasil Penyelesaian

2.3.a Ekspresi polinomial: Faktorisasi (x²-1)(x²-3) memberikan akar ±1 dan ±sqrt(3). Grafik genap, memiliki dua lembah pada x=±sqrt(2).

2.3.b Ekspresi dengan parameter: Untuk a,b positif, tinggi maksimum a; semakin besar b, semakin sempit kurva. Lebar pada setengah tinggi maksimum adalah 2 sqrt(ln(2)/b).

2.3.c Ekspresi simbolik dan turunannya: Turunan pertama e^{-x}(2x-x²), kedua e^{-x}(x²-4x+2). Maksimum g pada x=2, bernilai 4/e²; perubahan kecekungan terjadi pada x=2±sqrt(2).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 03 — GRAFIK FUNGSI NUMERIK

#### 3.1 Uraian Materi (Teori)

Fungsi numerik didefinisikan dengan function dan :=; argumen tambahan dapat diteruskan melalui parameter titik koma. Fungsi map mendukung masukan vektor. Fungsi komposisi menerapkan fungsi bagian dalam terlebih dahulu.

$$
(f\circ g)(x)=f(g(x)).
$$

#### 3.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 3.2.a Fungsi numerik polinomial

Definisikan fungsi, hitung pada x=-2,-1,0,1,2 dan gambarkan.

$$
f(x)=2x^3-5x+1.
$$

```text
>function p2f31(x) := 2*x^3-5*x+1
>p2f31(-2:2)
```

```text
[-5,  4,  1,  -2,  7]
```

```text
>plot2d("p2f31",-3,3,color=blue); ...
>plot2d(-2:2,p2f31(-2:2),>points,>add,color=red):
```

![Gambar 164](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-164.png)

*Gambar 164*

##### 3.2.b Fungsi numerik berparameter

Gambarkan untuk a=-4,-2,0,2,4 dan bandingkan titik puncak.

$$
f(x,a)=x^2+ax+1.
$$

```text
>function p2f32(x,a) := x^2+a*x+1
>plot2d("p2f32",-4,4,-4,34;-4,color=red); ...
>plot2d("p2f32",-4,4;-2,>add,color=blue); ...
>plot2d("p2f32",-4,4;0,>add,color=black); ...
>plot2d("p2f32",-4,4;2,>add,color=green); ...
>plot2d("p2f32",-4,4;4,>add,color=orange); ...
>labelbox(["a=-4","a=-2","a=0","a=2","a=4"],colors=[red,blue,black,green,orange]):
```

![Gambar 165](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-165.png)

*Gambar 165*

##### 3.2.c Fungsi sepotong-sepotong

Definisikan dengan function map, gambar pada \[-3,4\], dan selidiki kontinuitas di x=0 dan 1.

$$
f(x)=\begin{cases}x^2+1&x<0\\1&0\le x\le1\\2x-1&x>1\end{cases}.
$$

```text
>function map p2f33(x) ...
$  if x<0 then return x^2+1
$  else
$    if x<=1 then return 1
$    else return 2*x-1
$    endif;
$  endif;
$endfunction
>p2f33([-0.001,0,0.001,0.999,1,1.001])
```

```text
[1,  1,  1,  1,  1,  1.002]
```

```text
>plot2d("p2f33",-3,4,color=blue); ...
>plot2d([0,1],[1,1],>points,>add,color=red):
```

![Gambar 166](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-166.png)

*Gambar 166*

##### 3.2.d Komposisi fungsi numerik

Definisikan dan gambarkan kedua komposisi pada \[-3,3\].

$$
f(x)=x^2+1,\quad g(x)=\sin x.
$$

$$
(f\circ g)(x)=1+\sin^2x,\quad(g\circ f)(x)=\sin(x^2+1).
$$

```text
>function p2f34(x) := x^2+1
>function p2g34(x) := sin(x)
>function p2fg34(x) := p2f34(p2g34(x))
>function p2gf34(x) := p2g34(p2f34(x))
>plot2d(["p2fg34(x)","p2gf34(x)"],-3,3,color=[blue,red]); ...
>labelbox(["f(g(x))","g(f(x))"],colors=[blue,red]):
```

![Gambar 167](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-167.png)

*Gambar 167*

#### 3.3 Penjelasan Hasil Penyelesaian

3.3.a Fungsi numerik polinomial: Nilai berturut-turut -5,4,1,-2,7. Grafik kubik berkoefisien utama positif; titik yang ditandai sesuai hasil evaluasi numerik.

3.3.b Fungsi numerik berparameter: Puncak (-a/2,1-a²/4); berturut-turut (2,-3),(1,0),(0,1),(-1,0),(-2,-3). Semua parabola terbuka ke atas.

3.3.c Fungsi sepotong-sepotong: Limit kiri dan kanan di x=0 dan x=1 sama dengan 1, sesuai nilai fungsi. Fungsi kontinu di kedua sambungan, tetapi tidak terdiferensialkan di x=1.

3.3.d Komposisi fungsi numerik: Komposisi pertama periodik dengan periode pi dan range \[1,2\]; komposisi kedua genap dan tidak periodik, berosilasi semakin cepat saat \|x\| bertambah dengan range \[-1,1\].

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 04 — GRAFIK FUNGSI SIMBOLIK

#### 4.1 Uraian Materi (Teori)

Fungsi simbolik menggunakan &= sehingga dapat dimanipulasi oleh Maxima dan dievaluasi atau digambar oleh Euler. Turunan menentukan kemiringan, turunan kedua menentukan kecekungan, dan antiturunan merupakan fungsi yang turunannya sama dengan fungsi asal.

$$
T_n(x)=\sum_{k=0}^{n}\frac{f^{(k)}(0)}{k!}x^k.
$$

#### 4.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 4.2.a Fungsi dan turunan

Tentukan f', f'', titik stasioner dan titik belok. Gambarkan ketiganya.

$$
f(x)=x^3-6x^2+9x+1.
$$

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>solve(diff(x^3-6*x^2+9*x+1,x)=0,x)
```

```text
                            [x = 3, x = 1]
```

```text
>solve(diff(x^3-6*x^2+9*x+1,x,2)=0,x)
```

```text
                               [x = 2]
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>function p2f41(x) &= x^3-6*x^2+9*x+1
```

```text
                          3      2
                         x  - 6 x  + 9 x + 1
```

```text
>function p2d41(x) &= diff(p2f41(x),x)
```

```text
                              2
                           3 x  - 12 x + 9
```

```text
>function p2dd41(x) &= diff(p2f41(x),x,2)
```

```text
                               6 x - 12
```

```text
>plot2d(p2f41,-1,5,color=blue); ...
>plot2d([1,2,3],[5,3,1],>points,>add,color=red):
```

![Gambar 168](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-168.png)

*Gambar 168*

```text
>plot2d(p2d41,-1,5,title="Turunan pertama"):
```

![Gambar 169](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-169.png)

*Gambar 169*

```text
>plot2d(p2dd41,-1,5,title="Turunan kedua"):
```

![Gambar 170](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-170.png)

*Gambar 170*

##### 4.2.b Eksponensial dan trigonometri

Tentukan turunan pertama dan gambarkan keduanya pada \[0,3\*pi\].

$$
g(x)=e^{-x}\sin(2x).
$$

```text
>function p2f42(x) &= exp(-x)*sin(2*x)
```

```text
                             - x
                            E    sin(2 x)
```

```text
>function p2d42(x) &= diff(p2f42(x),x)
```

```text
                      - x             - x
                   2 E    cos(2 x) - E    sin(2 x)
```

```text
>plot2d(["p2f42(x)","p2d42(x)"],0,3*pi,color=[blue,red]); ...
>labelbox(["g","g'"],colors=[blue,red]):
```

![Gambar 171](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-171.png)

*Gambar 171*

##### 4.2.c Fungsi dan antiturunan

Tentukan antiturunan dengan C=0, gambar fungsi dan antiturunannya.

$$
h(x)=3x^2-4x+2.
$$

```text
>function p2f43(x) &= 3*x^2-4*x+2
```

```text
                               2
                            3 x  - 4 x + 2
```

```text
>function p2i43(x) &= integrate(p2f43(x),x)
```

```text
                            3      2
                           x  - 2 x  + 2 x
```

```text
>&diff(p2i43(x),x)
```

```text
                               2
                            3 x  - 4 x + 2
```

```text
>plot2d(["p2f43(x)","p2i43(x)"],-2,3,color=[blue,red]); ...
>labelbox(["h","H"],colors=[blue,red]):
```

![Gambar 172](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-172.png)

*Gambar 172*

##### 4.2.d Pendekatan deret Taylor

Tentukan Taylor cos(x) pada x=0 dengan orde 2,4,6; bandingkan dengan fungsi asli.

$$
T_2=1-\frac{x^2}{2},\quad T_4=T_2+\frac{x^4}{24},\quad T_6=T_4-\frac{x^6}{720}.
$$

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>taylor(cos(x),x,0,2)
```

```text
                                 2
                                x
       /T/                  1 - -- + . . .
                                2
```

```text
>taylor(cos(x),x,0,4)
```

```text
                              2    4
                             x    x
       /T/               1 - -- + -- + . . .
                             2    24
```

```text
>taylor(cos(x),x,0,6)
```

```text
                           2    4    6
                          x    x    x
       /T/            1 - -- + -- - --- + . . .
                          2    24   720
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("cos(x)",-4,4,-3,3,color=black); ...
>plot2d(&taylor(cos(x),x,0,2),>add,color=red); ...
>plot2d(&taylor(cos(x),x,0,4),>add,color=blue); ...
>plot2d(&taylor(cos(x),x,0,6),>add,color=green); ...
>labelbox(["cos(x)","T2","T4","T6"],colors=[black,red,blue,green]):
```

![Gambar 173](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-173.png)

*Gambar 173*

#### 4.3 Penjelasan Hasil Penyelesaian

4.3.a Fungsi dan turunan: Turunan 3x²-12x+9, turunan kedua 6x-12. Maksimum lokal (1,5), minimum lokal (3,1), dan titik belok (2,3).

4.3.b Eksponensial dan trigonometri: Turunan e^{-x}(2cos(2x)-sin(2x)); faktor e^{-x} meredam osilasi fungsi dan turunannya.

4.3.c Fungsi dan antiturunan: H=x³-2x²+2x dengan H(0)=0. H' = h; karena h\>0 di seluruh domain real, H meningkat.

4.3.d Pendekatan deret Taylor: Semua polinomial cocok dekat nol. Orde lebih tinggi memberi pendekatan lebih baik di sekitar pusat; jauh dari nol polinomial tidak mengikuti sifat periodik cosinus.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 05 — MENGGAMBAR BEBERAPA KURVA SEKALIGUS

#### 5.1 Uraian Materi (Teori)

figure(m,n) membagi jendela menjadi panel; figure(k) memilih panel ke-k dan figure(0) mengembalikan jendela penuh. Panel terpisah memudahkan perbandingan fungsi dengan skala berbeda. Gunakan rentang sama jika perbandingan bentuk memerlukannya.

#### 5.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 5.2.a Perbandingan fungsi pangkat

Buat panel 2 x 2 pada \[-2,2\].

$$
f_1=x,\ f_2=x^2,\ f_3=x^3,\ f_4=x^4.
$$

```text
>figure(2,2); ...
>figure(1); plot2d("x",-2,2,title="x"); ...
>figure(2); plot2d("x^2",-2,2,title="x^2"); ...
>figure(3); plot2d("x^3",-2,2,title="x^3"); ...
>figure(4); plot2d("x^4",-2,2,title="x^4"); ...
>figure(0):
```

![Gambar 174](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-174.png)

*Gambar 174*

##### 5.2.b Perbandingan fungsi trigonometri

Buat enam panel untuk fungsi berikut. Hindari asimtot tan dengan memisah interval.

$$
\sin x,\ \cos x,\ \tan x,\ \sin(2x),\ 2\cos x,\ \sin x+\cos x.
$$

```text
>figure(2,3); ...
>figure(1); plot2d("sin(x)",-pi,pi,title="sin(x)"); ...
>figure(2); plot2d("cos(x)",-pi,pi,title="cos(x)"); ...
>figure(3); p2tan=linspace(-pi,-pi/2-0.02,200); plot2d(p2tan,tan(p2tan),a=-pi,b=pi,c=-5,d=5,title="tan(x)"); ...
>p2tan=linspace(-pi/2+0.02,pi/2-0.02,400); plot2d(p2tan,tan(p2tan),>add); ...
>p2tan=linspace(pi/2+0.02,pi,200); plot2d(p2tan,tan(p2tan),>add); ...
>figure(4); plot2d("sin(2*x)",-pi,pi,title="sin(2*x)"); ...
>figure(5); plot2d("2*cos(x)",-pi,pi,title="2*cos(x)"); ...
>figure(6); plot2d("sin(x)+cos(x)",-pi,pi,title="sin(x)+cos(x)"); ...
>figure(0):
```

![Gambar 175](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-175.png)

*Gambar 175*

##### 5.2.c Eksponensial dan inversnya

Buat empat panel dengan domain sesuai.

$$
e^x,\ e^{-x},\ \ln x,\ -\ln x.
$$

```text
>figure(2,2); ...
>figure(1); plot2d("exp(x)",-3,3,title="exp(x)"); ...
>figure(2); plot2d("exp(-x)",-3,3,title="exp(-x)"); ...
>figure(3); plot2d("log(x)",0.05,5,title="log(x)"); ...
>figure(4); plot2d("-log(x)",0.05,5,title="-log(x)"); ...
>figure(0):
```

![Gambar 176](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-176.png)

*Gambar 176*

#### 5.3 Penjelasan Hasil Penyelesaian

5.3.a Perbandingan fungsi pangkat: Pangkat ganjil simetris terhadap titik asal; pangkat genap simetris terhadap sumbu-y. Pada \|x\|\>1, nilai mutlak pangkat tinggi tumbuh lebih cepat.

5.3.b Perbandingan fungsi trigonometri: Sinus dan cosinus berperiode 2pi dan amplitudo 1; tan berperiode pi tanpa amplitudo terbatas, dengan asimtot x=pi/2+k\*pi. sin(2x) berperiode pi, 2cos(x) beramplitudo 2, dan sin(x)+cos(x) beramplitudo sqrt(2).

5.3.c Eksponensial dan inversnya: exp(x) dan ln(x) saling invers; exp(-x) dan -ln(x) juga saling invers. Eksponensial berdomain real dengan range positif, logaritma berdomain positif dengan range real.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 06 — BEBERAPA KURVA DALAM SATU BIDANG KOORDINAT

#### 6.1 Uraian Materi (Teori)

Parameter \>add mempertahankan bidang koordinat dari plot sebelumnya. Tetapkan rentang yang mencakup kurva-kurva penting sejak plot pertama. Titik potong diperoleh dari f(x)=g(x). Garis singgung memiliki gradien f'(a), sedangkan garis normal memiliki gradien -1/f'(a) jika f'(a) tidak nol.

$$
y-f(a)=f'(a)(x-a).
$$

#### 6.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 6.2.a Fungsi dan invers

Gambarkan $y=e^x$, $y=\ln x$, dan $y=x$ pada bidang yang sama. Jelaskan simetrinya.

```text
>aspect(1);
>plot2d("exp(x)",-3,5,-3,5,color=blue); ...
>p2logx=linspace(exp(-3),5,600); plot2d(p2logx,log(p2logx),>add,color=red); ...
>plot2d("x",>add,color=black,style="--"); ...
>labelbox(["exp(x)","log(x)","y=x"],colors=[blue,red,black],styles=["-","-","--"]):
```

![Gambar 177](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-177.png)

*Gambar 177*

##### 6.2.b Titik potong dua kurva

Tentukan dan tandai titik potong y=x^2-2x dan y=x+4 menggunakan Maxima.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>solve(x^2-2*x=x+4,x)
```

```text
                           [x = 4, x = - 1]
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("x^2-2*x",-3,5,-2,16,color=blue); ...
>plot2d("x+4",>add,color=red); ...
>plot2d([-1,4],[3,8],>points,>add,color=black):
```

![Gambar 178](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-178.png)

*Gambar 178*

##### 6.2.c Fungsi trigonometri

Gambarkan $y=\sin x$ dan $y=\cos x$ pada $[0,2\pi]$, tandai titik potong dan jelaskan fase.

```text
>plot2d("sin(x)",0,2*pi,-1.2,1.2,color=blue); ...
>plot2d("cos(x)",>add,color=red,style="--"); ...
>plot2d([pi/4,5*pi/4],[sqrt(2)/2,-sqrt(2)/2],>points,>add); ...
>labelbox(["sin(x)","cos(x)"],colors=[blue,red],styles=["-","--"]):
```

![Gambar 179](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-179.png)

*Gambar 179*

##### 6.2.d Garis singgung dan garis normal

Tentukan persamaan kedua garis pada titik (1,2) dan gambarkan bersama f(x)=x^2+1.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>at(diff(x^2+1,x),x=1)
```

```text
                                  2
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d("x^2+1",-2,3,-4,11,color=blue); ...
>plot2d("2*x",>add,color=red); ...
>plot2d("-x/2+2.5",>add,color=green); ...
>plot2d(1,2,>points,>add); ...
>labelbox(["f","Singgung","Normal"],colors=[blue,red,green]):
```

![Gambar 180](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-180.png)

*Gambar 180*

#### 6.3 Penjelasan Hasil Penyelesaian

6.3.a Fungsi dan invers: Grafik exp dan ln merupakan pencerminan terhadap y=x. Titik (0,1) pada exp berpasangan dengan (1,0) pada ln. Untuk simetri visual, skala kedua sumbu harus sama.

6.3.b Titik potong dua kurva: Persamaan x²-3x-4=0 memberi x=-1 dan x=4; titik potong (-1,3) dan (4,8).

6.3.c Fungsi trigonometri: Titik potong pada $x=\pi/4$ dan $5\pi/4$; $\cos(x)=\sin(x+\pi/2)$, sehingga cosinus mendahului sinus sebesar $\pi/2$.

6.3.d Garis singgung dan garis normal: Gradien singgung 2; garis y=2x. Gradien normal -1/2; garis y=-x/2+5/2. Hasil kali gradien -1.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 07 — LABEL SUMBU, LABEL KURVA, DAN LEGEND

#### 7.1 Uraian Materi (Teori)

Judul dan label sumbu ditentukan melalui title, xl, dan yl. label() menempatkan keterangan pada koordinat tertentu. labelbox() menghubungkan nama kurva dengan warna atau style garis, sehingga pembaca dapat menafsirkan grafik dengan tepat.

#### 7.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 7.2.a Grafik gerak parabola

Gambarkan $h(t)=20t-5t^2$ pada $0\le t\le4$. Beri judul, label waktu (s), ketinggian (m), titik maksimum, dan titik kembali ke tanah.

```text
>plot2d("20*x-5*x^2",0,4,-2,24,title="Grafik Gerak Parabola",xl="Waktu (s)",yl="Ketinggian (m)",color=blue); ...
>plot2d([0,2,4],[0,20,0],>points,>add,color=red); ...
>label("Maksimum (2,20)",2,20,pos="bc"); ...
>label("Tanah (4,0)",4,0,pos="cl"):
```

![Gambar 181](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-181.png)

*Gambar 181*

##### 7.2.b Grafik fungsi dan turunan

Gambarkan f(x)=x^3-3x beserta turunan pertama dan kedua dengan warna berbeda dan legend.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>maximamode off
```

```text
Maxima mode is off
```

```text
>function p2f72(x) &= x^3-3*x
```

```text
                                3
                               x  - 3 x
```

```text
>function p2d72(x) &= diff(p2f72(x),x)
```

```text
                                  2
                               3 x  - 3
```

```text
>function p2dd72(x) &= diff(p2f72(x),x,2)
```

```text
                                 6 x
```

```text
>plot2d(["p2f72(x)","p2d72(x)","p2dd72(x)"],-2,2,-13,13,color=[blue,red,green],xl="x",yl="y",title="Fungsi dan Turunan"); ...
>labelbox(["f","f'","f''"],colors=[blue,red,green]):
```

![Gambar 182](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-182.png)

*Gambar 182*

##### 7.2.c Grafik osilasi teredam

Gambarkan pada \[0,15\] dengan judul, label sumbu, label kurva, dan legend.

$$
y=e^{-0.2t}\cos(3t),\quad y=\pm e^{-0.2t}.
$$

```text
>plot2d("exp(-0.2*x)*cos(3*x)",0,15,-1.2,1.2,color=blue,title="Grafik Osilasi Teredam",xl="Waktu (t)",yl="Amplitudo"); ...
>plot2d("exp(-0.2*x)",>add,color=red,style="--"); ...
>plot2d("-exp(-0.2*x)",>add,color=green,style="--"); ...
>label("Pembatas atas",5,exp(-1),pos="bc"); ...
>labelbox(["Osilasi","Pembatas atas","Pembatas bawah"],colors=[blue,red,green],styles=["-","--","--"]):
```

![Gambar 183](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-183.png)

*Gambar 183*

#### 7.3 Penjelasan Hasil Penyelesaian

7.3.a Grafik gerak parabola: Benda mulai di tanah pada t=0, mencapai 20 m pada t=2 s, lalu kembali ke tanah pada t=4 s. Grafik parabola terbuka ke bawah.

7.3.b Grafik fungsi dan turunan: Turunan pertama 3x²-3, turunan kedua 6x. Akar f' pada ±1 menunjukkan ekstrem; akar f'' di nol menunjukkan titik belok.

7.3.c Grafik osilasi teredam: Kurva berada di antara dua pembatas eksponensial. Amplitudo mengecil menuju nol, sedangkan periode faktor cosinus 2pi/3 tetap.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 08 — UKURAN, FORMAT, DAN WARNA KURVA

#### 8.1 Uraian Materi (Teori)

aspect() mengatur rasio tampilan; style mengatur pola garis; thickness mengatur ketebalan; color menggunakan konstanta warna atau rgb(r,g,b) dengan komponen 0 sampai 1. grid mengatur garis kisi, sumbu dan tanda skala. Pengaturan grafis tidak mengubah fungsi matematika.

#### 8.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 8.2.a Pengaturan rasio gambar

Gambarkan f(x)=x^3-x pada \[-2,2\] dengan rasio 1:1, 1.5:1, 2:1, dan 3:1.

```text
>aspect(1); plot2d("x^3-x",-2,2,-6,6,title="1:1"):
```

![Gambar 184](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-184.png)

*Gambar 184*

```text
>aspect(1.5); plot2d("x^3-x",-2,2,-6,6,title="1.5:1"):
```

![Gambar 185](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-185.png)

*Gambar 185*

```text
>aspect(2); plot2d("x^3-x",-2,2,-6,6,title="2:1"):
```

![Gambar 186](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-186.png)

*Gambar 186*

```text
>aspect(3); plot2d("x^3-x",-2,2,-6,6,title="3:1"):
```

![Gambar 187](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-187.png)

*Gambar 187*

```text
>aspect(1.5);
```

##### 8.2.b Pengaturan format garis

Gambarkan $f(x)=\sin x$ dalam empat panel dengan style dan ketebalan berbeda.

```text
>figure(2,2); ...
>figure(1); plot2d("sin(x)",0,2*pi,style="-",thickness=1); ...
>figure(2); plot2d("sin(x)",0,2*pi,style="--",thickness=2); ...
>figure(3); plot2d("sin(x)",0,2*pi,style=".",thickness=2); ...
>figure(4); plot2d("sin(x)",0,2*pi,style="-.",thickness=3); ...
>figure(0):
```

![Gambar 188](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-188.png)

*Gambar 188*

##### 8.2.c Pengaturan warna

Gambarkan y=x, y=x^2, y=x^3, y=x^4 dengan warna hitam, merah, biru, hijau; gunakan pula warna RGB.

```text
>plot2d(["x","x^2","x^3","x^4"],-2,2,color=[black,red,blue,green]); ...
>labelbox(["x","x^2","x^3","x^4"],colors=[black,red,blue,green]):
```

![Gambar 189](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-189.png)

*Gambar 189*

```text
>plot2d(["x","x^2","x^3","x^4"],-2,2,color=[rgb(0,0,0),rgb(0.8,0.1,0.1),rgb(0.1,0.2,0.8),rgb(0.1,0.6,0.2)]):
```

![Gambar 190](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-190.png)

*Gambar 190*

##### 8.2.d Pengaturan grid

Gambarkan $f(x)=\cos x$ dengan grid=0,1,2,3,4,6.

```text
>figure(2,3); ...
>figure(1); plot2d("cos(x)",0,2*pi,grid=0,title="grid=0"); ...
>figure(2); plot2d("cos(x)",0,2*pi,grid=1,title="grid=1"); ...
>figure(3); plot2d("cos(x)",0,2*pi,grid=2,title="grid=2"); ...
>figure(4); plot2d("cos(x)",0,2*pi,grid=3,title="grid=3"); ...
>figure(5); plot2d("cos(x)",0,2*pi,grid=4,title="grid=4"); ...
>figure(6); plot2d("cos(x)",0,2*pi,grid=6,title="grid=6"); ...
>figure(0):
```

![Gambar 191](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-191.png)

*Gambar 191*

#### 8.3 Penjelasan Hasil Penyelesaian

8.3.a Pengaturan rasio gambar: Rasio besar memberi tampilan lebih lebar. Akar -1,0,1 dan nilai fungsi tetap sama; kemiringan yang terlihat dapat berubah karena skala tampilan.

8.3.b Pengaturan format garis: Keempat panel menunjukkan sinus yang sama. Pola dan ketebalan berbeda membantu membedakan kurva.

8.3.c Pengaturan warna: Warna membedakan empat fungsi tanpa mengubah data. RGB memungkinkan pemilihan warna secara lebih rinci.

8.3.d Pengaturan grid: grid=0 menghilangkan grid dan label; grid=1 menekankan sumbu, grid=2 kisi normal, grid=3 sumbu di dalam, grid=4 tanpa kisi, dan grid=6 tanda skala pada bingkai. Tampilan mengikuti versi EMT.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 09 — SEKUMPULAN KURVA DENGAN SATU PERINTAH PLOT2D

#### 9.1 Uraian Materi (Teori)

plot2d() menerima vektor ekspresi string, atau data matriks dengan satu kurva pada setiap baris. Vektor kolom parameter dan vektor baris sampel menghasilkan matriks melalui operasi EMT. Polinomial Bernstein membentuk basis partisi satu.

$$
B_{k,n}(x)=\binom{n}{k} x^k(1-x)^{n-k}.
$$

#### 9.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 9.2.a Vektor ekspresi

Gambarkan $y=\sin x$, $y=\sin(2x)$, $y=\sin(3x)$ sekaligus pada $[0,2\pi]$.

```text
>plot2d(["sin(x)","sin(2*x)","sin(3*x)"],0,2*pi,color=[blue,red,green]); ...
>labelbox(["sin(x)","sin(2*x)","sin(3*x)"],colors=[blue,red,green]):
```

![Gambar 192](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-192.png)

*Gambar 192*

##### 9.2.b Keluarga fungsi pangkat

Gambarkan $f_n(x)=x^n$ untuk $n=1,2,\ldots,10$ pada $[0,1]$ dengan matriks dan satu plot2d.

```text
>p2x92=linspace(0,1,300); p2n92=(1:10)';
>p2y92=p2x92^p2n92;
>plot2d(p2x92,p2y92,color=1:10):
```

![Gambar 193](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-193.png)

*Gambar 193*

##### 9.2.c Keluarga kurva Gaussian

Gambarkan f\_a(x)=e^{-ax^2}, a=0.25,0.5,1,2,4 dalam satu perintah plot2d.

```text
>p2x93=linspace(-4,4,500); p2a93=[0.25,0.5,1,2,4]';
>p2y93=exp(-p2a93*p2x93^2);
>plot2d(p2x93,p2y93,color=[black,red,blue,green,orange]); ...
>labelbox(["a=0.25","a=0.5","a=1","a=2","a=4"],colors=[black,red,blue,green,orange]):
```

![Gambar 194](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-194.png)

*Gambar 194*

##### 9.2.d Polinomial Bernstein

Gambarkan $B_{k,5}(x)=\binom{5}{k} x^k(1-x)^{5-k}$, $k=0,...,5$ pada $[0,1]$. Verifikasi $\sum_{k=0}^5B_{k,5}(x)=1$.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>expand(sum(binomial(5,k)*x^k*(1-x)^(5-k),k,0,5))
```

```text
                                  1
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>plot2d(["(1-x)^5","5*x*(1-x)^4","10*x^2*(1-x)^3","10*x^3*(1-x)^2","5*x^4*(1-x)","x^5"],0,1,color=1:6):
```

![Gambar 195](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-195.png)

*Gambar 195*

#### 9.3 Penjelasan Hasil Penyelesaian

9.3.a Vektor ekspresi: Amplitudo semua 1. Periode berturut-turut 2pi, pi, 2pi/3; jumlah osilasi pada interval bertambah sesuai koefisien.

9.3.b Keluarga fungsi pangkat: Semua kurva melalui (0,0) dan (1,1). Untuk 0\<x\<1, semakin besar n semakin kecil x^n.

9.3.c Keluarga kurva Gaussian: Semua kurva bernilai 1 di x=0; a yang lebih besar menghasilkan kurva lebih sempit. Ini keluarga bentuk Gaussian, bukan otomatis fungsi densitas ternormalisasi.

9.3.d Polinomial Bernstein: Jumlah tepat 1 menurut teorema binomial (x+1-x)^5. Setiap basis nonnegatif pada \[0,1\]; basis pertama dan terakhir bernilai 1 pada ujung masing-masing.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 10 — GRAFIK INTERAKTIF

#### 10.1 Uraian Materi (Teori)

Parameter \>user mengaktifkan pergeseran dan perbesaran grafik. dragvalues() mengubah parameter suatu fungsi melalui kontrol interaktif. Pengguna dapat mengamati pengaruh parameter tanpa mengubah persamaan secara manual. Tekan Enter untuk mengakhiri setiap interaksi sesuai petunjuk EMT; hasil gambar merekam keadaan saat interaksi selesai.

#### 10.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 10.2.a Eksplorasi grafik fungsi

Gambarkan f(x)=x^3-3x+1 dengan \>user, perbesar di sekitar ekstrem lokal, dan amati perubahan tampilan.

```text
>plot2d("x^3-3*x+1",-3,3,>user,title="Zoom +/-; geser dengan panah; Enter untuk selesai"):
```

![Gambar 196](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-196.png)

*Gambar 196*

##### 10.2.b Parabola dengan parameter interaktif

Gunakan dragvalues untuk a pada \[-3,3\], h dan k pada \[-2,2\].

$$
f(x)=a(x-h)^2+k.
$$

```text
>function p2drag102([a,h,k]) := plot2d("a*(x-h)^2+k",-4,4,-12,12;a,h,k);
>dragvalues("p2drag102",["a","h","k"],[1,0,0],[[-3,3];[-2,2];[-2,2]],heading="Ubah parameter parabola; Enter untuk selesai"):
```

![Gambar 197](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-197.png)

*Gambar 197*

```text
>plot2d(["(x-1)^2+1","-(x+1)^2-1","0"],-4,4,-12,12,color=[blue,red,green]):
```

![Gambar 198](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-198.png)

*Gambar 198*

##### 10.2.c Fungsi trigonometri interaktif

Buat pengaturan A pada \[1,4\], omega pada \[0.5,4\], fase phi pada \[-pi,pi\].

$$
f(x)=A\sin(\omega x+\varphi).
$$

```text
>function p2drag103([a,w,p]) := plot2d("a*sin(w*x+p)",-2*pi,2*pi,-4.5,4.5;a,w,p);
>dragvalues("p2drag103",["A","omega","phi"],[2,1,0],[[1,4];[0.5,4];[-pi,pi]],heading="Ubah amplitudo, frekuensi dan fase"):
```

![Gambar 199](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-199.png)

*Gambar 199*

```text
>plot2d(["2*sin(x)","3*sin(2*x+pi/4)"],-2*pi,2*pi,-4.5,4.5,color=[blue,red]):
```

![Gambar 200](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-200.png)

*Gambar 200*

#### 10.3 Penjelasan Hasil Penyelesaian

10.3.a Eksplorasi grafik fungsi: Maksimum lokal (-1,3) dan minimum lokal (1,-1). Zoom mengubah jangkauan tampilan, bukan persamaan. Catat sendiri keadaan akhir yang dipilih.

10.3.b Parabola dengan parameter interaktif: a positif membuka ke atas, negatif ke bawah; \|a\| lebih besar memberi bentuk lebih sempit. h menggeser horizontal, k vertikal. Untuk a=0 fungsi konstan y=k. Grafik kedua adalah contoh statis, bukan hasil pilihan interaktif.

10.3.c Fungsi trigonometri interaktif: Amplitudo A, periode 2pi/omega, pergeseran horizontal -phi/omega. Grafik statis memperlihatkan dua kombinasi parameter; hasil pilihan interaktif bergantung pada tindakan pengguna.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 11 — KURVA FUNGSI PARAMETRIK

#### 11.1 Uraian Materi (Teori)

Kurva parametrik ditentukan oleh pasangan x(t),y(t). Berbeda dari grafik y=f(x), kurva dapat memiliki beberapa nilai y untuk satu x. EMT menerima dua vektor koordinat berpasangan atau dua ekspresi dengan xmin dan xmax sebagai rentang parameter. Gunakan skala sumbu sama untuk menampilkan geometri dengan tepat.

$$
C=\{(x(t),y(t))\mid t\in[a,b]\}.
$$

#### 11.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 11.2.a Lingkaran

Gambarkan $x(t)=3\cos t$, $y(t)=3\sin t$ untuk $0\le t\le2\pi$. Tentukan pusat, jari-jari, dan persamaan Kartesius.

```text
>aspect(1); p2t111=linspace(0,2*pi,600);
>plot2d(3*cos(p2t111),3*sin(p2t111),r=3.5,color=blue):
```

![Gambar 201](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-201.png)

*Gambar 201*

##### 11.2.b Elips

Gambarkan $x(t)=4\cos t$, $y(t)=2\sin t$ pada $[0,2\pi]$. Tentukan persamaan, panjang sumbu, dan fokus.

```text
>p2t112=linspace(0,2*pi,600);
>plot2d(4*cos(p2t112),2*sin(p2t112),r=4.5,color=blue); ...
>plot2d([-sqrt(12),sqrt(12)],[0,0],>points,>add,color=red):
```

![Gambar 202](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-202.png)

*Gambar 202*

##### 11.2.c Kurva Lissajous

Gambarkan $x(t)=\sin(3t)$, $y(t)=\cos(2t)$ pada $[0,2\pi]$, lalu bandingkan dengan koefisien (2,3) dan (3,4).

```text
>p2t113=linspace(0,2*pi,1200);
>plot2d(sin(3*p2t113),cos(2*p2t113),r=1.2,title="(3,2)"):
```

![Gambar 203](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-203.png)

*Gambar 203*

```text
>plot2d(sin(2*p2t113),cos(3*p2t113),r=1.2,title="(2,3)"):
```

![Gambar 204](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-204.png)

*Gambar 204*

```text
>plot2d(sin(3*p2t113),cos(4*p2t113),r=1.2,title="(3,4)"):
```

![Gambar 205](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-205.png)

*Gambar 205*

##### 11.2.d Sikloid

Gambarkan $x(t)=2(t-\sin t)$, $y(t)=2(1-\cos t)$ pada $[0,4\pi]$. Tentukan tinggi maksimum dan jarak antartitik cusp.

```text
>aspect(2); p2t114=linspace(0,4*pi,1000);
>plot2d(2*(p2t114-sin(p2t114)),2*(1-cos(p2t114)),color=blue,>square):
```

![Gambar 206](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-206.png)

*Gambar 206*

##### 11.2.e Spiral Archimedes

Gambarkan $x(t)=t\cos t$, $y(t)=t\sin t$ pada $[0,6\pi]$. Jelaskan hubungan jarak dengan t.

```text
>aspect(1); p2t115=linspace(0,6*pi,1500);
>plot2d(p2t115*cos(p2t115),p2t115*sin(p2t115),r=20,color=blue):
```

![Gambar 207](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-207.png)

*Gambar 207*

#### 11.3 Penjelasan Hasil Penyelesaian

11.3.a Lingkaran: Pusat (0,0), jari-jari 3. Identitas cos²+sin²=1 memberi x²+y²=9; kurva berputar berlawanan arah jarum jam.

11.3.b Elips: Persamaan x²/16+y²/4=1, sumbu mayor 8 dan minor 4. Fokus (±2sqrt(3),0).

11.3.c Kurva Lissajous: Rasio frekuensi menentukan jumlah osilasi sepanjang sumbu dan pola persilangan. Ketiga pasangan integer menghasilkan kurva tertutup pada interval satu putaran parameter.

11.3.d Sikloid: Tinggi maksimum 4 pada t=pi dan 3pi. Titik cusp berada pada t=0,2pi,4pi dengan jarak horizontal 4pi; kurva menggambarkan titik pada lingkaran berjari-jari 2 yang menggelinding.

11.3.e Spiral Archimedes: Jarak dari pusat sqrt(x²+y²)=t. Setiap putaran menambah jari-jari sebesar 2pi. Kurva membentuk tiga putaran.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 12 — KURVA FUNGSI IMPLISIT

#### 12.1 Uraian Materi (Teori)

Kurva implisit berupa himpunan titik yang memenuhi F(x,y)=c. plot2d dengan level=c menghitung kontur pada kisi dua dimensi. Parameter n mengatur resolusi; kurva yang rumit dapat membutuhkan kisi lebih rapat. Lingkaran, elips, dan hiperbola merupakan contoh irisan kerucut.

$$
C_c=\{(x,y):F(x,y)=c\}.
$$

#### 12.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 12.2.a Lingkaran

Gambarkan x^2+y^2-9=0 dan bandingkan dengan hasil parametrik Latihan 11a.

```text
>aspect(1); plot2d("x^2+y^2-9",r=3.5,level=0,n=150,contourcolor=blue):
```

![Gambar 208](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-208.png)

*Gambar 208*

##### 12.2.b Elips

Gambarkan $\frac{x^2}{16}+\frac{y^2}{9}=1$. Tentukan pusat, panjang sumbu, dan fokus.

```text
>plot2d("x^2/16+y^2/9",r=4.5,level=1,n=160,contourcolor=blue); ...
>plot2d([-sqrt(7),sqrt(7)],[0,0],>points,>add,color=red):
```

![Gambar 209](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-209.png)

*Gambar 209*

##### 12.2.c Hiperbola

Gambarkan $\frac{x^2}{4}-\frac{y^2}{9}=1$ beserta asimtotnya.

```text
>plot2d("x^2/4-y^2/9",r=6,level=1,n=180,contourcolor=blue); ...
>plot2d("1.5*x",>add,color=red,style="--"); ...
>plot2d("-1.5*x",>add,color=red,style="--"):
```

![Gambar 210](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-210.png)

*Gambar 210*

##### 12.2.d Lemniskat Bernoulli

Gambarkan (x^2+y^2)^2=4(x^2-y^2) dan jelaskan simetri.

```text
>plot2d("(x^2+y^2)^2-4*(x^2-y^2)",r=2.5,level=0,n=200,contourcolor=blue):
```

![Gambar 211](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-211.png)

*Gambar 211*

##### 12.2.e Kurva berbentuk hati

Gambarkan (x^2+y^2-1)^3-x^2y^3=0 dengan n=50,100,200. Bandingkan kehalusan.

```text
>plot2d("(x^2+y^2-1)^3-x^2*y^3",r=1.5,level=0,n=50,contourcolor=red,title="n=50"):
```

![Gambar 212](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-212.png)

*Gambar 212*

```text
>plot2d("(x^2+y^2-1)^3-x^2*y^3",r=1.5,level=0,n=100,contourcolor=red,title="n=100"):
```

![Gambar 213](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-213.png)

*Gambar 213*

```text
>plot2d("(x^2+y^2-1)^3-x^2*y^3",r=1.5,level=0,n=200,contourcolor=red,title="n=200"):
```

![Gambar 214](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-214.png)

*Gambar 214*

##### 12.2.f Kurva level

Gambarkan F(x,y)=x^2+2y^2 untuk level 1,2,4,8,16.

```text
>plot2d("x^2+2*y^2",r=4.5,level=[1,2,4,8,16],n=180,contourcolor=blue):
```

![Gambar 215](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-215.png)

*Gambar 215*

#### 12.3 Penjelasan Hasil Penyelesaian

12.3.a Lingkaran: Himpunan titik sama dengan lingkaran parametrik berjari-jari 3. Kontur implisit dihitung melalui kisi, sehingga ketelitian tampilan dipengaruhi resolusi.

12.3.b Elips: Pusat (0,0); panjang sumbu mayor 8, minor 6; fokus (±sqrt(7),0).

12.3.c Hiperbola: Cabang membuka ke kanan dan kiri dengan puncak (±2,0). Asimtot y=±3x/2. Kurva simetris terhadap kedua sumbu.

12.3.d Lemniskat Bernoulli: Kurva berbentuk dua gelung horizontal yang bertemu di asal; simetris terhadap kedua sumbu. Dalam koordinat polar, r²=4cos(2 theta).

12.3.e Kurva berbentuk hati: Kurva simetris terhadap sumbu-y. Resolusi lebih tinggi umumnya memperhalus kontur, terutama di sekitar lekukan dan ujung; komputasi lebih banyak. Periksa tampilan aktual di EMT.

12.3.f Kurva level: Setiap kontur adalah elips dengan semisumbu sqrt(c) dan sqrt(c/2). Rasio semisumbu tetap sqrt(2); ukuran meningkat sebanding dengan sqrt(c).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 13 — KURVA FUNGSI KOMPLEKS

#### 13.1 Uraian Materi (Teori)

Bilangan kompleks z=x+iy direpresentasikan sebagai titik (x,y). EMT menggunakan I sebagai satuan imajiner dan plot2d menerima vektor atau kisi kompleks. Rumus Euler menghubungkan eksponensial kompleks dengan trigonometri. Transformasi kompleks memetakan titik atau kisi ke bidang hasil.

$$
e^{it}=\cos t+i\sin t,\quad |z|=\sqrt{x^2+y^2}.
$$

#### 13.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 13.2.a Lingkaran pada bidang kompleks

Gambarkan $z(t)=2e^{it}$, $0\le t\le2\pi$; jelaskan modulus dan argumen.

```text
>aspect(1); p2t131=linspace(0,2*pi,600);
>p2z131=2*exp(I*p2t131);
>plot2d(p2z131,r=2.5,xl="Real",yl="Imajiner",color=blue):
```

![Gambar 216](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-216.png)

*Gambar 216*

##### 13.2.b Spiral kompleks

Gambarkan $z(t)=e^{(0.1+i)t}$, $0\le t\le6\pi$.

```text
>p2t132=linspace(0,6*pi,1200);
>p2z132=exp((0.1+I)*p2t132);
>plot2d(p2z132,r=7,xl="Real",yl="Imajiner",color=blue):
```

![Gambar 217](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-217.png)

*Gambar 217*

##### 13.2.c Penjumlahan eksponensial kompleks

Gambarkan $z(t)=e^{it}+\frac{1}{2}e^{5it}$ pada $[0,2\pi]$. Bandingkan koefisien 0.25,0.5,0.75.

```text
>p2t133=linspace(0,2*pi,1200);
>plot2d(exp(I*p2t133)+0.25*exp(5*I*p2t133),r=2,title="Koefisien 0.25"):
```

![Gambar 218](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-218.png)

*Gambar 218*

```text
>plot2d(exp(I*p2t133)+0.5*exp(5*I*p2t133),r=2,title="Koefisien 0.5"):
```

![Gambar 219](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-219.png)

*Gambar 219*

```text
>plot2d(exp(I*p2t133)+0.75*exp(5*I*p2t133),r=2,title="Koefisien 0.75"):
```

![Gambar 220](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-220.png)

*Gambar 220*

##### 13.2.d Transformasi kompleks

Gambarkan kisi $-2\le\operatorname{Re}z\le2$, $-2\le\operatorname{Im}z\le2$ dan hasil $w=z^2$.

```text
>p2re134=linspace(-2,2,40); p2im134=p2re134';
>p2z134=p2re134+I*p2im134;
>plot2d(p2z134,r=2.3,cgrid=5,title="Bidang z",xl="Real",yl="Imajiner"):
```

![Gambar 221](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-221.png)

*Gambar 221*

```text
>plot2d(p2z134^2,r=8.5,cgrid=5,title="Bidang w=z^2",xl="Real",yl="Imajiner"):
```

![Gambar 222](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-222.png)

*Gambar 222*

#### 13.3 Penjelasan Hasil Penyelesaian

13.3.a Lingkaran pada bidang kompleks: Modulus konstan 2, argumen t modulo 2pi. Kurva lingkaran berpusat di asal.

13.3.b Spiral kompleks: Modulus e^(0.1t) meningkat dari 1 hingga e^(0.6pi), sekitar 6.59. Argumen bertambah linear, membentuk spiral logaritmik tiga putaran.

13.3.c Penjumlahan eksponensial kompleks: Simetri rotasi orde empat karena z(t+pi/2)=i z(t). Koefisien kedua mengubah besar penyimpangan dari lingkaran dasar; amati gelung yang terbentuk.

13.3.d Transformasi kompleks: Untuk z=x+iy, w=(x²-y²)+2ixy. Garis kisi yang tidak melalui asal umumnya menjadi parabola, sedangkan sumbu menjadi bagian sumbu real. Modulus dikuadratkan dan argumen digandakan.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 14 — DAERAH YANG DIBATASI BEBERAPA KURVA

#### 14.1 Uraian Materi (Teori)

Daerah antara dua grafik kontinu dapat diisi dengan menggabungkan titik kurva atas dari kiri ke kanan dan titik kurva bawah dari kanan ke kiri, membentuk batas tertutup. plot2d dengan \>filled mengarsir batas poligonal tersebut. Luas daerah dihitung dengan integral selisih fungsi atas dan bawah; jika urutan berubah, pisahkan pada titik potong.

$$
L=\int_a^b|f(x)-g(x)|\,dx.
$$

#### 14.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 14.2.a Daerah antara garis dan parabola

Tentukan titik potong y=x^2 dan y=2x, arsir daerah, hitung luas.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>solve(x^2=2*x,x)
```

```text
                            [x = 0, x = 2]
```

```text
>integrate(2*x-x^2,x,0,2)
```

```text
                                  4
                                  -
                                  3
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>p2u141=linspace(0,2,400); p2v141=2-p2u141;
>plot2d(p2u141|p2v141,(2*p2u141)|(p2v141^2),a=-0.5,b=2.5,c=-0.5,d=5,>filled,style="/",fillcolor=lightblue); ...
>plot2d("x^2",>add,color=blue); plot2d("2*x",>add,color=red):
```

![Gambar 223](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-223.png)

*Gambar 223*

##### 14.2.b Daerah antara dua parabola

Tentukan batas, arsir daerah antara y=4-x^2 dan y=x^2, hitung luas simbolik.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>solve(4-x^2=x^2,x)
```

```text
                     [x = - sqrt(2), x = sqrt(2)]
```

```text
>integrate(4-2*x^2,x,-sqrt(2),sqrt(2))
```

```text
                                  9/2
                                 2
                                 ----
                                  3
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>p2u142=linspace(-sqrt(2),sqrt(2),400); p2v142=-p2u142;
>plot2d(p2u142|p2v142,(4-p2u142^2)|(p2v142^2),a=-2,b=2,c=-0.5,d=5,>filled,style="/",fillcolor=lightblue); ...
>plot2d("4-x^2",>add,color=blue); plot2d("x^2",>add,color=red):
```

![Gambar 224](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-224.png)

*Gambar 224*

##### 14.2.c Daerah antara kurva trigonometri

Arsir daerah di antara $y=\sin x$ dan $y=\cos x$ pada $[0,\pi/2]$; pisahkan integral pada titik potong.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>integrate(cos(x)-sin(x),x,0,%pi/4)+integrate(sin(x)-cos(x),x,%pi/4,%pi/2)
```

```text
                                3/2
                               2    - 2
```

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>p2u143=linspace(0,pi/4,250); p2v143=pi/4-p2u143;
>plot2d(p2u143|p2v143,cos(p2u143)|sin(p2v143),a=0,b=pi/2,c=0,d=1.1,>filled,style="/",fillcolor=lightblue); ...
>p2u143=linspace(pi/4,pi/2,250); p2v143=3*pi/4-p2u143; ...
>plot2d(p2u143|p2v143,sin(p2u143)|cos(p2v143),>filled,style="/",fillcolor=lightblue,>add); ...
>plot2d("sin(x)",>add,color=blue); plot2d("cos(x)",>add,color=red):
```

![Gambar 225](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-225.png)

*Gambar 225*

##### 14.2.d Daerah dibatasi tiga kurva

Gambarkan daerah y=x, y=0, x=3. Hitung luas secara geometri dan integral.

```text
>plot2d([0,3,3,0],[0,0,3,0],a=-0.5,b=3.5,c=-0.5,d=3.5,>filled,style="/",fillcolor=lightblue); ...
>plot2d("x",>add,color=blue); plot2d([3,3],[0,3],>add,color=red):
```

![Gambar 226](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-226.png)

*Gambar 226*

```text
>3*3/2
```

```text
4.5
```

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x);
>integrate(x,x,0,3)
```

```text
                                  9
                                  -
                                  2
```

```text
>maximamode off
```

```text
Maxima mode is off
```

##### 14.2.e Daerah yang dibatasi pertidaksamaan

Gambarkan irisan $x^2+y^2\le4$, $y\ge x$, $y\ge0$. Tentukan bentuk dan luas.

```text
>aspect(1); p2t145=linspace(pi/4,pi,500);
>plot2d(0|(2*cos(p2t145))|0,0|(2*sin(p2t145))|0,r=2.5,>filled,style="/",fillcolor=lightblue); ...
>p2t145=linspace(0,2*pi,600); plot2d(2*cos(p2t145),2*sin(p2t145),>add,color=blue); ...
>plot2d("x",>add,style="--",color=red):
```

![Gambar 227](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-227.png)

*Gambar 227*

```text
>2^2*(pi-pi/4)/2
```

```text
4.71238898038
```

#### 14.3 Penjelasan Hasil Penyelesaian

14.3.a Daerah antara garis dan parabola: Perpotongan (0,0) dan (2,4). Garis berada di atas parabola pada \[0,2\]. Luas eksak 4/3 satuan luas.

14.3.b Daerah antara dua parabola: Titik potong (±sqrt(2),2); parabola 4-x² berada di atas. Luas 16sqrt(2)/3.

14.3.c Daerah antara kurva trigonometri: Titik potong (pi/4,sqrt(2)/2). Cosinus di atas sebelum titik potong, sinus di atas sesudahnya. Luas total 2sqrt(2)-2.

14.3.d Daerah dibatasi tiga kurva: Daerah segitiga siku-siku dengan alas dan tinggi 3. Luas 9/2, sama dengan integral x dari 0 hingga 3.

14.3.e Daerah yang dibatasi pertidaksamaan: Daerah juring lingkaran berjari-jari 2 dengan sudut dari pi/4 sampai pi, yaitu 3pi/4. Luas 3pi/2. Batas bawah berupa sumbu-x negatif dan garis y=x pada kuadran pertama.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

### LATIHAN 15 — MENGGAMBAR SEGI BANYAK

#### 15.1 Uraian Materi (Teori)

Segi banyak terbentuk dengan menghubungkan titik sudut secara berurutan dan mengulangi titik awal agar kurva tertutup. Keliling adalah jumlah panjang sisi. Rumus Shoelace menghitung luas segi banyak sederhana, termasuk cekung, jika titik disusun mengikuti batas. Untuk segi banyak beraturan, titik sudut berjarak sudut sama pada lingkaran luar.

$$
L=\frac{1}{2}\left|\sum_{k=1}^n(x_ky_{k+1}-x_{k+1}y_k)\right|.
$$

$$
K=\sum_{k=1}^n\sqrt{(x_{k+1}-x_k)^2+(y_{k+1}-y_k)^2}.
$$

#### 15.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
>aspect(1.5);
```

##### 15.2.a Segitiga

Gambarkan A(0,0), B(4,0), C(1,3), beri label, hitung luas dan keliling.

```text
>aspect(1); p2px151=[0,4,1,0]; p2py151=[0,0,3,0];
>plot2d(p2px151,p2py151,a=-1,b=5,c=-1,d=5,>addpoints,color=blue); ...
>label("A",0,0,pos="ll"); label("B",4,0,pos="cl"); label("C",1,3,pos="bc"):
```

![Gambar 228](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-228.png)

*Gambar 228*

```text
>4*3/2
```

```text
6
```

```text
>4+sqrt(18)+sqrt(10)
```

```text
11.4049183473
```

##### 15.2.b Segi empat

Gambarkan dan isi A(0,0), B(5,0), C(4,3), D(1,4). Hitung luas dengan Shoelace.

```text
>p2px152=[0,5,4,1,0]; p2py152=[0,0,3,4,0];
>plot2d(p2px152,p2py152,a=-1,b=6,c=-1,d=6,>filled,style="/",fillcolor=lightblue):
```

![Gambar 229](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-229.png)

*Gambar 229*

```text
>abs(sum(p2px152[1:4]*p2py152[2:5]-p2px152[2:5]*p2py152[1:4]))/2
```

```text
14
```

##### 15.2.c Segi banyak beraturan

Gambarkan n=3,4,5,6,8,12 pada lingkaran luar R=2. Bandingkan luas dan keliling.

$$
x_k=R\cos(2\pi k/n),\quad y_k=R\sin(2\pi k/n).
$$

```text
>p2ns153=[3,4,5,6,8,12];
>figure(2,3); ...
>for p2i153=1 to 6; ...
>  figure(p2i153); p2n153=p2ns153[p2i153]; p2t153=2*pi*(0:p2n153)/p2n153; ...
>  plot2d(2*cos(p2t153),2*sin(p2t153),r=2.3,>filled,style="/",fillcolor=lightblue,title="n="+p2n153); ...
>end; ...
>figure(0):
```

![Gambar 230](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-230.png)

*Gambar 230*

```text
>p2l153=2*p2ns153*sin(2*pi/p2ns153); p2k153=4*p2ns153*sin(pi/p2ns153);
>[p2ns153',p2l153',p2k153']
```

```text
            3       5.19615       10.3923 
            4             8       11.3137 
            5       9.51057       11.7557 
            6       10.3923            12 
            8       11.3137       12.2459 
           12            12       12.4233 
```

##### 15.2.d Segi banyak cekung

Gambarkan dan arsir A(0,0), B(4,0), C(4,4), D(2,2), E(0,4); hitung luas Shoelace.

```text
>p2px154=[0,4,4,2,0,0]; p2py154=[0,0,4,2,4,0];
>plot2d(p2px154,p2py154,a=-1,b=5,c=-1,d=5,>filled,style="/",fillcolor=lightblue); ...
>label("D",2,2,pos="bc"):
```

![Gambar 231](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-231.png)

*Gambar 231*

```text
>abs(sum(p2px154[1:5]*p2py154[2:6]-p2px154[2:6]*p2py154[1:5]))/2
```

```text
12
```

##### 15.2.e Pendekatan luas dan keliling lingkaran

Untuk R=1 dan n=3,6,12,24,48,96, buat tabel luas dan keliling, gambarkan pendekatannya.

$$
L_n=\frac n2R^2\sin(2\pi/n),\quad K_n=2nR\sin(\pi/n).
$$

```text
>p2ns155=[3,6,12,24,48,96];
>p2l155=p2ns155/2*sin(2*pi/p2ns155);
>p2k155=2*p2ns155*sin(pi/p2ns155);
>[p2ns155',p2l155',p2k155']
```

```text
            3       1.29904       5.19615 
            6       2.59808             6 
           12             3       6.21166 
           24       3.10583       6.26526 
           48       3.13263        6.2787 
           96       3.13935       6.28206 
```

```text
>aspect(1.5); plot2d(p2ns155,p2l155,a=0,b=100,c=0,d=3.4,>addpoints,color=blue,title="Pendekatan luas",xl="Jumlah sisi",yl="Luas"); ...
>plot2d([0,100],[pi,pi],>add,style="--",color=red):
```

![Gambar 232](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-232.png)

*Gambar 232*

```text
>plot2d(p2ns155,p2k155,a=0,b=100,c=0,d=6.6,>addpoints,color=blue,title="Pendekatan keliling",xl="Jumlah sisi",yl="Keliling"); ...
>plot2d([0,100],[2*pi,2*pi],>add,style="--",color=red):
```

![Gambar 233](../images/EMT4Plot2D_fixed_Latihan_1-15_Indonesia-233.png)

*Gambar 233*

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(n);
>limit(n*sin(2*%pi/n)/2,n,inf)
```

```text
                                  pi
```

```text
>limit(2*n*sin(%pi/n),n,inf)
```

```text
                                 2 pi
```

```text
>maximamode off
```

```text
Maxima mode is off
```

#### 15.3 Penjelasan Hasil Penyelesaian

15.3.a Segitiga: Luas 6; sisi AB=4, BC=3sqrt(2), CA=sqrt(10), keliling 4+3sqrt(2)+sqrt(10).

15.3.b Segi empat: Jumlah silang berarah 28, luas 14. Titik berurutan membentuk segi empat cembung.

15.3.c Segi banyak beraturan: Dengan R=2, luas 2n sin(2pi/n) dan keliling 4n sin(pi/n). Keduanya meningkat menuju 4pi, dan bentuk semakin mendekati lingkaran.

15.3.d Segi banyak cekung: Sudut dalam pada D lebih besar dari 180 derajat, sehingga segi banyak cekung. Luas 12, sama dengan luas persegi 16 dikurangi segitiga lekukan 4.

15.3.e Pendekatan luas dan keliling lingkaran: Luas mendekati pi dari bawah dan keliling mendekati 2pi dari bawah. Limit diperoleh dari sin(u)/u menuju 1 saat u menuju 0. Untuk n=96, kedua hasil sudah dekat dengan nilai lingkaran.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>reset;
```

## 15 PENUTUP LATIHAN TAMBAHAN

Seluruh 15 topik telah dilengkapi 62 subsoal. Gunakan hasil eksekusi EMT untuk memeriksa interpretasi, terutama grafik interaktif, kontur implisit, dan pengisian daerah. Tidak ada hasil eksekusi atau gambar rekaan yang ditambahkan. Rujukan teknis: materi EMT4Plot2D dari dosen dan dokumentasi Euler Math Toolbox (<https://eumat.sourceforge.net/>).
