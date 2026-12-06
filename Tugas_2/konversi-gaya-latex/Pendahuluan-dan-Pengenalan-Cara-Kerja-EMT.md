<h1 align="center">Pendahuluan dan Pengenalan Cara Kerja EMT</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

Selamat datang! Ini adalah pengantar pertama ke Euler Math Toolbox (disingkat EMT atau Euler). EMT adalah sistem terintegrasi yang merupakan perpaduan kernel numerik Euler dan program komputer aljabar Maxima.

- Bagian numerik, GUI, dan komunikasi dengan Maxima telah dikembangkan oleh R. Grothmann, seorang profesor matematika di Universitas Eichstätt, Jerman. Banyak algoritma numerik dan pustaka software open source yang digunakan di dalamnya.

- Maxima adalah program open source yang matang dan sangat kaya untuk perhitungan simbolik dan aritmatika tak terbatas. Software ini dikelola oleh sekelompok pengembang di internet.

- Beberapa program lain (LaTeX, Povray, Tiny C Compiler, Python) dapat digunakan di Euler untuk memungkinkan perhitungan yang lebih cepat maupun tampilan atau grafik yang lebih baik.

Yang sedang Anda baca (jika dibaca di EMT) ini adalah berkas notebook di EMT. Notebook aslinya bawaan EMT (dalam bahasa Inggris) dapat dibuka melalui menu File, kemudian pilih "Open Tutorias and Example", lalu pilih file "00 First Steps.en". Perhatikan, file notebook EMT memiliki ekstensi ".en". Melalui notebook ini Anda akan belajar menggunakan software Euler untuk menyelesaikan berbagai masalah matematika.

```text
>//
```

Panduan ini ditulis dengan Euler dalam bentuk notebook Euler, yang berisi teks (deskriptif), baris-baris perintah, tampilan hasil perintah (numerik, ekspresi matematika, atau gambar/plot), dan gambar yang disisipkan dari file gambar.

Untuk menambah jendela EMT, Anda dapat menekan \[F11\]. EMT akan menampilkan jendela grafik di layar desktop Anda. Tekan \[F11\] lagi untuk kembali ke tata letak favorit Anda. Tata letak disimpan untuk sesi berikutnya.

Anda juga dapat menggunakan \[Ctrl\]+\[G\] untuk menyembunyikan jendela grafik. Selanjutnya Anda dapat beralih antara grafik dan teks dengan tombol \[TAB\].

Seperti yang Anda baca, notebook ini berisi tulisan (teks) berwarna hijau, yang dapat Anda edit dengan mengklik kanan teks atau tekan menu Edit -\> Edit Comment atau tekan \[F5\], dan juga baris perintah EMT yang ditandai dengan "\>" dan berwarna merah. Anda dapat menyisipkan baris perintah baru dengan cara menekan tiga tombol bersamaan: \[Shift\]+\[Ctrl\]+\[Enter\].

## 1 Komentar (Teks Uraian)

Komentar atau teks penjelasan dapat berisi beberapa "markup" dengan sintaks sebagai berikut.

```text
   - * Judul
   - ** Sub-Judul
   - latex: F (x) = \int_a^x f (t) \, dt
   - mathjax: \frac{x^2-1}{x-1} = x + 1
   - maxima: 'integrate(x^3,x) = integrate(x^3,x) + C
   - http://www.euler-math-toolbox.de
   - See: http://www.google.de | Google
   - image: hati.png
   - ---
```

Hasil sintaks-sintaks di atas (tanpa diawali tanda strip) adalah sebagai berikut.

### Judul

#### Sub-Judul

$$
F(x) = \int_a^x f(t) \, dt
$$

$$
\frac{x^2-1}{x-1} = x + 1
$$

$$
\int x^3\,dx=\frac{x^4}{4}+C
$$

<http://www.euler-math-toolbox.de> See: <http://www.google.de> \| Google

![Gambar 1](images/hati.png)

*Gambar 1*

---

Gambar diambil dari folder images di tempat file notebook berada dan tidak dapat dibaca dari Web. Untuk "See:", tautan (URL)web lokal dapat digunakan.

Paragraf terdiri atas satu baris panjang di editor. Pergantian baris akan memulai baris baru. Paragraf harus dipisahkan dengan baris kosong.

```text
>// baris perintah diawali dengan >, komentar (keterangan) diawali dengan //
```

## 2 Baris Perintah

Mari kita tunjukkan cara menggunakan EMT sebagai kalkulator yang sangat canggih.

EMT berorientasi pada baris perintah. Anda dapat menuliskan satu atau lebih perintah dalam satu baris perintah. Setiap perintah harus diakhiri dengan koma atau titik koma.

- Titik koma menyembunyikan output (hasil) dari perintah.
- Sebuah koma mencetak hasilnya.
- Setelah perintah terakhir, koma diasumsikan secara otomatis (boleh tidak ditulis).

Dalam contoh berikut, kita mendefinisikan variabel r yang diberi nilai 1,25. Output dari definisi ini adalah nilai variabel. Tetapi karena tanda titik koma, nilai ini tidak ditampilkan. Pada kedua perintah di belakangnya, hasil kedua perhitungan tersebut ditampilkan.

```text
>r=1.25; pi*r^2, 2*pi*r
```

```text
4.90873852123
7.85398163397
```

### Latihan untuk Anda

- Sisipkan beberapa baris perintah baru
- Tulis perintah-perintah baru untuk melakukan suatu perhitungan yang Anda inginkan, boleh menggunakan variabel, boleh tanpa variabel.

---

Beberapa catatan yang harus Anda perhatikan tentang penulisan sintaks perintah EMT.

- Pastikan untuk menggunakan titik desimal, bukan koma desimal untuk bilangan!
- Gunakan \* untuk perkalian dan ^ untuk eksponen (pangkat).
- Seperti biasa, \* dan / bersifat lebih kuat daripada + atau -.
- ^ mengikat lebih kuat dari \*, sehingga pi \* r ^ 2 merupakan rumus luas

lingkaran.

- Jika perlu, Anda harus menambahkan tanda kurung, seperti pada 2 ^ (2 ^ 3).

Perintah r = 1.25 adalah menyimpan nilai ke variabel di EMT. Anda juga dapat menulis r: = 1.25 jika mau. Anda dapat menggunakan spasi sesuka Anda.

Anda juga dapat mengakhiri baris perintah dengan komentar yang diawali dengan dua garis miring (//).

```text
>r := 1.25 // Komentar: Menggunakan  := sebagai ganti =
```

```text
1.25
```

Argumen atau input untuk fungsi ditulis di dalam tanda kurung.

```text
>sin(45°), cos(pi), log(sqrt(E))
```

```text
                                  1
                               -------
                               sqrt(2)

                                 - 1

                                  1
                                  -
                                  2
```

Seperti yang Anda lihat, fungsi trigonometri bekerja dengan radian, dan derajat dapat diubah dengan °. Jika keyboard Anda tidak memiliki karakter derajat tekan \[F7\], atau gunakan fungsi deg() untuk mengonversi.

EMT menyediakan banyak sekali fungsi dan operator matematika.Hampir semua fungsi matematika sudah tersedia di EMT. Anda dapat melihat daftar lengkap fungsi-fungsi matematika di EMT pada berkas Referensi (klik menu Help -\> Reference)

Untuk membuat rangkaian komputasi lebih mudah, Anda dapat merujuk ke hasil sebelumnya dengan "%". Cara ini sebaiknya hanya digunakan untuk merujuk hasil perhitungan dalam baris perintah yang sama.

```text
>(sqrt(5)+1)/2, %^2-%+1 // Memeriksa solusi x^2-x+1=0
```

```text
                             sqrt(5) + 1
                             -----------
                                  2

                                2
                   (sqrt(5) + 1)    sqrt(5) + 1
                   -------------- - ----------- + 1
                         4               2
```

### Latihan untuk Anda

- Buka berkas Reference dan baca fungsi-fungsi matematika yang tersedia di EMT.
- Sisipkan beberapa baris perintah baru.
- Lakukan contoh-contoh perhitungan menggunakan fungsi-fungsi matematika di EMT.

---

## 3 Satuan

EMT dapat mengubah unit satuan menjadi sistem standar internasional (SI). Tambahkan satuan di belakang angka untuk konversi sederhana.

```text
>1miles  // 1 mil = 1609,344 m
```

```text
incorrect syntax: miles is not an infix operator
1miles;
     ^
```

Beberapa satuan yang sudah dikenal di dalam EMT adalah sebagai berikut. Semua unit diakhiri dengan tanda dolar (\$), namun boleh tidak perlu ditulis dengan mengaktifkan easyunits.

```text
kilometer$:=1000;
km$:=kilometer$;
cm$:=0.01;
mm$:=0.001;
minute$:=60;
min$:=minute$;
minutes$:=minute$;
hour$:=60*minute$;
h$:=hour$;
hours$:=hour$;
day$:=24*hour$;
days$:=day$;
d$:=day$;
year$:=365.2425*day$;
years$:=year$;
y$:=year$;
inch$:=0.0254;
in$:=inch$;
feet$:=12*inch$;
foot$:=feet$;
ft$:=feet$;
yard$:=3*feet$;
yards$:=yard$;
yd$:=yard$;
mile$:=1760*yard$;
miles$:=mile$;
kg$:=1;
sec$:=1;
ha$:=10000;
Ar$:=100;
Tagwerk$:=3408;
Acre$:=4046.8564224;
pt$:=0.376mm;
```

Untuk konversi ke dan antar unit, EMT menggunakan operator khusus, yakni -\>.

```text
>4km -> miles, 4inch -> " mm"
```

```text
incorrect syntax: km is not an infix operator
4km 
  ^

incorrect syntax: inch is not an infix operator
 4inch 
     ^
```

## 4 Format Tampilan Nilai

Akurasi internal untuk nilai bilangan di EMT adalah standar IEEE, sekitar 16 digit desimal. Aslinya, EMT tidak mencetak semua digit suatu bilangan. Ini untuk menghemat tempat dan agar terlihat lebih baik. Untuk mengatrtamilan satu bilangan, operator berikut dapat digunakan.

```text
>pi
```

```text
                                  pi
```

```text
>longest pi
```

```text
incorrect syntax: pi is not an infix operator
longest pi;
         ^
```

```text
>long pi
```

```text
incorrect syntax: pi is not an infix operator
long pi;
      ^
```

```text
>short pi
```

```text
incorrect syntax: pi is not an infix operator
short pi;
       ^
```

```text
>shortest pi
```

```text
incorrect syntax: pi is not an infix operator
shortest pi;
          ^
```

```text
>fraction pi
```

```text
incorrect syntax: pi is not an infix operator
fraction pi;
          ^
```

```text
>short 1200*1.03^10, long E, longest pi
```

```text
incorrect syntax: 1200 is not an infix operator
short 1200*
         ^

incorrect syntax: E is not an infix operator
 long E;
      ^

incorrect syntax: pi is not an infix operator
 longest pi;
          ^
```

Format aslinya untuk menampilkan nilai menggunakan sekitar 10 digit. Format tampilan nilai dapat diatur secara global atau hanya untuk satu nilai.

Anda dapat mengganti format tampilan bilangan untuk semua perintah selanjutnya. Untuk mengembalikan ke format aslinya dapat digunakan perintah "defformat" atau "reset".

```text
>longestformat; pi, defformat; pi
```

```text
                                  pi

                                  pi
```

Kernel numerik EMT bekerja dengan bilangan titik mengambang (floating point) dalam presisi ganda IEEE (berbeda dengan bagian simbolik EMT). Hasil numerik dapat ditampilkan dalam bentuk pecahan.

```text
>1/7+1/4, fraction %
```

```text
                                  11
                                  --
                                  28

incorrect syntax: % is not an infix operator
 fraction %;
          ^
```

## 5 Perintah Multibaris

Perintah multi-baris membentang di beberapa baris yang terhubung dengan "..." di setiap akhir baris, kecuali baris terakhir. Untuk menghasilkan tanda pindah baris tersebut, gunakan tombol \[Ctrl\]+\[Enter\]. Ini akan menyambung perintah ke baris berikutnya dan menambahkan "..." di akhir baris sebelumnya. Untuk menggabungkan suatu baris ke baris sebelumnya, gunakan \[Ctrl\]+\[Backspace\].

Contoh perintah multi-baris berikut dapat dijalankan setiap kali kursor berada di salah satu barisnya. Ini juga menunjukkan bahwa ... harus berada di akhir suatu baris meskipun baris tersebut memuat komentar.

```text
>a=4; b=15; c=2; // menyelesaikan a*x^2+b*x+c=0 secara manual ...
>D=sqrt(b^2/(a^2*4)-c/a); ...
>-b/(2*a) + D, ...
>-b/(2*a) - D
```

```text
                                    b
                               D - ---
                                   2 a

                                     b
                              - D - ---
                                    2 a
```

## 6 Menampilkan Daftar Variabe

Untuk menampilkan semua variabel yang sudah pernah Anda definisikan sebelumnya (dan dapat dilihat kembali nilainya), gunakan perintah "listvar".

```text
>listvar
```

```text
                               listvar
```

Perintah listvar hanya menampilkan variabel buatan pengguna.

Dimungkinkan untuk menampilkan variabel lain, dengan menambahkan string  termuat di dalam nama variabel yang diinginkan.

Perlu Anda perhatikan, bahwa EMT membedakan huruf besar dan huruf kecil. Jadi variabel "d" berbeda dengan variabel "D".

Contoh berikut ini menampilkan semua unit yang diakhiri dengan "m" dengan mencari semua variabel yang berisi "m\$".

```text
>listvar m$
```

```text
km$                 1000
cm$                 0.01
mm$                 0.001
nm$                 1853.24496
gram$               0.001
m$                  1
hquantum$           6.62606957e-34
atm$                101325
```

Untuk menghapus variabel tanpa harus memulai ulang EMT gunakan perintah "remvalue".

```text
>remvalue a,b,c,D
>D
```

```text
Variable D not found!
Error in:
D ...
 ^
```

## 7 Menampilkan Panduan

Untuk mendapatkan panduan tentang penggunaan perintah atau fungsi di EMT, buka jendela panduan dengan menekan \[F1\] dan cari fungsinya. Anda juga dapat mengklik dua kali pada fungsi yang tertulis di baris perintah atau di teks untuk membuka jendela panduan.

Coba klik dua kali pada perintah "intrandom" berikut ini!

```text
>intrandom(10,6)
```

```text
[4,  2,  6,  2,  4,  2,  3,  2,  2,  6]
```

Di jendela panduan, Anda dapat mengklik kata apa saja untuk menemukan referensi atau fungsi.

Misalnya, coba klik kata "random" di jendela panduan. Kata tersebut boleh ada dalam teks atau di bagian "See:" pada panduan. Anda akan menemukan penjelasan fungsi "random", untuk menghasilkan bilangan acak berdistribusi uniform antara 0,0 dan 1,0. Dari panduan untuk "random" Anda dapat menampilkan panduan untuk fungsi "normal", dll.

```text
>random(10)
```

```text
[0.270906,  0.704419,  0.217693,  0.445363,  0.308411,  0.914541,  0.193585,
0.463387,  0.095153,  0.595017]
```

```text
>normal(10)
```

```text
[-0.495418,  1.6463,  -0.390056,  -1.98151,  3.44132,  0.308178,  -0.733427,
-0.526167,  1.10018,  0.108453]
```

## 8 Matriks dan Vektor

EMT merupakan suatu aplikasi matematika yang mengerti "bahasa matriks". Artinya, EMT menggunakan vektor dan matriks untuk perhitungan-perhitungan tingkat lanjut. Suatu vektor atau matriks dapat didefinisikan dengan tanda kurung siku. Elemen-elemennya dituliskan di dalam tanda kurung siku, antar elemen dalam satu baris dipisahkan oleh koma(,), antar baris dipisahkan oleh titik koma (;).

Vektor dan matriks dapat diberi nama seperti variabel biasa.

```text
>v=[4,5,6,3,2,1]
```

```text
[4,  5,  6,  3,  2,  1]
```

```text
>A=[1,2,3;4,5,6;7,8,9]
```

```text
            1             2             3 
            4             5             6 
            7             8             9 
```

Karena EMT mengerti bahasa matriks, EMT memiliki kemampuan yang sangat canggih untuk melakukan perhitungan matematis untuk masalah-masalah aljabar linier, statistika, dan optimisasi.

Vektor juga dapat didefinisikan dengan menggunakan rentang nilai dengan interval tertentu menggunakan tanda titik dua (:),seperti contoh berikut ini.

```text
>c=1:5
```

```text
[1,  2,  3,  4,  5]
```

```text
>w=0:0.1:1
```

```text
[0,  0.1,  0.2,  0.3,  0.4,  0.5,  0.6,  0.7,  0.8,  0.9,  1]
```

```text
>mean(w^2)
```

```text
0.35
```

## 9 Bilangan Kompleks

EMT juga dapat menggunakan bilangan kompleks. Tersedia banyak fungsi untuk bilangan kompleks di EMT. Bilangan imaginer

$$
i = \sqrt{-1}
$$

dituliskan dengan huruf I (huruf besar I), namun akan ditampilkan dengan huruf i (i kecil).

re(x) : bagian riil pada bilangan kompleks x.

im(x) : bagian imaginer pada bilangan kompleks x.

complex(x) : mengubah bilangan riil x menjadi bilangan kompleks.

conj(x) : Konjugat untuk bilangan bilangan komplkes x.

arg(x) : argumen (sudut dalam radian) bilangan kompleks x.

real(x) : mengubah x menjadi bilangan riil.

Apabila bagian imaginer x terlalu besar, hasilnya akan menampilkan pesan kesalahan.

```text
  >sqrt(-1) // Error!
  >sqrt(complex(-1))
```

```text
>z=2+3*I, re(z), im(z), conj(z), arg(z), deg(arg(z)), deg(arctan(3/2))
```

```text
2+3i
2
3
2-3i
0.982793723247
56.309932474
56.309932474
```

```text
>deg(arg(I)) // 90°
```

```text
90
```

```text
>sqrt(-1)
```

```text
Floating point error!
Error in sqrt
Error in:
sqrt(-1) ...
        ^
```

```text
>sqrt(complex(-1))
```

```text
0+1i
```

EMT selalu menganggap semua hasil perhitungan berupa bilangan riil dan tidak akan secara otomatis mengubah ke bilangan kompleks.

Jadi akar kuadrat -1 akan menghasilkan kesalahan, tetapi akar kuadrat kompleks didefinisikan untuk bidang koordinat dengan cara seperti biasa. Untuk mengubah bilangan riil menjadi kompleks, Anda dapat menambahkan 0i atau menggunakan fungsi "complex".

```text
>complex(-1), sqrt(%)
```

```text
-1+0i 
0+1i
```

## 10 Matematika Simbolik

EMT dapat melakukan perhitungan matematika simbolis (eksak) dengan bantuan software Maxima. Software Maxima otomatis sudah terpasang di komputer Anda ketika Anda memasang EMT. Meskipun demikian, Anda dapat juga memasang software Maxima tersendiri (yang terpisah dengan instalasi Maxima di EMT).

Pengguna Maxima yang sudah mahir harus memperhatikan bahwa terdapat sedikit perbedaan dalam sintaks antara sintaks asli Maxima dan sintaks ekspresi simbolik di EMT.

Untuk melakukan perhitungan matematika simbolis di EMT, awali perintah Maxima dengan tanda "&". Setiap ekspresi yang dimulai dengan "&" adalah ekspresi simbolis dan dikerjakan oleh Maxima.

```text
>&(a+b)^2
```

```text
                                           2
                                    (b + a)
```

```text
>&expand((a+b)^2), &factor(x^2+5*x+6)
```

```text
                                  2            2
                                 b  + 2 a b + a

                                 (x + 2) (x + 3)
```

```text
>&solve(a*x^2+b*x+c,x) // rumus abc
```

```text
                          2                          2
                 (- sqrt(b  - 4 a c)) - b      sqrt(b  - 4 a c) - b
            [x = ------------------------, x = --------------------]
                           2 a                         2 a
```

```text
>&(a^2-b^2)/(a+b), &ratsimp(%) // ratsimp menyederhanakan bentuk pecahan
```

```text
                                      2    2
                                     a  - b
                                     -------
                                      b + a

                                      a - b
```

```text
>10! // nilai faktorial (modus EMT)
```

```text
3628800
```

```text
>&10! //nilai faktorial (simbolik dengan Maxima)
```

```text
                                     3628800
```

Untuk menggunakan perintah Maxima secara langsung (seperti perintah pada layar Maxima) awali perintahnya dengan tanda "::" pada baris perintah EMT. Sintaks Maxima disesuaikan dengan sintaks EMT (disebut "modus kompatibilitas").

```text
>factor(1000) // mencari semua faktor 1000 (EMT)
```

```text
[2,  2,  2,  5,  5,  5]
```

```text
>:: factor(1000) // faktorisasi prima 1000 (dengan Maxima) 
```

```text
                                       3  3
                                      2  5
```

```text
>:: factor(20!)
```

```text
                             18  8  4  2
                            2   3  5  7  11 13 17 19
```

Jika Anda sudah mahir menggunakan Maxima, Anda dapat menggunakan sintaks asli perintah Maxima dengan menggunakan tanda ":::" untuk mengawali setiap perintah Maxima di EMT. Perhatikan, harus ada spasi antara ":::" dan perintahnya.

```text
>::: binomial(5,2); // nilai C(5,2)
```

```text
                                       10
```

```text
>::: binomial(m,4); // C(m,4)=m!/(4!(m-4)!)
```

```text
                            (m - 3) (m - 2) (m - 1) m
                            -------------------------
                                       24
```

```text
>::: trigexpand(cos(x+y)); // rumus cos(x+y)=cos(x) cos(y)-sin(x)sin(y) 
```

```text
                          cos(x) cos(y) - sin(x) sin(y)
```

```text
>::: trigexpand(sin(x+y));
```

```text
                          cos(x) sin(y) + sin(x) cos(y)
```

```text
>::: trigsimp(((1-sin(x)^2)*cos(x))/cos(x)^2+tan(x)*sec(x)^2) //menyederhanakan fungsi trigonometri
```

```text
                                            4
                                sin(x) + cos (x)
                                ----------------
                                       3
                                    cos (x)
```

Untuk menyimpan ekspresi simbolik ke dalam suatu variabel digunakan tanda "&=".

```text
>p1 &= (x^3+1)/(x+1)
```

```text
                                      3
                                     x  + 1
                                     ------
                                     x + 1
```

```text
>&ratsimp(p1)
```

```text
                                    2
                                   x  - x + 1
```

Untuk mensubstitusikan suatu nilai ke dalam variabel dapat digunakan perintah "with".

```text
>&p1 with x=3 // (3^3+1)/(3+1)
```

```text
                                        7
```

```text
>&p1 with x=a+b, &ratsimp(%) //substitusi dengan variabel baru
```

```text
                                         3
                                  (b + a)  + 1
                                  ------------
                                   b + a + 1

                           2                  2
                          b  + (2 a - 1) b + a  - a + 1
```

```text
>&diff(p1,x) //turunan p1 terhadap x
```

```text
                                   2      3
                                3 x      x  + 1
                                ----- - --------
                                x + 1          2
                                        (x + 1)
```

```text
>&integrate(p1,x) // integral p1 terhadap x
```

```text
                                   3      2
                                2 x  - 3 x  + 6 x
                                -----------------
                                        6
```

## 11 Tampilan Matematika Simbolik dengan LaTeX

Anda dapat menampilkan hasil perhitunagn simbolik secara lebih bagus menggunakan LaTeX. Untuk melakukan hal ini, tambahkan tanda dolar (\$) di depan tanda & pada setiap perintah Maxima. Perhatikan, hal ini hanya dapat menghasilkan tampilan yang diinginkan apabila komputer Anda sudah terpasang software LaTeX.

```text
>$&(a+b)^2
>$&expand((a+b)^2), $&factor(x^2+5*x+6)
>$&solve(a*x^2+b*x+c,x) // rumus abc
>$&(a^2-b^2)/(a+b), $&ratsimp(%)
```

## 12 Selamat Belajar dan Berlatih!

Baik, itulah sekilas pengantar penggunaan software EMT. Masih banyak kemampuan EMT yang akan Anda pelajari dan praktikkan.

Sebagai latihan untuk memperlancar penggunaan perintah-perintah EMT yang sudah dijelaskan di atas, silakan Anda lakukan hal-hal sebagai berikut.

- Carilah soal-soal matematika dari buku-buku Matematika.
- Tambahkan beberapa baris perintah EMT pada notebook ini.
- Selesaikan soal-soal matematika tersebut dengan menggunakan EMT.

Pilih soal-soal yang sesuai dengan perintah-perintah yang sudah dijelaskan dan dicontohkan di atas.

## 13 Latihan Aljabar dari Buku College Algebra 2e

Sumber: Jay Abramson, College Algebra 2e, OpenStax, bagian 2.3, Models and Applications, soal 6, 7, 8, 11, 18, 19, 20, 21, 22, dan 26. Soal diambil dari college-algebra-2e\_-\_WEB.md dan diterjemahkan ke bahasa Indonesia. Access for free at openstax.org. Atribusi dan lisensi lengkap ada di awal berkas sumber. Soal berikut merupakan adaptasi untuk latihan EMT.

Gunakan variabel, operasi hitung, dan &solve yang sudah dicontohkan di atas. Jawaban dicantumkan dalam komentar sebagai acuan. Baris perintah di bawah belum dijalankan di EMT. Jalankan berurutan untuk menampilkan hasilnya. Pada setiap soal, perintah pemeriksaan terakhir seharusnya menghasilkan 0.

### Soal 1: Koleksi Kelereng (2.3, nomor 6)

Don memiliki satu kelereng lebih banyak daripada tiga kali jumlah kelereng Mark. Jumlah kelereng mereka 113. Berapa kelereng masing-masing? Misalkan x jumlah kelereng Mark; jumlah milik Don adalah 3\*x+1.

Model:

$$
x+(3\cdot x+1)=113.
$$

```text
>&solve(x+(3*x+1)=113,x)
>mark=(113-1)/4; don=3*mark+1; mark, don
```

**Jawaban:** Mark memiliki 28 kelereng dan Don memiliki 85 kelereng.

```text
>mark+don-113 // pemeriksaan jumlah kelereng
```

### Soal 2: Usia Beth dan Ann (2.3, nomor 7)

Usia Beth dua kali usia Ann. Jumlah usia mereka sama dengan usia Sam, yaitu 69 tahun. Berapakah usia Beth dan Ann?

Misalkan x usia Ann; usia Beth adalah 2\*x. Model:

$$
x+2\cdot x=69.
$$

```text
>&solve(x+2*x=69,x)
>ann=69/3; beth=2*ann; ann, beth
```

**Jawaban:** Ann berusia 23 tahun dan Beth berusia 46 tahun.

```text
>ann+beth-69 // pemeriksaan jumlah usia
```

### Soal 3: Jumlah Lamaran (2.3, nomor 8)

Ruden awalnya mengisi delapan lamaran lebih banyak daripada Hanh. Kemudian masing-masing mengisi tiga lamaran tambahan sehingga jumlah seluruhnya 28. Berapa lamaran yang mula-mula diisi masing-masing? Misalkan x jumlah awal lamaran Hanh; jumlah awal lamaran Ruden adalah x+8.

Model:

$$
(x+3)+(x+8+3)=28.
$$

```text
>&solve((x+3)+(x+8+3)=28,x)
>hanh=(28-8-3-3)/2; ruden=hanh+8; hanh, ruden
```

**Jawaban:** Hanh mula-mula mengisi 7 lamaran dan Ruden 15 lamaran.

```text
>(hanh+3)+(ruden+3)-28 // pemeriksaan jumlah setelah penambahan
```

### Soal 4: Biaya Telepon (2.3, nomor 11)

Perusahaan A mengenakan biaya bulanan 20 dolar ditambah 0.05 dolar per menit. Perusahaan B mengenakan biaya bulanan 5 dolar ditambah 0.10 dolar per menit. Berapa menit pemakaian agar biaya kedua paket sama?

Misalkan x lama panggilan dalam menit. Model:

$$
20+0.05\cdot x=5+0.10\cdot x.
$$

Pada perintah simbolik, gunakan pecahan agar hasilnya eksak.

```text
>&solve(20+5*x/100=5+10*x/100,x)
>menit=(20-5)/(0.10-0.05); biayaA=20+0.05*menit; biayaB=5+0.10*menit;
>menit, biayaA, biayaB
```

**Jawaban:** 300 menit; biaya masing-masing paket adalah 35 dolar.

```text
>biayaA-biayaB // pemeriksaan kesamaan biaya
```

### Soal 5: Pembagian Investasi (2.3, nomor 18)

Seorang perempuan mempunyai 50000 dolar untuk diinvestasikan dan memerlukan bunga 6000 dolar per tahun. Satu investasi berbunga 15% per tahun, sedangkan investasi lainnya berbunga 7% per tahun. Berapa dana untuk masing-masing? Misalkan x dana pada bunga 15%; dana pada bunga 7% adalah 50000-x.

Model:

$$
0.15\cdot x+0.07\cdot (50000-x)=6000.
$$

```text
>&solve(15*x/100+7*(50000-x)/100=6000,x)
>dana15=(6000-7*50000/100)/((15-7)/100); dana7=50000-dana15;
>dana15, dana7
```

**Jawaban:** 31250 dolar pada bunga 15% dan 18750 dolar pada bunga 7%.

```text
>15*dana15/100+7*dana7/100-6000 // pemeriksaan bunga tahunan
```

### Soal 6: Dua Pesawat (2.3, nomor 19)

Dua pesawat terbang berlawanan arah dari titik awal yang sama. Kecepatannya 450 mil/jam dan 550 mil/jam. Kapan jarak antara keduanya mencapai 4000 mil?

Misalkan x waktu dalam jam. Model:

$$
450\cdot x+550\cdot x=4000.
$$

```text
>&solve(450*x+550*x=4000,x)
>waktuPesawat=4000/(450+550); waktuPesawat
```

**Jawaban:** setelah 4 jam, jarak kedua pesawat adalah 4000 mil.

```text
>(450+550)*waktuPesawat-4000 // pemeriksaan jarak
```

### Soal 7: Amanda Menyusul Ben (2.3, nomor 20)

Ben berjalan dengan kecepatan 4 mil/jam. Amanda mulai berlari pada jalur yang sama 1.5 jam kemudian dengan kecepatan 6 mil/jam. Berapa lama setelah Amanda mulai berlari ia menyusul Ben? Misalkan x waktu sejak Amanda mulai. Waktu berjalan Ben adalah x+1.5 jam.

Model:

$$
6\cdot x=4\cdot (x+1.5).
$$

```text
>&solve(6*x=4*(x+3/2),x)
>waktuAmanda=(4*1.5)/(6-4); jarakSusul=6*waktuAmanda;
>waktuAmanda, jarakSusul
```

**Jawaban:** Amanda menyusul setelah berlari 3 jam, pada jarak 18 mil dari awal.

```text
>6*waktuAmanda-4*(waktuAmanda+1.5) // pemeriksaan kesamaan jarak
```

### Soal 8: Perjalanan Sepeda Fiora (2.3, nomor 21)

Fiora mula-mula bersepeda dengan kecepatan 20 mil/jam, lalu melambat menjadi 12 mil/jam sampai akhir perjalanan. Ia menempuh 70 mil dalam 4.5 jam. Berapa mil yang ditempuh pada kecepatan 20 mil/jam? Misalkan x waktu pada kecepatan 20 mil/jam; sisa waktu adalah 4.5-x jam.

Model:

$$
20\cdot x+12\cdot (4.5-x)=70.
$$

```text
>&solve(20*x+12*(9/2-x)=70,x)
>waktuCepat=(70-12*4.5)/(20-12); jarakCepat=20*waktuCepat;
>waktuCepat, jarakCepat
```

**Jawaban:** 2 jam pada kecepatan 20 mil/jam, sehingga jaraknya 40 mil.

```text
>jarakCepat+12*(4.5-waktuCepat)-70 // pemeriksaan total jarak
```

### Soal 9: Campuran Larutan Garam (2.3, nomor 22)

Guru mencampurkan larutan garam 30% dan 70% untuk menghasilkan 20 kuart larutan garam 40%. Berapa kuart masing-masing larutan yang diperlukan? Misalkan x volume larutan 30%; volume larutan 70% adalah 20-x.

Model:

$$
0.30\cdot x+0.70\cdot (20-x)=0.40\cdot 20.
$$

```text
>&solve(30*x/100+70*(20-x)/100=40*20/100,x)
```

```text
                               [x = 15]
```

```text
>volume30=(70*20-40*20)/(70-30); volume70=20-volume30;
>volume30, volume70
```

```text
15
5
```

**Jawaban:** 15 kuart larutan 30% dan 5 kuart larutan 70%.

```text
>30*volume30/100+70*volume70/100-40*20/100 // pemeriksaan jumlah garam
```

```text
0
```

### Soal 10: Sewa Truk (2.3, nomor 26)

Paket A mengenakan biaya 75 dolar per minggu ditambah 0.10 dolar per mil. Paket B mengenakan biaya 100 dolar per minggu ditambah 0.05 dolar per mil. Untuk sewa satu minggu, pada jarak berapa mil biaya keduanya sama?

Misalkan x jarak tempuh dalam mil. Model:

$$
75+0.10\cdot x=100+0.05\cdot x.
$$

```text
>&solve(75+10*x/100=100+5*x/100,x)
```

```text
                              [x = 500]
```

```text
>milTruk=(100-75)/(0.10-0.05); sewaA=75+0.10*milTruk; sewaB=100+0.05*milTruk;
>milTruk, sewaA, sewaB
```

```text
500
125
125
```

**Jawaban:** 500 mil; biaya masing-masing paket adalah 125 dolar.

```text
>sewaA-sewaB // pemeriksaan kesamaan biaya sewa
```

```text
0
```
