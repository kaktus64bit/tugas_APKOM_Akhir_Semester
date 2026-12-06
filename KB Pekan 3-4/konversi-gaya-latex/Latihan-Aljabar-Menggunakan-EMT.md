<h1 align="center">Latihan Aljabar Menggunakan EMT</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

Sumber soal: AlgebraExcercises.pdf. Empat subtopik, masing-masing lima soal. Jalankan perintah untuk menghasilkan jawaban simbolik dan grafik.

## Subtopik 1: Menyederhanakan Bentuk Aljabar

Latihan R.2 (Nomor 46-50)

Uraian materi: Pangkat dengan basis yang sama dijumlahkan ketika dikalikan dan dikurangkan ketika dibagi. Pangkat negatif menyatakan kebalikan. Variabel yang berada dalam penyebut harus tidak nol.

### 1. Soal (Nomor 46):

$$
(4n^{-1})^2(2n^3)^3
$$

```text
>$ratsimp((4*n^(-1))^2*(2*n^3)^3)
```

```text
                                     7
                                128 n
```

**Penjelasan:** Koefisien menjadi 16 kali 8, sedangkan pangkat n menjadi -2 + 9 = 7.

### 2. Soal (Nomor 47):

$$
\left(\frac{2x^{-3}y^7}{z^{-1}}\right)^3
$$

```text
>$ratsimp((2*x^(-3)*y^7/z^(-1))^3)
```

```text
                                  21  3
                               8 y   z
                               --------
                                   9
                                  x
```

**Penjelasan:** Pembagian dengan z berpangkat -1 setara dengan perkalian dengan z. Seluruh pangkat kemudian dikalikan 3.

### 3. Soal (Nomor 48):

$$
\left(\frac{3x^5y^{-8}}{z^{-2}}\right)^4
$$

```text
>$ratsimp((3*x^5*y^(-8)/z^(-2))^4)
```

```text
                                  20  8
                              81 x   z
                              ---------
                                  32
                                 y
```

**Penjelasan:** Pangkat 4 diterapkan pada koefisien dan semua variabel; pangkat negatif y dipindahkan ke penyebut.

### 4. Soal (Nomor 49):

$$
\left(\frac{24a^{10}b^{-8}c^7}{12a^6b^{-3}c^5}\right)^{-5}
$$

```text
>$ratsimp((24*a^10*b^(-8)*c^7/(12*a^6*b^(-3)*c^5))^(-5))
```

```text
                                  25
                                 b
                              ----------
                                  20  10
                              32 a   c
```

**Penjelasan:** Pecahan dalam kurung disederhanakan menjadi 2 kali a pangkat 4, b pangkat -5, dan c pangkat 2. Pangkat -5 membalik pecahan.

### 5. Soal (Nomor 50):

$$
\left(\frac{125p^{12}q^{-14}r^{22}}{25p^8q^6r^{-15}}\right)^{-4}
$$

```text
>$ratsimp((125*p^12*q^(-14)*r^22/(25*p^8*q^6*r^(-15)))^(-4))
```

```text
                                  80
                                 q
                             ------------
                                  16  148
                             625 p   r
```

**Penjelasan:** Koefisien dalam kurung menjadi 5 dan pangkat p, q, r masing-masing 4, -20, 37. Pangkat -4 menghasilkan bentuk akhir.

### Grafik Soal 5

Gambarkan grafik fungsi berikut. Untuk grafik 2D, tetapkan p = 1 dan r = 1, dengan q sebagai variabel bebas (x pada EMT).

$$
f(q)=\frac{q^{80}}{625},\quad p=r=1
$$

```text
>plot2d("x^80/625",0.8,1.05); insimg(20);
```

![Gambar 1](images/aljabar-01.png)

*Gambar 1*

**Penjelasan grafik:** Pada interval positif yang ditampilkan, grafik meningkat dan semakin curam ketika q bertambah. Bentuk awal mensyaratkan q tidak nol.

## Subtopik 2: Menjabarkan Polinomial

Latihan R.3 (Nomor 20-24)

Uraian materi: Penjabaran polinomial menggunakan sifat distributif: setiap suku pada faktor pertama dikalikan dengan setiap suku pada faktor kedua, kemudian suku sejenis dijumlahkan.

### 1. Soal (Nomor 20):

$$
(z+4)(z-2)
$$

```text
>$expand((z+4)*(z-2))
```

```text
                              2
                             z  + 2 z - 8
```

**Penjelasan:** Suku linear -2z dan 4z dijumlahkan menjadi 2z, dengan konstanta -8.

### 2. Soal (Nomor 21):

$$
(x+6)(x+3)
$$

```text
>$expand((x+6)*(x+3))
```

```text
                             2
                            x  + 9 x + 18
```

**Penjelasan:** Suku linear 3x dan 6x dijumlahkan menjadi 9x, dengan konstanta 18.

### 3. Soal (Nomor 22):

$$
(a-8)(a-1)
$$

```text
>$expand((a-8)*(a-1))
```

```text
                              2
                             a  - 9 a + 8
```

**Penjelasan:** Suku linear -a dan -8a menjadi -9a, dengan konstanta 8.

### 4. Soal (Nomor 23):

$$
(2a+3)(a+5)
$$

```text
>$expand((2*a+3)*(a+5))
```

```text
                              2
                           2 a  + 13 a + 15
```

**Penjelasan:** Perkalian menghasilkan 2a kuadrat, 10a, 3a dan 15; suku linear menjadi 13a.

### 5. Soal (Nomor 24):

$$
(3b+1)(b-2)
$$

```text
>$expand((3*b+1)*(b-2))
```

```text
                               2
                            3 b  - 5 b - 2
```

**Penjelasan:** Perkalian menghasilkan 3b kuadrat, -6b, b dan -2; suku linear menjadi -5b.

### Grafik Soal 5

Gambarkan grafik fungsi berikut. Variabel b diganti dengan x dalam perintah plot2d.

$$
f(b)=(3b+1)(b-2)=3b^2-5b-2
$$

```text
>plot2d("3*x^2-5*x-2",-2,4); insimg(20);
```

![Gambar 2](images/aljabar-02.png)

*Gambar 2*

**Penjelasan grafik:** Grafik adalah parabola terbuka ke atas. Grafik memotong sumbu horizontal pada b = -1/3 dan b = 2. Bentuk awal dan bentuk hasil penjabaran memiliki grafik yang sama.

## Subtopik 3: Pemfaktoran

Latihan R.4 (Nomor 47-51)

Uraian materi: Pemfaktoran mengubah bentuk jumlah atau selisih menjadi perkalian faktor. Selisih dua kuadrat dapat ditulis sebagai hasil kali jumlah dan selisih kedua bentuk. Faktor persekutuan dikeluarkan terlebih dahulu.

### 1. Soal (Nomor 47):

$$
z^2-81
$$

```text
>$factor(z^2-81)
```

```text
                           (z - 9) (z + 9)
```

**Penjelasan:** Karena 81 adalah kuadrat dari 9, digunakan rumus selisih dua kuadrat.

### 2. Soal (Nomor 48):

$$
m^2-4
$$

```text
>$factor(m^2-4)
```

```text
                           (m - 2) (m + 2)
```

**Penjelasan:** Karena 4 adalah kuadrat dari 2, faktor yang diperoleh adalah m dikurangi 2 dan m ditambah 2.

### 3. Soal (Nomor 49):

$$
16x^2-9
$$

```text
>$factor(16*x^2-9)
```

```text
                         (4 x - 3) (4 x + 3)
```

**Penjelasan:** Kedua suku adalah kuadrat dari 4x dan 3.

### 4. Soal (Nomor 50):

$$
4z^2-81
$$

```text
>$factor(4*z^2-81)
```

```text
                         (2 z - 9) (2 z + 9)
```

**Penjelasan:** Kedua suku adalah kuadrat dari 2z dan 9.

### 5. Soal (Nomor 51):

$$
6x^2-6y^2
$$

```text
>$factor(6*x^2-6*y^2)
```

```text
                         - 6 (y - x) (y + x)
```

**Penjelasan:** Faktor persekutuan 6 dikeluarkan, kemudian selisih x kuadrat dan y kuadrat difaktorkan.

### Grafik Soal 5

Gambarkan grafik fungsi berikut. Untuk grafik 2D, tetapkan y = 1 sehingga bentuk menjadi fungsi satu variabel x.

$$
f(x)=6(x^2-1),\quad y=1
$$

```text
>plot2d("6*x^2-6",-3,3); insimg(20);
```

![Gambar 3](images/aljabar-03.png)

*Gambar 3*

**Penjelasan grafik:** Grafik berbentuk parabola terbuka ke atas, memotong sumbu horizontal di x = -1 dan x = 1, serta memiliki titik minimum (0,-6). Kedua akar berasal dari faktor x-1 dan x+1.

## Subtopik 4: Menyelesaikan Persamaan Kuadrat

Latihan R.5 (Nomor 35-39)

Uraian materi: Persamaan kuadrat memiliki bentuk umum a\*x^2 + b\*x + c = 0 dengan a tidak nol. Jika dapat difaktorkan, sifat perkalian nol menentukan akar-akar persamaan. Akar kembar terjadi apabila kedua faktor linear sama.

### 1. Soal (Nomor 35):

$$
x^2+3x-28=0
$$

```text
>$solve(x^2+3*x-28=0,x)
```

```text
                           [x = 4, x = - 7]
```

**Penjelasan:** Faktornya adalah (x+7) dan (x-4), sehingga terdapat dua akar berbeda.

### 2. Soal (Nomor 36):

$$
y^2-4y-45=0
$$

```text
>$solve(y^2-4*y-45=0,y)
```

```text
                           [y = 9, y = - 5]
```

**Penjelasan:** Faktornya adalah (y-9) dan (y+5), sehingga terdapat dua akar berbeda.

### 3. Soal (Nomor 37):

$$
x^2+5x=0
$$

```text
>$solve(x^2+5*x=0,x)
```

```text
                           [x = - 5, x = 0]
```

**Penjelasan:** Faktor x dikeluarkan sehingga salah satu akar adalah nol dan akar lain adalah -5.

### 4. Soal (Nomor 38):

$$
t^2+6t=0
$$

```text
>$solve(t^2+6*t=0,t)
```

```text
                           [t = - 6, t = 0]
```

**Penjelasan:** Faktor t dikeluarkan sehingga akar-akarnya adalah nol dan -6.

### 5. Soal (Nomor 39):

$$
y^2+6y+9=0
$$

```text
>$solve(y^2+6*y+9=0,y)
```

```text
                              [y = - 3]
```

**Penjelasan:** Persamaan merupakan kuadrat sempurna (y+3)^2 = 0, sehingga terdapat akar kembar y = -3.

### Grafik Soal 5

Gambarkan grafik fungsi berikut. Variabel y diganti dengan x dalam perintah plot2d; sumbu horizontal x mewakili y pada soal.

$$
f(y)=y^2+6y+9=(y+3)^2
$$

```text
>plot2d("x^2+6*x+9",-7,1); insimg(20);
```

![Gambar 4](images/aljabar-04.png)

*Gambar 4*

**Penjelasan grafik:** Grafik berbentuk parabola terbuka ke atas dengan titik puncak (-3,0). Grafik hanya menyinggung sumbu horizontal pada y = -3, sesuai dengan akar kembar persamaan.
