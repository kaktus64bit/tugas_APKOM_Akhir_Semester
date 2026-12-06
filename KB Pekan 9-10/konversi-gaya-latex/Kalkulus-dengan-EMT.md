<h1 align="center">Kalkulus dengan EMT</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

Materi Kalkulus mencakup di antaranya:

- Fungsi (fungsi aljabar, trigonometri, eksponensial, logaritma, komposisi fungsi)
- Limit Fungsi,
- Turunan Fungsi,
- Integral Tak Tentu,
- Integral Tentu dan Aplikasinya,
- Barisan dan Deret (kekonvergenan barisan dan deret).

EMT (bersama Maxima) dapat digunakan untuk melakukan semua perhitungan di dalam kalkulus, baik secara numerik maupun analitik (eksak).

### Mendefinisikan Fungsi

Terdapat beberapa cara mendefinisikan fungsi pada EMT, yakni:

- Menggunakan format nama\_fungsi := rumus fungsi (untuk fungsi numerik),
- Menggunakan format nama\_fungsi &= rumus fungsi (untuk fungsi simbolik, namun dapat dihitung secara numerik),
- Menggunakan format nama\_fungsi &&= rumus fungsi (untuk fungsi simbolik murni, tidak dapat dihitung langsung),
- Fungsi sebagai program EMT.

Setiap format harus diawali dengan perintah function (bukan sebagai ekspresi).

Berikut adalah adalah beberapa contoh cara mendefinisikan fungsi:

$$
f(x)=2x^2+e^{\sin(x)}.
$$

Catatan teknis: mode Euler untuk perintah numerik dan simbolik berawalan &. Keluaran lama dihapus; jalankan ulang perintah. Rumus LaTeX sumber dipertahankan sebagai teks.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,b,c,h,k,l,n,r,s,t,x,y,z);
>function f(x) := 2*x^2+exp(sin(x)) // fungsi numerik
>f(0), f(1), f(pi)
```

```text
1
4.31977682472
20.7392088022
```

Fungsi numerik memerlukan nilai numerik a. Untuk a bebas, gunakan ekspresi simbolik berikut.

```text
>&2*a^2+exp(sin(a))
```

```text
                             sin(a)      2
                            E       + 2 a
```

Silakan Anda plot kurva fungsi di atas!

Berikutnya kita definisikan fungsi:

$$
g(x)=\frac{\sqrt{x^2-3x}}{x+1}.
$$

```text
>function g(x) := sqrt(x^2-3*x)/(x+1)
>g(3)
```

```text
0
```

```text
>g(0)
```

```text
0
```

g(1) tidak terdefinisi dalam bilangan real; hasil berikut menggunakan bilangan kompleks.

```text
>&sqrt(-2)/2
```

```text
                                  I
                               -------
                               sqrt(2)
```

Silakan Anda plot kurva fungsi di atas!

```text
>f(g(5)) // komposisi fungsi
```

```text
2.20920171961
```

```text
>g(f(5))
```

```text
0.950898070639
```

```text
>function h(x) := f(g(x)) // definisi komposisi fungsi 
>h(5) // sama dengan f(g(5))
```

```text
2.20920171961
```

Silakan Anda plot kurva fungsi komposisi fungsi f dan g:

$$
h(x)=f(g(x))
$$

dan

$$
u(x)=g(f(x))
$$

bersama-sama kurva fungsi f dan g dalam satu bidang koordinat.

```text
>f(0:10) // nilai-nilai f(0), f(1), f(2), ..., f(10)
```

```text
[1,  4.31978,  10.4826,  19.1516,  32.4692,  50.3833,  72.7562,
99.929,  130.69,  163.51,  200.58]
```

```text
>fmap(0:10) // sama dengan f(0:10), berlaku untuk semua fungsi
```

```text
[1,  4.31978,  10.4826,  19.1516,  32.4692,  50.3833,  72.7562,
99.929,  130.69,  163.51,  200.58]
```

```text
>gmap(200:210)
```

```text
[0.987534,  0.987596,  0.987657,  0.987718,  0.987778,  0.987837,
0.987896,  0.987954,  0.988012,  0.988069,  0.988126]
```

Misalkan kita akan mendefinisikan fungsi

$$
f(x) = \begin{cases} x^3 & x>0 \\ x^2 & x\le 0. \end{cases}
$$

Fungsi tersebut tidak dapat didefinisikan sebagai fungsi numerik secara "inline" menggunakan format :=, melainkan didefinisikan sebagai program. Perhatikan, kata "map" digunakan agar fungsi dapat menerima vektor sebagai input, dan hasilnya berupa vektor. Jika tanpa kata "map" fungsinya hanya dapat menerima input satu nilai.

```text
>function map f(x) ...
$  if x>0 then return x^3
$  else return x^2
$  endif;
$endfunction
>f(1)
```

```text
1
```

```text
>f(-2)
```

```text
4
```

```text
>f(-5:5)
```

```text
[25,  16,  9,  4,  1,  0,  1,  8,  27,  64,  125]
```

```text
>aspect(1.5); plot2d("f(x)",-5,5):
```

![Gambar 1](../images/EMT4Kalkulus_fixed_Latihan-001.png)

*Gambar 1*

```text
>function f(x) &= 2*exp(x) // fungsi simbolik
```

```text
                                    x
                                 2 E
```

```text
>&f(a) // nilai fungsi secara simbolik
```

```text
                                    a
                                 2 E
```

$$
2\,e^{a}
$$

```text
>f(E) // nilai fungsi berupa bilangan desimal
```

```text
30.308524483
```

```text
>&f(E), &float(%)
```

```text
                                    E
                                 2 E

                          30.30852448295852
```

$$
30.30852448295852
$$

```text
>function g(x) &= 3*x+1
```

```text
                               3 x + 1
```

```text
>function h(x) &= f(g(x)) // komposisi fungsi
```

```text
                                 3 x + 1
                              2 E
```

```text
>plot2d("h(x)",-1,1):
```

![Gambar 2](../images/EMT4Kalkulus_fixed_Latihan-002.png)

*Gambar 2*

## 1 Latihan

Bukalah buku Kalkulus. Cari dan pilih beberapa (paling sedikit 5 fungsi berbeda tipe/bentuk/jenis) fungsi dari buku tersebut, kemudian definisikan fungsi-fungsi tersebut dan komposisinya di EMT pada baris-baris perintah berikut (jika perlu tambahkan lagi). Untuk setiap fungsi, hitung beberapa nilainya, baik untuk satu nilai maupun vektor. Gambar grafik fungsi-fungsi tersebut dan komposisi-komposisi 2 fungsi.

Juga, carilah fungsi beberapa (dua) variabel. Lakukan hal sama seperti di atas.

## 2 Menghitung Limit

Perhitungan limit pada EMT dapat dilakukan dengan menggunakan fungsi Maxima, yakni "limit". Fungsi "limit" dapat digunakan untuk menghitung limit fungsi dalam bentuk ekspresi maupun fungsi yang sudah didefinisikan sebelumnya. Nilai limit dapat dihitung pada sebarang nilai atau pada tak hingga (-inf, minf, dan inf). Limit kiri dan limit kanan juga dapat dihitung, dengan cara memberi opsi "plus" atau "minus". Hasil limit dapat berupa nilai, "und" (tak definisi), "ind" (tak tentu namun terbatas), "infinity" (kompleks tak hingga).

Perhatikan beberapa contoh berikut. Perhatikan cara menampilkan perhitungan secara lengkap, tidak hanya menampilkan hasilnya saja.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,h,k,t);
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>showev('limit(sqrt(x^2-3*x)/(x+1),x,inf))
```

```text
                                    2
                              sqrt(x  - 3 x)
                     limit    -------------- = 1
                     x -> inf     x + 1
```

$$
\lim_{x\rightarrow \infty }{\frac{\sqrt{x^2-3\,x}}{x+1}}=1
$$

```text
>limit((x^3-13*x^2+51*x-63)/(x^3-4*x^2-3*x+18),x,3)
```

```text
                                   4
                                 - -
                                   5
```

```text
>maximamode off
```

```text
Maxima mode is off
```

$$
-\frac{4}{5}
$$

Ekspresi Maxima: 'limit((x^3-13\*x^2+51\*x-63)/(x^3-4\*x^2-3\*x+18),x,3)=limit((x^3-13\*x^2+51\*x-63)/(x^3-4\*x^2-3\*x+18),x,3)

$$
\lim_{x\rightarrow 3}{\frac{x^3-13\,x^2+51\,x-63}{x^3-4\,x^2-3\,x+  18}}=-\frac{4}{5}
$$

Fungsi tersebut diskontinu di titik x=3. Berikut adalah grafik fungsinya.

```text
>aspect(1.5); plot2d("(x-7)/(x+2)",0,4); plot2d(3,-4/5,>points,style="ow",>add):
```

![Gambar 3](../images/EMT4Kalkulus_fixed_Latihan-003.png)

*Gambar 3*

Kurva memakai bentuk yang telah disederhanakan, dengan titik kosong pada x=3.

```text
>&limit(2*x*sin(x)/(1-cos(x)),x,0)
```

```text
                                  4
```

$$
4
$$

Ekspresi Maxima: 'limit(2\*x\*sin(x)/(1-cos(x)),x,0)=limit(2\*x\*sin(x)/(1-cos(x)),x,0)

$$
2\,\left(\lim_{x\rightarrow 0}{\frac{x\,\sin x}{1-\cos x}}\right)=4
$$

Fungsi tersebut diskontinu di titik x=0. Berikut adalah grafik fungsinya.

```text
>xlm=linspace(-pi,-0.0001,500); xrm=linspace(0.0001,pi,500); ...
>plot2d(xlm,2*xlm*cos(xlm/2)/sin(xlm/2),a=-pi,b=pi,c=0,d=4.2); ...
>plot2d(xrm,2*xrm*cos(xrm/2)/sin(xrm/2),>add); plot2d(0,4,>points,style="ow",>add):
```

![Gambar 4](../images/EMT4Kalkulus_fixed_Latihan-004.png)

*Gambar 4*

```text
>&limit(cot(7*h)/cot(5*h),h,0)
```

```text
                                  5
                                  -
                                  7
```

$$
\frac{5}{7}
$$

Ekspresi Maxima: showev('limit(cot(7\*h)/cot(5\*h),h,0))

$$
\lim_{h\rightarrow 0}{\frac{\cot \left(7\,h\right)}{\cot \left(5\,h  \right)}}=\frac{5}{7}
$$

Fungsi tersebut juga diskontinu (karena tidak terdefinisi) di x=0. Berikut adalah grafiknya.

```text
>xlm=linspace(-0.001,-0.000001,500); xrm=linspace(0.000001,0.001,500); ...
>plot2d(xlm,tan(5*xlm)/tan(7*xlm),a=-0.001,b=0.001,c=0.71427,d=0.71429); ...
>plot2d(xrm,tan(5*xrm)/tan(7*xrm),>add); plot2d(0,5/7,>points,style="ow",>add):
```

![Gambar 5](../images/EMT4Kalkulus_fixed_Latihan-005.png)

*Gambar 5*

```text
>&showev('limit(((x/8)^(1/3)-1)/(x-8),x,8))
```

```text
                                 1/3
                                x
                                ---- - 1
                                 2         1
                         limit  -------- = --
                         x -> 8  x - 8     24
```

$$
\lim_{x\rightarrow 8}{\frac{\frac{x^{\frac{1}{3}}}{2}-1}{x-8}}=  \frac{1}{24}
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(1/(2*x-1),x,0))
```

```text
                                   1
                         limit  ------- = - 1
                         x -> 0 2 x - 1
```

$$
\lim_{x\rightarrow 0}{\frac{1}{2\,x-1}}=-1
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit((x^2-3*x-10)/(x-5),x,5))
```

```text
                               2
                              x  - 3 x - 10
                       limit  ------------- = 7
                       x -> 5     x - 5
```

$$
\lim_{x\rightarrow 5}{\frac{x^2-3\,x-10}{x-5}}=7
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(sqrt(x^2+x)-x,x,inf))
```

```text
                                   2             1
                   limit    (sqrt(x  + x) - x) = -
                   x -> inf                      2
```

$$
\lim_{x\rightarrow \infty }{\sqrt{x^2+x}-x}=\frac{1}{2}
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(abs(x-1)/(x-1),x,1,minus))
```

```text
                              mabs(x - 1)
                      limit   ----------- = - 1
                      x -> 1-    x - 1
```

$$
\lim_{x\uparrow 1}{\frac{\left| x-1\right| }{x-1}}=-1
$$

Hitung limit di atas untuk x menuju 1 dari kanan. Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(sin(x)/x,x,0))
```

```text
                                 sin(x)
                          limit  ------ = 1
                          x -> 0   x
```

$$
\lim_{x\rightarrow 0}{\frac{\sin x}{x}}=1
$$

```text
>xlm=linspace(-pi,-0.0001,500); xrm=linspace(0.0001,pi,500); ...
>plot2d(xlm,sin(xlm)/xlm,a=-pi,b=pi,c=0,d=1.1); ...
>plot2d(xrm,sin(xrm)/xrm,>add); plot2d(0,1,>points,style="ow",>add):
```

![Gambar 6](../images/EMT4Kalkulus_fixed_Latihan-006.png)

*Gambar 6*

```text
>&showev('limit(sin(x^3)/x,x,0))
```

```text
                                      3
                                 sin(x )
                          limit  ------- = 0
                          x -> 0    x
```

$$
\lim_{x\rightarrow 0}{\frac{\sin x^3}{x}}=0
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(log(x),x,minf))
```

```text
                     limit     log(x) = infinity
                     x -> minf
```

Catatan: hasil Maxima berada pada perluasan kompleks; log(x) tidak terdefinisi pada x\<0 dalam kalkulus real. Hasil lama Maxima (kompleks): infinity; tidak ada limit real.

```text
>&showev('limit((-2)^x,x,inf))
```

```text
                                    x
                      limit    (- 2)  = infinity
                      x -> inf
```

Catatan: tidak ada limit real biasa untuk basis negatif dengan eksponen real sembarang. Hasil lama Maxima (kompleks): infinity; tidak ada limit real.

```text
>&showev('limit(t-sqrt(2-t),t,2,minus))
```

```text
                    limit   (t - sqrt(2 - t)) = 2
                    t -> 2-
```

$$
\lim_{t\uparrow 2}{t-\sqrt{2-t}}=2
$$

```text
>&showev('limit(t-sqrt(2-t),t,2,plus))
```

```text
                    limit   (t - sqrt(2 - t)) = 2
                    t -> 2+
```

Catatan: limit kanan tidak tersedia dalam domain real t\<=2; keluaran Maxima menggunakan perluasan kompleks.

$$
\lim_{t\downarrow 2}{t-\sqrt{2-t}}=2
$$

```text
>&showev('limit(t-sqrt(2-t),t,5,plus)) // Perhatikan hasilnya
```

```text
              limit   (t - sqrt(2 - t)) = 5 - sqrt(3) I
              t -> 5+
```

$$
\lim_{t\downarrow 5}{t-\sqrt{2-t}}=5-\sqrt{3}\,i
$$

```text
>plot2d("x-sqrt(2-x)",0,2):
```

![Gambar 7](../images/EMT4Kalkulus_fixed_Latihan-007.png)

*Gambar 7*

```text
>&showev('limit((x^2-9)/(2*x^2-5*x-3),x,3))
```

```text
                                  2
                                 x  - 9       6
                      limit  -------------- = -
                      x -> 3    2             7
                             2 x  - 5 x - 3
```

$$
\lim_{x\rightarrow 3}{\frac{x^2-9}{2\,x^2-5\,x-3}}=\frac{6}{7}
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit((1-cos(x))/x,x,0))
```

```text
                               1 - cos(x)
                        limit  ---------- = 0
                        x -> 0     x
```

$$
\lim_{x\rightarrow 0}{\frac{1-\cos x}{x}}=0
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit((x^2+abs(x))/(x^2-abs(x)),x,0))
```

```text
                                        2
                             mabs(x) + x
                      limit  ------------ = - 1
                      x -> 0  2
                             x  - mabs(x)
```

$$
\lim_{x\rightarrow 0}{\frac{\left| x\right| +x^2}{x^2-\left| x  \right| }}=-1
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit((1+1/x)^x,x,inf))
```

```text
                                  1     x
                        limit    (- + 1)  = E
                        x -> inf  x
```

$$
\lim_{x\rightarrow \infty }{\left(\frac{1}{x}+1\right)^{x}}=e
$$

```text
>plot2d("(1+1/x)^x",0.001,1000):
```

![Gambar 8](../images/EMT4Kalkulus_fixed_Latihan-008.png)

*Gambar 8*

```text
>&showev('limit((1+k/x)^x,x,inf))
```

```text
                                  k     x    k
                        limit    (- + 1)  = E
                        x -> inf  x
```

$$
\lim_{x\rightarrow \infty }{\left(\frac{k}{x}+1\right)^{x}}=e^{k}
$$

```text
>&showev('limit((1+x)^(1/x),x,0))
```

```text
                                      1/x
                        limit  (x + 1)    = E
                        x -> 0
```

$$
\lim_{x\rightarrow 0}{\left(x+1\right)^{\frac{1}{x}}}=e
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit((x/(x+k))^x,x,inf))
```

```text
                                   x   x    - k
                       limit    (-----)  = E
                       x -> inf  x + k
```

$$
\lim_{x\rightarrow \infty }{\left(\frac{x}{x+k}\right)^{x}}=e^ {- k   }
$$

```text
>&showev('limit((E^x-E^2)/(x-2),x,2))
```

```text
                                 x    2
                                E  - E     2
                         limit  ------- = E
                         x -> 2  x - 2
```

$$
\lim_{x\rightarrow 2}{\frac{e^{x}-e^2}{x-2}}=e^2
$$

Tunjukkan limit tersebut dengan grafik, seperti contoh-contoh sebelumnya.

```text
>&showev('limit(sin(1/x),x,0))
```

```text
                                    1
                         limit  sin(-) = ind
                         x -> 0     x
```

$$
\lim_{x\rightarrow 0}{\sin \left(\frac{1}{x}\right)}=\mathit{ind}
$$

```text
>&showev('limit(sin(1/x),x,inf))
```

```text
                                      1
                         limit    sin(-) = 0
                         x -> inf     x
```

$$
\lim_{x\rightarrow \infty }{\sin \left(\frac{1}{x}\right)}=0
$$

```text
>xlm=linspace(-0.001,-0.000001,2000); xrm=linspace(0.000001,0.001,2000); ...
>plot2d(xlm,sin(1/xlm),a=-0.001,b=0.001,c=-1,d=1); ...
>plot2d(xrm,sin(1/xrm),>add):
```

![Gambar 9](../images/EMT4Kalkulus_fixed_Latihan-009.png)

*Gambar 9*

## 3 Latihan

Bukalah buku Kalkulus. Cari dan pilih beberapa (paling sedikit 5 fungsi berbeda tipe/bentuk/jenis) fungsi dari buku tersebut, kemudian definisikan di EMT pada baris-baris perintah berikut (jika perlu tambahkan lagi). Untuk setiap fungsi, hitung nilai limit fungsi tersebut di beberapa nilai dan di tak hingga. Gambar grafik fungsi tersebut untuk mengkonfirmasi nilai-nilai limit tersebut.

## 4 Turunan Fungsi

Definisi turunan:

$$
f'(x) = \lim_{h\to 0} \frac{f(x+h)-f(x)}{h}
$$

Berikut adalah contoh-contoh menentukan turunan fungsi dengan menggunakan definisi turunan (limit).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,h,n,p,q);
>&showev('limit(((x+h)^2-x^2)/h,h,0)) // turunan x^2
```

```text
                                    2    2
                             (x + h)  - x
                      limit  ------------- = 2 x
                      h -> 0       h
```

$$
\lim_{h\rightarrow 0}{\frac{\left(x+h\right)^2-x^2}{h}}=2\,x
$$

```text
>p &= expand((x+h)^2-x^2); &p // pembilang dijabarkan dan disederhanakan
```

```text
                                       2
                              2 h x + h
```

$$
2\,h\,x+h^2
$$

```text
>q &=ratsimp(p/h); &q // ekspresi yang akan dihitung limitnya disederhanakan
```

```text
                               2 x + h
```

$$
2\,x+h
$$

```text
>&limit(q,h,0) // nilai limit sebagai turunan
```

```text
                                 2 x
```

$$
2\,x
$$

```text
>&assume(x>0);
>&showev('limit(((x+h)^n-x^n)/h,h,0)) // turunan x^n
```

```text
                                 n    n
                          (x + h)  - x       n - 1
                   limit  ------------- = n x
                   h -> 0       h
```

```text
>&forget(x>0);
```

$$
\lim_{h\rightarrow 0}{\frac{\left(x+h\right)^{n}-x^{n}}{h}}=n\,x^{n  -1}
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar.  Tulis penjelasan Anda di komentar ini.

Sebagai petunjuk, ekspansikan (x+h)^n dengan menggunakan teorema binomial.

```text
>&showev('limit((sin(x+h)-sin(x))/h,h,0)) // turunan sin(x)
```

```text
                        sin(x + h) - sin(x)
                 limit  ------------------- = cos(x)
                 h -> 0          h
```

$$
\lim_{h\rightarrow 0}{\frac{\sin \left(x+h\right)-\sin x}{h}}=\cos   x
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar.  Tulis penjelasan Anda di komentar ini.

Sebagai petunjuk, ekspansikan sin(x+h) dengan menggunakan rumus jumlah dua sudut.

```text
>&assume(x>0);
>&showev('limit((log(x+h)-log(x))/h,h,0)) // turunan log(x)
```

```text
                           log(x + h) - log(x)   1
                    limit  ------------------- = -
                    h -> 0          h            x
```

```text
>&forget(x>0);
```

$$
\lim_{h\rightarrow 0}{\frac{\log \left(x+h\right)-\log x}{h}}=  \frac{1}{x}
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar.  Tulis penjelasan Anda di komentar ini.

Sebagai petunjuk, gunakan sifat-sifat logaritma dan hasil limit pada bagian sebelumnya di atas.

```text
>&assume(x>0);
>&showev('limit((1/(x+h)-1/x)/h,h,0)) // turunan 1/x
```

```text
                                1     1
                              ----- - -
                              x + h   x     1
                       limit  --------- = - --
                       h -> 0     h          2
                                            x
```

```text
>&forget(x>0);
```

Rumus turunan berlaku untuk seluruh x yang tidak nol.

$$
\lim_{h\rightarrow 0}{\frac{\frac{1}{x+h}-\frac{1}{x}}{h}}=-\frac{1  }{x^2}
$$

Gunakan faktorisasi eksponensial untuk menghindari pertanyaan asumsi dari Maxima.

```text
>&exp(x)*limit((exp(h)-1)/h,h,0) // turunan f(x)=e^x
```

```text
                                   x
                                  E
```

Bentuk limit sebelum difaktorkan:

$$
\lim_{h\to 0}\frac{e^{x+h}-e^x}{h}.
$$

Oleh karena itu diperlukan trik khusus agar hasilnya benar.

```text
>&showev('limit((exp(h)-1)/h,h,0))
```

```text
                                  h
                                 E  - 1
                          limit  ------ = 1
                          h -> 0   h
```

$$
\lim_{h\rightarrow 0}{\frac{e^{h}-1}{h}}=1
$$

```text
>&factor(exp(x+h)-exp(x))
```

```text
                               h       x
                             (E  - 1) E
```

$$
\mathit{factor}\left(e^{x+h}-e^{x}\right)=\left(e^{h}-1\right)\,e^{x}
$$

```text
>&exp(x)*limit((exp(h)-1)/h,h,0) // turunan f(x)=e^x
```

```text
                                   x
                                  E
```

$$
\left(\lim_{h\rightarrow 0}{\frac{e^{h}-1}{h}}\right)\,e^{x}=e^{x}
$$

```text
>function f(x) &= x^x
```

```text
                                   x
                                  x
```

```text
>&showev('limit(f(x),x,0,plus))
```

```text
                                     x
                            limit   x  = 1
                            x -> 0+
```

$$
\lim_{x\to0^+}x^x=1
$$

Silakan Anda gambar kurva

$$
y=x^x.
$$

Bentuk x^x dianalisis pada domain real x\>0; asumsi diberikan sebelum menghitung turunan. Bentuk limit untuk turunan x^x adalah:

$$
\lim_{h\to 0} \frac{(x+h)^{x+h}-x^x}{h}.
$$

Dalam hal ini diperlukan asumsi nilai x.

```text
>&assume(x>0); &showev('limit((f(x+h)-f(x))/h,h,0)) // turunan f(x)=x^x
```

```text
                            x + h    x
                     (x + h)      - x     x
              limit  ----------------- = x  (log(x) + 1)
              h -> 0         h
```

$$
\lim_{h\rightarrow 0}{\frac{\left(x+h\right)^{x+h}-x^{x}}{h}}=x^{x}  \,\left(\log x+1\right)
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar. Tulis penjelasan Anda di komentar ini.

```text
>&forget(x>0) // jangan lupa, lupakan asumsi untuk kembali ke semula
```

```text
                               [x > 0]
```

```text
>&facts()
```

```text
                                  []
```

```text
>&showev('limit((asin(x+h)-asin(x))/h,h,0)) // turunan arcsin(x)
```

```text
                    asin(x + h) - asin(x)        1
             limit  --------------------- = ------------
             h -> 0           h                       2
                                            sqrt(1 - x )
```

$$
\lim_{h\rightarrow 0}{\frac{\arcsin \left(x+h\right)-\arcsin x}{h}}=  \frac{1}{\sqrt{1-x^2}}
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar. Tulis penjelasan Anda di komentar ini.

```text
>&showev('limit((tan(x+h)-tan(x))/h,h,0)) // turunan tan(x)
```

```text
                        tan(x + h) - tan(x)      1
                 limit  ------------------- = -------
                 h -> 0          h               2
                                              cos (x)
```

$$
\lim_{h\rightarrow 0}{\frac{\tan \left(x+h\right)-\tan x}{h}}=  \frac{1}{\cos ^2x}
$$

Mengapa hasilnya seperti itu? Tuliskan atau tunjukkan bahwa hasil limit tersebut benar, sehingga benar turunan fungsinya benar. Tulis penjelasan Anda di komentar ini.

```text
>function f(x) &= sinh(x) // definisikan f(x)=sinh(x)
```

```text
                               sinh(x)
```

```text
>function df(x) &= limit((f(x+h)-f(x))/h,h,0); &df(x) // df(x) = f'(x)
```

```text
                            - x   2 x
                           E    (E    + 1)
                           ---------------
                                  2
```

$$
\frac{e^ {- x }\,\left(e^{2\,x}+1\right)}{2}
$$

Hasilnya adalah cosh(x), karena

$$
\frac{e^x+e^{-x}}{2}=\cosh(x).
$$

```text
>plot2d(["f(x)","df(x)"],-pi,pi,color=[blue,red]):
```

![Gambar 10](../images/EMT4Kalkulus_fixed_Latihan-010.png)

*Gambar 10*

```text
>function f(x) &= sin(3*x^5+7)^2
```

```text
                               2    5
                            sin (3 x  + 7)
```

```text
>diff(f,3), diffc(f,3)
```

```text
1198.32948904
1198.72863721
```

Apakah perbedaan diff dan diffc?

```text
>&showev('diff(f(x),x))
```

```text
        d      2    5             4        5             5
        -- (sin (3 x  + 7)) = 30 x  cos(3 x  + 7) sin(3 x  + 7)
        dx
```

$$
\frac{d}{d\,x}\,\sin ^2\left(3\,x^5+7\right)=30\,x^4\,\cos \left(3  \,x^5+7\right)\,\sin \left(3\,x^5+7\right)
$$

```text
>deriv3 &= subst(3,x,diff(f(x),x)); &deriv3
```

```text
                        2430 cos(736) sin(736)
```

$$
\mathit{\%at}\left(\frac{d}{d\,x}\,\sin ^2\left(3\,x^5+7\right) , x=3  \right)=2430\,\cos 736\,\sin 736
$$

```text
>&float(deriv3)
```

```text
                          1198.728637211748
```

$$
\mathit{\%at}\left(\frac{d}{d\,x}\,\sin ^2\left(3.0\,x^5+7.0\right) ,   x=3.0\right)=1198.728637211748
$$

```text
>plot2d(f,0,3.1):
```

![Gambar 11](../images/EMT4Kalkulus_fixed_Latihan-011.png)

*Gambar 11*

```text
>function f(x) &=5*cos(2*x)-2*x*sin(2*x) // mendifinisikan fungsi f
```

```text
                      5 cos(2 x) - 2 x sin(2 x)
```

```text
>function df(x) &=diff(f(x),x) // fd(x) = f'(x)
```

```text
                     - 12 sin(2 x) - 4 x cos(2 x)
```

```text
>&'f(1)=f(1), &float(f(1)), &'f(2)=f(2), &float(f(2)) // nilai f(1) dan f(2)
```

```text
                      f(1) = 5 cos(2) - 2 sin(2)

                         - 3.899329036387075

                      f(2) = 5 cos(4) - 4 sin(4)

                         - 0.2410081230863468
```

$$
-0.2410081230863468
$$

```text
>xp=solve("df(x)",1,2,0) // solusi f'(x)=0 pada interval [1, 2]
```

```text
1.35822987384
```

```text
>df(xp), f(xp) // cek bahwa f'(xp)=0 dan nilai ekstrim di titik tersebut
```

```text
0
-5.67530133759
```

```text
>plot2d(["f(x)","df(x)"],0,2*pi,color=[blue,red]): //grafik fungsi dan turunannya
```

![Gambar 12](../images/EMT4Kalkulus_fixed_Latihan-012.png)

*Gambar 12*

Perhatikan titik-titik "puncak" grafik y=f(x) dan nilai turunan pada saat grafik fungsinya mencapai titik "puncak" tersebut.

## 5 Latihan

Bukalah buku Kalkulus. Cari dan pilih beberapa (paling sedikit 5 fungsi berbeda tipe/bentuk/jenis) fungsi dari buku tersebut, kemudian definisikan di EMT pada baris-baris perintah berikut (jika perlu tambahkan lagi). Untuk setiap fungsi, tentukan turunannya dengan menggunakan definisi turunan (limit), menggunakan perintah diff, dan secara manual (langkah demi langkah yang dihitung dengan Maxima) seperti contoh-contoh di atas. Gambar grafik fungsi asli dan fungsi turunannya pada sumbu koordinat yang sama.

## 6 Integral

EMT dapat digunakan untuk menghitung integral, baik integral tak tentu maupun integral tentu. Untuk integral tak tentu (simbolik) sudah tentu EMT menggunakan Maxima, sedangkan untuk perhitungan integral tentu EMT sudah menyediakan beberapa fungsi yang mengimplementasikan algoritma kuadratur (perhitungan integral tentu menggunakan metode numerik).

Pada notebook ini akan ditunjukkan perhitungan integral tentu dengan menggunakan Teorema Dasar Kalkulus:

$$
\int_a^b f(x)\ dx = F(b)-F(a), \quad \text{ dengan  } F'(x) = f(x).
$$

Fungsi untuk menentukan integral adalah integrate. Fungsi ini dapat digunakan untuk menentukan, baik integral tentu maupun tak tentu (jika fungsinya memiliki antiderivatif). Untuk perhitungan integral tentu fungsi integrate menggunakan metode numerik (kecuali fungsinya tidak integrabel, kita tidak akan menggunakan metode ini).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,a,b,n,t,i,fx);
>&assume(n>-1,x>0);
>&showev('integrate(x^n,x))
```

```text
                           /          n + 1
                           [  n      x
                           I x  dx = ------
                           ]         n + 1
                           /
```

```text
>&forget(n>-1,x>0);
```

Rumus pangkat berlaku untuk n tidak sama dengan -1 pada x\>0; kasus n=-1 menghasilkan log(x)+C.

$$
\int {x^{n}}{\;dx}=\frac{x^{n+1}}{n+1}
$$

```text
>&showev('integrate(1/(1+x),x))
```

```text
                       /
                       [   1
                       I ----- dx = log(x + 1)
                       ] x + 1
                       /
```

$$
\int {\frac{1}{x+1}}{\;dx}=\log \left(x+1\right)
$$

```text
>&showev('integrate(1/(1+x^2),x))
```

```text
                        /
                        [   1
                        I ------ dx = atan(x)
                        ]  2
                        / x  + 1
```

$$
\int {\frac{1}{x^2+1}}{\;dx}=\arctan x
$$

```text
>&showev('integrate(1/sqrt(1-x^2),x))
```

```text
                     /
                     [      1
                     I ------------ dx = asin(x)
                     ]           2
                     / sqrt(1 - x )
```

$$
\int {\frac{1}{\sqrt{1-x^2}}}{\;dx}=\arcsin x
$$

```text
>&showev('integrate(sin(x),x,0,pi))
```

```text
                           pi
                          /
                          [
                          I   sin(x) dx = 2
                          ]
                          /
                           0
```

$$
\int_{0}^{\pi}{\sin x\;dx}=2
$$

```text
>plot2d("sin(x)",0,2*pi):
```

![Gambar 13](../images/EMT4Kalkulus_fixed_Latihan-013.png)

*Gambar 13*

```text
>&showev('integrate(sin(x),x,a,b))
```

```text
                     b
                    /
                    [
                    I  sin(x) dx = cos(a) - cos(b)
                    ]
                    /
                     a
```

$$
\int_{a}^{b}{\sin x\;dx}=\cos a-\cos b
$$

```text
>&assume(n>0,a>0,b>a);
>&showev('integrate(x^n,x,a,b))
```

```text
                       b
                      /           n + 1    n + 1
                      [   n      b        a
                      I  x  dx = ------ - ------
                      ]          n + 1    n + 1
                      /
                       a
```

```text
>&forget(n>0,a>0,b>a);
```

$$
\int_{a}^{b}{x^{n}\;dx}=\frac{b^{n+1}}{n+1}-\frac{a^{n+1}}{n+1}
$$

```text
>&showev('integrate(x^2*sqrt(2*x+1),x))
```

```text
        /                                7/2            5/2
        [  2                    (2 x + 1)      (2 x + 1)
        I x  sqrt(2 x + 1) dx = ------------ - ------------
        ]                            28             10
        /
                                                                   3/2
                                                          (2 x + 1)
                                                        + ------------
                                                               12
```

$$
\int {x^2\,\sqrt{2\,x+1}}{\;dx}=\frac{\left(2\,x+1\right)^{\frac{7  }{2}}}{28}-\frac{\left(2\,x+1\right)^{\frac{5}{2}}}{10}+\frac{\left(  2\,x+1\right)^{\frac{3}{2}}}{12}
$$

```text
>&showev('integrate(x^2*sqrt(2*x+1),x,0,2))
```

```text
                 2
                /                           5/2
                [   2                    2 5       2
                I  x  sqrt(2 x + 1) dx = ------ - ---
                ]                          21     105
                /
                 0
```

$$
\int_{0}^{2}{x^2\,\sqrt{2\,x+1}\;dx}=\frac{2\,5^{\frac{5}{2}}}{21}-  \frac{2}{105}
$$

```text
>&ratsimp(%)
```

```text
                  2
                 /                           7/2
                 [   2                    2 5    - 2
                 I  x  sqrt(2 x + 1) dx = ----------
                 ]                           105
                 /
                  0
```

$$
\int_{0}^{2}{x^2\,\sqrt{2\,x+1}\;dx}=\frac{2\,5^{\frac{7}{2}}-2}{  105}
$$

```text
>&showev('integrate((sin(sqrt(x)+a)*E^sqrt(x))/sqrt(x),x,0,pi^2))
```

```text
           2
         pi
        /                      sqrt(x)
        [    sin(sqrt(x) + a) E
        I    ------------------------- dx = 
        ]             sqrt(x)
        /
         0
                                     pi                 pi
                                 (- E   - 1) sin(a) + (E   + 1) cos(a)
```

$$
\int_{0}^{\pi^2}{\frac{\sin \left(\sqrt{x}+a\right)\,e^{\sqrt{x}}}{  \sqrt{x}}\;dx}=\left(-e^{\pi}-1\right)\,\sin a+\left(e^{\pi}+1  \right)\,\cos a
$$

```text
>&factor(%)
```

```text
           2
         pi
        /                      sqrt(x)
        [    sin(sqrt(x) + a) E
        I    ------------------------- dx = 
        ]             sqrt(x)
        /
         0
                                             pi
                                         (- E   - 1) (sin(a) - cos(a))
```

$$
\int_{0}^{\pi^2}{\frac{\sin \left(\sqrt{x}+a\right)\,e^{\sqrt{x}}}{  \sqrt{x}}\;dx}=\left(-e^{\pi}-1\right)\,\left(\sin a-\cos a\right)
$$

```text
>function f(x) &= exp(-x^2)
```

```text
                                    2
                                 - x
                                E
```

```text
>&showev('integrate(f(x),x))
```

```text
                     /     2
                     [  - x       sqrt(pi) erf(x)
                     I E     dx = ---------------
                     ]                   2
                     /
```

$$
\int {e^ {- x^2 }}{\;dx}=\frac{\sqrt{\pi}\,\mathrm{erf}\left(x  \right)}{2}
$$

Fungsi f tidak memiliki antiturunan elementer; antiturunannya dapat ditulis menggunakan erf.

$$
\mathrm{erf}(x)=\frac{2}{\sqrt{\pi}}\int_0^x e^{-t^2}\,dt.
$$

Teorema Dasar Kalkulus tetap berlaku; nilai eksak dapat dinyatakan dengan erf. Dalam hal ini dapat digunakan metode numerik (rumus kuadratur).

Misalkan kita akan menghitung:

Ekspresi Maxima: 'integrate(f(x),x,0,pi)

$$
\int_{0}^{\pi}{f\left(x\right)\;dx}
$$

```text
>Nriem=32; driem=pi/Nriem; x=(0:Nriem-1)*driem; ...
>plot2d(x|pi,f(x+driem),>bar); plot2d("f(x)",0,pi,>add):
```

![Gambar 14](../images/EMT4Kalkulus_fixed_Latihan-014.png)

*Gambar 14*

Integral tentu

Ekspresi Maxima: 'integrate(f(x),x,0,pi)

$$
\int_{0}^{\pi}{e^ {- x^2 }\;dx}
$$

dapat dihampiri dengan jumlah luas persegi-persegi panjang di bawah kurva y=f(x) tersebut. Langkah-langkahnya adalah sebagai berikut.

```text
>t=(1:Nriem)*driem; // titik ujung kanan subinterval
>fx=f(t); // simpan nilai-nilai f(x)
>// jangan menggunakan x sebagai list, kecuali Anda pakar Maxima!
```

Hasilnya adalah:

Jumlah Riemann dengan 32 subinterval sama lebar:

Jumlah tersebut diperoleh dari lebar subinterval pi/32 dan nilai-nilai f pada ujung kanan.

```text
>driem*sum(fx) // hampiran integral tentu
```

```text
0.837133953286
```

```text
>integrate("f(x)",0,pi) // pembanding kuadratur numerik
```

```text
0.886219059173
```

```text
>&sqrt(pi)*erf(pi)/2 // bentuk eksak
```

```text
                           sqrt(pi) erf(pi)
                           ----------------
                                  2
```

Untuk mendapatkan nilai integral tentu yang mendekati nilai sebenarnya, lebar sub-intervalnya dapat diperkecil lagi, sehingga daerah di bawah kurva tertutup semuanya, misalnya dapat digunakan lebar subinterval 0.001. (Silakan dicoba!)

Integral pada batas berhingga dapat dinyatakan dengan fungsi erf; untuk batas tak hingga, hasilnya dapat disederhanakan menjadi konstanta berikut.

```text
>&showev('integrate(f(x),x,0,inf))
```

```text
                        inf
                       /        2
                       [     - x       sqrt(pi)
                       I    E     dx = --------
                       ]                  2
                       /
                        0
```

$$
\int_{0}^{\infty }{e^ {- x^2 }\;dx}=\frac{\sqrt{\pi}}{2}
$$

Tunjukkan kebenaran hasil di atas!

Berikut adalah contoh lain fungsi yang tidak memiliki antiderivatif, sehingga integral tentunya hanya dapat dihitung dengan metode numerik.

```text
>function f(x) &= x^x
```

```text
                                   x
                                  x
```

```text
>&showev('integrate(f(x),x,0,1))
```

```text
                          1          1
                         /          /
                         [   x      [   x
                         I  x  dx = I  x  dx
                         ]          ]
                         /          /
                          0          0
```

$$
\int_{0}^{1}{x^{x}\;dx}=\int_{0}^{1}{x^{x}\;dx}
$$

```text
>x=(0:99)/100; plot2d(x|1,f(x+0.01),>bar); plot2d("f(x)",0.000001,1,>add):
```

![Gambar 15](../images/EMT4Kalkulus_fixed_Latihan-015.png)

*Gambar 15*

Maxima gagal menghitung integral tentu tersebut secara langsung menggunakan perintah integrate. Berikut kita lakukan seperti contoh sebelumnya untuk mendapat hasil atau pendekatan nilai integral tentu tersebut.

```text
>t=(1:100)/100;
>fx=f(t);
>0.01*sum(fx) // jumlah Riemann kanan
```

```text
0.783493587903
```

Apakah hasil tersebut cukup baik? perhatikan gambarnya.

```text
>function f(x) &= sin(3*x^5+7)^2
```

```text
                               2    5
                            sin (3 x  + 7)
```

```text
>integrate(f,0,1)
```

```text
0.542581176074
```

```text
>&showev('integrate(f(x),x,0,1))
```

```text
         1                           1              pi
        /                      gamma(-) sin(14) sin(--)
        [     2    5                 5              10
        I  sin (3 x  + 7) dx = ------------------------
        ]                                  1/5
        /                              10 6
         0
       4/5                  1          4/5                  1
 - (((6    gamma_incomplete(-, 6 I) + 6    gamma_incomplete(-, - 6 I))
                            5                               5
             4/5                    1
 sin(14) + (6    I gamma_incomplete(-, 6 I)
                                    5
    4/5                    1                       pi
 - 6    I gamma_incomplete(-, - 6 I)) cos(14)) sin(--) - 60)/120
                           5                       10
```

```text
>&float(%)
```

```text
         1.0
        /
        [       2      5
        I    sin (3.0 x  + 7.0) dx = 
        ]
        /
         0.0
0.09820784258795788 - 0.008333333333333333
 (0.3090169943749474 (0.1367372182078336
 (4.192962712629476 I gamma__incomplete(0.2, 6.0 I)
 - 4.192962712629476 I gamma__incomplete(0.2, - 6.0 I))
 + 0.9906073556948704 (4.192962712629476 gamma__incomplete(0.2, 6.0 I)
 + 4.192962712629476 gamma__incomplete(0.2, - 6.0 I))) - 60.0)
```

```text
>&showev('integrate(x*exp(-x),x,0,1)) // Integral tentu (eksak)
```

```text
                       1
                      /
                      [     - x             - 1
                      I  x E    dx = 1 - 2 E
                      ]
                      /
                       0
```

$$
\int_{0}^{1}{x\,e^ {- x }\;dx}=1-2\,e^ {- 1 }
$$

## 7 Aplikasi Integral Tentu

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,a,b);
>plot2d("x^3-x",-0.1,1.1); plot2d("-x^2",>add);  ...
>b=solve("x^3-x+x^2",0.5); x=linspace(0,b,200); xi=flipx(x); ...
>plot2d(x|xi,x^3-x|-xi^2,>filled,style="|",fillcolor=1,>add): // Plot daerah antara 2 kurva
```

![Gambar 16](../images/EMT4Kalkulus_fixed_Latihan-016.png)

*Gambar 16*

```text
>a=solve("x^3-x+x^2",0), b=solve("x^3-x+x^2",1) // absis titik-titik potong kedua kurva
```

```text
0
0.61803398875
```

```text
>integrate("(-x^2)-(x^3-x)",a,b) // luas daerah yang diarsir
```

```text
0.0758191713542
```

Hasil tersebut akan kita bandingkan dengan perhitungan secara analitik.

```text
>rootsArea &= solve((-x^2)-(x^3-x),x); &rootsArea // absis titik potong kedua kurva secara eksak
```

```text
                  - sqrt(5) - 1      sqrt(5) - 1
             [x = -------------, x = -----------, x = 0]
                        2                 2
```

$$
\left[ x=\frac{-\sqrt{5}-1}{2} , x=\frac{\sqrt{5}-1}{2} , x=0   \right]
$$

```text
>&showev('integrate(-x^2-x^3+x,x,0,(sqrt(5)-1)/2)) // Nilai integral secara eksak
```

```text
              sqrt(5) - 1
              -----------
                   2
             /                                       3/2
             [                3    2           13 - 5
             I            (- x  - x  + x) dx = ---------
             ]                                    24
             /
              0
```

$$
\int_{0}^{\frac{\sqrt{5}-1}{2}}{-x^3-x^2+x\;dx}=\frac{13-5^{\frac{3  }{2}}}{24}
$$

```text
>&float(%)
```

```text
         0.6180339887498949
        /
        [                           3        2
        I                   (- 1.0 x  - 1.0 x  + x) dx = 
        ]
        /
         0.0
                                                   0.07581917135421037
```

$$
\int_{0.0}^{0.6180339887498949}{-1.0\,x^3-1.0\,x^2+x\;dx}=  0.07581917135421037
$$

### Panjang Kurva

Hitunglah panjang kurva berikut ini dan luas daerah di dalam kurva tersebut.

$$
\gamma(t) = (r(t) \cos(t), r(t) \sin(t))
$$

dengan

$$
r(t) = 1 + \dfrac{\sin(3t)}{2},\quad 0\le t\le 2\pi.
$$

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,t,r,fx,fy,ds);
>t=linspace(0,2pi,1000); r=1+sin(3*t)/2; x=r*cos(t); y=r*sin(t); ...
>plot2d(x,y,>filled,fillcolor=red,style="/",r=1.5): // Kita gambar kurvanya terlebih dahulu
```

![Gambar 17](../images/EMT4Kalkulus_fixed_Latihan-017.png)

*Gambar 17*

```text
>function r(t) &= 1+sin(3*t)/2; &'r(t)=r(t)
```

```text
                                sin(3 t)
                         r(t) = -------- + 1
                                   2
```

$$
r\left(t\right)=\frac{\sin \left(3\,t\right)}{2}+1
$$

```text
>function fx(t) &= r(t)*cos(t); &'fx(t)=fx(t)
```

```text
                                    sin(3 t)
                    fx(t) = cos(t) (-------- + 1)
                                       2
```

$$
\mathit{fx}\left(t\right)=\cos t\,\left(\frac{\sin \left(3\,t\right)}{  2}+1\right)
$$

```text
>function fy(t) &= r(t)*sin(t); &'fy(t)=fy(t)
```

```text
                                    sin(3 t)
                    fy(t) = sin(t) (-------- + 1)
                                       2
```

$$
\mathit{fy}\left(t\right)=\sin t\,\left(\frac{\sin \left(3\,t\right)}{  2}+1\right)
$$

```text
>function ds(t) &= trigreduce(radcan(sqrt(diff(fx(t),t)^2+diff(fy(t),t)^2))); &'ds(t)=ds(t)
```

```text
                      sqrt(4 cos(6 t) + 4 sin(3 t) + 9)
              ds(t) = ---------------------------------
                                      2
```

$$
\mathit{ds}\left(t\right)=\frac{\sqrt{4\,\cos \left(6\,t\right)+4\,  \sin \left(3\,t\right)+9}}{2}
$$

```text
>&integrate(ds(x),x,0,2*pi) //panjang (keliling) kurva
```

```text
               2 pi
              /
              [
              I     sqrt(4 cos(6 x) + 4 sin(3 x) + 9) dx
              ]
              /
               0
              ------------------------------------------
                                  2
```

$$
\frac{\int_{0}^{2\,\pi}{\sqrt{4\,\cos \left(6\,x\right)+4\,\sin   \left(3\,x\right)+9}\;dx}}{2}
$$

Maxima gagal melakukan perhitungan eksak integral tersebut.

Berikut kita hitung integralnya secara umerik dengan perintah EMT.

```text
>integrate("ds(x)",0,2*pi)
```

```text
9.0749467823
```

Spiral Logaritmik

$$
x=e^{ax}\cos x,\ y=e^{ax}\sin x.
$$

```text
>a=0.1; plot2d("exp(a*x)*cos(x)","exp(a*x)*sin(x)",r=2,xmin=0,xmax=2*pi):
```

![Gambar 18](../images/EMT4Kalkulus_fixed_Latihan-018.png)

*Gambar 18*

```text
>&remvalue(a); &assume(a>0); // parameter spiral positif
>function fx(t) &= exp(a*t)*cos(t); &'fx(t)=fx(t)
```

```text
                                  a t
                         fx(t) = E    cos(t)
```

$$
\mathit{fx}\left(t\right)=e^{a\,t}\,\cos t
$$

```text
>function fy(t) &= exp(a*t)*sin(t); &'fy(t)=fy(t)
```

```text
                                  a t
                         fy(t) = E    sin(t)
```

$$
\mathit{fy}\left(t\right)=e^{a\,t}\,\sin t
$$

```text
>function df(t) &= trigreduce(radcan(sqrt(diff(fx(t),t)^2+diff(fy(t),t)^2))); &'df(t)=df(t)
```

```text
                                    2       a t
                      df(t) = sqrt(a  + 1) E
```

$$
\mathit{df}\left(t\right)=\sqrt{a^2+1}\,e^{a\,t}
$$

```text
>S &= integrate(df(t),t,0,2*pi); &S // panjang kurva (spiral)
```

```text
                                     2 pi a
                            2       E         1
                      sqrt(a  + 1) (------- - -)
                                       a      a
```

$$
\sqrt{a^2+1}\,\left(\frac{e^{2\,\pi\,a}}{a}-\frac{1}{a}\right)
$$

```text
>S(a=0.1) // Panjang kurva untuk a=0.1
```

```text
8.78817491636
```

```text
>&forget(a>0);
```

Soal:

Tunjukkan bahwa keliling lingkaran dengan jari-jari r adalah K=2.pi.r.

Berikut adalah contoh menghitung panjang parabola.

```text
>plot2d("x^2",xmin=-1,xmax=1):
```

![Gambar 19](../images/EMT4Kalkulus_fixed_Latihan-019.png)

*Gambar 19*

```text
>&showev('integrate(sqrt(1+diff(x^2,x)^2),x,-1,1))
```

```text
             1
            /
            [            2           asinh(2) + 2 sqrt(5)
            I    sqrt(4 x  + 1) dx = --------------------
            ]                                 2
            /
             - 1
```

$$
\int_{-1}^{1}{\sqrt{4\,x^2+1}\;dx}=\frac{\mathrm{asinh}\; 2+2\,\sqrt{5  }}{2}
$$

```text
>&float(%)
```

```text
            1.0
           /
           [                2
           I      sqrt(4.0 x  + 1.0) dx = 2.957885715089195
           ]
           /
            - 1.0
```

$$
\int_{-1.0}^{1.0}{\sqrt{4.0\,x^2+1.0}\;dx}=2.957885715089195
$$

```text
>x=-1:0.2:1; y=x^2; plot2d(x,y);  ...
>  plot2d(x,y,points=1,style="o#",add=1):
```

![Gambar 20](../images/EMT4Kalkulus_fixed_Latihan-020.png)

*Gambar 20*

Panjang tersebut dapat dihampiri dengan menggunakan jumlah panjang ruas-ruas garis yang menghubungkan titik-titik pada parabola tersebut.

```text
>i=1:cols(x)-1; sum(sqrt((x[i+1]-x[i])^2+(y[i+1]-y[i])^2))
```

```text
2.95191957027
```

Hasilnya mendekati panjang yang dihitung secara eksak. Untuk mendapatkan hampiran yang cukup akurat, jarak antar titik dapat diperkecil, misalnya 0.1, 0.05, 0.01, dan seterusnya. Cobalah Anda ulangi perhitungannya dengan nilai-nilai tersebut.

### Koordinat Kartesius

Berikut diberikan contoh perhitungan panjang kurva menggunakan koordinat Kartesius. Kita akan hitung panjang kurva dengan persamaan implisit:

$$
x^3+y^3-3xy=0.
$$

```text
>&remvalue(x,y,l);
>z &= x^3+y^3-3*x*y; &z
```

```text
                            3            3
                           y  - 3 x y + x
```

$$
y^3-3\,x\,y+x^3
$$

```text
>plot2d(z,r=2,level=0,n=100):
```

![Gambar 21](../images/EMT4Kalkulus_fixed_Latihan-021.png)

*Gambar 21*

Kita tertarik pada kurva di kuadran pertama.

```text
>plot2d(z,a=0,b=2,c=0,d=2,level=[-10;0],n=100,contourwidth=3,style="/"):
```

![Gambar 22](../images/EMT4Kalkulus_fixed_Latihan-022.png)

*Gambar 22*

Kita selesaikan persamaannya untuk x.

```text
>sol &= solve(subst(l*x,y,z),x); &sol
```

```text
                               3 l
                         [x = ------, x = 0]
                               3
                              l  + 1
```

$$
\left[ x=\frac{3\,l}{l^3+1} , x=0 \right]
$$

Kita gunakan solusi tersebut untuk mendefinisikan fungsi dengan Maxima.

```text
>function f(l) &= 3*l/(1+l^3); &'f(l)=f(l) // solusi nonnol, tidak bergantung pada urutan solve
```

```text
                                    3 l
                            f(l) = ------
                                    3
                                   l  + 1
```

$$
f\left(l\right)=\frac{3\,l}{l^3+1}
$$

Fungsi tersebut juga dapat digunaka untuk menggambar kurvanya. Ingat, bahwa fungsi tersebut adalah nilai x dan nilai y=l\*x, yakni x=f(l) dan y=l\*f(l).

```text
>plot2d(&f(x),&x*f(x),xmin=-0.5,xmax=2,a=0,b=2,c=0,d=2,r=1.5):
```

![Gambar 23](../images/EMT4Kalkulus_fixed_Latihan-023.png)

*Gambar 23*

Elemen panjang kurva adalah:

$$
ds=\sqrt{f'(l)^2+(lf'(l)+f(l))^2}.
$$

```text
>function ds(l) &= ratsimp(sqrt(diff(f(l),l)^2+diff(l*f(l),l)^2)); &'ds(l)=ds(l)
```

```text
                        8       6       5       3       2
                sqrt(9 l  + 36 l  - 36 l  - 36 l  + 36 l  + 9)
        ds(l) = ----------------------------------------------
                            12      9      6      3
                      sqrt(l   + 4 l  + 6 l  + 4 l  + 1)
```

$$
\mathit{ds}\left(l\right)=\frac{\sqrt{9\,l^8+36\,l^6-36\,l^5-36\,l^3+  36\,l^2+9}}{\sqrt{l^{12}+4\,l^9+6\,l^6+4\,l^3+1}}
$$

```text
>&integrate(ds(l),l,0,1)
```

```text
          1
         /          8       6       5       3       2
         [  sqrt(9 l  + 36 l  - 36 l  - 36 l  + 36 l  + 9)
         I  ---------------------------------------------- dl
         ]              12      9      6      3
         /        sqrt(l   + 4 l  + 6 l  + 4 l  + 1)
          0
```

$$
\int_{0}^{1}{\frac{\sqrt{9\,l^8+36\,l^6-36\,l^5-36\,l^3+36\,l^2+9}  }{\sqrt{l^{12}+4\,l^9+6\,l^6+4\,l^3+1}}\;dl}
$$

Integral tersebut tidak dapat dihitung secara eksak menggunakan Maxima. Kita hitung integral etrsebut secara numerik dengan Euler. Karena kurva simetris, kita hitung untuk nilai variabel integrasi dari 0 sampai 1, kemudian hasilnya dikalikan 2.

```text
>2*integrate("ds(x)",0,1)
```

```text
4.91748872168
```

```text
>2*romberg(&ds(x),0,1)// perintah Euler lain untuk menghitung nilai hampiran integral yang sama
```

```text
4.91748872168
```

Perhitungan di datas dapat dilakukan untuk sebarang fungsi x dan y dengan mendefinisikan fungsi EMT, misalnya kita beri nama panjangkurva. Fungsi ini selalu memanggil Maxima untuk menurunkan fungsi yang diberikan.

```text
>function panjangkurva(fx,fy,a,b) ...
$ds=mxm("sqrt(diff(@fx,x)^2+diff(@fy,x)^2)");
$return romberg(ds,a,b);
$endfunction
>panjangkurva("x","x^2",-1,1) // cek untuk menghitung panjang kurva parabola sebelumnya
```

```text
2.95788571509
```

Bandingkan dengan nilai eksak di atas.

```text
>2*panjangkurva(mxm("f(x)"),mxm("x*f(x)"),0,1) // cek contoh terakhir, bandingkan hasilnya!
```

```text
4.91748872168
```

Kita hitung panjang spiral Archimides berikut ini dengan fungsi tersebut.

```text
>plot2d("x*cos(x)","x*sin(x)",xmin=0,xmax=2*pi,square=1):
```

![Gambar 24](../images/EMT4Kalkulus_fixed_Latihan-024.png)

*Gambar 24*

```text
>panjangkurva("x*cos(x)","x*sin(x)",0,2*pi)
```

```text
21.2562941482
```

Berikut kita definisikan fungsi yang sama namun dengan Maxima, untuk perhitungan eksak.

```text
>&kill(ds,x,fx,fy)
```

```text
                                 done
```

```text
>function ds(fx,fy) &&= sqrt(diff(fx,x)^2+diff(fy,x)^2)
```

```text
                           2              2
                  sqrt(diff (fy, x) + diff (fx, x))
```

```text
>sol &= ds(x*cos(x),x*sin(x)); &sol // Kita gunakan untuk menghitung panjang kurva terakhir di atas
```

```text
                                  2                      2
          sqrt((cos(x) - x sin(x))  + (sin(x) + x cos(x)) )
```

$$
\sqrt{\left(\cos x-x\,\sin x\right)^2+\left(\sin x+x\,\cos x\right)  ^2}
$$

```text
>arcint &= integrate(sqrt(1+x^2),x,0,2*pi); &arcint, arcint()
```

```text
                                              2
                  asinh(2 pi) + 2 pi sqrt(4 pi  + 1)
                  ----------------------------------
                                  2

21.2562941482
```

$$
\frac{\mathrm{asinh}\; \left(2\,\pi\right)+2\,\pi\,\sqrt{4\,\pi^2+1}}{  2}
$$

Hasilnya sama dengan perhitungan menggunakan fungsi EMT.

Berikut adalah contoh lain penggunaan fungsi Maxima tersebut.

```text
>plot2d("3*x^2-1","3*x^3-1",xmin=-1/sqrt(3),xmax=1/sqrt(3),square=1):
```

![Gambar 25](../images/EMT4Kalkulus_fixed_Latihan-025.png)

*Gambar 25*

```text
>sol &= radcan(ds(3*x^2-1,3*x^3-1)); &sol
```

```text
                                      2
                          3 x sqrt(9 x  + 4)
```

$$
3\,x\,\sqrt{9\,x^2+4}
$$

```text
>&showev('integrate(3*x*sqrt(9*x^2+4),x,0,1/sqrt(3)))
```

```text
                  1
               -------
               sqrt(3)
              /                                  3/2
              [                  2              7      8
            3 I        x sqrt(9 x  + 4) dx = 3 (---- - --)
              ]                                  27    27
              /
               0
```

```text
>&float(2*integrate(3*x*sqrt(9*x^2+4),x,0,1/sqrt(3))) // panjang seluruh kurva
```

```text
                          2.337835372767141
```

### Sikloid

Berikut kita akan menghitung panjang kurva lintasan (sikloid) suatu titik pada lingkaran yang berputar ke kanan pada permukaan datar. Misalkan jari-jari lingkaran tersebut adalah r. Posisi titik pusat lingkaran pada saat t adalah:

$$
(rt,r).
$$

Misalkan posisi titik pada lingkaran tersebut mula-mula (0,0) dan posisinya pada saat t adalah:

$$
(r(t-\sin(t)),r(1-\cos(t))).
$$

Berikut kita plot lintasan tersebut dan beberapa posisi lingkaran ketika t=0, t=pi/2, t=r\*pi.

```text
>&remvalue(r,t,x,y);
>cycloidX &= r*(t-sin(t)); &cycloidX
```

```text
                            r (t - sin(t))
```

```text
>cycloidY &= r*(1-cos(t)); &cycloidY
```

```text
                            r (1 - cos(t))
```

Berikut kita gambar sikloid untuk r=1.

```text
>ex &= x-sin(x); ey &= 1-cos(x); aspect(1);
>plot2d(ex,ey,xmin=0,xmax=4pi,square=1); ...
>  plot2d("2+cos(x)","1+sin(x)",xmin=0,xmax=2pi,>add,color=blue); ...
>  plot2d([2,ex(2)],[1,ey(2)],color=red,>add); ...
>  plot2d(ex(2),ey(2),>points,>add,color=red); ...
>  plot2d("2pi+cos(x)","1+sin(x)",xmin=0,xmax=2pi,>add,color=blue); ...
>  plot2d([2pi,ex(2pi)],[1,ey(2pi)],color=red,>add);  ...
>  plot2d(ex(2pi),ey(2pi),>points,>add,color=red):
```

![Gambar 26](../images/EMT4Kalkulus_fixed_Latihan-026.png)

*Gambar 26*

Berikut dihitung panjang lintasan untuk 1 putaran penuh. (Jangan salah menduga bahwa panjang lintasan 1 putaran penuh sama dengan keliling lingkaran!)

```text
>ds &= radcan(sqrt(diff(ex,x)^2+diff(ey,x)^2)); &ds=trigsimp(ds) // elemen panjang kurva sikloid
```

```text
                2         2
        sqrt(sin (x) + cos (x) - 2 cos(x) + 1) = sqrt(2 - 2 cos(x))
```

$$
\sqrt{\sin ^2x+\cos ^2x-2\,\cos x+1}=\sqrt{2-2\,\cos x}
$$

```text
>ds &= trigsimp(ds); &ds
```

```text
                          sqrt(2 - 2 cos(x))
```

$$
\sqrt{2-2\,\cos x}
$$

```text
>&showev('integrate(ds,x,0,2*pi)) // hitung panjang sikloid satu putaran penuh
```

```text
                    2 pi
                   /
                   [
                   I     sqrt(2 - 2 cos(x)) dx = 8
                   ]
                   /
                    0
```

$$
\int_{0}^{2\,\pi}{\sqrt{2-2\,\cos x}\;dx}=8
$$

```text
>integrate(mxm("ds"),0,2*pi) // hitung secara numerik
```

```text
8
```

```text
>romberg(mxm("ds"),0,2*pi) // cara lain hitung secara numerik
```

```text
8
```

Perhatikan, seperti terlihat pada gambar, panjang sikloid lebih besar daripada keliling lingkarannya, yakni:

$$
2\pi.
$$

### Kurvatur (Kelengkungan) Kurva

`image: Osculating.png`

Aslinya, kelengkungan kurva diferensiabel (yakni, kurva mulus yang tidak lancip) di titik P didefinisikan melalui lingkaran oskulasi (yaitu, lingkaran yang melalui titik P dan terbaik memperkirakan, paling banyak menyinggung kurva di sekitar P). Pusat dan radius kelengkungan kurva di P adalah pusat dan radius lingkaran oskulasi. Kelengkungan adalah kebalikan dari radius kelengkungan:

$$
\kappa =\frac {1}{R}
$$

dengan R adalah radius kelengkungan. (Setiap lingkaran memiliki kelengkungan ini pada setiap titiknya, dapat diartikan, setiap lingkaran berputar 2pi sejauh 2piR.) Definisi ini sulit dimanipulasi dan dinyatakan ke dalam rumus untuk kurva umum. Oleh karena itu digunakan definisi lain yang ekivalen.

### Definisi Kurvatur dengan Fungsi Parametrik Panjang Kurva

Setiap kurva diferensiabel dapat dinyatakan dengan persamaan parametrik terhadap panjang kurva s:

$$
\gamma(s) = (x(s),\ y(s)),
$$

dengan x dan y adalah fungsi riil yang diferensiabel, yang memenuhi:

$$
\|\gamma'(s)\|=\sqrt{x'(s)^2+y'(s)^2}=1.
$$

Ini berarti bahwa vektor singgung

$$
\mathbf{T}(s)=(x'(s),\ y'(s))
$$

memiliki norm 1 dan merupakan vektor singgung satuan.

Apabila kurvanya memiliki turunan kedua, artinya turunan kedua x dan y ada, maka T'(s) ada. Vektor ini merupakan normal kurva yang arahnya menuju pusat kurvatur, norm-nya merupakan nilai kurvatur (kelengkungan):

$$
\begin{aligned}\mathbf{T}(s) &= \mathbf{\gamma}'(s),\\ \mathbf{T}^{2}(s) &=1\ \text{(konstanta)}\Rightarrow \mathbf{T}'(s)\cdot \mathbf{T}(s)=0\\ \kappa(s) &=\|\mathbf {T}'(s)\|= \|\mathbf{\gamma}''(s)\|=\sqrt{x''(s)^{2}+y''(s)^{2}}.\end{aligned}
$$

Nilai

$$
R(s)=\frac{1}{\kappa(s)}
$$

disebut jari-jari (radius) kelengkungan kurva.

Bilangan riil

$$
k(s) = \pm\kappa(s)
$$

disebut nilai kelengkungan bertanda.

Contoh: Akan ditentukan kurvatur lingkaran

$$
x=r\cos t,\ y= r\sin t.
$$

```text
>&remvalue(r,t,s,fx,fy);
>fx &= r*cos(t); fy &=r*sin(t);
>&assume(t>0,r>0); s &=integrate(sqrt(diff(fx,t)^2+diff(fy,t)^2),t,0,t); &s // panjang busur
```

```text
                                 r t
```

```text
>&kill(s); fx &= r*cos(s/r); fy &=r*sin(s/r); // definisi ulang persamaan parametrik terhadap s dengan substitusi t=s/r
>k &= trigsimp(sqrt(diff(fx,s,2)^2+diff(fy,s,2)^2)); &k // nilai kurvatur lingkaran dengan menggunakan definisi di atas
```

```text
                                  1
                                  -
                                  r
```

$$
\frac{1}{r}
$$

```text
>&forget(t>0,r>0);
```

Untuk representasi parametrik umum, misalkan

$$
x = x(t),\ y= y(t)
$$

merupakan persamaan parametrik untuk kurva bidang yang terdiferensialkan dua kali. Kurvatur untuk kurva tersebut didefinisikan sebagai

$$
\begin{aligned}\kappa &= \frac{d\phi}{ds}=\frac{\frac{d\phi}{dt}}{\frac{ds}{dt}}\\ &\quad (\phi \text{ adalah sudut kemiringan garis singgung dan }s \text{ adalah panjang kurva})\\ &=\frac{\frac{d\phi}{dt}}{\sqrt{(\frac{dx}{dt})^2+(\frac{dy}{dt})^2}}= \frac{\frac{d\phi}{dt}}{\sqrt{x'(t)^2+y'(t)^2}}.\end{aligned}.
$$

Selanjutnya, pembilang pada persamaan di atas dapat dicari sebagai berikut.

$$
\begin{aligned}\sec^2\phi\frac{d\phi}{dt} &= \frac{d}{dt}\left(\tan\phi\right)= \frac{d}{dt}\left(\frac{dy}{dx}\right)\\ &= \frac{d}{dt}\left(\frac{dy/dt}{dx/dt}\right)= \frac{d}{dt}\left(\frac{y'(t)}{x'(t)}\right)=\frac{x'(t)y''(t)-x''(t)y'(t)}{x'(t)^2}.\\ & \\ \frac{d\phi}{dt} &= \frac{1}{\sec^2\phi}\frac{x'(t)y''(t)-x''(t)y'(t)}{x'(t)^2}\\ &= \frac{1}{1+\tan^2\phi}\frac{x'(t)y''(t)-x''(t)y'(t)}{x'(t)^2}\\ &= \frac{1}{1+\left(\frac{y'(t)}{x'(t)}\right)^2}\frac{x'(t)y''(t)-x''(t)y'(t)}{x'(t)^2}\\ &= \frac{x'(t)y''(t)-x''(t)y'(t)}{x'(t)^2+y'(t)^2}.\end{aligned}
$$

Jadi, rumus kurvatur untuk kurva parametrik

$$
x=x(t),\ y=y(t)
$$

adalah

$$
\kappa(t) = \frac{x'(t)y''(t)-x''(t)y'(t)}{\left(x'(t)^2+y'(t)^2\right)^{3/2}}.
$$

Jika kurvanya dinyatakan dengan persamaan parametrik pada koordinat kutub

$$
x=r(\theta)\cos\theta,\ y=r(\theta)\sin\theta,
$$

maka rumus kurvaturnya adalah

$$
\kappa(\theta) = \frac{r(\theta)^2+2r'(\theta)^2-r(\theta)r''(\theta)}{\left(r'(\theta)^2+r'(\theta)^2\right)^{3/2}}.
$$

(Silakan Anda turunkan rumus tersebut!)

Contoh: Lingkaran dengan pusat (0,0) dan jari-jari r dapat dinyatakan dengan persamaan parametrik

$$
x=r\cos t,\ y=r\sin t.
$$

Nilai kelengkungan lingkaran tersebut adalah

$$
\kappa(t)=\frac{x'(t)y''(t)-x''(t)y'(t)}{\left(x'(t)^2+y'(t)^2\right)^{3/2}}=\frac{r^2}{r^3}=\frac 1 r.
$$

Hasil cocok dengan definisi kurvatur suatu kelengkungan.

Kurva

$$
y=f(x)
$$

dapat dinyatakan ke dalam persamaan parametrik

$$
x=t,\ y=f(t),\ \text{ dengan } x'(t)=1,\ x''(t)=0,
$$

sehingga kurvaturnya adalah

$$
\kappa(t) = \frac{y''(t)}{\left(1+y'(t)^2\right)^{3/2}}.
$$

Contoh: Akan ditentukan kurvatur parabola

$$
y=ax^2+bx+c.
$$

```text
>&remvalue(a,b,c,x);
>function f(x) &= a*x^2+b*x+c; &y=f(x)
```

```text
                                 2
                          y = a x  + b x + c
```

$$
y=a\,x^2+b\,x+c
$$

```text
>function k(x) &= (diff(f(x),x,2))/(1+diff(f(x),x)^2)^(3/2); &'k(x)=k(x) // kelengkungan parabola 
```

```text
                                     2 a
                     k(x) = ---------------------
                                        2     3/2
                            ((2 a x + b)  + 1)
```

$$
k\left(x\right)=\frac{2\,a}{\left(\left(2\,a\,x+b\right)^2+1\right)  ^{\frac{3}{2}}}
$$

```text
>function f(x) &= x^2+x+1; &y=f(x) // akan kita plot kelengkungan parabola untuk a=b=c=1
```

```text
                                 2
                            y = x  + x + 1
```

$$
y=x^2+x+1
$$

```text
>function k(x) &= (diff(f(x),x,2))/(1+diff(f(x),x)^2)^(3/2); &'k(x)=k(x) // kelengkungan parabola 
```

```text
                                      2
                      k(x) = -------------------
                                       2     3/2
                             ((2 x + 1)  + 1)
```

$$
k\left(x\right)=\frac{2}{\left(\left(2\,x+1\right)^2+1\right)^{  \frac{3}{2}}}
$$

Berikut kita gambar parabola tersebut beserta kurva kelengkungan, kurva jari-jari kelengkungan dan salah satu lingkaran oskulasi di titik puncak parabola. Perhatikan, puncak parabola dan jari-jari lingkaran oskulasi di puncak parabola adalah

$$
(-1/2,3/4),\quad 1/k(-1/2)=1/2,
$$

sehingga pusat lingkaran oskulasi adalah (-1/2, 5/4).

```text
>plot2d(["f(x)", "k(x)"],-2,1, color=[blue,red]); plot2d("1/k(x)",-1.5,1,color=green,>add); ...
>plot2d("-1/2+1/k(-1/2)*cos(x)","5/4+1/k(-1/2)*sin(x)",xmin=0,xmax=2pi,>add,color=blue):
```

![Gambar 27](../images/EMT4Kalkulus_fixed_Latihan-027.png)

*Gambar 27*

Untuk kurva yang dinyatakan dengan fungsi implisit

$$
F(x,y)=0
$$

dengan turunan-turunan parsial

$$
F_x=\frac{\partial F}{\partial x},\ F_y=\frac{\partial F}{\partial y},\ F_{xy}=\frac{\partial}{\partial y}\left(\frac{\partial F}{\partial x}\right),\ F_{xx}=\frac{\partial}{\partial x}\left(\frac{\partial F}{\partial x}\right),\ F_{yy}=\frac{\partial}{\partial y}\left(\frac{\partial F}{\partial y}\right),
$$

berlaku

$$
F_x dx+ F_y dy = 0\text{ atau } \frac{dy}{dx}=-\frac{F_x}{F_y},
$$

sehingga kurvaturnya adalah

$$
\kappa =\frac {F_y^2F_{xx}-2F_xF_yF_{xy}+F_x^2F_{yy}}{\left(F_x^2+F_y^2\right)^{3/2}}.
$$

(Silakan Anda turunkan sendiri!)

Contoh 1: Parabola

$$
y=ax^2+bx+c
$$

dapat dinyatakan ke dalam persamaan implisit

$$
ax^2+bx+c-y=0.
$$

```text
>function F(x,y) &=a*x^2+b*x+c-y; &F(x,y)
```

```text
                                  2
                         - y + a x  + b x + c
```

$$
-y+a\,x^2+b\,x+c
$$

```text
>Fx &= diff(F(x,y),x), Fxx &=diff(F(x,y),x,2), Fy &=diff(F(x,y),y), Fxy &=diff(diff(F(x,y),x),y), Fyy &=diff(F(x,y),y,2)  
```

```text
                              2 a x + b

                                 2 a

                                 - 1

                                  0

                                  0
```

```text
>function k(x) &= (Fy^2*Fxx-2*Fx*Fy*Fxy+Fx^2*Fyy)/(Fx^2+Fy^2)^(3/2); &'k(x)=k(x) // kurvatur parabola tersebut
```

```text
                                     2 a
                     k(x) = ---------------------
                                        2     3/2
                            ((2 a x + b)  + 1)
```

$$
k\left(x\right)=\frac{2\,a}{\left(\left(2\,a\,x+b\right)^2+1\right)  ^{\frac{3}{2}}}
$$

Hasilnya sama dengan sebelumnya yang menggunakan persamaan parabola biasa.

## 8 Latihan

- Bukalah buku Kalkulus.
- Cari dan pilih beberapa (paling sedikit 5 fungsi berbeda tipe/bentuk/jenis) fungsi dari buku tersebut, kemudian definisikan di

EMT pada baris-baris perintah berikut (jika perlu tambahkan lagi).

- Untuk setiap fungsi, tentukan anti turunannya (jika ada), hitunglah integral tentu dengan batas-batas yang menarik (Anda

tentukan sendiri), seperti contoh-contoh tersebut.

- Lakukan hal yang sama untuk fungsi-fungsi yang tidak dapat diintegralkan (cari sedikitnya 3 fungsi).
- Gambar grafik fungsi dan daerah integrasinya pada sumbu koordinat yang sama.
- Gunakan integral tentu untuk mencari luas daerah yang dibatasi oleh dua kurva yang berpotongan di dua titik. (Cari dan gambar

kedua kurva dan arsir (warnai) daerah yang dibatasi oleh keduanya.)

- Gunakan integral tentu untuk menghitung volume benda putar kurva y= f(x) yang diputar mengelilingi sumbu x dari x=a sampai x=b,

yakni

$$
V = \int_a^b \pi (f(x))^2\,dx.
$$

(Pilih fungsinya dan gambar kurva dan benda putar yang dihasilkan. Anda dapat mencari contoh-contoh bagaimana cara menggambar benda hasil perputaran suatu kurva.)

- Gunakan integral tentu untuk menghitung panjang kurva y=f(x) dari x=a sampai x=b dengan menggunakan rumus:

$$
S = \int_a^b \sqrt{1+(f'(x))^2} \ dx.
$$

(Pilih fungsi dan gambar kurvanya.)

- Apabila fungsi dinyatakan dalam koordinat kutub x=f(r,t), y=g(r,t), r=h(t), x=a bersesuaian dengan t=t0 dan x=b bersesuian

dengan t=t1, maka rumus di atas akan menjadi:

$$
S=\int_{t_0}^{t_1} \sqrt{x'(t)^2+y'(t)^2}\ dt.
$$

- Pilih beberapa kurva menarik (selain lingkaran dan parabola) dari buku  kalkulus. Nyatakan setiap kurva tersebut dalam bentuk:

  a. koordinat Kartesius (persamaan y=f(x))   b. koordinat kutub ( r=r(theta))   c. persamaan parametrik x=x(t), y=y(t)   d. persamaan implit F(x,y)=0

- Tentukan kurvatur masing-masing kurva dengan menggunakan keempat representasi tersebut (hasilnya harus sama).
- Gambarlah kurva asli, kurva kurvatur, kurva jari-jari lingkaran oskulasi, dan salah satu lingkaran oskulasinya.

## 9 Barisan dan Deret

(Catatan: bagian ini belum lengkap. Anda dapat membaca contoh-contoh pengguanaan EMT dan Maxima untuk menghitung limit barisan, rumus jumlah parsial suatu deret, jumlah tak hingga suatu deret konvergen, dan sebagainya. Anda dapat mengeksplor contoh-contoh di EMT atau perbagai panduan penggunaan Maxima di software Maxima atau dari Internet.)

Barisan dapat didefinisikan dengan beberapa cara di dalam EMT, di antaranya:

- dengan cara yang sama seperti mendefinisikan vektor dengan elemen-elemen beraturan

(menggunakan titik dua ":");

- menggunakan perintah "sequence" dan rumus barisan (suku ke -n);
- menggunakan perintah "iterate" atau "niterate";
- menggunakan fungsi Maxima "create\_list" atau "makelist" untuk menghasilkan barisan

simbolik;

- menggunakan fungsi biasa yang inputnya vektor atau barisan;
- menggunakan fungsi rekursif.

EMT menyediakan beberapa perintah (fungsi) terkait barisan, yakni:

- sum: menghitung jumlah semua elemen suatu barisan
- cumsum: jumlah kumulatif suatu barisan
- differences: selisih antar elemen-elemen berturutan

EMT juga dapat digunakan untuk menghitung jumlah deret berhingga maupun deret tak hingga, dengan menggunakan perintah (fungsi) "sum". Perhitungan dapat dilakukan secara numerik maupun simbolik dan eksak.

Berikut adalah beberapa contoh perhitungan barisan dan deret menggunakan EMT.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,a,b,c,r,n,k,t,s);
>1:10 // barisan sederhana
```

```text
[1,  2,  3,  4,  5,  6,  7,  8,  9,  10]
```

```text
>1:2:30
```

```text
[1,  3,  5,  7,  9,  11,  13,  15,  17,  19,  21,  23,  25,  27,  29]
```

## 10 Iterasi dan Barisan

EMT menyediakan fungsi iterate("g(x)", x0, n) untuk melakukan iterasi

$$
x_{k+1}=g(x_k), \ x_0=x_0, k= 1, 2, 3, ..., n.
$$

Berikut ini disajikan contoh-contoh penggunaan iterasi dan rekursi dengan EMT. Contoh pertama menunjukkan pertumbuhan dari nilai awal 1000 dengan laju pertambahan 5%, selama 10 periode.

```text
>q=1.05; iterate("x*q",1000,n=10)'
```

```text
         1000 
         1050 
       1102.5 
      1157.63 
      1215.51 
      1276.28 
       1340.1 
       1407.1 
      1477.46 
      1551.33 
      1628.89 
```

Contoh berikutnya memperlihatkan bahaya menabung di bank pada masa sekarang! Dengan bunga tabungan sebesar 6% per tahun atau 0.5% per bulan dipotong pajak 20%, dan biaya administrasi 10000 per bulan, tabungan sebesar 1 juta tanpa diambil selama sekitar 10 tahunan akan habis diambil oleh bank!

```text
>r=0.005; plot2d(iterate("(1+0.8*r)*x-10000",1000000,n=130)):
```

![Gambar 28](../images/EMT4Kalkulus_fixed_Latihan-028.png)

*Gambar 28*

Silakan Anda coba-coba, dengan tabungan minimal berapa agar tidak akan habis diambil oleh bank dengan ketentuan bunga dan biaya administrasi seperti di atas.

Berikut adalah perhitungan minimal tabungan agar aman di bank dengan bunga sebesar r dan biaya administrasi a, pajak bunga 20%.

```text
>&remvalue(r,A,a);
>&solve(0.8*r*A-a,A), &% with [r=0.005,a=10]
```

```text
                                   5 a
                              [A = ---]
                                   4 r

                             [A = 2500.0]
```

$$
\left[ A=2500.0 \right]
$$

Berikut didefinisikan fungsi untuk menghitung saldo tabungan, kemudian dilakukan iterasi.

```text
>function saldo(x,r,a) := round((1+0.8*r)*x-a,2);
>iterate({{"saldo",0.005,10}},1000,n=6)
```

```text
[1000,  994,  987.98,  981.93,  975.86,  969.76,  963.64]
```

```text
>iterate({{"saldo",0.005,10}},2000,n=6)
```

```text
[2000,  1998,  1995.99,  1993.97,  1991.95,  1989.92,  1987.88]
```

```text
>iterate({{"saldo",0.005,10}},2500,n=6)
```

```text
[2500,  2500,  2500,  2500,  2500,  2500,  2500]
```

Tabungan senilai 2,5 juta akan aman dan tidak akan berubah nilai (jika tidak ada penarikan), sedangkan jika tabungan awal kurang dari 2,5 juta, lama kelamaan akan berkurang meskipun tidak pernah dilakukan penarikan uang tabungan.

```text
>iterate({{"saldo",0.005,10}},3000,n=6)
```

```text
[3000,  3002,  3004.01,  3006.03,  3008.05,  3010.08,  3012.12]
```

Tabungan yang lebih dari 2,5 juta baru akan bertambah jika tidak ada penarikan.

Untuk barisan yang lebih kompleks dapat digunakan fungsi "sequence()". Fungsi ini menghitung nilai-nilai x\[n\] dari semua nilai sebelumnya, x\[1\],...,x\[n-1\] yang diketahui. Berikut adalah contoh barisan Fibonacci.

$$
x_n = x_{n-1}+x_{n-2}, \quad x_1=1, \quad x_2 =1
$$

```text
>sequence("x[n-1]+x[n-2]",[1,1],15)
```

```text
[1,  1,  2,  3,  5,  8,  13,  21,  34,  55,  89,  144,  233,  377,  610]
```

Barisan Fibonacci memiliki banyak sifat menarik, salah satunya adalah akar pangkat ke-n suku ke-n akan konvergen ke pecahan emas:

```text
>&'(1+sqrt(5))/2=float((1+sqrt(5))/2)
```

```text
                   sqrt(5) + 1
                   ----------- = 1.618033988749895
                        2
```

$$
\frac{\sqrt{5}+1}{2}=1.618033988749895
$$

```text
>plot2d(sequence("x[n-1]+x[n-2]",[1,1],250)^(1/(1:250))):
```

![Gambar 29](../images/EMT4Kalkulus_fixed_Latihan-029.png)

*Gambar 29*

Barisan yang sama juga dapat dihasilkan dengan menggunakan loop.

```text
>x=ones(500); for k=3 to 500; x[k]=x[k-1]+x[k-2]; end;
```

Rekursi dapat dilakukan dengan menggunakan rumus yang tergantung pada semua elemen sebelumnya. Pada contoh berikut, elemen ke-n merupakan jumlah (n-1) elemen sebelumnya, dimulai dengan 1 (elemen ke-1). Jelas, nilai elemen ke-n adalah 2^(n-2), untuk n=2, 4, 5, ....

```text
>sequence("sum(x)",1,10)
```

```text
[1,  1,  2,  4,  8,  16,  32,  64,  128,  256]
```

Selain menggunakan ekspresi dalam x dan n, kita juga dapat menggunakan fungsi.

Pada contoh berikut, digunakan iterasi

$$
x_n =A \cdot x_{n-1},
$$

dengan A suatu matriks 2x2, dan setiap x\[n\] merupakan matriks/vektor 2x1.

```text
>A=[1,1;1,2]; function suku(x,n) := A.x[,n-1]
>sequence("suku",[1;1],6)
```

```text
Real 2 x 6 matrix

            1             2             5            13     ...
            1             3             8            21     ...
```

Hasil yang sama juga dapat diperoleh dengan menggunakan fungsi perpangkatan matriks "matrixpower()". Cara ini lebih cepat, karena hanya menggunakan perkalian matriks sebanyak log\_2(n).

$$
x_n=A.x_{n-1}=A^2.x_{n-2}=A^3.x_{n-3}= ... = A^{n-1}.x_1.
$$

```text
>sequence("matrixpower(A,n-1).[1;1]",[1;1],6)
```

```text
Real 2 x 6 matrix

            1             2             5            13     ...
            1             3             8            21     ...
```

## 11 Spiral Theodorus

`image: Spiral_of_Theodorus.png`

Spiral Theodorus (spiral segitiga siku-siku) dapat digambar secara rekursif. Rumus rekursifnya adalah:

$$
x_n = \left( 1 + \frac{i}{\sqrt{n-1}} \right) \, x_{n-1}, \quad x_1=1,
$$

yang menghasilkan barisan bilangan kompleks.

```text
>function g(n) := 1+I/sqrt(n)
```

Rekursinya dapat dijalankan sebanyak 17 untuk menghasilkan barisan 17 bilangan kompleks, kemudian digambar bilangan-bilangan kompleksnya.

```text
>x=sequence("g(n-1)*x[n-1]",1,17); plot2d(x,r=3.5,title="Spiral Theodorus"):
```

![Gambar 30](../images/EMT4Kalkulus_fixed_Latihan-030.png)

*Gambar 30*

Selanjutnya dihubungan titik 0 dengan titik-titik kompleks tersebut menggunakan loop.

```text
>for i=1:cols(x); plot2d([0,x[i]],>add); end:
```

![Gambar 31](../images/EMT4Kalkulus_fixed_Latihan-031.png)

*Gambar 31*

Spiral tersebut juga dapat didefinisikan menggunakan fungsi rekursif, yang tidak memmerlukan indeks dan bilangan kompleks. Dalam hal ini diigunakan vektor kolom pada bidang.

```text
>function gstep (v) ...
$w=[-v[2];v[1]];
$return v+w/norm(w);
$endfunction
```

Jika dilakukan iterasi 16 kali dimulai dari \[1;0\] akan didapatkan matriks yang memuat vektor-vektor dari setiap iterasi.

```text
>x=iterate("gstep",[1;0],16); plot2d(x[1],x[2],r=3.5,>points):
```

![Gambar 32](../images/EMT4Kalkulus_fixed_Latihan-032.png)

*Gambar 32*

## 12 Kekonvergenan

Terkadang kita ingin melakukan iterasi sampai konvergen. Apabila iterasinya tidak konvergen setelah ditunggu lama, Anda dapat menghentikannya dengan menekan tombol \[ESC\].

```text
>iterate("cos(x)",1) // iterasi x(n+1)=cos(x(n)), dengan x(0)=1.
```

```text
0.739085133216
```

Iterasi tersebut konvergen ke penyelesaian persamaan

$$
x = \cos(x).
$$

Iterasi ini juga dapat dilakukan pada interval, hasilnya adalah barisan interval yang memuat akar tersebut.

```text
>hasil := iterate("cos(x)",~1,2~) //iterasi x(n+1)=cos(x(n)), dengan interval awal (1, 2)
```

```text
~0.739085133211,0.7390851332133~
```

Jika interval hasil tersebut sedikit diperlebar, akan terlihat bahwa interval tersebut memuat akar persamaan x=cos(x).

```text
>h=expand(hasil,100), cos(h) << h
```

```text
~0.73908513309,0.73908513333~
1
```

Iterasi juga dapat digunakan pada fungsi yang didefinisikan.

```text
>function f(x) := (x+2/x)/2
```

Iterasi x(n+1)=f(x(n)) akan konvergen ke akar kuadrat 2.

```text
>iterate("f",2), sqrt(2)
```

```text
1.41421356237
1.41421356237
```

Jika pada perintah iterate diberikan tambahan parameter n, maka hasil iterasinya akan ditampilkan mulai dari iterasi pertama sampai ke-n.

```text
>iterate("f",2,5)
```

```text
[2,  1.5,  1.41667,  1.41422,  1.41421,  1.41421]
```

Untuk iterasi ini tidak dapat dilakukan terhadap interval.

```text
>niterate("f",~1,2~,5)
```

```text
[ ~1,2~,  ~1,2~,  ~1,2~,  ~1,2~,  ~1,2~,  ~1,2~ ]
```

Perhatikan, hasil iterasinya sama dengan interval awal. Alasannya adalah perhitungan dengan interval bersifat terlalu longgar. Untuk meingkatkan perhitungan pada ekspresi dapat digunakan pembagian intervalnya, menggunakan fungsi ieval().

```text
>function s(x) := ieval("(x+2/x)/2",x,10)
```

Selanjutnya dapat dilakukan iterasi hingga diperoleh hasil optimal, dan intervalnya tidak semakin mengecil. Hasilnya berupa interval yang memuat akar persamaan:

$$
x = \frac{1}{2} \left( x + \frac{2}{x} \right).
$$

Satu-satunya solusi adalah

$$
x = \sqrt2.
$$

```text
>iterate("s",~1,2~)
```

```text
~1.41421356236,1.41421356239~
```

Fungsi "iterate()" juga dapat bekerja pada vektor. Berikut adalah contoh fungsi vektor, yang menghasilkan rata-rata aritmetika dan rata-rata geometri.

$$
(a_{n+1},b_{n+1}) = \left( \frac{a_n+b_n}{2}, \sqrt{a_nb_n} \right)
$$

Iterasi ke-n disimpan pada vektor kolom x\[n\].

```text
>function g(x) := [(x[1]+x[2])/2;sqrt(x[1]*x[2])]
```

Iterasi dengan menggunakan fungsi tersebut akan konvergen ke rata-rata aritmetika dan geometri dari nilai-nilai awal.

```text
>iterate("g",[1;5])
```

```text
      2.60401 
      2.60401 
```

Hasil tersebut konvergen agak cepat, seperti kita cek sebagai berikut.

```text
>iterate("g",[1;5],4)
```

```text
            1             3       2.61803       2.60403       2.60401 
            5       2.23607       2.59002       2.60399       2.60401 
```

Iterasi pada interval dapat dilakukan dan stabil, namun tidak menunjukkan bahwa limitnya pada batas-batas yang dihitung.

```text
>iterate("g",[~1~;~5~],4)
```

```text
Interval 2 x 5 matrix

~0.999999999999999778,1.00000000000000022~     ...
~4.99999999999999911,5.00000000000000089~     ...
```

Iterasi berikut konvergen sangat lambat.

$$
x_{n+1} = \sqrt{x_n}.
$$

```text
>iterate("sqrt(x)",2,10)
```

```text
[2,  1.41421,  1.18921,  1.09051,  1.04427,  1.0219,  1.01089,
1.00543,  1.00271,  1.00135,  1.00068]
```

Kekonvergenan iterasi tersebut dapat dipercepatdengan percepatan Steffenson:

```text
>steffenson("sqrt(x)",2,10)
```

```text
[1.04888,  1.00028,  1,  1]
```

## 13 Iterasi menggunakan Loop yang ditulis Langsung

Berikut adalah beberapa contoh penggunaan loop untuk melakukan iterasi yang ditulis langsung pada baris perintah.

```text
>x=2; repeat x=(x+2/x)/2; until x^2~=2; end; x,
```

```text
1.41421356237
```

Penggabungan matriks menggunakan tanda "\|" dapat digunakan untuk menyimpan semua hasil iterasi.

```text
>v=[1]; for i=2 to 8; v=v|(v[i-1]*i); end; v,
```

```text
[1,  2,  6,  24,  120,  720,  5040,  40320]
```

hasil iterasi juga dapat disimpan pada vektor yang sudah ada.

```text
>v=ones(1,100); for i=2 to cols(v); v[i]=v[i-1]*i; end; ...
>plot2d(v,logplot=1,title="Faktorial (skala logaritmik)"):
```

![Gambar 33](../images/EMT4Kalkulus_fixed_Latihan-033.png)

*Gambar 33*

```text
>A =[0.5,0.2;0.7,0.1]; b=[2;2]; ...
>x=[1;1]; repeat xnew=A.x-b; until all(xnew~=x); x=xnew; end; ...
>x,
```

```text
     -7.09677 
     -7.74194 
```

```text
>//
```

## 14 Iterasi di dalam Fungsi

Fungsi atau program juga dapat menggunakan iterasi dan dapat digunakan untuk melakukan iterasi. Berikut adalah beberapa contoh iterasi di dalam fungsi.

Contoh berikut adalah suatu fungsi untuk menghitung berapa lama suatu iterasi konvergen. Nilai fungsi tersebut adalah hasil akhir iterasi dan banyak iterasi sampai konvergen.

```text
>function map hiter(f$,x0) ...
$x=x0;
$maxiter=0;
$repeat
$  xnew=f$(x);
$  maxiter=maxiter+1;
$  until xnew~=x;
$  x=xnew;
$end;
$return maxiter;
$endfunction
```

Misalnya, berikut adalah iterasi untuk mendapatkan hampiran akar kuadrat 2, cukup cepat, konvergen pada iterasi ke-5, jika dimulai dari hampiran awal 2.

```text
>hiter("(x+2/x)/2",2)
```

```text
5
```

Karena fungsinya didefinisikan menggunakan "map". maka nilai awalnya dapat berupa vektor.

```text
>x=1.5:0.1:10; hasil=hiter("(x+2/x)/2",x); ...
>  plot2d(x,hasil):
```

![Gambar 34](../images/EMT4Kalkulus_fixed_Latihan-034.png)

*Gambar 34*

Dari gambar di atas terlihat bahwa kekonvergenan iterasinya semakin lambat, untuk nilai awal semakin besar, namun penambahnnya tidak kontinu. Kita dapat menemukan kapan maksimum iterasinya bertambah.

```text
>hasil[1:10]
```

```text
[4,  5,  5,  5,  5,  5,  6,  6,  6,  6]
```

```text
>x[nonzeros(differences(hasil))]
```

```text
[1.5,  2,  3.4,  6.6]
```

maksimum iterasi sampai konvergen meningkat pada saat nilai awalnya 1.5, 2, 3.4, dan 6.6.

Contoh berikutnya adalah metode Newton pada polinomial kompleks berderajat 3.

```text
>&remvalue(x,p);
>p &= x^3-1; newton &= x-p/diff(p,x); &newton
```

```text
                                   3
                                  x  - 1
                              x - ------
                                      2
                                   3 x
```

$$
x-\frac{x^3-1}{3\,x^2}
$$

Selanjutnya didefinisikan fungsi untuk melakukan iterasi (aslinya 10 kali).

```text
>function iterasi(f$,x,n=10) ...
$loop 1 to n; x=f$(x); end;
$return x;
$endfunction
```

Kita mulai dengan menentukan titik-titik grid pada bidang kompleksnya.

```text
>r=1.5; x=-r+(0.5+(0:499))*2*r/500; Z=x+I*x'; W=iterasi(newton,Z);
```

Berikut adalah akar-akar polinomial di atas.

```text
>z=&solve(p)()
```

```text
[ -0.5+0.866025i,  -0.5-0.866025i,  1+0i  ]
```

Untuk menggambar hasil iterasinya, dihitung jarak dari hasil iterasi ke-10 ke masing-masing akar, kemudian digunakan untuk menghitung warna yang akan digambar, yang menunjukkan limit untuk masing-masing nilai awal.

Fungsi plotrgb() menggunakan jendela gambar terkini untuk menggambar warna RGB sebagai matriks.

```text
>C=rgb(max(abs(W-z[1]),1),max(abs(W-z[2]),1),max(abs(W-z[3]),1)); ...
>  plot2d(none,-r,r,-r,r); plotrgb(C):
```

![Gambar 35](../images/EMT4Kalkulus_fixed_Latihan-035.png)

*Gambar 35*

## 15 Iterasi Simbolik

Seperti sudah dibahas sebelumnya, untuk menghasilkan barisan ekspresi simbolik dengan Maxima dapat digunakan fungsi makelist().

```text
>&remvalue(x,k,n,a);
>&powerdisp:true // untuk menampilkan deret pangkat mulai dari suku berpangkat terkecil
```

```text
                                 true
```

```text
>deret &= makelist(taylor(exp(x),x,0,k),k,1,3); &deret // barisan deret Taylor untuk e^x
```

```text
                                  2           2    3
                                 x           x    x
                 [1 + x, 1 + x + --, 1 + x + -- + --]
                                 2           2    6
```

$$
\left[ 1+x , 1+x+\frac{x^2}{2} , 1+x+\frac{x^2}{2}+\frac{x^3}{6}   \right]
$$

Untuk mengubah barisan deret tersebut menjadi vektor string di EMT digunakan fungsi mxm2str(). Selanjutnya, vektor string/ekspresi hasilnya dapat digambar seperti menggambar vektor eskpresi pada EMT.

```text
>plot2d("exp(x)",0,3); // plot fungsi aslinya, e^x
>plot2d(mxm2str("deret"),>add,color=4:6): // plot ketiga deret taylor hampiran fungsi tersebut
```

![Gambar 36](../images/EMT4Kalkulus_fixed_Latihan-036.png)

*Gambar 36*

Selain cara di atas dapat juga dengan cara menggunakan indeks pada vektor/list yang dihasilkan.

```text
>&deret[3]
```

```text
                                    2    3
                                   x    x
                           1 + x + -- + --
                                   2    6
```

$$
1+x+\frac{x^2}{2}+\frac{x^3}{6}
$$

```text
>plot2d(["exp(x)",&deret[1],&deret[2],&deret[3]],0,3,color=1:4):
```

![Gambar 37](../images/EMT4Kalkulus_fixed_Latihan-037.png)

*Gambar 37*

```text
>&sum(sin(k*x)/k,k,1,5)
```

```text
                   sin(2 x)   sin(3 x)   sin(4 x)   sin(5 x)
          sin(x) + -------- + -------- + -------- + --------
                      2          3          4          5
```

$$
\sin x+\frac{\sin \left(2\,x\right)}{2}+\frac{\sin \left(3\,x  \right)}{3}+\frac{\sin \left(4\,x\right)}{4}+\frac{\sin \left(5\,x  \right)}{5}
$$

Berikut adalah cara menggambar kurva

$$
y=\sin(x) + \dfrac{\sin 3x}{3} + \dfrac{\sin 5x}{5} + \ldots.
$$

```text
>plot2d(&sum(sin((2*k+1)*x)/(2*k+1),k,0,20),0,2pi):
```

![Gambar 38](../images/EMT4Kalkulus_fixed_Latihan-038.png)

*Gambar 38*

Hal serupa juga dapat dilakukan dengan menggunakan matriks, misalkan kita akan menggambar kurva

$$
y = \sum_{k=1}^{100} \dfrac{\sin(kx)}{k},\quad 0\le x\le 2\pi.
$$

```text
>x=linspace(0,2pi,1000); k=1:100; y=sum(sin(k*x')/k)'; plot2d(x,y):
```

![Gambar 39](../images/EMT4Kalkulus_fixed_Latihan-039.png)

*Gambar 39*

## 16 Tabel Fungsi

Terdapat cara menarik untuk menghasilkan barisan dengan ekspresi Maxima. Perintah mxmtable() berguna untuk menampilkan dan menggambar barisan dan menghasilkan barisan sebagai vektor kolom.

Sebagai contoh berikut adalah barisan turunan ke-n x^x di x=1.

```text
>mxmtable("diffat(x^x,x=1,n)","n",1,8,frac=1);
```

```text
        1 
        2 
        3 
        8 
       10 
       54 
      -42 
      944 
```

![Gambar 40](../images/EMT4Kalkulus_fixed_Latihan-040.png)

*Gambar 40*

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,k,n,a);
>&'sum(k, k, 1, n) = factor(ev(sum(k, k, 1, n),simpsum=true)) // simpsum:menghitung deret secara simbolik
```

```text
                          n
                         ====
                         \         n (1 + n)
                          >    k = ---------
                         /             2
                         ====
                         k = 1
```

$$
\sum_{k=1}^{n}{k}=\frac{n\,\left(n+1\right)}{2}
$$

```text
>&'sum(1/(3^k+k), k, 0, inf) = factor(ev(sum(1/(3^k+k), k, 0, inf),simpsum=true))
```

```text
                     inf            inf
                     ====           ====
                     \       1      \       1
                      >    ------ =  >    ------
                     /          k   /          k
                     ====  k + 3    ====  k + 3
                     k = 0          k = 0
```

$$
\sum_{k=0}^{\infty }{\frac{1}{3^{k}+k}}=\sum_{k=0}^{\infty }{\frac{  1}{3^{k}+k}}
$$

Di sini masih gagal, hasilnya tidak dihitung.

```text
>&'sum(1/x^2, x, 1, inf)= ev(sum(1/x^2, x, 1, inf),simpsum=true) // ev: menghitung nilai ekspresi
```

```text
                            inf
                            ====         2
                            \     1    pi
                             >    -- = ---
                            /      2    6
                            ====  x
                            x = 1
```

$$
\sum_{x=1}^{\infty }{\frac{1}{x^2}}=\frac{\pi^2}{6}
$$

```text
>&'sum((-1)^(k-1)/k,k,1,inf)=log(2)
```

```text
                     inf
                     ====       - 1 + k
                     \     (- 1)
                      >    ------------ = log(2)
                     /          k
                     ====
                     k = 1
```

```text
>k=1:10000; sum((-1)^(k-1)/k) // verifikasi numerik jumlah parsial
```

```text
0.69309718306
```

$$
\sum_{k=1}^{\infty}\frac{(-1)^{k-1}}{k}=\log(2)
$$

Jumlah eksak mengikuti deret Taylor log(1+x) pada x=1.

```text
>&'sum((-1)^k/(2*k-1),k,1,inf)=-pi/4
```

```text
                        inf
                        ====        k
                        \      (- 1)        pi
                         >    --------- = - --
                        /     - 1 + 2 k     4
                        ====
                        k = 1
```

```text
>k=1:10000; sum((-1)^k/(2*k-1)) // verifikasi numerik
```

```text
-0.785373163398
```

$$
\sum_{k=1}^{\infty}\frac{(-1)^k}{2k-1}=-\frac{\pi}{4}
$$

```text
>&'sum(1/n!,n,0,inf)=exp(1)
```

```text
                             inf
                             ====
                             \     1
                              >    -- = E
                             /     n!
                             ====
                             n = 0
```

```text
>calcfac=ones(1,21); for calci=2 to 21; calcfac[calci]=calcfac[calci-1]*(calci-1); end; sum(1/calcfac)
```

```text
2.71828182846
```

$$
\sum_{n=0}^{\infty}\frac{1}{n!}=e
$$

Identitas ini berasal dari deret Taylor exp(x) pada x=1.

```text
>&assume(x>-1,x<1);
>&'sum(a*x^k,k,0,inf)=a/(1-x)
```

```text
                            inf
                            ====
                            \      k     a
                          a  >    x  = -----
                            /          1 - x
                            ====
                            k = 0
```

```text
>&forget(x>-1,x<1);
```

$$
a\,\sum_{k=0}^{\infty }{x^{k}}=\frac{a}{1-x}
$$

Deret geometri tak hingga, dengan asumsi rasional antara -1 dan 1.

```text
>&'sum(x^k/k!,k,0,inf)=exp(x)
```

```text
                            inf
                            ====   k
                            \     x     x
                             >    -- = E
                            /     k!
                            ====
                            k = 0
```

$$
\sum_{k=0}^{\infty}\frac{x^k}{k!}=e^x
$$

```text
>&'limit(sum(x^k/k!,k,0,n),n,inf)=exp(x)
```

```text
                                  n
                                 ====   k
                                 \     x     x
                        limit     >    -- = E
                        n -> inf /     k!
                                 ====
                                 k = 0
```

$$
\lim_{n\to\infty}\sum_{k=0}^n\frac{x^k}{k!}=e^x
$$

```text
>function d(n) &= sum(1/(k^2-k),k,2,n); &'d(n)=d(n)
```

```text
                                n
                               ====
                               \        1
                        d(n) =  >    --------
                               /            2
                               ====  - k + k
                               k = 2
```

$$
d\left(n\right)=\sum_{k=2}^{n}{\frac{1}{k^2-k}}
$$

```text
>&d(10)=ev(d(10),simpsum=true)
```

```text
                          10
                         ====
                         \        1       9
                          >    -------- = --
                         /            2   10
                         ====  - k + k
                         k = 2
```

$$
\sum_{k=2}^{10}{\frac{1}{k^2-k}}=\frac{9}{10}
$$

```text
>&d(100)=ev(d(100),simpsum=true)
```

```text
                         100
                         ====
                         \        1       99
                          >    -------- = ---
                         /            2   100
                         ====  - k + k
                         k = 2
```

$$
\sum_{k=2}^{100}{\frac{1}{k^2-k}}=\frac{99}{100}
$$

## 17 Deret Taylor

Deret Taylor suatu fungsi f yang diferensiabel sampai tak hingga di sekitar x=a adalah:

$$
f(x) = \sum_{k=0}^\infty \frac{(x-a)^k f^{(k)}(a)}{k!}.
$$

```text
>&'e^x =taylor(exp(x),x,0,10) // deret Taylor e^x di sekitar x=0, sampai suku ke-11
```

```text
                      2    3    4    5     6      7      8        9
         x           x    x    x    x     x      x      x        x
        e  = 1 + x + -- + -- + -- + --- + --- + ---- + ----- + ------
                     2    6    24   120   720   5040   40320   362880
                                                                  10
                                                                 x
                                                             + -------
                                                               3628800
```

$$
\begin{aligned}&e^{x}=1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}+\frac{x^5}{120  }+\frac{x^6}{720}\\ &\quad +\frac{x^7}{5040}+\frac{x^8}{40320}+\frac{x^9}{  362880}+\frac{x^{10}}{3628800}\end{aligned}
$$

```text
>&'log(x)=taylor(log(x),x,1,10)// deret log(x) di sekitar x=1
```

```text
                                2            3            4
                       (- 1 + x)    (- 1 + x)    (- 1 + x)
        log(x) = - 1 - ---------- + ---------- - ----------
                           2            3            4
            5            6            7            8            9
   (- 1 + x)    (- 1 + x)    (- 1 + x)    (- 1 + x)    (- 1 + x)
 + ---------- - ---------- + ---------- - ---------- + ----------
       5            6            7            8            9
            10
   (- 1 + x)
 - ----------- + x
       10
```

$$
\begin{aligned}&\log x=-1-\frac{\left(-1+x\right)^2}{2}+\frac{\left(-1+x\right)^3}{  3}-\frac{\left(-1+x\right)^4}{4}+\frac{\left(-1+x\right)^5}{5}\\ &\quad -  \frac{\left(-1+x\right)^6}{6}+\frac{\left(-1+x\right)^7}{7}-\frac{  \left(-1+x\right)^8}{8}+\frac{\left(-1+x\right)^9}{9}\\ &\quad -\frac{\left(-1  +x\right)^{10}}{10}+x\end{aligned}
$$

```text
>maximamode off
```

```text
Maxima mode is off
```

## 18 LATIHAN TAMBAHAN KALKULUS DENGAN EMT

Latihan tambahan ini disusun secara mandiri sesuai tujuh topik tugas. Teori menggunakan konsep kalkulus standar, bukan kutipan buku dosen. Jalankan perintah berurutan. Perintah numerik menggunakan mode Euler (maximamode off); awalan & memanggil Maxima untuk satu ekspresi. Hasil yang disebut dalam komentar adalah nilai yang diharapkan secara matematis. Grafik dan hasil aktual muncul setelah perintah dijalankan. Daftar latihan: 01 Fungsi; 02 Limit; 03 Turunan; 04 Integral Tak Tentu; 05 Integral Tentu; 06 Barisan dan Deret; 07 Fungsi Multivariabel.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load over statistics;
```

### LATIHAN 01 — FUNGSI DAN SIFAT-SIFATNYA

#### 1.1 Uraian Materi (Teori)

Fungsi memasangkan setiap anggota domain dengan tepat satu nilai. Range adalah himpunan semua hasil. Fungsi kontinu apabila limitnya sama dengan nilai fungsi. Fungsi genap memenuhi f(-x)=f(x), fungsi ganjil memenuhi f(-x)=-f(x). Monotonisitas dapat diperiksa melalui tanda turunan; fungsi periodik memenuhi f(x+T)=f(x) untuk suatu T\>0.

$$
(f\circ g)(x)=f(g(x)).
$$

#### 1.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 1.2.a Polinomial

Soal: Definisikan f(x)=x^3-4\*x+1, hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=x^{3} - 4 x + 1
$$

```text
>function klfun1(x) := x^3-4*x+1
>klfun1(0)
```

```text
1
```

```text
>klv=[-2,-1,0,1,2]; klfun1(klv)
```

```text
[1,  4,  1,  -2,  1]
```

```text
>plot2d("klfun1(x)",-3,3,title="Polinomial"):
```

![Gambar 41](../images/EMT4Kalkulus_fixed_Latihan-041.png)

*Gambar 41*

Penjelasan hasil: Domain dan range R; kontinu, tidak genap atau ganjil. Naik untuk \|x\|\>2/sqrt(3), turun di antaranya; tidak periodik.

##### 1.2.b Rasional

Soal: Definisikan f(x)=(x+2)/(x-1), hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=\frac{x + 2}{x - 1}
$$

```text
>function klfun2(x) := (x+2)/(x-1)
>klfun2(0)
```

```text
-2
```

```text
>klv=[-2,0,2,3,4]; klfun2(klv)
```

```text
[0,  -2,  4,  2.5,  2]
```

```text
>klu=-4:0.02:0.98; klw=1.02:0.02:4; plot2d(klu,klfun2(klu),a=-4,b=4,c=-10,d=10); plot2d(klw,klfun2(klw),>add):
```

![Gambar 42](../images/EMT4Kalkulus_fixed_Latihan-042.png)

*Gambar 42*

Penjelasan hasil: Domain R kecuali 1; range R kecuali 1. Turun pada masing-masing interval domain; asimtot x=1 dan y=1. Tidak genap, ganjil, atau periodik.

##### 1.2.c Trigonometri

Soal: Definisikan f(x)=2\*sin(x)+cos(x), hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=2 \sin{\left(x \right)} + \cos{\left(x \right)}
$$

```text
>function klfun3(x) := 2*sin(x)+cos(x)
>klfun3(0)
```

```text
1
```

```text
>klv=[-pi,-pi/2,0,pi/2,pi]; klfun3(klv)
```

```text
[-1,  -2,  1,  2,  -1]
```

```text
>plot2d("klfun3(x)",-2*pi,2*pi,title="Trigonometri"):
```

![Gambar 43](../images/EMT4Kalkulus_fixed_Latihan-043.png)

*Gambar 43*

Penjelasan hasil: Domain R, range \[-sqrt(5),sqrt(5)\]. Kontinu dan periodik dengan periode 2\*pi; tidak genap atau ganjil. Naik jika 2\*cos(x)-sin(x)\>0, turun jika negatif.

##### 1.2.d Eksponensial

Soal: Definisikan f(x)=exp(2\*x), hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=e^{2 x}
$$

```text
>function klfun4(x) := exp(2*x)
>klfun4(0)
```

```text
1
```

```text
>klv=[-2,-1,0,1,2]; klfun4(klv)
```

```text
[0.0183156,  0.135335,  1,  7.38906,  54.5982]
```

```text
>plot2d("klfun4(x)",-2,2,title="Eksponensial"):
```

![Gambar 44](../images/EMT4Kalkulus_fixed_Latihan-044.png)

*Gambar 44*

Penjelasan hasil: Domain R, range (0,inf). Kontinu, naik ketat, tidak periodik, tidak genap atau ganjil.

##### 1.2.e Logaritma

Soal: Definisikan f(x)=log(x+2), hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=\log{\left(x + 2 \right)}
$$

```text
>function klfun5(x) := log(x+2)
>klfun5(0)
```

```text
0.69314718056
```

```text
>klv=[-1.5,-1,0,1,2]; klfun5(klv)
```

```text
[-0.693147,  0,  0.693147,  1.09861,  1.38629]
```

```text
>plot2d("klfun5(x)",-1.95,5,title="Logaritma"):
```

![Gambar 45](../images/EMT4Kalkulus_fixed_Latihan-045.png)

*Gambar 45*

Penjelasan hasil: Domain (-2,inf), range R. Kontinu dan naik ketat pada domain; asimtot x=-2, tidak periodik dan tidak genap atau ganjil.

##### 1.2.f Komposisi

Soal: Definisikan f(x)=sin(x^2+1), hitung nilai skalar dan vektor, tentukan domain, range dan sifat, serta gambar grafik.

$$
f(x)=\sin{\left(x^{2} + 1 \right)}
$$

```text
>function klfun6(x) := sin(x^2+1)
>klfun6(0)
```

```text
0.841470984808
```

```text
>klv=[-2,-1,0,1,2]; klfun6(klv)
```

```text
[-0.958924,  0.909297,  0.841471,  0.909297,  -0.958924]
```

```text
>plot2d("klfun6(x)",-3,3,title="Komposisi"):
```

![Gambar 46](../images/EMT4Kalkulus_fixed_Latihan-046.png)

*Gambar 46*

Penjelasan hasil: Domain R, range \[-1,1\]. Kontinu dan genap, tidak periodik; naik jika 2\*x\*cos(x^2+1)\>0 dan turun jika negatif.

##### 1.2.g Fungsi bagian

Soal: Definisikan f(x)=x^2+1 untuk x\<0 dan f(x)=2x+1 untuk x\>=0. Hitung nilai dan gambarkan grafik.

$$
f(x)=\begin{cases}x^2+1,&x<0\\2x+1,&x\geq0\end{cases}
$$

```text
>function map klfun7(x) ...
$ if x<0 then return x^2+1;
$ else return 2*x+1;
$ endif;
$endfunction
>klfun7(0), klfun7(-2), klfun7(-3:3)
```

```text
1
5
[10,  5,  2,  1,  3,  5,  7]
```

```text
>plot2d("klfun7(x)",-3,3,title="Fungsi bagian"):
```

![Gambar 47](../images/EMT4Kalkulus_fixed_Latihan-047.png)

*Gambar 47*

Penjelasan hasil: Domain R, range \[1,inf). Kontinu di 0, turun pada x\<0 dan naik pada x\>0; tidak genap, ganjil atau periodik.

##### 1.2.h Komposisi dua fungsi

Soal: Untuk f(x)=x^2+1 dan g(x)=2x-3, tentukan f(g(x)) dan g(f(x)), nilai dan grafiknya.

```text
>&expand((2*x-3)^2+1)
```

```text
                                          2
                           10 - 12 x + 4 x
```

```text
>&expand(2*(x^2+1)-3)
```

```text
                                       2
                              - 1 + 2 x
```

```text
>function klfg(x) := (2*x-3)^2+1
>function klgf(x) := 2*x^2-1
>klfg(0:4), klgf(0:4)
```

```text
[10,  2,  2,  10,  26]
[-1,  1,  7,  17,  31]
```

```text
>plot2d(["klfg(x)","klgf(x)"],-2,4,color=[blue,red]):
```

![Gambar 48](../images/EMT4Kalkulus_fixed_Latihan-048.png)

*Gambar 48*

Penjelasan hasil: f(g(x))=4\*x^2-12\*x+10, g(f(x))=2\*x^2-1. Pada x=0 diperoleh 10 dan -1; komposisi tidak komutatif.

#### 1.3 Penjelasan Hasil Penyelesaian

Domain harus diperiksa sebelum evaluasi numerik, khususnya pada pembagian dan logaritma. Grafik mendukung analisis sifat fungsi tetapi bukan pengganti pembuktian.

### LATIHAN 02 — LIMIT FUNGSI

#### 2.1 Uraian Materi (Teori)

Limit menyatakan nilai yang didekati fungsi ketika variabel mendekati suatu titik. Limit dua sisi ada jika limit kiri dan kanan sama. Kontinuitas mensyaratkan nilai fungsi sama dengan limitnya. Limit tak hingga menggambarkan perilaku fungsi untuk x yang semakin besar.

$$
\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=L.
$$

#### 2.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 2.2.a Rasional

Soal: Tentukan limit (x^2-9)/(x-3) saat x menuju 3. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 3}\left(\frac{x^{2} - 9}{x - 3}\right)
$$

```text
>&limit((x^2-9)/(x-3),x,3)
```

```text
                                  6
```

```text
>function kllim1(x) := (x^2-9)/(x-3)
>kleps=[0.1,0.01,0.001,0.0001]; kll=3-kleps; klr=3+kleps; writetable(kll'|kllim1(kll)'|klr'|kllim1(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
       2.9       5.9       3.1       6.1
      2.99      5.99      3.01      6.01
         3         6         3         6
         3         6         3         6
```

```text
>kll=linspace(2.2,3-0.0001,200); klr=linspace(3+0.0001,3.8,200); plot2d(kll,kllim1(kll),a=2.2,b=3.8); plot2d(klr,kllim1(klr),>add); plot2d(3,6,>points,style="ow",>add):
```

![Gambar 49](../images/EMT4Kalkulus_fixed_Latihan-049.png)

*Gambar 49*

Penjelasan hasil: Limit = 6. Faktorkan pembilang menjadi (x-3)(x+3). Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.b Irasional

Soal: Tentukan limit (sqrt(1+x)-1)/x saat x menuju 0. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 0}\left(\frac{\sqrt{x + 1} - 1}{x}\right)
$$

```text
>&limit((sqrt(1+x)-1)/x,x,0)
```

```text
                                  1
                                  -
                                  2
```

```text
>function kllim2(x) := 1/(sqrt(1+x)+1)
>kleps=[0.1,0.01,0.001,0.0001]; kll=0-kleps; klr=0+kleps; writetable(kll'|kllim2(kll)'|klr'|kllim2(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
      -0.1      0.51       0.1      0.49
     -0.01       0.5      0.01       0.5
         0       0.5         0       0.5
         0       0.5         0       0.5
```

```text
>kll=linspace(-0.8,0-0.0001,200); klr=linspace(0+0.0001,0.8,200); plot2d(kll,kllim2(kll),a=-0.8,b=0.8); plot2d(klr,kllim2(klr),>add); plot2d(0,0.5,>points,style="ow",>add):
```

![Gambar 50](../images/EMT4Kalkulus_fixed_Latihan-050.png)

*Gambar 50*

Penjelasan hasil: Limit = 0.5. Rasionalkan pembilang. Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.c Trigonometri

Soal: Tentukan limit sin(5\*x)/x saat x menuju 0. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 0}\left(\frac{\sin{\left(5 x \right)}}{x}\right)
$$

```text
>&limit(sin(5*x)/x,x,0)
```

```text
                                  5
```

```text
>function kllim3(x) := sin(5*x)/x
>kleps=[0.1,0.01,0.001,0.0001]; kll=0-kleps; klr=0+kleps; writetable(kll'|kllim3(kll)'|klr'|kllim3(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
      -0.1      4.79       0.1      4.79
     -0.01         5      0.01         5
         0         5         0         5
         0         5         0         5
```

```text
>kll=linspace(-0.8,0-0.0001,200); klr=linspace(0+0.0001,0.8,200); plot2d(kll,kllim3(kll),a=-0.8,b=0.8); plot2d(klr,kllim3(klr),>add); plot2d(0,5,>points,style="ow",>add):
```

![Gambar 51](../images/EMT4Kalkulus_fixed_Latihan-051.png)

*Gambar 51*

Penjelasan hasil: Limit = 5. Gunakan limit sin(u)/u=1. Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.d Eksponensial

Soal: Tentukan limit (exp(3\*x)-1)/x saat x menuju 0. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 0}\left(\frac{e^{3 x} - 1}{x}\right)
$$

```text
>&limit((exp(3*x)-1)/x,x,0)
```

```text
                                  3
```

```text
>function kllim4(x) := (exp(3*x)-1)/x
>kleps=[0.1,0.01,0.001,0.0001]; kll=0-kleps; klr=0+kleps; writetable(kll'|kllim4(kll)'|klr'|kllim4(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
      -0.1      2.59       0.1       3.5
     -0.01      2.96      0.01      3.05
         0         3         0         3
         0         3         0         3
```

```text
>kll=linspace(-0.8,0-0.0001,200); klr=linspace(0+0.0001,0.8,200); plot2d(kll,kllim4(kll),a=-0.8,b=0.8); plot2d(klr,kllim4(klr),>add); plot2d(0,3,>points,style="ow",>add):
```

![Gambar 52](../images/EMT4Kalkulus_fixed_Latihan-052.png)

*Gambar 52*

Penjelasan hasil: Limit = 3. Turunan exp(3\*x) di nol adalah 3. Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.e Logaritma

Soal: Tentukan limit log(1+2\*x)/x saat x menuju 0. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 0}\left(\frac{\log{\left(2 x + 1 \right)}}{x}\right)
$$

```text
>&limit(log(1+2*x)/x,x,0)
```

```text
                                  2
```

```text
>function kllim5(x) := log(1+2*x)/x
>kleps=[0.1,0.01,0.001,0.0001]; kll=0-kleps; klr=0+kleps; writetable(kll'|kllim5(kll)'|klr'|kllim5(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
      -0.1      2.23       0.1      1.82
     -0.01      2.02      0.01      1.98
         0         2         0         2
         0         2         0         2
```

```text
>kll=linspace(-0.4,0-0.0001,200); klr=linspace(0+0.0001,0.4,200); plot2d(kll,kllim5(kll),a=-0.4,b=0.4); plot2d(klr,kllim5(klr),>add); plot2d(0,2,>points,style="ow",>add):
```

![Gambar 53](../images/EMT4Kalkulus_fixed_Latihan-053.png)

*Gambar 53*

Penjelasan hasil: Limit = 2. Gunakan limit log(1+u)/u=1. Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.f Komposisi

Soal: Tentukan limit sin(x^2)/x^2 saat x menuju 0. Buat tabel pendekatan dan grafik.

$$
\lim_{x \to 0}\left(\frac{\sin{\left(x^{2} \right)}}{x^{2}}\right)
$$

```text
>&limit(sin(x^2)/x^2,x,0)
```

```text
                                  1
```

```text
>function kllim6(x) := sin(x^2)/x^2
>kleps=[0.1,0.01,0.001,0.0001]; kll=0-kleps; klr=0+kleps; writetable(kll'|kllim6(kll)'|klr'|kllim6(klr)',labc=["x kiri","f kiri","x kanan","f kanan"])
```

```text
    x kiri    f kiri   x kanan   f kanan
      -0.1         1       0.1         1
     -0.01         1      0.01         1
         0         1         0         1
         0         1         0         1
```

```text
>kll=linspace(-0.8,0-0.0001,200); klr=linspace(0+0.0001,0.8,200); plot2d(kll,kllim6(kll),a=-0.8,b=0.8); plot2d(klr,kllim6(klr),>add); plot2d(0,1,>points,style="ow",>add):
```

![Gambar 54](../images/EMT4Kalkulus_fixed_Latihan-054.png)

*Gambar 54*

Penjelasan hasil: Limit = 1. Substitusi u=x^2. Titik kosong menunjukkan titik asal tidak terdefinisi.

##### 2.2.g Limit tak hingga

Soal: Hitung limit (3\*x^2+2\*x-1)/(2\*x^2+5) saat x menuju tak hingga.

```text
>&limit((3*x^2+2*x-1)/(2*x^2+5),x,inf)
```

```text
                                  3
                                  -
                                  2
```

```text
>klx=[10,100,1000,10000]; writetable(klx'|((3*klx^2+2*klx-1)/(2*klx^2+5))',labc=["x","f(x)"])
```

```text
         x      f(x)
        10      1.56
       100      1.51
      1000       1.5
     10000       1.5
```

```text
>plot2d("(3*x^2+2*x-1)/(2*x^2+5)",0,100,title="Limit tak hingga"):
```

![Gambar 55](../images/EMT4Kalkulus_fixed_Latihan-055.png)

*Gambar 55*

Penjelasan hasil: Limit 3/2, yaitu rasio koefisien pangkat tertinggi.

##### 2.2.h Limit kiri dan kanan

Soal: Tentukan limit kiri, kanan dan dua sisi dari abs(x-2)/(x-2) di x=2.

```text
>&limit(abs(x-2)/(x-2),x,2,minus)
```

```text
                                 - 1
```

```text
>&limit(abs(x-2)/(x-2),x,2,plus)
```

```text
                                  1
```

```text
>plot2d([0,1.999],[-1,-1],a=0,b=4,c=-2,d=2); plot2d([2.001,4],[1,1],>add); plot2d([2,2],[-1,1],>points,style="ow",>add):
```

![Gambar 56](../images/EMT4Kalkulus_fixed_Latihan-056.png)

*Gambar 56*

Penjelasan hasil: Limit kiri -1 dan kanan 1; limit dua sisi tidak ada.

##### 2.2.i Kekontinuan

Soal: f(x)=x^2+1 jika x\<2 dan a\*x+1 jika x\>=2. Tentukan a agar kontinu; gambarkan sebelum dan sesudah.

```text
>&solve(limit(x^2+1,x,2,minus)=2*a+1,a)
```

```text
                               [a = 2]
```

```text
>klx=linspace(0,1.999,100); kly=linspace(2,4,100); plot2d(klx,klx^2+1,a=0,b=4,c=0,d=10); plot2d(kly,kly+1,>add):
```

![Gambar 57](../images/EMT4Kalkulus_fixed_Latihan-057.png)

*Gambar 57*

```text
>plot2d(klx,klx^2+1,a=0,b=4,c=0,d=10); plot2d(kly,2*kly+1,>add):
```

![Gambar 58](../images/EMT4Kalkulus_fixed_Latihan-058.png)

*Gambar 58*

Penjelasan hasil: a=2 karena limit kiri 5 harus sama dengan 2\*a+1. Grafik pertama menggunakan a=1 dan memiliki lompatan, grafik kedua kontinu.

#### 2.3 Penjelasan Hasil Penyelesaian

Pendekatan numerik dilakukan dari kedua sisi tanpa mengevaluasi titik singular. Limit simbolik memberikan nilai eksak; ketidaksamaan limit satu sisi menandakan limit dua sisi tidak ada.

### LATIHAN 03 — TURUNAN FUNGSI

#### 3.1 Uraian Materi (Teori)

Turunan adalah laju perubahan sesaat. Aturan hasil kali, hasil bagi dan rantai memudahkan perhitungan. Titik stasioner terjadi jika f prime = 0; tanda turunan menentukan interval naik dan turun. Turunan kedua membantu menguji ekstrem dan kecekungan.

$$
f\prime(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}.
$$

#### 3.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 3.2.a Polinomial

Soal: Tentukan turunan f(x)=3\*x^4-5\*x^2+2\*x-7 menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=3 x^{4} - 5 x^{2} + 2 x - 7
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,3*x^4-5*x^2+2*x-7),h,0,1))-(3*x^4-5*x^2+2*x-7))/h),h,0)
```

```text
                                          3
                           2 - 10 x + 12 x
```

```text
>&diff(3*x^4-5*x^2+2*x-7,x)
```

```text
                                          3
                           2 - 10 x + 12 x
```

```text
>function kldf1(x) := 3*x^4-5*x^2+2*x-7
>function kldd1(x) := 12*x^3-10*x+2
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd1(klx)'|((kldf1(klx+klh)-kldf1(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1         0         0
         0         2         2
         1         4         4
```

```text
>plot2d(["kldf1(x)","kldd1(x)"],-2,2,color=[blue,red]):
```

![Gambar 59](../images/EMT4Kalkulus_fixed_Latihan-059.png)

*Gambar 59*

Penjelasan hasil: Turunan = 12\*x^3-10\*x+2. Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.b Rasional

Soal: Tentukan turunan f(x)=(x+1)/(x^2+1) menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=\frac{x + 1}{x^{2} + 1}
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,(x+1)/(x^2+1)),h,0,1))-((x+1)/(x^2+1)))/h),h,0)
```

```text
                                                  2
                  1              2 x             x
            ------------- - ------------- - -------------
                   2    4          2    4          2    4
            1 + 2 x  + x    1 + 2 x  + x    1 + 2 x  + x
```

```text
>&diff((x+1)/(x^2+1),x)
```

```text
                          2 x (1 + x)     1
                        - ----------- + ------
                                 2 2         2
                           (1 + x )     1 + x
```

```text
>function kldf2(x) := (x+1)/(x^2+1)
>function kldd2(x) := (1-x^2-2*x)/(x^2+1)^2
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd2(klx)'|((kldf2(klx+klh)-kldf2(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1       0.5       0.5
         0         1         1
         1      -0.5      -0.5
```

```text
>plot2d(["kldf2(x)","kldd2(x)"],-2,2,color=[blue,red]):
```

![Gambar 60](../images/EMT4Kalkulus_fixed_Latihan-060.png)

*Gambar 60*

Penjelasan hasil: Turunan = (1-x^2-2\*x)/(x^2+1)^2. Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.c Trigonometri

Soal: Tentukan turunan f(x)=sin(2\*x)+cos(3\*x) menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=\sin{\left(2 x \right)} + \cos{\left(3 x \right)}
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,sin(2*x)+cos(3*x)),h,0,1))-(sin(2*x)+cos(3*x)))/h),h,0)
```

```text
                       2 cos(2 x) - 3 sin(3 x)
```

```text
>&diff(sin(2*x)+cos(3*x),x)
```

```text
                       2 cos(2 x) - 3 sin(3 x)
```

```text
>function kldf3(x) := sin(2*x)+cos(3*x)
>function kldd3(x) := 2*cos(2*x)-3*sin(3*x)
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd3(klx)'|((kldf3(klx+klh)-kldf3(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1     -0.41     -0.41
         0         2         2
         1     -1.26     -1.26
```

```text
>plot2d(["kldf3(x)","kldd3(x)"],-2,2,color=[blue,red]):
```

![Gambar 61](../images/EMT4Kalkulus_fixed_Latihan-061.png)

*Gambar 61*

Penjelasan hasil: Turunan = 2\*cos(2\*x)-3\*sin(3\*x). Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.d Eksponensial

Soal: Tentukan turunan f(x)=x\*exp(2\*x) menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=x e^{2 x}
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,x*exp(2*x)),h,0,1))-(x*exp(2*x)))/h),h,0)
```

```text
                            2 x        2 x
                           E    + 2 x E
```

```text
>&diff(x*exp(2*x),x)
```

```text
                            2 x        2 x
                           E    + 2 x E
```

```text
>function kldf4(x) := x*exp(2*x)
>function kldd4(x) := (1+2*x)*exp(2*x)
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd4(klx)'|((kldf4(klx+klh)-kldf4(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1     -0.14     -0.14
         0         1         1
         1     22.17     22.17
```

```text
>plot2d(["kldf4(x)","kldd4(x)"],-2,2,color=[blue,red]):
```

![Gambar 62](../images/EMT4Kalkulus_fixed_Latihan-062.png)

*Gambar 62*

Penjelasan hasil: Turunan = (1+2\*x)\*exp(2\*x). Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.e Logaritma

Soal: Tentukan turunan f(x)=log(x^2+1) menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=\log{\left(x^{2} + 1 \right)}
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,log(x^2+1)),h,0,1))-(log(x^2+1)))/h),h,0)
```

```text
                                 2 x
                                ------
                                     2
                                1 + x
```

```text
>&diff(log(x^2+1),x)
```

```text
                                 2 x
                                ------
                                     2
                                1 + x
```

```text
>function kldf5(x) := log(x^2+1)
>function kldd5(x) := 2*x/(x^2+1)
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd5(klx)'|((kldf5(klx+klh)-kldf5(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1        -1        -1
         0         0         0
         1         1         1
```

```text
>plot2d(["kldf5(x)","kldd5(x)"],-2,2,color=[blue,red]):
```

![Gambar 63](../images/EMT4Kalkulus_fixed_Latihan-063.png)

*Gambar 63*

Penjelasan hasil: Turunan = 2\*x/(x^2+1). Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.f Komposisi

Soal: Tentukan turunan f(x)=(2\*x^2+3)^5 menggunakan definisi limit dan diff; bandingkan dengan pendekatan numerik dan gambar.

$$
f(x)=\left(2 x^{2} + 3\right)^{5}
$$

```text
>&limit(ratsimp((ratdisrep(taylor(subst(x+h,x,(2*x^2+3)^5),h,0,1))-((2*x^2+3)^5))/h),h,0)
```

```text
                           3         5         7        9
            1620 x + 4320 x  + 4320 x  + 1920 x  + 320 x
```

```text
>&diff((2*x^2+3)^5,x)
```

```text
                                        2 4
                           20 x (3 + 2 x )
```

```text
>function kldf6(x) := (2*x^2+3)^5
>function kldd6(x) := 20*x*(2*x^2+3)^4
>klx=[-1,0,1]; klh=0.00001; writetable(klx'|kldd6(klx)'|((kldf6(klx+klh)-kldf6(klx-klh))/(2*klh))',labc=["x","Eksak","Numerik"])
```

```text
         x     Eksak   Numerik
        -1    -12500    -12500
         0         0         0
         1     12500     12500
```

```text
>plot2d(["kldf6(x)","kldd6(x)"],-2,2,color=[blue,red]):
```

![Gambar 64](../images/EMT4Kalkulus_fixed_Latihan-064.png)

*Gambar 64*

Penjelasan hasil: Turunan = 20\*x\*(2\*x^2+3)^4. Ekspansi sampai orde satu pada h mempertahankan koefisien limit definisi; beda pusat mendekati hasil eksak. Kurva biru adalah f, merah adalah turunan.

##### 3.2.g Garis singgung dan normal

Soal: f(x)=x^3-2\*x^2+3 di x=2. Tentukan garis singgung dan normal.

```text
>&subst(2,x,diff(x^3-2*x^2+3,x))
```

```text
                                  4
```

```text
>plot2d(["x^3-2*x^2+3","3+4*(x-2)","3-(x-2)/4"],0,4,color=[blue,red,green]):
```

![Gambar 65](../images/EMT4Kalkulus_fixed_Latihan-065.png)

*Gambar 65*

Penjelasan hasil: P=(2,3), gradien 4, garis singgung y=4\*x-5 dan normal y=3-(x-2)/4.

##### 3.2.h Ekstrem dan titik belok

Soal: Analisis f(x)=x^3-6\*x^2+9\*x+2.

```text
>&solve(diff(x^3-6*x^2+9*x+2,x)=0,x)
```

```text
                            [x = 3, x = 1]
```

```text
>&diff(x^3-6*x^2+9*x+2,x,2)
```

```text
                              - 12 + 6 x
```

```text
>&solve(diff(x^3-6*x^2+9*x+2,x,2)=0,x)
```

```text
                               [x = 2]
```

```text
>plot2d("x^3-6*x^2+9*x+2",-0.5,4.5); plot2d([1,2,3],[6,4,2],>points,>add):
```

![Gambar 66](../images/EMT4Kalkulus_fixed_Latihan-066.png)

*Gambar 66*

Penjelasan hasil: Maksimum lokal (1,6), minimum lokal (3,2), titik belok (2,4). Naik pada x\<1 dan x\>3, turun pada 1\<x\<3.

##### 3.2.i Optimasi volume kotak

Soal: Karton 30 cm x 20 cm dipotong persegi bersisi x. Tentukan volume maksimum kotak tanpa tutup.

```text
>&solve(diff(x*(30-2*x)*(20-2*x),x)=0,x)
```

```text
                    25 - 5 sqrt(7)      25 + 5 sqrt(7)
               [x = --------------, x = --------------]
                          3                   3
```

```text
>klopt=(25-5*sqrt(7))/3; klopt, klopt*(30-2*klopt)*(20-2*klopt)
```

```text
3.92374781489
1056.30589546
```

```text
>plot2d("x*(30-2*x)*(20-2*x)",0,10); plot2d(klopt,klopt*(30-2*klopt)*(20-2*klopt),>points,>add):
```

![Gambar 67](../images/EMT4Kalkulus_fixed_Latihan-067.png)

*Gambar 67*

Penjelasan hasil: Domain fisik 0\<x\<10. Akar yang layak (25-5\*sqrt(7))/3 sekitar 3.924 cm; volume maksimum sekitar 1056.306 cm^3. Batas domain memberi volume nol.

#### 3.3 Penjelasan Hasil Penyelesaian

Turunan simbolik, definisi limit, dan beda pusat memberikan cara saling memeriksa. Titik stasioner tidak selalu ekstrem; periksa tanda turunan atau turunan kedua.

### LATIHAN 04 — INTEGRAL TAK TENTU

#### 4.1 Uraian Materi (Teori)

Integral tak tentu adalah keluarga antiturunan F+C dengan F prime = f. Aturan linearitas, substitusi, parsial dan dekomposisi pecahan membantu integrasi. Konstanta integrasi bebas pada setiap interval domain yang terhubung.

$$
\int f(x)\,dx=F(x)+C;\quad \int u\,dv=uv-\int v\,du.
$$

#### 4.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 4.2.a Polinomial

Soal: Hitung integral tak tentu dari 4\*x^3-6\*x+5 dan verifikasi dengan turunan.

$$
\int \left(4 x^{3} - 6 x + 5\right)\, dx
$$

```text
>&integrate(4*x^3-6*x+5,x)
```

```text
                                    2    4
                           5 x - 3 x  + x
```

```text
>&ratsimp(diff(integrate(4*x^3-6*x+5,x),x)-(4*x^3-6*x+5))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: x^4-3\*x^2+5\*x+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.b Rasional

Soal: Hitung integral tak tentu dari 2\*x/(x^2+1) dan verifikasi dengan turunan.

$$
\int \frac{2 x}{x^{2} + 1}\, dx
$$

```text
>&integrate(2*x/(x^2+1),x)
```

```text
                                      2
                             log(1 + x )
```

```text
>&ratsimp(diff(integrate(2*x/(x^2+1),x),x)-(2*x/(x^2+1)))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: log(x^2+1)+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.c Trigonometri

Soal: Hitung integral tak tentu dari sin(3\*x) dan verifikasi dengan turunan.

$$
\int \sin{\left(3 x \right)}\, dx
$$

```text
>&integrate(sin(3*x),x)
```

```text
                                cos(3 x)
                              - --------
                                   3
```

```text
>&ratsimp(diff(integrate(sin(3*x),x),x)-(sin(3*x)))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: -cos(3\*x)/3+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.d Eksponensial

Soal: Hitung integral tak tentu dari exp(2\*x) dan verifikasi dengan turunan.

$$
\int e^{2 x}\, dx
$$

```text
>&integrate(exp(2*x),x)
```

```text
                                  2 x
                                 E
                                 ----
                                  2
```

```text
>&ratsimp(diff(integrate(exp(2*x),x),x)-(exp(2*x)))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: exp(2\*x)/2+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.e Logaritma

Soal: Hitung integral tak tentu dari log(x) dan verifikasi dengan turunan.

$$
\int \log{\left(x \right)}\, dx
$$

```text
>&integrate(log(x),x)
```

```text
                            - x + x log(x)
```

```text
>&ratsimp(diff(integrate(log(x),x),x)-(log(x)))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: x\*log(x)-x+C (x\>0). Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.f Substitusi

Soal: Hitung integral tak tentu dari x\*(x^2+4)^3 dan verifikasi dengan turunan.

$$
\int x \left(x^{2} + 4\right)^{3}\, dx
$$

```text
>&integrate(x*(x^2+4)^3,x)
```

```text
                                    2 4
                              (4 + x )
                              ---------
                                  8
```

```text
>&ratsimp(diff(integrate(x*(x^2+4)^3,x),x)-(x*(x^2+4)^3))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: (x^2+4)^4/8+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.g Parsial

Soal: Hitung integral tak tentu dari x\*exp(x) dan verifikasi dengan turunan.

$$
\int x e^{x}\, dx
$$

```text
>&integrate(x*exp(x),x)
```

```text
                                        x
                             (- 1 + x) E
```

```text
>&ratsimp(diff(integrate(x*exp(x),x),x)-(x*exp(x)))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: (x-1)\*exp(x)+C. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.h Pecahan parsial

Soal: Hitung integral tak tentu dari (3\*x+5)/((x+1)\*(x+2)) dan verifikasi dengan turunan.

$$
\int \frac{3 x + 5}{\left(x + 1\right) \left(x + 2\right)}\, dx
$$

```text
>&integrate((3*x+5)/((x+1)*(x+2)),x)
```

```text
                      2 log(1 + x) + log(2 + x)
```

```text
>&ratsimp(diff(integrate((3*x+5)/((x+1)*(x+2)),x),x)-((3*x+5)/((x+1)*(x+2))))
```

```text
                                  0
```

Penjelasan hasil: Antiturunan: 2\*log(abs(x+1))+log(abs(x+2))+C pada interval domain. Selisih turunan dengan integran adalah nol pada domain yang sesuai.

##### 4.2.i Keluarga antiturunan

Soal: Tentukan antiturunan 2\*x+3 dan gambarkan untuk C=-4,-2,0,2,4.

```text
>&integrate(2*x+3,x)
```

```text
                                      2
                               3 x + x
```

```text
>plot2d(["x^2+3*x-4","x^2+3*x-2","x^2+3*x","x^2+3*x+2","x^2+3*x+4"],-5,3,color=1:5):
```

![Gambar 68](../images/EMT4Kalkulus_fixed_Latihan-068.png)

*Gambar 68*

Penjelasan hasil: F=x^2+3\*x+C. Konstanta menggeser grafik vertikal tanpa mengubah turunan.

##### 4.2.j Kondisi awal

Soal: F prime=6\*x^2-4\*x+3 dan F(1)=5. Tentukan F.

```text
>&integrate(6*x^2-4*x+3,x)
```

```text
                                   2      3
                          3 x - 2 x  + 2 x
```

```text
>&solve(subst(1,x,2*x^3-2*x^2+3*x+c)=5,c)
```

```text
                               [c = 2]
```

```text
>plot2d("2*x^3-2*x^2+3*x+2",-2,2,title="Antiturunan dengan kondisi awal"):
```

![Gambar 69](../images/EMT4Kalkulus_fixed_Latihan-069.png)

*Gambar 69*

Penjelasan hasil: C=2, F=2\*x^3-2\*x^2+3\*x+2; F(1)=5.

#### 4.3 Penjelasan Hasil Penyelesaian

Verifikasi dengan diferensiasi menghindari kesalahan konstanta. Pada integran rasional, antiturunan real dapat menggunakan logaritma nilai mutlak pada interval yang tidak memuat kutub.

### LATIHAN 05 — INTEGRAL TENTU DAN APLIKASINYA

#### 5.1 Uraian Materi (Teori)

Integral tentu adalah limit jumlah Riemann dan memberikan luas bertanda. Teorema dasar kalkulus menghubungkan integral dengan antiturunan. Luas geometris memakai selisih kurva atas dan bawah, volume putar memakai luas penampang, panjang kurva memakai norma turunan, dan jarak tempuh memakai nilai mutlak kecepatan.

$$
\int_a^b f(x)\,dx=F(b)-F(a);\quad V=\pi\int_a^b R(x)^2\,dx;\quad L=\int_a^b\sqrt{1+f\prime(x)^2}\,dx.
$$

#### 5.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 5.2.a Aljabar

Soal: Hitung integral tentu x^2+2\*x+1 dari 0 hingga 2 secara eksak dan numerik; arsir daerah.

$$
\int\limits_{0}^{2} \left(x^{2} + 2 x + 1\right)\, dx
$$

```text
>&integrate(x^2+2*x+1,x,0,2)
```

```text
                                  26
                                  --
                                  3
```

```text
>integrate("x^2+2*x+1",0,2)
```

```text
8.66666666667
```

```text
>plot2d("x^2+2*x+1",0,2,>filled,title="Integral Aljabar"):
```

![Gambar 70](../images/EMT4Kalkulus_fixed_Latihan-070.png)

*Gambar 70*

Penjelasan hasil: Nilai eksak 26/3. Integral numerik mendekati nilai eksak; integran tidak negatif pada interval ini.

##### 5.2.b Trigonometri

Soal: Hitung integral tentu sin(x) dari 0 hingga pi secara eksak dan numerik; arsir daerah.

$$
\int\limits_{0}^{\pi} \sin{\left(x \right)}\, dx
$$

```text
>&integrate(sin(x),x,0,pi)
```

```text
                                  2
```

```text
>integrate("sin(x)",0,pi)
```

```text
2
```

```text
>plot2d("sin(x)",0,pi,>filled,title="Integral Trigonometri"):
```

![Gambar 71](../images/EMT4Kalkulus_fixed_Latihan-071.png)

*Gambar 71*

Penjelasan hasil: Nilai eksak 2. Integral numerik mendekati nilai eksak; integran tidak negatif pada interval ini.

##### 5.2.c Eksponensial

Soal: Hitung integral tentu exp(2\*x) dari 0 hingga 1 secara eksak dan numerik; arsir daerah.

$$
\int\limits_{0}^{1} e^{2 x}\, dx
$$

```text
>&integrate(exp(2*x),x,0,1)
```

```text
                                      2
                                 1   E
                               - - + --
                                 2   2
```

```text
>integrate("exp(2*x)",0,1)
```

```text
3.19452804947
```

```text
>plot2d("exp(2*x)",0,1,>filled,title="Integral Eksponensial"):
```

![Gambar 72](../images/EMT4Kalkulus_fixed_Latihan-072.png)

*Gambar 72*

Penjelasan hasil: Nilai eksak (exp(2)-1)/2. Integral numerik mendekati nilai eksak; integran tidak negatif pada interval ini.

##### 5.2.d Logaritma

Soal: Hitung integral tentu log(x) dari 1 hingga exp(1) secara eksak dan numerik; arsir daerah.

$$
\int\limits_{1}^{e} \log{\left(x \right)}\, dx
$$

```text
>&integrate(log(x),x,1,exp(1))
```

```text
                                  1
```

```text
>integrate("log(x)",1,exp(1))
```

```text
1
```

```text
>plot2d("log(x)",1,exp(1),>filled,title="Integral Logaritma"):
```

![Gambar 73](../images/EMT4Kalkulus_fixed_Latihan-073.png)

*Gambar 73*

Penjelasan hasil: Nilai eksak 1. Integral numerik mendekati nilai eksak; integran tidak negatif pada interval ini.

##### 5.2.e Komposisi

Soal: Hitung integral tentu 2\*x\*cos(x^2) dari 0 hingga 1 secara eksak dan numerik; arsir daerah.

$$
\int\limits_{0}^{1} 2 x \cos{\left(x^{2} \right)}\, dx
$$

```text
>&integrate(2*x*cos(x^2),x,0,1)
```

```text
                                sin(1)
```

```text
>integrate("2*x*cos(x^2)",0,1)
```

```text
0.841470984808
```

```text
>plot2d("2*x*cos(x^2)",0,1,>filled,title="Integral Komposisi"):
```

![Gambar 74](../images/EMT4Kalkulus_fixed_Latihan-074.png)

*Gambar 74*

Penjelasan hasil: Nilai eksak sin(1). Integral numerik mendekati nilai eksak; integran tidak negatif pada interval ini.

##### 5.2.f Integral tak wajar

Soal: Hitung integral exp(-2\*x) dari 0 hingga tak hingga.

```text
>&integrate(exp(-2*x),x,0,inf)
```

```text
                                  1
                                  -
                                  2
```

```text
>integrate("exp(-2*x)",0,5), integrate("exp(-2*x)",0,10), integrate("exp(-2*x)",0,20)
```

```text
0.499977300035
0.499999998969
0.5
```

```text
>plot2d("exp(-2*x)",0,10,title="Integral tak wajar"):
```

![Gambar 75](../images/EMT4Kalkulus_fixed_Latihan-075.png)

*Gambar 75*

Penjelasan hasil: Nilai eksak 1/2; untuk batas atas B, sisa integral adalah exp(-2\*B)/2, sehingga pendekatan menuju 0.5.

##### 5.2.g Jumlah Riemann

Soal: Hampiri integral x^2+1 dari 0 sampai 2 dengan jumlah kiri, kanan dan titik tengah untuk n=10,50,100,1000.

```text
>&integrate(x^2+1,x,0,2)
```

```text
                                  14
                                  --
                                  3
```

```text
>klriem=[]; for kln=[10,50,100,1000]; klh=2/kln; klx=(0:kln-1)*klh; klk=klh*sum(klx^2+1); klr=klh*sum((klx+klh)^2+1); klm=klh*sum((klx+klh/2)^2+1); klriem=klriem_[kln,klk,klr,klm,abs(klk-14/3),abs(klr-14/3),abs(klm-14/3)]; end;
>writetable(klriem,labc=["n","Kiri","Kanan","Tengah","Galat K","Galat R","Galat T"],wc=12)
```

```text
           n        Kiri       Kanan      Tengah     Galat K     Galat R     Galat T
          10        4.28        5.08        4.66        0.39        0.41        0.01
          50        4.59        4.75        4.67        0.08        0.08           0
         100        4.63        4.71        4.67        0.04        0.04           0
        1000        4.66        4.67        4.67           0           0           0
```

```text
>klh=0.2; klx=(0:10)*klh; plot2d(klx,(klx[1:10]+klh/2)^2+1,>bar); plot2d("x^2+1",0,2,>add):
```

![Gambar 76](../images/EMT4Kalkulus_fixed_Latihan-076.png)

*Gambar 76*

Penjelasan hasil: Integral = 14/3. Karena fungsi naik, jumlah kiri kurang dan kanan lebih dari nilai eksak. Jumlah tengah mempunyai galat 2/(3\*n^2) dan lebih akurat.

##### 5.2.h Luas antara dua kurva

Soal: Tentukan titik potong dan luas antara y=x^2 dan y=2\*x+3; arsir daerah.

```text
>&solve(x^2=2*x+3,x)
```

```text
                           [x = 3, x = - 1]
```

```text
>&integrate(2*x+3-x^2,x,-1,3)
```

```text
                                  32
                                  --
                                  3
```

```text
>integrate("2*x+3-x^2",-1,3)
```

```text
10.6666666667
```

```text
>klx=linspace(-1,3,200); klrev=flipx(klx); plot2d("x^2",-2,4); plot2d("2*x+3",>add); plot2d(klx|klrev,2*klx+3|klrev^2,>filled,style="/",>add):
```

![Gambar 77](../images/EMT4Kalkulus_fixed_Latihan-077.png)

*Gambar 77*

Penjelasan hasil: Titik potong (-1,1) dan (3,9). Garis berada di atas parabola; luas = 32/3.

##### 5.2.i Volume benda putar

Soal: Daerah y=sqrt(x), y=0, x=4 diputar terhadap sumbu x. Hitung volume dan gambarkan.

```text
>&integrate(%pi*x,x,0,4)
```

```text
                                 8 pi
```

```text
>pi*integrate("x",0,4)
```

```text
25.1327412287
```

```text
>plot2d("sqrt(x)",0,4,>filled):
```

![Gambar 78](../images/EMT4Kalkulus_fixed_Latihan-078.png)

*Gambar 78*

```text
>plot3d("sqrt(x)",a=0,b=4,rotate=1,grid=10):
```

![Gambar 79](../images/EMT4Kalkulus_fixed_Latihan-079.png)

*Gambar 79*

Penjelasan hasil: Luas penampang cakram pi\*x, volume 8\*pi atau sekitar 25.133 satuan kubik.

##### 5.2.j Panjang kurva

Soal: Hitung panjang y=x^2 untuk 0\<=x\<=2 dan bandingkan dengan jumlah ruas garis.

```text
>&integrate(sqrt(1+4*x^2),x,0,2)
```

```text
                        4 sqrt(17) + asinh(4)
                        ---------------------
                                  4
```

```text
>integrate("sqrt(1+4*x^2)",0,2)
```

```text
4.64678376243
```

```text
>klpan=[]; for kln=[10,100,1000]; klx=(0:kln)*2/kln; kly=klx^2; kli=1:kln; klpan=klpan_[kln,sum(sqrt((klx[kli+1]-klx[kli])^2+(kly[kli+1]-kly[kli])^2))]; end; writetable(klpan,labc=["n","Panjang"])
```

```text
         n   Panjang
        10      4.64
       100      4.65
      1000      4.65
```

```text
>klx=0:0.2:2; plot2d("x^2",0,2); plot2d(klx,klx^2,>points,>add):
```

![Gambar 80](../images/EMT4Kalkulus_fixed_Latihan-080.png)

*Gambar 80*

Penjelasan hasil: Panjang eksak sqrt(17)+asinh(4)/4, sekitar 4.647. Jumlah panjang tali busur mendekati panjang kurva ketika ukuran subinterval mengecil.

##### 5.2.k Perpindahan dan jarak

Soal: Kecepatan v(t)=t^2-4\*t+3 pada 0\<=t\<=4 detik. Tentukan perpindahan dan jarak.

```text
>&solve(t^2-4*t+3=0,t)
```

```text
                            [t = 3, t = 1]
```

```text
>&integrate(t^2-4*t+3,t,0,4)
```

```text
                                  4
                                  -
                                  3
```

```text
>&integrate(t^2-4*t+3,t,0,1)-integrate(t^2-4*t+3,t,1,3)+integrate(t^2-4*t+3,t,3,4)
```

```text
                                  4
```

```text
>integrate("x^2-4*x+3",0,4), integrate("abs(x^2-4*x+3)",0,4)
```

```text
1.33333333333
4
```

```text
>plot2d("x^2-4*x+3",0,4,title="Kecepatan terhadap waktu"):
```

![Gambar 81](../images/EMT4Kalkulus_fixed_Latihan-081.png)

*Gambar 81*

Penjelasan hasil: Perpindahan 4/3 satuan panjang; jarak 4 satuan panjang. Pada t antara 1 dan 3 kecepatan negatif, tetapi jarak tetap bertambah.

#### 5.3 Penjelasan Hasil Penyelesaian

Integral tentu memberikan akumulasi bertanda. Periksa batas, satuan, tanda integran, serta konvergensi jika batas tak hingga. Perbandingan numerik dengan hasil eksak membantu menguji ketelitian.

### LATIHAN 06 — BARISAN DAN DERET

#### 6.1 Uraian Materi (Teori)

Barisan adalah daftar berurutan suku a\_n, sedangkan deret adalah penjumlahan suku. Deret konvergen jika jumlah parsial S\_n memiliki limit berhingga. Uji suku, perbandingan, p-series, rasio, dan deret selang-seling dapat membantu. Polinomial Maclaurin merupakan deret Taylor di sekitar nol.

$$
S_n=\sum_{k=1}^n a_k;\quad S_n^{\mathrm{geo}}=a_1\frac{1-r^n}{1-r};\quad S_\infty=\frac{a_1}{1-r},\ |r|<1.
$$

#### 6.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 6.2.a Barisan aritmetika

Soal: Barisan 3,7,11,15,...; rumus suku, 20 suku pertama, suku ke-50, jumlah 50 suku, diagram titik.

```text
>&expand(3+4*(n-1))
```

```text
                              - 1 + 4 n
```

```text
>kln=1:20; klv=4*kln-1; klv, 4*50-1, sum(4*(1:50)-1)
```

```text
[3,  7,  11,  15,  19,  23,  27,  31,  35,  39,  43,  47,  51,  55,
59,  63,  67,  71,  75,  79]
199
5050
```

```text
>plot2d(kln,klv,>points):
```

![Gambar 82](../images/EMT4Kalkulus_fixed_Latihan-082.png)

*Gambar 82*

Penjelasan hasil: a\_n=4\*n-1; a\_50=199 dan S\_50=5050.

##### 6.2.b Barisan dan deret geometri

Soal: Barisan 8,4,2,1,...; rumus, jumlah 10 suku, limit dan jumlah tak hingga; grafik.

```text
>&sum(8*(1/2)^(k-1),k,1,10)
```

```text
                                 1023
                                 ----
                                  64
```

```text
>&limit(8*(1/2)^(n-1),n,inf)
```

```text
                                  0
```

```text
>kln=1:20; klv=8*(0.5)^(kln-1); sum(klv[1:10]), 8/(1-0.5)
```

```text
15.984375
16
```

```text
>plot2d(kln,klv,>points):
```

![Gambar 83](../images/EMT4Kalkulus_fixed_Latihan-083.png)

*Gambar 83*

```text
>plot2d(kln,cumsum(klv),>points):
```

![Gambar 84](../images/EMT4Kalkulus_fixed_Latihan-084.png)

*Gambar 84*

Penjelasan hasil: a\_n=8\*(1/2)^(n-1), S\_10=15.984375, a\_n menuju nol, S\_inf=16.

##### 6.2.c Limit barisan

Soal: Selidiki lima barisan dan gambar 100 suku pertama.

```text
>kln=1:100;
```

Butir c.1: a\_n=(2\*n+1)/(n+3).

```text
>&limit((2*n+1)/(n+3),n,inf)
```

```text
                                  2
```

```text
>klv=(2*kln+1)/(kln+3); plot2d(kln,klv,>points,title="Barisan 1"):
```

![Gambar 85](../images/EMT4Kalkulus_fixed_Latihan-085.png)

*Gambar 85*

Penjelasan hasil: Limit: 2. Butir c.2: a\_n=(1+1/n)^n.

```text
>&limit((1+1/n)^n,n,inf)
```

```text
                                  E
```

```text
>klv=(1+1/kln)^kln; plot2d(kln,klv,>points,title="Barisan 2"):
```

![Gambar 86](../images/EMT4Kalkulus_fixed_Latihan-086.png)

*Gambar 86*

Penjelasan hasil: Limit: e. Butir c.3: a\_n=(-1)^n.

```text
>(-1)^(2*(1:5)), (-1)^(2*(1:5)-1)
```

```text
[1,  1,  1,  1,  1]
[-1,  -1,  -1,  -1,  -1]
```

```text
>klv=(-1)^kln; plot2d(kln,klv,>points,title="Barisan 3"):
```

![Gambar 87](../images/EMT4Kalkulus_fixed_Latihan-087.png)

*Gambar 87*

Penjelasan hasil: Limit: tidak ada: subsekuens genap 1, ganjil -1. Butir c.4: a\_n=sin(n)/n.

```text
>&limit(1/n,n,inf)
```

```text
                                  0
```

```text
>klv=sin(kln)/kln; plot2d(kln,klv,>points,title="Barisan 4"):
```

![Gambar 88](../images/EMT4Kalkulus_fixed_Latihan-088.png)

*Gambar 88*

Penjelasan hasil: Limit: 0, dengan teorema apit. Butir c.5: a\_n=(n^2+1)/(3\*n^2-2).

```text
>&limit((n^2+1)/(3*n^2-2),n,inf)
```

```text
                                  1
                                  -
                                  3
```

```text
>klv=(kln^2+1)/(3*kln^2-2); plot2d(kln,klv,>points,title="Barisan 5"):
```

![Gambar 89](../images/EMT4Kalkulus_fixed_Latihan-089.png)

*Gambar 89*

Penjelasan hasil: Limit: 1/3.

##### 6.2.d Deret berhingga

Soal: Tentukan rumus umum jumlah k, k^2, k^3 dari 1 sampai n dan hitung untuk n=100.

```text
>&factor(ev(sum(k^1,k,1,n),simpsum=true))
```

```text
                              n (1 + n)
                              ---------
                                  2
```

```text
>sum((1:100)^1)
```

```text
5050
```

Penjelasan hasil: Rumus untuk pangkat 1: n\*(n+1)/2.

```text
>&factor(ev(sum(k^2,k,1,n),simpsum=true))
```

```text
                         n (1 + n) (1 + 2 n)
                         -------------------
                                  6
```

```text
>sum((1:100)^2)
```

```text
338350
```

Penjelasan hasil: Rumus untuk pangkat 2: n\*(n+1)\*(2\*n+1)/6.

```text
>&factor(ev(sum(k^3,k,1,n),simpsum=true))
```

```text
                              2        2
                             n  (1 + n)
                             -----------
                                  4
```

```text
>sum((1:100)^3)
```

```text
25502500
```

Penjelasan hasil: Rumus untuk pangkat 3: (n\*(n+1)/2)^2. Penjelasan hasil: Jumlah untuk n=100 berturut-turut 5050, 338350, 25502500.

##### 6.2.e Kekonvergenan deret tak hingga

Soal: Selidiki p-series 1/n^2, harmonik 1/n, geometri (1/3)^n, selang-seling (-1)^(n+1)/n, dan deret 1/n!. Hitung jumlah bila konvergen dan gambar jumlah parsial.

```text
>kln=1:1000;
```

Butir e.1: deret 1/n^2.

```text
>klv=1/kln^2; sum(klv), pi^2/6
```

```text
1.64393456668
1.64493406685
```

```text
>plot2d(kln,cumsum(klv),title="Jumlah parsial 1"):
```

![Gambar 90](../images/EMT4Kalkulus_fixed_Latihan-090.png)

*Gambar 90*

Penjelasan hasil: p=2\>1; konvergen ke pi^2/6. Butir e.2: deret 1/n.

```text
>klv=1/kln; sum(klv)
```

```text
7.48547086055
```

```text
>plot2d(kln,cumsum(klv),title="Jumlah parsial 2"):
```

![Gambar 91](../images/EMT4Kalkulus_fixed_Latihan-091.png)

*Gambar 91*

Penjelasan hasil: p=1; divergen, jumlah parsial bertambah tanpa batas. Butir e.3: deret (1/3)^n.

```text
>klv=(1/3)^(kln-1); sum(klv), 3/2
```

```text
1.5
1.5
```

```text
>plot2d(kln,cumsum(klv),title="Jumlah parsial 3"):
```

![Gambar 92](../images/EMT4Kalkulus_fixed_Latihan-092.png)

*Gambar 92*

Penjelasan hasil: r=1/3, mulai n=0; konvergen ke 3/2. Butir e.4: deret (-1)^(n+1)/n.

```text
>klv=(-1)^(kln+1)/kln; sum(klv), log(2)
```

```text
0.69264743056
0.69314718056
```

```text
>plot2d(kln,cumsum(klv),title="Jumlah parsial 4"):
```

![Gambar 93](../images/EMT4Kalkulus_fixed_Latihan-093.png)

*Gambar 93*

Penjelasan hasil: Uji Leibniz; konvergen bersyarat ke log(2), deret mutlak harmonik divergen. Butir e.5: deret 1/n! mulai n=0.

```text
>klfac=ones(1,21); for kli=2 to 21; klfac[kli]=klfac[kli-1]*(kli-1); end; sum(1/klfac), exp(1)
```

```text
2.71828182846
2.71828182846
```

```text
>plot2d(0:20,cumsum(1/klfac),>points):
```

![Gambar 94](../images/EMT4Kalkulus_fixed_Latihan-094.png)

*Gambar 94*

Penjelasan hasil: Uji rasio menghasilkan limit 1/(n+1)=0; jumlah e dari deret Maclaurin exp(x) pada x=1. Grafik menggunakan 21 suku agar faktorial tetap berhingga secara numerik.

##### 6.2.f Deret Maclaurin

Soal: Tentukan polinomial orde 2,4,6,10 untuk exp(x) dan sin(x), plot, dan hitung galat pada x=1 dan 2.

```text
>&ratdisrep(taylor(exp(x),x,0,2))
```

```text
                                       2
                                      x
                              1 + x + --
                                      2
```

```text
>function kle2(x) &= ratdisrep(taylor(exp(x),x,0,2))
```

```text
                                       2
                                      x
                              1 + x + --
                                      2
```

```text
>abs(exp(1)-kle2(1)), abs(exp(2)-kle2(2))
```

```text
0.218281828459
2.38905609893
```

```text
>&ratdisrep(taylor(exp(x),x,0,4))
```

```text
                                  2    3    4
                                 x    x    x
                         1 + x + -- + -- + --
                                 2    6    24
```

```text
>function kle4(x) &= ratdisrep(taylor(exp(x),x,0,4))
```

```text
                                  2    3    4
                                 x    x    x
                         1 + x + -- + -- + --
                                 2    6    24
```

```text
>abs(exp(1)-kle4(1)), abs(exp(2)-kle4(2))
```

```text
0.00994849512571
0.389056098931
```

```text
>&ratdisrep(taylor(exp(x),x,0,6))
```

```text
                            2    3    4    5     6
                           x    x    x    x     x
                   1 + x + -- + -- + -- + --- + ---
                           2    6    24   120   720
```

```text
>function kle6(x) &= ratdisrep(taylor(exp(x),x,0,6))
```

```text
                            2    3    4    5     6
                           x    x    x    x     x
                   1 + x + -- + -- + -- + --- + ---
                           2    6    24   120   720
```

```text
>abs(exp(1)-kle6(1)), abs(exp(2)-kle6(2))
```

```text
0.00022627290349
0.0335005433751
```

```text
>&ratdisrep(taylor(exp(x),x,0,10))
```

```text
                  2    3    4    5     6      7      8        9
                 x    x    x    x     x      x      x        x
         1 + x + -- + -- + -- + --- + --- + ---- + ----- + ------
                 2    6    24   120   720   5040   40320   362880
                                                                  10
                                                                 x
                                                             + -------
                                                               3628800
```

```text
>function kle10(x) &= ratdisrep(taylor(exp(x),x,0,10))
```

```text
                  2    3    4    5     6      7      8        9
                 x    x    x    x     x      x      x        x
         1 + x + -- + -- + -- + --- + --- + ---- + ----- + ------
                 2    6    24   120   720   5040   40320   362880
                                                                  10
                                                                 x
                                                             + -------
                                                               3628800
```

```text
>abs(exp(1)-kle10(1)), abs(exp(2)-kle10(2))
```

```text
2.73126605776e-08
6.13899359427e-05
```

```text
>plot2d(["exp(x)","kle2(x)","kle4(x)","kle6(x)","kle10(x)"],-3,3,color=1:5):
```

![Gambar 95](../images/EMT4Kalkulus_fixed_Latihan-095.png)

*Gambar 95*

Penjelasan hasil: Galat umumnya mengecil dengan orde pada titik yang diuji. Untuk sin(x), koefisien pangkat genap nol, sehingga orde genap berakhir pada pangkat ganjil sebelumnya.

```text
>&ratdisrep(taylor(sin(x),x,0,2))
```

```text
                                  x
```

```text
>function kls2(x) &= ratdisrep(taylor(sin(x),x,0,2))
```

```text
                                  x
```

```text
>abs(sin(1)-kls2(1)), abs(sin(2)-kls2(2))
```

```text
0.158529015192
1.09070257317
```

```text
>&ratdisrep(taylor(sin(x),x,0,4))
```

```text
                                     3
                                    x
                                x - --
                                    6
```

```text
>function kls4(x) &= ratdisrep(taylor(sin(x),x,0,4))
```

```text
                                     3
                                    x
                                x - --
                                    6
```

```text
>abs(sin(1)-kls4(1)), abs(sin(2)-kls4(2))
```

```text
0.00813765147456
0.242630760159
```

```text
>&ratdisrep(taylor(sin(x),x,0,6))
```

```text
                                  3    5
                                 x    x
                             x - -- + ---
                                 6    120
```

```text
>function kls6(x) &= ratdisrep(taylor(sin(x),x,0,6))
```

```text
                                  3    5
                                 x    x
                             x - -- + ---
                                 6    120
```

```text
>abs(sin(1)-kls6(1)), abs(sin(2)-kls6(2))
```

```text
0.00019568185877
0.0240359065077
```

```text
>&ratdisrep(taylor(sin(x),x,0,10))
```

```text
                          3    5      7       9
                         x    x      x       x
                     x - -- + --- - ---- + ------
                         6    120   5040   362880
```

```text
>function kls10(x) &= ratdisrep(taylor(sin(x),x,0,10))
```

```text
                          3    5      7       9
                         x    x      x       x
                     x - -- + --- - ---- + ------
                         6    120   5040   362880
```

```text
>abs(sin(1)-kls10(1)), abs(sin(2)-kls10(2))
```

```text
2.4892279904e-08
5.00158550943e-05
```

```text
>plot2d(["sin(x)","kls2(x)","kls4(x)","kls6(x)","kls10(x)"],-3,3,color=1:5):
```

![Gambar 96](../images/EMT4Kalkulus_fixed_Latihan-096.png)

*Gambar 96*

Penjelasan hasil: Galat umumnya mengecil dengan orde pada titik yang diuji. Untuk sin(x), koefisien pangkat genap nol, sehingga orde genap berakhir pada pangkat ganjil sebelumnya.

##### 6.2.g Aplikasi deret geometri

Soal: Bola dijatuhkan dari 10 m, setiap pantulan mencapai 60% tinggi sebelumnya. Hitung tinggi pantulan ke-n, jarak setelah 10 pantulan lengkap, dan jarak total ideal.

```text
>kln=1:10; kltinggi=10*0.6^kln; kltinggi, 10+2*sum(kltinggi), 10+2*10*0.6/(1-0.6)
```

```text
[6,  3.6,  2.16,  1.296,  0.7776,  0.46656,  0.279936,  0.167962,
0.100777,  0.0604662]
39.818601472
40
```

```text
>plot2d(kln,kltinggi,>points):
```

![Gambar 97](../images/EMT4Kalkulus_fixed_Latihan-097.png)

*Gambar 97*

Penjelasan hasil: h\_n=10\*(0.6)^n. Jarak setelah sepuluh pantulan lengkap (kembali ke tanah) adalah 40-30\*(0.6)^10 sekitar 39.819 m. Jarak total model ideal 40 m.

#### 6.3 Penjelasan Hasil Penyelesaian

Limit suku nol merupakan syarat perlu, tetapi tidak cukup untuk konvergensi deret. Jumlah parsial dan grafik menunjukkan perilaku deret, sedangkan uji konvergensi memberi dasar pembuktian.

### LATIHAN 07 — FUNGSI MULTIVARIABEL

#### 7.1 Uraian Materi (Teori)

Fungsi dua variabel memetakan pasangan (x,y) ke nilai z. Grafiknya berupa permukaan; kurva kontur menghubungkan titik dengan nilai fungsi yang sama. Turunan parsial mengukur perubahan terhadap satu variabel. Gradien menunjukkan arah kenaikan tercepat, Hessian menguji titik stasioner, dan pengali Lagrange digunakan untuk optimasi dengan kendala. Integral lipat menjumlahkan nilai pada daerah dua atau tiga dimensi.

$$
\nabla f=(f_x,f_y);\quad D_{\mathbf u}f=\nabla f\cdot\mathbf u;\quad \iint_D f(x,y)\,dA.
$$

#### 7.2 Penyelesaian Masalah/Soal Menggunakan EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y,z,h,n,k,a,b,c,t,r,klp,klq);
```

##### 7.2.a Definisi dan visualisasi

Soal: Definisikan lima fungsi dua variabel, tentukan domain, nilai di beberapa titik, grafik 3D dan kontur. Butir a.1: Paraboloid, z=x^2+y^2.

```text
>function klmulti1(x,y) := x^2+y^2
>klmulti1(0,0), klmulti1(1,2), klmulti1(-1,1)
```

```text
0
5
2
```

```text
>plot3d("x^2+y^2",-2,2,-2,2,>hue):
```

![Gambar 98](../images/EMT4Kalkulus_fixed_Latihan-098.png)

*Gambar 98*

```text
>plot2d("x^2+y^2",r=2,level=0:1:8,n=100):
```

![Gambar 99](../images/EMT4Kalkulus_fixed_Latihan-099.png)

*Gambar 99*

Penjelasan hasil: Domain R^2. Minimum 0 di asal, kontur lingkaran. Butir a.2: Pelana, z=x^2-y^2.

```text
>function klmulti2(x,y) := x^2-y^2
>klmulti2(0,0), klmulti2(1,2), klmulti2(-1,1)
```

```text
0
-3
0
```

```text
>plot3d("x^2-y^2",-2,2,-2,2,>hue):
```

![Gambar 100](../images/EMT4Kalkulus_fixed_Latihan-100.png)

*Gambar 100*

```text
>plot2d("x^2-y^2",r=2,level=-8:1:8,n=100):
```

![Gambar 101](../images/EMT4Kalkulus_fixed_Latihan-101.png)

*Gambar 101*

Penjelasan hasil: Domain R^2. Naik searah x dan turun searah y; kontur hiperbola. Butir a.3: Eksponensial, z=exp(-(x^2+y^2)).

```text
>function klmulti3(x,y) := exp(-(x^2+y^2))
>klmulti3(0,0), klmulti3(1,2), klmulti3(-1,1)
```

```text
1
0.00673794699909
0.135335283237
```

```text
>plot3d("exp(-(x^2+y^2))",-2,2,-2,2,>hue):
```

![Gambar 102](../images/EMT4Kalkulus_fixed_Latihan-102.png)

*Gambar 102*

```text
>plot2d("exp(-(x^2+y^2))",r=2,level=0.1:0.1:0.9,n=100):
```

![Gambar 103](../images/EMT4Kalkulus_fixed_Latihan-103.png)

*Gambar 103*

Penjelasan hasil: Domain R^2. Maksimum 1 di asal, turun radial menuju nol. Butir a.4: Trigonometri, z=sin(x)\*cos(y).

```text
>function klmulti4(x,y) := sin(x)*cos(y)
>klmulti4(0,0), klmulti4(1,2), klmulti4(-1,1)
```

```text
0
-0.350175488374
-0.454648713413
```

```text
>plot3d("sin(x)*cos(y)",-2,2,-2,2,>hue):
```

![Gambar 104](../images/EMT4Kalkulus_fixed_Latihan-104.png)

*Gambar 104*

```text
>plot2d("sin(x)*cos(y)",r=2,level=-0.8:0.2:0.8,n=100):
```

![Gambar 105](../images/EMT4Kalkulus_fixed_Latihan-105.png)

*Gambar 105*

Penjelasan hasil: Domain R^2. Bergelombang dan periodik terhadap masing-masing variabel. Butir a.5: Logaritma, z=log(1+x^2+y^2).

```text
>function klmulti5(x,y) := log(1+x^2+y^2)
>klmulti5(0,0), klmulti5(1,2), klmulti5(-1,1)
```

```text
0
1.79175946923
1.09861228867
```

```text
>plot3d("log(1+x^2+y^2)",-2,2,-2,2,>hue):
```

![Gambar 106](../images/EMT4Kalkulus_fixed_Latihan-106.png)

*Gambar 106*

```text
>plot2d("log(1+x^2+y^2)",r=2,level=0:0.25:2,n=100):
```

![Gambar 107](../images/EMT4Kalkulus_fixed_Latihan-107.png)

*Gambar 107*

Penjelasan hasil: Domain R^2. Minimum 0 di asal; meningkat radial lebih lambat.

##### 7.2.b Limit dua variabel

Soal: Selidiki limit xy/(x^2+y^2) di (0,0) dengan beberapa lintasan; gambar permukaan.

```text
>&limit(subst(0,y,x*y/(x^2+y^2)),x,0)
```

```text
                                  0
```

```text
>&limit(ratsimp(subst(x,y,x*y/(x^2+y^2))),x,0)
```

```text
                                  1
                                  -
                                  2
```

```text
>&limit(ratsimp(subst(-x,y,x*y/(x^2+y^2))),x,0)
```

```text
                                   1
                                 - -
                                   2
```

```text
>klx=linspace(-1,1,99); kly=klx'; plot3d(klx,kly,klx*kly/(klx^2+kly^2+1e-12),>hue):
```

![Gambar 108](../images/EMT4Kalkulus_fixed_Latihan-108.png)

*Gambar 108*

Penjelasan hasil: Lintasan y=0, y=x, y=-x menghasilkan 0, 1/2, -1/2. Limit tidak ada. Grafik menggunakan regularisasi 10^(-12) agar penyebut tidak nol; titik asal tetap tidak terdefinisi pada fungsi asli.

##### 7.2.c Turunan parsial

Soal: Untuk f=x^3\*y+2\*x\*y^2+exp(x), hitung enam turunan parsial dan nilai di (1,2).

```text
>&klp:[diff(x^3*y+2*x*y^2+exp(x),x),diff(x^3*y+2*x*y^2+exp(x),y),diff(x^3*y+2*x*y^2+exp(x),x,2),diff(x^3*y+2*x*y^2+exp(x),y,2),diff(diff(x^3*y+2*x*y^2+exp(x),x),y),diff(diff(x^3*y+2*x*y^2+exp(x),y),x)]
```

```text
           x      2        2   3           x
         [E  + 3 x  y + 2 y , x  + 4 x y, E  + 6 x y, 4 x, 
                                                  2           2
                                               3 x  + 4 y, 3 x  + 4 y]
```

```text
>&at(klp,[x=1,y=2])
```

```text
                    [14 + E, 9, 12 + E, 4, 11, 11]
```

```text
>&float(at(klp,[x=1,y=2]))
```

```text
         [16.71828182845904, 9.0, 14.71828182845904, 4.0, 11.0, 11.0]
```

```text
>&ratsimp(klp[5]-klp[6])
```

```text
                                  0
```

Penjelasan hasil: f\_x=3\*x^2\*y+2\*y^2+exp(x), f\_y=x^3+4\*x\*y, f\_xx=6\*x\*y+exp(x), f\_yy=4\*x, f\_xy=f\_yx=3\*x^2+4\*y. Di (1,2): \[14+e,9,12+e,4,11,11\].

##### 7.2.d Gradien dan turunan berarah

Soal: f=x^2+3\*y^2 di (1,2), arah (3,4). Tentukan gradien, turunan berarah, arah kenaikan maksimum dan gambar kontur.

```text
>&at([diff(x^2+3*y^2,x),diff(x^2+3*y^2,y)],[x=1,y=2])
```

```text
                               [2, 12]
```

```text
>klgrad=[2,12]; klunit=[3,4]/5; sum(klgrad*klunit), norm(klgrad), klgrad/norm(klgrad)
```

```text
10.8
12.1655250606
[0.164399,  0.986394]
```

```text
>plot2d("x^2+3*y^2",r=4,level=2:2:40,n=100); plot2d([1,1.2],[2,3.2],color=red,thickness=3,>add); plot2d([1,1.2],[2,3.2],>points,>add):
```

![Gambar 109](../images/EMT4Kalkulus_fixed_Latihan-109.png)

*Gambar 109*

Penjelasan hasil: Gradien (2,12), turunan berarah 54/5=10.8, laju maksimum sqrt(148), arah unit (2,12)/sqrt(148). Garis merah dari (1,2) menunjukkan arah gradien dengan skala 0.1.

##### 7.2.e Bidang singgung

Soal: Permukaan z=x^2+y^2 di P(1,2,5). Tentukan bidang singgung dan gambar bersama permukaan.

```text
>&5+at(diff(x^2+y^2,x),[x=1,y=2])*(x-1)+at(diff(x^2+y^2,y),[x=1,y=2])*(y-2)
```

```text
                    5 + 2 (- 1 + x) + 4 (- 2 + y)
```

```text
>function klplaneplot() ...
$ klx=linspace(0,2,50); kly=linspace(1,3,50)';
$ plot3d(klx,kly,2*klx+4*kly-5,<scale,<frame,>hue,color=orange);
$ klhold=holding(1);
$ plot3d(klx,kly,klx^2+kly^2,<scale,<frame,>hue);
$ holding(klhold);
$endfunction
>framedplot("klplaneplot",[0,2,1,3,-1,13],angle=-45°):
```

![Gambar 110](../images/EMT4Kalkulus_fixed_Latihan-110.png)

*Gambar 110*

Penjelasan hasil: Bidang z=2\*x+4\*y-5. Selisih permukaan dan bidang adalah (x-1)^2+(y-2)^2, nol tepat di titik singgung.

##### 7.2.f Ekstrem dua variabel

Soal: f=x^2+2\*y^2-4\*x-8\*y+10. Tentukan titik stasioner dan jenis dengan Hessian, gambar permukaan dan kontur.

```text
>&solve([2*x-4=0,4*y-8=0],[x,y])
```

```text
                           [[x = 2, y = 2]]
```

```text
>&matrix([2,0],[0,4])
```

```text
                               [ 2  0 ]
                               [      ]
                               [ 0  4 ]
```

```text
>det([2,0;0,4]), 2^2+2*2^2-4*2-8*2+10
```

```text
8
-2
```

```text
>plot3d("x^2+2*y^2-4*x-8*y+10",-1,5,-1,5,>hue):
```

![Gambar 111](../images/EMT4Kalkulus_fixed_Latihan-111.png)

*Gambar 111*

```text
>plot2d("x^2+2*y^2-4*x-8*y+10",a=-1,b=5,c=-1,d=5,level=-1:2:20,n=100); plot2d(2,2,>points,>add):
```

![Gambar 112](../images/EMT4Kalkulus_fixed_Latihan-112.png)

*Gambar 112*

Penjelasan hasil: Titik (2,2), Hessian positif definit (determinan 8 dan f\_xx=2). Minimum global -2; tidak ada maksimum pada R^2.

##### 7.2.g Optimasi dengan kendala

Soal: Maksimum dan minimum xy dengan x^2+y^2=16; gunakan Lagrange.

```text
>&solve([y=2*a*x,x=2*a*y,x^2+y^2=16],[x,y,a])
```

```text
                3/2       3/2      1
         [[x = 2   , y = 2   , a = -], 
                                   2
        3/2         3/2      1         3/2         3/2        1
[x = - 2   , y = - 2   , a = -], [x = 2   , y = - 2   , a = - -], 
                             2                                2
        3/2       3/2        1
[x = - 2   , y = 2   , a = - -]]
                             2
```

```text
>klc=2*sqrt(2); klc^2, -klc^2
```

```text
8
-8
```

```text
>plot2d("x*y",r=5,level=-8:2:8,n=100); plot2d("x^2+y^2",level=16,>add); plot2d([klc,-klc,klc,-klc],[klc,-klc,-klc,klc],>points,>add):
```

![Gambar 113](../images/EMT4Kalkulus_fixed_Latihan-113.png)

*Gambar 113*

Penjelasan hasil: Maksimum 8 di (2sqrt(2),2sqrt(2)) dan (-2sqrt(2),-2sqrt(2)); minimum -8 di dua titik dengan tanda berlawanan. Lingkaran kendala kompak menjamin ekstrem global.

##### 7.2.h Integral lipat dua

Soal: Hitung integral x+y pada persegi panjang 0\<=x\<=2,0\<=y\<=3 dan pada segitiga 0\<=x\<=1,0\<=y\<=1-x; numerik dan eksak, gambar daerah.

```text
>&integrate(integrate(x+y,y,0,3),x,0,2)
```

```text
                                  15
```

```text
>&integrate(integrate(x+y,y,0,1-x),x,0,1)
```

```text
                                  1
                                  -
                                  3
```

```text
>kln=200; klu=((1:kln)-0.5)/kln; klv=klu'; klrect=2*klu+3*klv; 6*sum(sum(klrect)')/kln^2
```

```text
15
```

```text
>kltri=(klu+(1-klu)*klv)*(1-klu); sum(sum(kltri)')/kln^2
```

```text
0.333334375
```

```text
>plot2d([0,2,2,0,0],[0,0,3,3,0],>filled,r=4):
```

![Gambar 114](../images/EMT4Kalkulus_fixed_Latihan-114.png)

*Gambar 114*

```text
>plot2d([0,1,0,0],[0,0,1,0],>filled,r=1.2):
```

![Gambar 115](../images/EMT4Kalkulus_fixed_Latihan-115.png)

*Gambar 115*

Penjelasan hasil: Persegi panjang: 15. Segitiga: 1/3. Jumlah titik tengah memakai pemetaan (x,y)=(u,(1-u)\*v) dengan Jacobian 1-u untuk segitiga.

##### 7.2.i Integral lipat tiga

Soal: Hitung integral x+y+z dengan x dari 0 ke 1, y dari 0 ke 2, z dari 0 ke 3 secara simbolik dan numerik.

```text
>&integrate(integrate(integrate(x+y+z,z,0,3),y,0,2),x,0,1)
```

```text
                                  18
```

```text
>kln=50; klu=((1:kln)-0.5)/kln; klxy=klu+2*klu'; klvol=0; for klz=3*klu; klvol=klvol+sum(sum(klxy+klz)'); end; 6*klvol/kln^3
```

```text
18
```

Penjelasan hasil: Nilai integral 18; volume balok 6 dan nilai rata-rata integran 3.

##### 7.2.j Volume dengan integral lipat dua

Soal: Volume di bawah z=9-x^2-y^2 dan di atas cakram x^2+y^2\<=9; gunakan polar dan plot 3D.

```text
>&integrate(integrate((9-r^2)*r,r,0,3),t,0,2*%pi)
```

```text
                                81 pi
                                -----
                                  2
```

```text
>2*pi*integrate("(9-x^2)*x",0,3)
```

```text
127.23450247
```

```text
>klrad=linspace(0,3,100); klth=linspace(0,2*pi,120)'; plot3d(klrad*cos(klth),klrad*sin(klth),9-klrad^2+0*klth,>hue):
```

![Gambar 116](../images/EMT4Kalkulus_fixed_Latihan-116.png)

*Gambar 116*

Penjelasan hasil: Jacobian polar r; volume 81\*pi/2 atau sekitar 127.235 satuan kubik. Permukaan paraboloid terbalik berpotongan dengan bidang xy pada lingkaran radius 3.

#### 7.3 Penjelasan Hasil Penyelesaian

Analisis multivariabel memerlukan pemeriksaan lintasan limit, turunan parsial, Hessian atau kendala, serta batas integrasi yang sesuai. Visualisasi permukaan dan kontur membantu memahami hasil, namun keputusan matematis didasarkan pada perhitungan dan pembuktian.

## 19 Referensi dan Catatan Pelaksanaan

Rujukan konsep umum: materi kalkulus standar; dokumentasi resmi Euler Math Toolbox (<https://eumat.sourceforge.net/>), terutama tutorial sintaks, Maxima, grafik 2D/3D, dan metode numerik. Buku kalkulus dari Google Drive dosen tidak tersedia, sehingga soal dan uraian ini tidak diklaim sebagai kutipan dari buku tersebut. Perintah telah diperiksa secara statis; hasil dan gambar perlu digenerasi melalui EMT.

```text
>maximamode off
```

```text
Maxima mode is off
```
