<h1 align="center">Visualisasi dan Perhitungan Geometri dengan EMT</h1>

<p align="center">
Nama: Hanifa Arya Nurdiansyah<br>
NIM: 25030630087<br>
Kelas: Matematika F
</p>

Catatan perbaikan: jalankan dari awal secara berurutan. Perintah simbolik memakai & agar tidak memerlukan LaTeX untuk hasil perhitungan. Gambar hasil lama tidak disertakan karena file PNG pendamping tidak tersedia; jalankan kembali perintah plot untuk membuat gambar baru.

```text
>maximamode off
```

```text
Maxima mode is off
```

Euler menyediakan beberapa fungsi untuk melakukan visualisasi dan perhitungan geometri, baik secara numerik maupun analitik (seperti biasanya tentunya, menggunakan Maxima). Fungsi-fungsi untuk visualisasi dan perhitungan geometri tersebut disimpan di dalam file program "geometry.e", sehingga file tersebut harus dipanggil sebelum menggunakan fungsi-fungsi atau perintah-perintah untuk geometri.

```text
>load geometry
```

```text
Numerical and symbolic geometry.
```

## 1 Fungsi-fungsi Geometri

Fungsi-fungsi untuk Menggambar Objek Geometri:

defaultd:=textheight()\*1.5: nilai asli untuk parameter d

setPlotrange(x1,x2,y1,y2): menentukan rentang x dan y pada bidang koordinat

setPlotRange(r): pusat bidang koordinat (0,0) dan batas-batas sumbu-x dan y adalah -r sd r

plotPoint (P, "P"): menggambar titik P dan diberi label "P"

plotSegment (A,B, "AB", d): menggambar ruas garis AB, diberi label "AB" sejauh d

plotLine (g, "g", d): menggambar garis g diberi label "g" sejauh d

plotCircle (c,"c",v,d): Menggambar lingkaran c dan diberi label "c"

plotLabel (label, P, V, d): menuliskan label pada posisi P

Fungsi-fungsi Geometri Analitik (numerik maupun simbolik):

turn(v, phi): memutar vektor v sejauh phi

turnLeft(v):   memutar vektor v ke kiri

turnRight(v):  memutar vektor v ke kanan

normalize(v): normal vektor v

crossProduct(v, w): hasil kali silang vektor v dan w.

lineThrough(A, B): garis melalui A dan B, hasilnya \[a,b,c\] sdh. ax+by=c.

lineWithDirection(A,v): garis melalui A searah vektor v

getLineDirection(g): vektor arah (gradien) garis g

getNormal(g): vektor normal (tegak lurus) garis g

getPointOnLine(g):  titik pada garis g

perpendicular(A, g):  garis melalui A tegak lurus garis g

parallel (A, g):  garis melalui A sejajar garis g

lineIntersection(g, h):  titik potong garis g dan h

projectToLine(A, g):   proyeksi titik A pada garis g

distance(A, B):  jarak titik A dan B

distanceSquared(A, B):  kuadrat jarak A dan B

quadrance(A, B): kuadrat jarak A dan B

areaTriangle(A, B, C):  luas segitiga ABC

computeAngle(A, B, C):   besar sudut \<ABC

angleBisector(A, B, C): garis bagi sudut \<ABC

circleWithCenter (A, r): lingkaran dengan pusat A dan jari-jari r

getCircleCenter(c):  pusat lingkaran c

getCircleRadius(c):  jari-jari lingkaran c

circleThrough(A,B,C):  lingkaran melalui A, B, C

middlePerpendicular(A, B): titik tengah AB

lineCircleIntersections(g, c): titik potong garis g dan lingkaran c

circleCircleIntersections (c1, c2):  titik potong lingkaran c1 dan c2

planeThrough(A, B, C):  bidang melalui titik A, B, C

Fungsi-fungsi Khusus Untuk Geometri Simbolik:

getLineEquation (g,x,y): persamaan garis g dinyatakan dalam x dan y

getHesseForm (g,x,y,A): bentuk Hesse garis g dinyatakan dalam x dan y dengan titik A pada

sisi positif (kanan/atas) garis

quad(A,B): kuadrat jarak AB

spread(a,b,c): Spread segitiga dengan panjang sisi-sisi a,b,c, yakni sin(alpha)^2 dengan

alpha sudut yang menghadap sisi a.

crosslaw(a,b,c,sa): persamaan 3 quads dan 1 spread pada segitiga dengan panjang sisi a, b, c.

triplespread(sa,sb,sc): persamaan 3 spread sa,sb,sc yang membentuk suatu segitiga

doublespread(sa): Spread sudut rangkap Spread 2\*phi, dengan sa=sin(phi)^2 spread a.

## 2 Contoh 1: Luas, Lingkaran Luar, Lingkaran Dalam Segitiga

Untuk menggambar objek-objek geometri, langkah pertama adalah menentukan rentang sumbu-sumbu koordinat. Semua objek geometri akan digambar pada satu bidang koordinat, sampai didefinisikan bidang koordinat yang baru.

```text
>setPlotRange(-0.5,2.5,-0.5,2.5); // mendefinisikan bidang koordinat baru 
```

Sekarang tentukan tiga titik dan gambarkan ketiganya.

```text
>A=[1,0]; plotPoint(A,"A"); // definisi dan gambar tiga titik
>B=[0,1]; plotPoint(B,"B");
>C=[2,2]; plotPoint(C,"C");
```

Kemudian gambarkan tiga ruas garis.

```text
>plotSegment(A,B,"c"); // c=AB
>plotSegment(B,C,"a"); // a=BC
>plotSegment(A,C,"b"); // b=AC
```

Fungsi geometri mencakup fungsi untuk membentuk garis dan lingkaran. Garis dinyatakan dalam format \[a,b,c\], yang merepresentasikan persamaan ax+by=c.

```text
>lineThrough(B,C) // garis yang melalui B dan C
```

```text
[-1,  2,  2]
```

Hitung garis yang melalui A dan tegak lurus BC.

```text
>h=perpendicular(A,lineThrough(B,C)); // garis h tegak lurus BC melalui A
```

Tentukan titik potongnya dengan BC.

```text
>D=lineIntersection(h,lineThrough(B,C)); // D adalah titik potong h dan BC
```

Gambarkan hasilnya.

```text
>plotPoint(D,value=1); // koordinat D ditampilkan
>aspect(1); plotSegment(A,D): // tampilkan semua gambar hasil plot...()
```

![Gambar 1](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-001.png)

*Gambar 1*

Hitung luas ABC:

$$
L_{\triangle ABC}= \frac{1}{2}AD.BC.
$$

```text
>norm(A-D)*norm(B-C)/2 // AD=norm(A-D), BC=norm(B-C)
```

```text
1.5
```

Bandingkan dengan rumus determinan.

```text
>areaTriangle(A,B,C) // hitung luas segitiga langusng dengan fungsi
```

```text
1.5
```

Cara lain menghitung luas segitiga ABC:

```text
>distance(A,D)*distance(B,C)/2
```

```text
1.5
```

Besar sudut di C.

```text
>degprint(computeAngle(B,C,A))
```

```text
36°52'11.63''
```

Sekarang tentukan lingkaran luar segitiga.

```text
>c=circleThrough(A,B,C); // lingkaran luar segitiga ABC
>R=getCircleRadius(c); // jari2 lingkaran luar 
>O=getCircleCenter(c); // titik pusat lingkaran c 
>plotPoint(O,"O"); // gambar titik "O"
>plotCircle(c,"Lingkaran luar segitiga ABC"):
```

![Gambar 2](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-002.png)

*Gambar 2*

Tampilkan koordinat titik pusat dan jari-jari lingkaran luar.

```text
>O, R
```

```text
[1.16667,  1.16667]
1.17851130198
```

Sekarang akan digambar lingkaran dalam segitiga ABC. Titik pusat lingkaran dalam adalah titik potong garis-garis bagi sudut.

```text
>l=angleBisector(A,C,B); // garis bagi <ACB
>g=angleBisector(C,A,B); // garis bagi <CAB
>P=lineIntersection(l,g) // titik potong kedua garis bagi sudut
```

```text
[0.86038,  0.86038]
```

Tambahkan semua objek ke gambar.

```text
>color(5); plotLine(l); plotLine(g); color(1); // gambar kedua garis bagi sudut
>plotPoint(P,"P"); // gambar titik potongnya
>r=norm(P-projectToLine(P,lineThrough(A,B))) // jari-jari lingkaran dalam
```

```text
0.509653732104
```

```text
>plotCircle(circleWithCenter(P,r),"Lingkaran dalam segitiga ABC"): // gambar lingkaran dalam
```

![Gambar 3](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-003.png)

*Gambar 3*

### Latihan

1\. Tentukan ketiga titik singgung lingkaran dalam dengan sisi-sisi segitiga ABC.

2\. Gambar segitiga dengan titik-titik sudut ketiga titik singgung tersebut. Merupakan segitiga apakah itu?

3\. Hitung luas segitiga tersebut.

4\. Tunjukkan bahwa garis bagi sudut yang ketiga juga melalui titik pusat lingkaran dalam.

5\. Gambar jari-jari lingkaran dalam.

6\. Hitung luas lingkaran luar dan luas lingkaran dalam segitiga ABC. Adakah hubungan antara luas kedua lingkaran tersebut dengan luas segitiga ABC?

## 3 Contoh 2: Geometri Simbolik

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(A,B,C,c,h,Q,cc,r,P,l,a1,a2,b1,b2,x,y,x1,x2,y1,y2);
```

Kita dapat melakukan perhitungan geometri eksak dan simbolik menggunakan Maxima.

File geometry.e menyediakan fungsi-fungsi yang sama (dan lebih banyak lagi) dalam Maxima. Kini kita dapat melakukan perhitungan simbolik.

```text
>A &= [1,0]; B &= [0,1]; C &= [2,2]; // menentukan tiga titik A, B, C
```

Fungsi garis dan lingkaran bekerja seperti fungsi Euler, tetapi mendukung perhitungan simbolik.

```text
>c &= lineThrough(B,C) // c=BC
```

```text
                             [- 1, 2, 2]
```

Kita dapat memperoleh persamaan garis dengan mudah.

```text
>&getLineEquation(c,x,y), &solve(%,y) | expand // persamaan garis c
```

```text
                             2 y - x = 2

                                  x
                             [y = - + 1]
                                  2
```

```text
>&getLineEquation(lineThrough([x1,y1],[x2,y2]),x,y), &solve(%,y) // persamaan garis melalui(x1, y1) dan (x2, y2)
```

```text
        x (y1 - y2) + (x2 - x1) y = x1 (y1 - y2) + (x2 - x1) y1

                       - (x1 - x) y2 - (x - x2) y1
                  [y = ---------------------------]
                                 x2 - x1
```

```text
>&getLineEquation(lineThrough(A,[x1,y1]),x,y) // persamaan garis melalui A dan (x1, y1)
```

```text
                       (x1 - 1) y - x y1 = - y1
```

```text
>h &= perpendicular(A,lineThrough(B,C)) // h melalui A tegak lurus BC
```

```text
                              [2, 1, 2]
```

```text
>Q &= lineIntersection(c,h) // Q titik potong garis c=BC dan h
```

```text
                                 2  6
                                [-, -]
                                 5  5
```

```text
>&projectToLine(A,lineThrough(B,C)) // proyeksi A pada BC
```

```text
                                 2  6
                                [-, -]
                                 5  5
```

```text
>&distance(A,Q) // jarak AQ
```

```text
                                  3
                               -------
                               sqrt(5)
```

```text
>cc &= circleThrough(A,B,C); &cc // (titik pusat dan jari-jari) lingkaran melalui A, B, C
```

```text
                           7  7      5
                          [-, -, ---------]
                           6  6  3 sqrt(2)
```

```text
>r&=getCircleRadius(cc); &r , &float(r) // tampilkan nilai jari-jari
```

```text
                                  5
                              ---------
                              3 sqrt(2)

                          1.178511301977579
```

```text
>&computeAngle(A,C,B) // nilai <ACB
```

```text
                                    4
                               acos(-)
                                    5
```

```text
>&solve(getLineEquation(angleBisector(A,C,B),x,y),y)[1] // persamaan garis bagi <ACB
```

```text
                                y = x
```

```text
>P &= lineIntersection(angleBisector(A,C,B),angleBisector(C,B,A)); &P // titik potong 2 garis bagi sudut
```

```text
               sqrt(2) sqrt(5) + 2  sqrt(2) sqrt(5) + 2
              [-------------------, -------------------]
                        6                    6
```

```text
>P() // hasilnya sama dengan perhitungan sebelumnya
```

```text
[0.86038,  0.86038]
```

### Titik Potong Garis dan Lingkaran

Tentu saja, kita juga dapat menentukan titik potong garis dengan lingkaran serta titik potong dua lingkaran.

```text
>A &:= [1,0]; c=circleWithCenter(A,4);
>B &:= [1,2]; C &:= [2,1]; l=lineThrough(B,C);
>setPlotRange(5); plotCircle(c); plotLine(l);
```

Perpotongan garis dengan lingkaran menghasilkan dua titik dan jumlah titik potong.

```text
>{P1,P2,f}=lineCircleIntersections(l,c);
>P1, P2, f
```

```text
[4.64575,  -1.64575]
[-0.645751,  3.64575]
2
```

```text
>plotPoint(P1); plotPoint(P2):
```

![Gambar 4](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-004.png)

*Gambar 4*

Lakukan hal yang sama dalam Maxima.

```text
>c &= circleWithCenter(A,4) // lingkaran dengan pusat A jari-jari 4
```

```text
                              [1, 0, 4]
```

```text
>l &= lineThrough(B,C) // garis l melalui B dan C
```

```text
                              [1, 1, 3]
```

```text
>&lineCircleIntersections(l,c) | radcan, // titik potong lingkaran c dan garis l
```

```text
        [[sqrt(7) + 2, 1 - sqrt(7)], [2 - sqrt(7), sqrt(7) + 1]]
```

Akan ditunjukkan bahwa sudut-sudut yang menghadap busur yang sama adalah sama besar.

```text
>C=A+normalize([-2,-3])*4; plotPoint(C); plotSegment(P1,C); plotSegment(P2,C);
>degprint(computeAngle(P1,C,P2))
```

```text
69°17'42.68''
```

```text
>C=A+normalize([-4,-3])*4; plotPoint(C); plotSegment(P1,C); plotSegment(P2,C);
>degprint(computeAngle(P1,C,P2))
```

```text
69°17'42.68''
```

```text
>insimg;
```

![Gambar 5](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-005.png)

*Gambar 5*

### Garis Sumbu

Berikut adalah langkah-langkah menggambar garis sumbu ruas garis AB:

1\. Gambar lingkaran dengan pusat A melalui B.

2\. Gambar lingkaran dengan pusat B melalui A.

3\. Tarik garis melalui kedua titik potong kedua lingkaran tersebut. Garis ini merupakan garis sumbu (melalui titik tengah dan tegak lurus) AB.

```text
>A=[2,2]; B=[-1,-2];
>c1=circleWithCenter(A,distance(A,B));
>c2=circleWithCenter(B,distance(A,B));
>{P1,P2,f}=circleCircleIntersections(c1,c2);
>l=lineThrough(P1,P2);
>setPlotRange(5); plotCircle(c1); plotCircle(c2);
>plotPoint(A); plotPoint(B); plotSegment(A,B); plotLine(l):
```

![Gambar 6](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-006.png)

*Gambar 6*

Selanjutnya, lakukan hal yang sama dalam Maxima menggunakan koordinat umum.

```text
>A &= [a1,a2]; B &= [b1,b2];
>c1 &= circleWithCenter(A,distance(A,B));
>c2 &= circleWithCenter(B,distance(A,B));
>P &= circleCircleIntersections(c1,c2); P1 &= P[1]; P2 &= P[2];
```

Persamaan titik potong cukup rumit, tetapi dapat disederhanakan dengan menyelesaikannya terhadap y.

```text
>g &= getLineEquation(lineThrough(P1,P2),x,y);
>&solve(g,y)
```

```text
                                      2     2     2     2
                - (2 b1 - 2 a1) x + b2  + b1  - a2  - a1
           [y = -----------------------------------------]
                               2 b2 - 2 a2
```

Hasil ini memang sama dengan garis sumbu yang dihitung dengan cara yang sama sekali berbeda.

```text
>&solve(getLineEquation(middlePerpendicular(A,B),x,y),y)
```

```text
                                      2     2     2     2
                - (2 b1 - 2 a1) x + b2  + b1  - a2  - a1
           [y = -----------------------------------------]
                               2 b2 - 2 a2
```

```text
>h &=getLineEquation(lineThrough(A,B),x,y);
>&solve(h,y)
```

```text
                       (b2 - a2) x - a1 b2 + a2 b1
                  [y = ---------------------------]
                                 b1 - a1
```

Perhatikan hasil kali gradien garis g dan h adalah:

$$
\frac{-(b_1-a_1)}{(b_2-a_2)}\times \frac{(b_2-a_2)}{(b_1-a_1)} = -1.
$$

Artinya kedua garis tegak lurus.

## 4 Contoh 3: Rumus Heron

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,b,c,d,x,y,u,v,la,sol,ysol,s1,A,B,C,U,h,g);
```

Rumus Heron menyatakan bahwa luas segitiga dengan panjang sisi-sisi a, b dan c adalah:

$$
L = \sqrt{s(s-a)(s-b)(s-c)}\quad \text{ dengan } s=(a+b+c)/2,
$$

atau bisa ditulis dalam bentuk lain:

$$
L = \frac{1}{4}\sqrt{(a+b+c)(b+c-a)(a+c-b)(a+b-c)}
$$

Untuk membuktikan hal ini kita misalkan C(0,0), B(a,0) dan A(x,y), b=AC, c=AB. Luas segitiga ABC adalah

$$
L_{\triangle ABC}=\frac{1}{2}a\times y.
$$

Nilai y didapat dengan menyelesaikan sistem persamaan:

$$
x^2+y^2=b^2, \quad (x-a)^2+y^2=c^2.
$$

```text
>setPlotRange(-1,10,-1,8); plotPoint([0,0], "C(0,0)"); plotPoint([5.5,0], "B(a,0)");  ...
> plotPoint([7.5,6], "A(x,y)");
>plotSegment([0,0],[5.5,0], "a",25); plotSegment([5.5,0],[7.5,6],"c",15);  ...
>plotSegment([0,0],[7.5,6],"b",25); 
>plotSegment([7.5,6],[7.5,0],"t=y",25):
```

![Gambar 7](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-007.png)

*Gambar 7*

```text
>&assume(a>0); sol &= solve([x^2+y^2=b^2,(x-a)^2+y^2=c^2],[x,y])
```

```text
                 2    2    2
              - c  + b  + a
        [[x = --------------, y = 
                   2 a
          4      2  2      2  2    4      2  2    4
  sqrt(- c  + 2 b  c  + 2 a  c  - b  + 2 a  b  - a )
- --------------------------------------------------], 
                         2 a
        2    2    2
     - c  + b  + a
[x = --------------, y = 
          2 a
        4      2  2      2  2    4      2  2    4
sqrt(- c  + 2 b  c  + 2 a  c  - b  + 2 a  b  - a )
--------------------------------------------------]]
                       2 a
```

Ambil solusi untuk y.

```text
>ysol &= sqrt((a+b+c)*(a+b-c)*(a-b+c)*(-a+b+c))/(2*a); &'y=ysol
```

```text
            sqrt((- c + b + a) (c - b + a) (c + b - a) (c + b + a))
        y = -------------------------------------------------------
                                      2 a
```

Kita memperoleh rumus Heron.

```text
>function heronArea(a,b,c) &= sqrt(factor((ysol*a/2)^2)); &'heronArea(a,b,c)=heronArea(a,b,c)
```

```text
        heronArea(a, b, c) = 
               sqrt((- c + b + a) (c - b + a) (c + b - a) (c + b + a))
               -------------------------------------------------------
                                          4
```

```text
>&'Luas=heronArea(2,5,6) // luas segitiga dengan panjang sisi-sisi 2, 5, 6
```

```text
                                 3 sqrt(39)
                          Luas = ----------
                                     4
```

Tentu saja, segitiga siku-siku merupakan kasus yang sudah dikenal.

```text
>heronArea(3,4,5) //luas segitiga siku-siku dengan panjang sisi 3, 4, 5
```

```text
6
```

Terlihat pula bahwa segitiga ini memiliki luas maksimum untuk dua sisi yang panjangnya 3 dan 4.

```text
>aspect (1.5); plot2d(&heronArea(3,4,x),1,7): // Kurva luas segitiga sengan panjang sisi 3, 4, x (1<= x <=7)
```

![Gambar 8](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-008.png)

*Gambar 8*

Kasus umum juga berlaku.

```text
>&solve(diff(heronArea(a,b,c)^2,c)=0,c)
```

```text
                        2    2             2    2
           [c = - sqrt(b  + a ), c = sqrt(b  + a ), c = 0]
```

Sekarang tentukan himpunan semua titik yang memenuhi b+c=d, dengan d suatu konstanta. Himpunan ini dikenal sebagai elips.

```text
>s1 &= subst(d-c,b,[x=(a^2+b^2-c^2)/(2*a),y=ysol]); &s1
```

```text
                    2    2    2
             (d - c)  - c  + a
        [x = ------------------, y = 
                    2 a
                  sqrt((- d + 2 c + a) (d - a) (d + a) (d - 2 c + a))
                  ---------------------------------------------------]
                                          2 a
```

Bentuk fungsi-fungsi dari hasil ini.

```text
>function fx(a,c,d) &= rhs(s1[1]); &fx(a,c,d), function fy(a,c,d) &= rhs(s1[2]); &fy(a,c,d)
```

```text
                                 2    2    2
                          (d - c)  - c  + a
                          ------------------
                                 2 a

         sqrt((- d + 2 c + a) (d - a) (d + a) (d - 2 c + a))
         ---------------------------------------------------
                                 2 a
```

Sekarang kita dapat menggambar himpunan tersebut. Panjang sisi b berubah dari 1 hingga 4. Kurva yang diperoleh adalah elips.

```text
>aspect(1); plot2d(&fx(3,x,5),&fy(3,x,5),xmin=1,xmax=4,square=1):
```

![Gambar 9](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-009.png)

*Gambar 9*

Kita dapat memeriksa persamaan umum elips ini, yaitu:

$$
\frac{(x-x_m)^2}{u^2}+\frac{(y-y_m)}{v^2}=1,
$$

dengan (xm,ym) sebagai pusat dan u serta v sebagai panjang semisumbunya.

```text
>&ratsimp((fx(a,c,d)-a/2)^2/u^2+fy(a,c,d)^2/v^2 with [u=d/2,v=sqrt(d^2-a^2)/2])
```

```text
                                  1
```

Terlihat bahwa tinggi dan luas segitiga maksimum untuk x=0. Dengan demikian, luas segitiga dengan a+b+c=d mencapai maksimum jika segitiga tersebut sama sisi. Kita ingin menurunkan hasil ini secara analitik.

```text
>eqns &= [diff(heronArea(a,b,d-(a+b))^2,a)=0,diff(heronArea(a,b,d-(a+b))^2,b)=0]; &eqns
```

```text
         d (d - 2 a) (d - 2 b)   (- d + 2 b + 2 a) d (d - 2 b)
        [--------------------- - ----------------------------- = 0, 
                   8                           8
            d (d - 2 a) (d - 2 b)   (- d + 2 b + 2 a) d (d - 2 a)
            --------------------- - ----------------------------- = 0]
                      8                           8
```

Kita memperoleh beberapa nilai minimum yang bersesuaian dengan segitiga bersisi nol, serta solusi a=b=c=d/3.

```text
>&solve(eqns,[a,b])
```

```text
              d      d               d        d
        [[a = -, b = -], [a = 0, b = -], [a = -, b = 0], 
              3      3               2        2
                                                            d      d
                                                       [a = -, b = -]]
                                                            2      2
```

Metode Lagrange juga dapat digunakan untuk memaksimumkan H(a,b,c)^2 dengan kendala a+b+d=d.

```text
>&solve([diff(heronArea(a,b,c)^2,a)=la,diff(heronArea(a,b,c)^2,b)=la, ...
>   diff(heronArea(a,b,c)^2,c)=la,a+b+c=d],[a,b,c,la])
```

```text
                     d      d
        [[a = 0, b = -, c = -, la = 0], 
                     2      2
     d             d                d      d
[a = -, b = 0, c = -, la = 0], [a = -, b = -, c = 0, la = 0], 
     2             2                2      2
                            3
     d      d      d       d
[a = -, b = -, c = -, la = ---]]
     3      3      3       108
```

Kita dapat menggambarkan keadaan tersebut.

Pertama, tentukan titik-titik dalam Maxima.

```text
>A &= [(a^2+b^2-c^2)/(2*a),ysol]; &A
```

```text
            2    2    2
         - c  + b  + a
        [--------------, 
              2 a
              sqrt((- c + b + a) (c - b + a) (c + b - a) (c + b + a))
              -------------------------------------------------------]
                                        2 a
```

```text
>B &= [0,0]; &B, C &= [a,0]; &C
```

```text
                                [0, 0]

                                [a, 0]
```

Kemudian atur rentang bidang koordinat dan gambarkan titik-titik tersebut.

```text
>setPlotRange(0,5,-2,3); ...
>a=4; b=3; c=2; ...
>plotPoint(mxmeval("B"),"B"); plotPoint(mxmeval("C"),"C"); ...
>plotPoint(mxmeval("A"),"A"):
```

![Gambar 10](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-010.png)

*Gambar 10*

Gambarkan ruas-ruas garis.

```text
>plotSegment(mxmeval("A"),mxmeval("C")); ...
>plotSegment(mxmeval("B"),mxmeval("C")); ...
>plotSegment(mxmeval("B"),mxmeval("A")):
```

![Gambar 11](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-011.png)

*Gambar 11*

Hitung garis sumbu dalam Maxima.

```text
>h &= middlePerpendicular(A,B); g &= middlePerpendicular(B,C);
```

Kemudian tentukan pusat lingkaran luar.

```text
>U &= lineIntersection(h,g);
```

Kita memperoleh rumus jari-jari lingkaran luar.

```text
>&assume(b>0,c>0); &a*b*c/(4*heronArea(a,b,c)) // jari-jari lingkaran luar (segitiga tidak degenerat)
```

```text
                                   a b c
        -----------------------------------------------------------
        sqrt((- c + b + a) (c - b + a) (c + b - a)) sqrt(c + b + a)
```

Tambahkan objek ini ke gambar.

```text
>plotPoint(U()); ...
>plotCircle(circleWithCenter(mxmeval("U"),mxmeval("distance(U,C)"))):
```

![Gambar 12](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-012.png)

*Gambar 12*

Dengan menggunakan geometri, kita memperoleh rumus sederhana:

$$
\frac{a}{\sin(\alpha)}=2r
$$

untuk jari-jari. Kita dapat memeriksa kebenarannya menggunakan Maxima. Maxima hanya akan memfaktorkannya jika kita menguadratkan ekspresi tersebut.

```text
>&c^2/sin(computeAngle(A,B,C))^2  | factor
```

```text
                                 2  2  2
                              4 a  b  c
          - -----------------------------------------------
            (c - b - a) (c - b + a) (c + b - a) (c + b + a)
```

```text
>&forget(a>0,b>0,c>0);
```

## 5 Contoh 4: Garis Euler dan Parabola

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(A,B,C,c,x,y,LL,O,H,el,M,Q,r,LD,p,akar,T,U,dTC,dU2AB);
```

Garis Euler adalah garis yang ditentukan oleh setiap segitiga yang bukan segitiga sama sisi. Garis ini merupakan garis pusat segitiga yang melalui beberapa titik penting, termasuk titik tinggi (ortosenter), pusat lingkaran luar, titik berat, titik Exeter, dan pusat lingkaran sembilan titik segitiga.

Sebagai demonstrasi, kita menghitung dan menggambar garis Euler pada sebuah segitiga.

Pertama, definisikan titik-titik sudut segitiga dalam Euler. Gunakan definisi yang dapat diakses dalam ekspresi simbolik.

```text
>A &:= [-1,-1]; B &:= [2,0]; C &:= [1,2];
```

Untuk menggambar objek geometri, atur bidang gambar dan tambahkan titik-titik. Semua gambar objek geometri ditambahkan ke bidang gambar yang sedang aktif.

```text
>setPlotRange(3); plotPoint(A,"A"); plotPoint(B,"B"); plotPoint(C,"C");
```

Kita juga dapat menambahkan sisi-sisi segitiga.

```text
>plotSegment(A,B,""); plotSegment(B,C,""); plotSegment(C,A,""):
```

![Gambar 13](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-013.png)

*Gambar 13*

Berikut adalah luas segitiga menggunakan rumus determinan. Tentu saja, kita harus mengambil nilai mutlak hasilnya.

```text
>&areaTriangle(A,B,C)
```

```text
                                   7
                                 - -
                                   2
```

Kita dapat menghitung koefisien garis pada sisi c.

```text
>c &= lineThrough(A,B)
```

```text
                            [- 1, 3, - 2]
```

Kita juga memperoleh persamaan garis ini.

```text
>&getLineEquation(c,x,y)
```

```text
                            3 y - x = - 2
```

Untuk bentuk Hesse, tentukan suatu titik yang berada pada sisi positif garis. Substitusi titik tersebut menghasilkan jarak positif ke garis.

```text
>&getHesseForm(c,x,y,C), &at(%,[x=C[1],y=C[2]])
```

```text
                             3 y - x + 2
                             -----------
                              sqrt(10)

                                  7
                               --------
                               sqrt(10)
```

Sekarang hitung lingkaran luar ABC.

```text
>LL &= circleThrough(A,B,C); &getCircleEquation(LL,x,y)
```

```text
                          5  2        3  2   325
                     (y - --)  + (x - --)  = ---
                          14          14     98
```

```text
>O &= getCircleCenter(LL); &O
```

```text
                                3   5
                               [--, --]
                                14  14
```

Gambarkan lingkaran dan pusatnya. Cu dan U bersifat simbolik. Evaluasi ekspresi tersebut untuk digunakan dalam Euler.

```text
>plotCircle(LL()); plotPoint(O(),"O"):
```

![Gambar 14](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-014.png)

*Gambar 14*

Kita dapat menghitung titik potong garis-garis tinggi ABC (ortosenter) secara numerik dengan perintah berikut.

```text
>H &= lineIntersection(perpendicular(A,lineThrough(C,B)),...
>  perpendicular(B,lineThrough(A,C))); &H
```

```text
                                11  2
                               [--, -]
                                7   7
```

Sekarang kita dapat menghitung garis Euler segitiga.

```text
>el &= lineThrough(H,O); &getLineEquation(el,x,y)
```

```text
                            19 y   x      1
                          - ---- - -- = - -
                             14    14     2
```

Tambahkan garis tersebut ke gambar.

```text
>plotPoint(H(),"H"); plotLine(el(),"Garis Euler"):
```

![Gambar 15](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-015.png)

*Gambar 15*

Titik berat seharusnya berada pada garis ini.

```text
>M &= (A+B+C)/3; &getLineEquation(el,x,y) with [x=M[1],y=M[2]]
```

```text
                                1     1
                              - - = - -
                                2     2
```

```text
>plotPoint(M(),"M"): // titik berat
```

![Gambar 16](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-016.png)

*Gambar 16*

Menurut teori, MH=2\*MO. Gunakan radcan untuk menyederhanakan ekspresi dan memperoleh hubungan tersebut.

```text
>&distance(M,H)/distance(M,O)|radcan
```

```text
                                  2
```

Tersedia pula fungsi-fungsi untuk sudut.

```text
>&computeAngle(A,C,B), degprint(%())
```

```text
                                    4
                        acos(----------------)
                             sqrt(5) sqrt(13)

60°15'18.43''
```

Persamaan pusat lingkaran dalam cukup rumit.

```text
>Q &= lineIntersection(angleBisector(A,C,B),angleBisector(C,B,A))|radcan; &Q
```

```text
           3/2
         (2    + 1) sqrt(5) sqrt(13) - 15 sqrt(2) + 3
        [--------------------------------------------, 
                              14
                                                              3/2
                          (sqrt(2) - 3) sqrt(5) sqrt(13) + 5 2    + 5
                          -------------------------------------------]
                                              14
```

Hitung pula ekspresi jari-jari lingkaran dalam.

```text
>r &= distance(Q,projectToLine(Q,lineThrough(A,B)))|ratsimp; &r
```

```text
        sqrt((- 41 sqrt(2) - 31) sqrt(5) sqrt(13) + 115 sqrt(2) + 614)
        --------------------------------------------------------------
                                  7 sqrt(2)
```

```text
>LD &=  circleWithCenter(Q,r); // Lingkaran dalam
```

Tambahkan lingkaran tersebut ke gambar.

```text
>color(5); plotCircle(LD()):
```

![Gambar 17](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-017.png)

*Gambar 17*

### Parabola

Selanjutnya akan dicari persamaan tempat kedudukan titik-titik yang berjarak sama ke titik C dan ke garis AB.

```text
>p &= getHesseForm(lineThrough(A,B),x,y,C)-distance([x,y],C); &p='0
```

```text
             3 y - x + 2               2          2
             ----------- - sqrt((2 - y)  + (1 - x) ) = 0
              sqrt(10)
```

Persamaan tersebut dapat digambar menjadi satu dengan gambar sebelumnya.

```text
>plot2d(p,level=0,add=1,contourcolor=6):
```

![Gambar 18](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-018.png)

*Gambar 18*

Seharusnya hasilnya berupa suatu fungsi, tetapi pemecah persamaan bawaan Maxima hanya dapat memperoleh solusi jika persamaan dikuadratkan. Akibatnya, muncul solusi semu.

```text
>akar &= solve(getHesseForm(lineThrough(A,B),x,y,C)^2-distance([x,y],C)^2,y)
```

```text
        [y = - 3 x - sqrt(70) sqrt(9 - 2 x) + 26, 
                              y = - 3 x + sqrt(70) sqrt(9 - 2 x) + 26]
```

Solusi pertama adalah:

Ekspresi Maxima: akar\[1\]

Dengan menambahkan solusi pertama ke gambar, terlihat bahwa kurva tersebut merupakan tempat kedudukan yang dicari. Menurut teori, kurva ini adalah parabola yang diputar.

```text
>plot2d(&(-3*x-sqrt(70)*sqrt(9-2*x)+26),add=1):
```

![Gambar 19](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-019.png)

*Gambar 19*

```text
>function parabolaY(x) &= -3*x-sqrt(70)*sqrt(9-2*x)+26; &'parabolaY(x)=parabolaY(x)
```

```text
          parabolaY(x) = - 3 x - sqrt(70) sqrt(9 - 2 x) + 26
```

```text
>T &=[-1, parabolaY(-1)]; // ambil sebarang titik pada kurva tersebut
>dTC &= distance(T,C); &fullratsimp(dTC), &float(%) // jarak T ke C
```

```text
                  sqrt(1503 - 54 sqrt(11) sqrt(70))

                          2.135605779339061
```

```text
>U &= projectToLine(T,lineThrough(A,B)); &U // proyeksi T pada garis AB 
```

```text
           80 - 3 sqrt(11) sqrt(70)  20 - sqrt(11) sqrt(70)
          [------------------------, ----------------------]
                      10                       10
```

```text
>dU2AB &= distance(T,U); &fullratsimp(dU2AB), &float(%) // jatak T ke AB
```

```text
                  sqrt(1503 - 54 sqrt(11) sqrt(70))

                          2.135605779339061
```

Ternyata jarak T ke C sama dengan jarak T ke AB. Coba Anda pilih titik T yang lain dan ulangi perhitungan-perhitungan di atas untuk menunjukkan bahwa hasilnya juga sama.

## 6 Contoh 5: Trigonometri Rasional

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,b,c,aa,bb,cc,sa,sb,sc,saa,ha,x,y,r,sa2,bisa,py,rabc);
```

Pembahasan ini terinspirasi oleh ceramah N. J. Wildberger. Dalam bukunya Divine Proportions, Wildberger mengusulkan penggantian konsep jarak dan sudut klasik dengan kuadrans (quadrance) dan spread. Dengan konsep tersebut, fungsi trigonometri dapat dihindari dalam banyak contoh sehingga perhitungan tetap rasional.

Berikut ini diperkenalkan konsep-konsep tersebut dan beberapa masalah diselesaikan. Perhitungan simbolik Maxima digunakan di sini, meskipun hal itu menyamarkan keunggulan utama trigonometri rasional, yaitu bahwa perhitungan dapat dilakukan hanya dengan kertas dan pensil. Anda dipersilakan memeriksa hasilnya tanpa komputer.

Perhitungan simbolik rasional sering menghasilkan bentuk yang sederhana. Sebaliknya, trigonometri klasik menghasilkan ekspresi trigonometri yang rumit dan biasanya hanya dapat dievaluasi menjadi pendekatan numerik.

```text
>load geometry;
```

Sebagai pengantar, gunakan segitiga siku-siku dengan perbandingan Mesir yang terkenal, yaitu 3, 4, dan 5. Perintah berikut merupakan perintah Euler untuk menggambar geometri bidang yang terdapat dalam file geometry.e.

```text
>C&:=[0,0]; A&:=[4,0]; B&:=[0,3]; ...
>setPlotRange(-1,5,-1,5); ...
>plotPoint(A,"A"); plotPoint(B,"B"); plotPoint(C,"C"); ...
>plotSegment(B,A,"c"); plotSegment(A,C,"b"); plotSegment(C,B,"a"); ...
>insimg(30);
```

![Gambar 20](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-020.png)

*Gambar 20*

Tentu saja,

$$
\sin(w_a)=\frac{a}{c},
$$

dengan wa sebagai sudut di A. Cara biasa untuk menghitung sudut ini adalah menggunakan invers fungsi sinus. Hasilnya berupa sudut yang sulit dinyatakan secara sederhana dan hanya dapat ditampilkan secara pendekatan.

```text
>wa := arcsin(3/5); degprint(wa)
```

```text
36°52'11.63''
```

Trigonometri rasional berusaha menghindari hal ini.

Konsep pertama trigonometri rasional adalah kuadrans (quadrance), yang menggantikan jarak. Kuadrans adalah kuadrat jarak. Selanjutnya, a, b, dan c menyatakan kuadrans sisi-sisi segitiga.

Teorema Pythagoras kemudian menjadi a+b=c.

```text
>a &= 3^2; b &= 4^2; c &= 5^2; &a+b=c
```

```text
                               25 = 25
```

Konsep kedua trigonometri rasional adalah spread, yang mengukur bukaan antara dua garis. Nilainya 0 jika kedua garis sejajar dan 1 jika kedua garis tegak lurus. Spread adalah kuadrat sinus sudut antara kedua garis.

Spread garis AB dan AC pada gambar di atas didefinisikan sebagai:

$$
s_a = \sin(\alpha)^2 = \frac{a}{c},
$$

dengan a dan c sebagai kuadrans pada segitiga siku-siku yang salah satu titik sudutnya berada di A.

```text
>sa &= a/c; &sa
```

```text
                                  9
                                  --
                                  25
```

Hal ini tentu lebih mudah dihitung daripada sudut. Namun, sifat penjumlahan sudut yang sederhana tidak lagi berlaku.

Kita dapat mengubah nilai pendekatan sudut wa menjadi spread dan menampilkannya dalam bentuk pecahan.

```text
>fracprint(sin(wa)^2)
```

```text
9/25
```

Aturan kosinus pada trigonometri klasik menjadi aturan silang (cross law) berikut.

$$
(c+b-a)^2 = 4 b c \, (1-s_a)
$$

Di sini a, b, dan c merupakan kuadrans sisi-sisi segitiga, sedangkan sa adalah spread di titik sudut A. Sisi a, seperti biasa, berhadapan dengan titik sudut A.

Aturan-aturan ini diimplementasikan dalam file geometry.e yang telah dimuat ke Euler.

```text
>&crosslaw(aa,bb,cc,saa)
```

```text
                               2
                 (cc + bb - aa)  = 4 bb cc (1 - saa)
```

Untuk kasus ini, diperoleh:

```text
>&crosslaw(a,b,c,sa)
```

```text
                             1024 = 1024
```

Gunakan aturan silang untuk mencari spread di A. Bentuk aturan silang untuk kuadrans a, b, dan c, lalu selesaikan terhadap spread sa yang belum diketahui.

Perhitungan ini mudah dilakukan secara manual, tetapi di sini digunakan Maxima. Hasilnya sama dengan hasil sebelumnya.

```text
>&crosslaw(a,b,c,x), &solve(%,x)
```

```text
                         1024 = 1600 (1 - x)

                                    9
                               [x = --]
                                    25
```

Hasil ini sudah diketahui. Definisi spread merupakan kasus khusus aturan silang.

Persamaan ini juga dapat diselesaikan untuk a, b, dan c secara umum. Hasilnya berupa rumus untuk menghitung spread sudut segitiga berdasarkan kuadrans ketiga sisinya.

```text
>&solve(crosslaw(aa,bb,cc,x),x)
```

```text
                 2                          2               2
             - cc  - (- 2 bb - 2 aa) cc - bb  + 2 aa bb - aa
        [x = ------------------------------------------------]
                                 4 bb cc
```

Hasil tersebut dapat dijadikan fungsi. Fungsi demikian telah didefinisikan dalam file geometry.e pada Euler.

```text
>&spread(a,b,c)
```

```text
                                  9
                                  --
                                  25
```

Sebagai contoh, gunakan fungsi tersebut untuk menghitung sudut segitiga dengan sisi-sisi:

$$
a, \quad a, \quad \frac{4a}{7}
$$

Hasilnya rasional, sesuatu yang tidak mudah diperoleh melalui trigonometri klasik.

```text
>&spread(a,a,4*a/7)
```

```text
                                  6
                                  -
                                  7
```

Berikut adalah sudut dalam derajat.

```text
>degprint(arcsin(sqrt(6/7)))
```

```text
67°47'32.44''
```

### Contoh Lain

Sekarang, coba contoh yang lebih lanjut.

Tentukan tiga titik sudut segitiga sebagai berikut.

```text
>A&:=[1,2]; B&:=[4,3]; C&:=[0,4]; ...
>setPlotRange(-1,5,1,7); ...
>plotPoint(A,"A"); plotPoint(B,"B"); plotPoint(C,"C"); ...
>plotSegment(B,A,"c"); plotSegment(A,C,"b"); plotSegment(C,B,"a"); ...
>insimg;
```

![Gambar 21](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-021.png)

*Gambar 21*

Dengan teorema Pythagoras, jarak antara dua titik mudah dihitung. Pertama gunakan fungsi distance dari file geometri Euler. Fungsi distance menggunakan geometri klasik.

```text
>&distance(A,B)
```

```text
                               sqrt(10)
```

Euler juga menyediakan fungsi untuk menghitung kuadrans antara dua titik.

Pada contoh berikut, karena c+b tidak sama dengan a, segitiga tersebut bukan segitiga siku-siku.

```text
>c &= quad(A,B); &c, b &= quad(A,C); &b, a &= quad(B,C); &a,
```

```text
                                  10

                                  5

                                  17
```

Pertama, hitung sudut dengan cara biasa. Fungsi computeAngle menggunakan metode berdasarkan hasil kali titik dua vektor. Hasilnya berupa pendekatan bilangan titik mengambang.

$$
A=<1,2>\quad B=<4,3>,\quad C=<0,4>
$$

$$
\mathbf{a}=C-B=<-4,1>,\quad \mathbf{c}=A-B=<-3,-1>,\quad \beta=\angle ABC
$$

$$
\mathbf{a}.\mathbf{c}=|\mathbf{a}|.|\mathbf{c}|\cos \beta
$$

$$
\begin{aligned}&\cos \angle ABC =\cos\beta=\frac{\mathbf{a}.\mathbf{c}}{|\mathbf{a}|.|\mathbf{c}|}\\ &=\frac{12-1}{\sqrt{17}\sqrt{10}}=\frac{11}{\sqrt{17}\sqrt{10}}\end{aligned}
$$

```text
>wb &= computeAngle(A,B,C); &wb, &(wb/pi*180)()
```

```text
                                   11
                       acos(-----------------)
                            sqrt(10) sqrt(17)

32.4711922908
```

Dengan kertas dan pensil, kita dapat melakukan hal yang sama menggunakan aturan silang. Substitusikan kuadrans a, b, dan c ke dalam aturan silang dan selesaikan terhadap x.

```text
>&crosslaw(a,b,c,x), &solve(%,x), //(b+c-a)^=4b.c(1-x)
```

```text
                           4 = 200 (1 - x)

                                    49
                               [x = --]
                                    50
```

Itulah yang dilakukan fungsi spread yang didefinisikan dalam geometry.e.

```text
>sb &= spread(b,a,c); &sb
```

```text
                                 49
                                 ---
                                 170
```

Maxima memperoleh hasil yang sama dengan trigonometri biasa jika diarahkan untuk melakukannya. Ekspresi sin(arccos(...)) disederhanakan menjadi pecahan. Kebanyakan mahasiswa mungkin belum dapat melakukannya secara manual.

```text
>&sin(computeAngle(A,B,C))^2
```

```text
                                 49
                                 ---
                                 170
```

Setelah memperoleh spread di B, kita dapat menghitung tinggi ha terhadap sisi a. Ingat bahwa:

$$
s_b=\frac{h_a}{c}
$$

berdasarkan definisi.

```text
>ha &= c*sb; &ha
```

```text
                                  49
                                  --
                                  17
```

Gambar berikut dibuat menggunakan program geometri C.a.R., yang dapat menggambarkan kuadrans dan spread.

`image: (20) Rational_Geometry_CaR.png`

![Gambar 22](./images/Rational_Geometry_CaR.png)

*Gambar 22*

Berdasarkan definisi, panjang ha adalah akar kuadrat dari kuadransnya.

```text
>&sqrt(ha)
```

```text
                                  7
                               --------
                               sqrt(17)
```

Sekarang kita dapat menghitung luas segitiga. Jangan lupa bahwa yang digunakan adalah kuadrans.

```text
>&sqrt(ha)*sqrt(a)/2
```

```text
                                  7
                                  -
                                  2
```

Rumus determinan yang biasa digunakan memberikan hasil yang sama.

```text
>&areaTriangle(B,A,C)
```

```text
                                  7
                                  -
                                  2
```

### Rumus Heron

Sekarang, selesaikan masalah ini secara umum.

```text
>&remvalue(a,b,c,sb,ha);
```

Pertama, hitung spread di B untuk segitiga dengan sisi a, b, dan c. Kemudian hitung kuadrat luas (atau quadrea), faktorkan menggunakan Maxima, dan diperoleh rumus Heron yang terkenal.

Perhitungan ini memang sulit dilakukan hanya dengan kertas dan pensil.

```text
>&spread(b^2,c^2,a^2), &factor(%*c^2*a^2/4)
```

```text
               4         2      2   2    4      2  2    4
            - c  - (- 2 b  - 2 a ) c  - b  + 2 a  b  - a
            ---------------------------------------------
                                  2  2
                               4 a  c

          (- c + b + a) (c - b + a) (c + b - a) (c + b + a)
          -------------------------------------------------
                                 16
```

### Aturan Tiga Spread

Kelemahan spread adalah bahwa nilainya tidak dapat langsung dijumlahkan seperti sudut.

However, the three spreads of a triangle satisfy the following "triple spread" rule.

```text
>&remvalue(sa,sb,sc); &triplespread(sa,sb,sc)
```

```text
                        2        2     2     2
          (sc + sb + sa)  = 2 (sc  + sb  + sa ) + 4 sa sb sc
```

Namun, ketiga spread segitiga memenuhi aturan tiga spread berikut. Aturan ini berlaku untuk tiga sudut yang jumlahnya 180°.

$$
\alpha+\beta+\gamma=\pi
$$

Karena spread dari:

$$
\alpha, \pi-\alpha
$$

bernilai sama, aturan tiga spread juga berlaku jika:

$$
\alpha+\beta=\gamma
$$

Karena spread sudut negatif bernilai sama, aturan tiga spread juga berlaku jika:

$$
\alpha+\beta+\gamma=0
$$

Sebagai contoh, kita dapat menghitung spread sudut 60°. Nilainya 3/4. Akan tetapi, persamaan tersebut memiliki solusi kedua, yaitu ketika semua spread bernilai 0.

```text
>&solve(triplespread(x,x,x),x)
```

```text
                                 3
                            [x = -, x = 0]
                                 4
```

Spread sudut 90° jelas bernilai 1. Jika dua sudut berjumlah 90°, spread keduanya memenuhi persamaan tiga spread untuk a,b,1. Perhitungan berikut menghasilkan a+b=1.

```text
>&triplespread(x,y,1), &solve(%,x)
```

```text
                           2       2    2
                (y + x + 1)  = 2 (y  + x  + 1) + 4 x y

                             [x = 1 - y]
```

Karena spread 180°-t sama dengan spread t, rumus tiga spread juga berlaku jika salah satu sudut merupakan jumlah atau selisih dua sudut lainnya.

Dengan demikian, kita dapat mencari spread sudut rangkap. Perhatikan bahwa terdapat dua solusi lagi. Kita bentuk fungsi dari hasil tersebut.

```text
>&solve(triplespread(a,a,x),x), &factor(4*a*(1-a)) // fungsi doublespread sudah tersedia di geometry.e
```

```text
                                     2
                       [x = 4 a - 4 a , x = 0]

                            - 4 (a - 1) a
```

### Garis Bagi Sudut

Ini adalah keadaan yang sudah kita kenal.

```text
>C&:=[0,0]; A&:=[4,0]; B&:=[0,3]; ...
>setPlotRange(-1,5,-1,5); ...
>plotPoint(A,"A"); plotPoint(B,"B"); plotPoint(C,"C"); ...
>plotSegment(B,A,"c"); plotSegment(A,C,"b"); plotSegment(C,B,"a"); ...
>insimg;
```

![Gambar 23](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-022.png)

*Gambar 23*

Hitung panjang garis bagi sudut di A. Namun, kita ingin menyelesaikannya secara umum untuk a,b,c.

```text
>&remvalue(a,b,c);
```

Pertama, hitung spread dari sudut yang dibagi dua di A menggunakan rumus tiga spread.

Permasalahan rumus ini kembali muncul, yaitu terdapat dua solusi. Kita harus memilih solusi yang benar. Solusi lainnya berkaitan dengan pembagian dua sudut 180°-wa.

```text
>&triplespread(x,x,a/(a+b)), &solve(%,x), sa2 &= (1-sqrt(b/(a+b)))/2; &sa2
```

```text
                                           2            2
                     a   2         2      a        4 a x
            (2 x + -----)  = 2 (2 x  + --------) + ------
                   b + a                      2    b + a
                                       (b + a)

                     2                           2
             - sqrt(b  + a b) + b + a      sqrt(b  + a b) + b + a
        [x = ------------------------, x = ----------------------]
                    2 b + 2 a                    2 b + 2 a

                                      b
                           1 - sqrt(-----)
                                    b + a
                           ---------------
                                  2
```

Periksa hasilnya untuk segitiga siku-siku Mesir.

```text
>&sa2 with [a=3^2,b=4^2]
```

```text
                                  1
                                  --
                                  10
```

Kita dapat menampilkan sudut dalam Euler setelah mengubah spread menjadi radian.

```text
>wa2 := arcsin(sqrt(1/10)); degprint(wa2)
```

```text
18°26'5.82''
```

Titik P adalah titik potong garis bagi sudut dengan sumbu-y.

```text
>P := [0,tan(wa2)*4]
```

```text
[0,  1.33333]
```

```text
>plotPoint(P,"P"); plotSegment(A,P):
```

![Gambar 24](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-023.png)

*Gambar 24*

Periksa sudut-sudut pada contoh khusus ini.

```text
>computeAngle(C,A,P), computeAngle(P,A,B)
```

```text
0.321750554397
0.321750554397
```

Sekarang hitung panjang garis bagi AP.

Gunakan aturan sinus pada segitiga APC. Aturan ini menyatakan bahwa:

$$
\frac{BC}{\sin(w_a)} = \frac{AC}{\sin(w_b)} = \frac{AB}{\sin(w_c)}
$$

berlaku pada setiap segitiga. Jika dikuadratkan, diperoleh aturan spread (spread law):

$$
\frac{a}{s_a} = \frac{b}{s_b} = \frac{c}{s_b}
$$

dengan a,b,c menyatakan kuadrans.

Karena spread CPA adalah 1-sa2, diperoleh bisa/1=b/(1-sa2) sehingga bisa (kuadrans garis bagi sudut) dapat dihitung.

```text
>&factor(ratsimp(b/(1-sa2))); bisa &= %; &bisa
```

```text
                                 2 b
                           ---------------
                                  b
                           sqrt(-----) + 1
                                b + a
```

Periksa rumus ini untuk nilai-nilai pada segitiga Mesir.

```text
>sqrt(mxmeval("at(bisa,[a=3^2,b=4^2])")), distance(A,P)
```

```text
4.21637021356
4.21637021356
```

Kita juga dapat menghitung P menggunakan rumus spread.

```text
>py&=factor(ratsimp(sa2*bisa)); &py
```

```text
                                    b
                          b (sqrt(-----) - 1)
                                  b + a
                        - -------------------
                                   b
                            sqrt(-----) + 1
                                 b + a
```

Nilainya sama dengan yang diperoleh melalui rumus trigonometri.

```text
>sqrt(mxmeval("at(py,[a=3^2,b=4^2])"))
```

```text
1.33333333333
```

### Sudut Keliling yang Menghadap Tali Busur

Perhatikan keadaan berikut.

```text
>setPlotRange(1.2); ...
>color(1); plotCircle(circleWithCenter([0,0],1)); ...
>A:=[cos(1),sin(1)]; B:=[cos(2),sin(2)]; C:=[cos(6),sin(6)]; ...
>plotPoint(A,"A"); plotPoint(B,"B"); plotPoint(C,"C"); ...
>color(3); plotSegment(A,B,"c"); plotSegment(A,C,"b"); plotSegment(C,B,"a"); ...
>color(1); O:=[0,0];  plotPoint(O,"0"); ...
>plotSegment(A,O); plotSegment(B,O); plotSegment(C,O,"r"); ...
>insimg;
```

![Gambar 25](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-024.png)

*Gambar 25*

Gunakan Maxima untuk menyelesaikan rumus tiga spread bagi sudut-sudut di pusat O terhadap r. Dengan demikian, diperoleh rumus kuadrat jari-jari lingkaran luar berdasarkan kuadrans sisi-sisi segitiga.

Kali ini Maxima menghasilkan beberapa akar kompleks yang kita abaikan.

```text
>&remvalue(a,b,c,r); // hapus nilai-nilai sebelumnya untuk perhitungan baru
>&solve(triplespread(spread(b,r,r),spread(a,r,r),spread(c,r,r)),r)
```

```text
                sqrt(3) I   1
        [r = (- --------- - -) expt(sqrt(- a b c
                    2       2
   3                2       2               2       3        2
 (c  + (3 b + 3 a) c  + (3 b  - 21 a b + 3 a ) c + b  + 3 a b
      2      3        3/2      3         2               2         2
 + 3 a  b + a ))/(32 3   ) - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c
    2                  2      3    3        1
 + a  (3 c + 3 b) + 3 b  c + b  + a )/1728, -)
                                            3
     sqrt(3) I   1    2                            2    2
 + ((--------- - -) (c  + a (2 c + 2 b) + 2 b c + b  + a ))
         2       2
                          3                2
/(144 expt(sqrt(- a b c (c  + (3 b + 3 a) c
       2               2       3        2      2      3        3/2
 + (3 b  - 21 a b + 3 a ) c + b  + 3 a b  + 3 a  b + a ))/(32 3   )
     3         2               2         2    2                  2
 - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c  + a  (3 c + 3 b) + 3 b  c
    3    3        1     c + b + a
 + b  + a )/1728, -)) + ---------, 
                  3         6
     sqrt(3) I   1
r = (--------- - -) expt(sqrt(- a b c
         2       2
   3                2       2               2       3        2
 (c  + (3 b + 3 a) c  + (3 b  - 21 a b + 3 a ) c + b  + 3 a b
      2      3        3/2      3         2               2         2
 + 3 a  b + a ))/(32 3   ) - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c
    2                  2      3    3        1
 + a  (3 c + 3 b) + 3 b  c + b  + a )/1728, -)
                                            3
       sqrt(3) I   1    2                            2    2
 + ((- --------- - -) (c  + a (2 c + 2 b) + 2 b c + b  + a ))
           2       2
                          3                2
/(144 expt(sqrt(- a b c (c  + (3 b + 3 a) c
       2               2       3        2      2      3        3/2
 + (3 b  - 21 a b + 3 a ) c + b  + 3 a b  + 3 a  b + a ))/(32 3   )
     3         2               2         2    2                  2
 - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c  + a  (3 c + 3 b) + 3 b  c
    3    3        1     c + b + a
 + b  + a )/1728, -)) + ---------, 
                  3         6
                        3                2       2               2
r = expt(sqrt(- a b c (c  + (3 b + 3 a) c  + (3 b  - 21 a b + 3 a ) c
    3        2      2      3        3/2
 + b  + 3 a b  + 3 a  b + a ))/(32 3   )
     3         2               2         2    2                  2
 - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c  + a  (3 c + 3 b) + 3 b  c
    3    3        1      2                            2    2
 + b  + a )/1728, -) + (c  + a (2 c + 2 b) + 2 b c + b  + a )
                  3
                          3                2
/(144 expt(sqrt(- a b c (c  + (3 b + 3 a) c
       2               2       3        2      2      3        3/2
 + (3 b  - 21 a b + 3 a ) c + b  + 3 a b  + 3 a  b + a ))/(32 3   )
     3         2               2         2    2                  2
 - (c  + a (3 c  - 48 b c + 3 b ) + 3 b c  + a  (3 c + 3 b) + 3 b  c
    3    3        1     c + b + a
 + b  + a )/1728, -)) + ---------, 
                  3         6
                      a b c
r = - --------------------------------------]
       2                              2    2
      c  - 2 b c + a (- 2 c - 2 b) + b  + a
```

```text
>rabc &= a*b*c/(2*a*b+2*a*c+2*b*c-a^2-b^2-c^2); &rabc
```

```text
                                a b c
                --------------------------------------
                   2                    2            2
                - c  + 2 b c + 2 a c - b  + 2 a b - a
```

Hasil tersebut dapat dijadikan fungsi Euler.

```text
>function periradius(a,b,c) &= rabc;
```

Periksa hasilnya untuk titik-titik A,B,C.

```text
>a:=quadrance(B,C); b:=quadrance(A,C); c:=quadrance(A,B);
```

Jari-jarinya memang 1.

```text
>periradius(a,b,c)
```

```text
1
```

Spread CBA hanya bergantung pada b dan c. Ini merupakan teorema sudut keliling.

```text
>&spread(b,a,c)*rabc | ratsimp
```

```text
                                  b
                                  -
                                  4
```

Spread tersebut adalah b/(4r), dan terlihat bahwa sudut keliling yang menghadap tali busur b adalah setengah sudut pusatnya.

```text
>&doublespread(b/(4*r))-spread(b,r,r) | ratsimp
```

```text
                                  0
```

## 7 Contoh 6: Jarak Minimal pada Bidang

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,b,c,d,r,x,y,u);
```

### Catatan Pendahuluan

Fungsi yang memetakan titik M pada bidang ke jarak AM antara titik tetap A dan M memiliki kurva aras yang sederhana, yaitu lingkaran-lingkaran berpusat di A.

```text
>A=[-1,-1];
>function d1(x,y):=sqrt((x-A[1])^2+(y-A[2])^2)
>fcontour("d1",xmin=-2,xmax=0,ymin=-2,ymax=0,hue=1, ...
>title="Jika terlihat elips, atur jendela menjadi persegi"):
```

![Gambar 26](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-025.png)

*Gambar 26*

Grafiknya juga cukup sederhana, yaitu bagian atas sebuah kerucut.

```text
>plot3d("d1",xmin=-2,xmax=0,ymin=-2,ymax=0):
```

![Gambar 27](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-026.png)

*Gambar 27*

Tentu saja nilai minimum 0 dicapai di A.

### Dua Titik

Sekarang perhatikan fungsi MA+MB, dengan A dan B sebagai dua titik tetap. Kurva arasnya merupakan elips dengan fokus A dan B, kecuali nilai minimum AB yang konstan pada ruas garis AB.

```text
>B=[1,-1];
>function d2(x,y):=d1(x,y)+sqrt((x-B[1])^2+(y-B[2])^2)
>fcontour("d2",xmin=-2,xmax=2,ymin=-3,ymax=1,hue=1):
```

![Gambar 28](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-027.png)

*Gambar 28*

Grafiknya lebih menarik.

```text
>plot3d("d2",xmin=-2,xmax=2,ymin=-3,ymax=1):
```

![Gambar 29](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-028.png)

*Gambar 29*

Pembatasan pada garis AB lebih umum dikenal.

```text
>plot2d("abs(x+1)+abs(x-1)",xmin=-3,xmax=3):
```

![Gambar 30](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-029.png)

*Gambar 30*

### Tiga Titik

Sekarang persoalannya lebih rumit. Fungsi MA+MB+MC mencapai minimum di suatu titik pada bidang, tetapi menentukan titik tersebut tidaklah sederhana.

1) Jika salah satu sudut segitiga ABC lebih besar dari 120° (misalnya di A), maka nilai minimum dicapai di titik tersebut, yaitu AB+AC.

Contoh:

```text
>C=[-4,1];
>function d3(x,y):=d2(x,y)+sqrt((x-C[1])^2+(y-C[2])^2)
>plot3d("d3",xmin=-5,xmax=3,ymin=-4,ymax=4);
>insimg;
```

![Gambar 31](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-030.png)

*Gambar 31*

```text
>fcontour("d3",xmin=-4,xmax=1,ymin=-2,ymax=2,hue=1,title="Nilai minimum di A");
>P=(A_B_C_A)'; plot2d(P[1],P[2],add=1,color=12);
>insimg;
```

![Gambar 32](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-031.png)

*Gambar 32*

2) Jika semua sudut segitiga ABC kurang dari 120°, nilai minimum dicapai pada titik F di dalam segitiga. Titik ini merupakan satu-satunya titik yang membentuk sudut sama besar terhadap pasangan titik sudut ABC, yaitu masing-masing 120°.

```text
>C=[-0.5,1];
>plot3d("d3",xmin=-2,xmax=2,ymin=-2,ymax=2):
```

![Gambar 33](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-032.png)

*Gambar 33*

```text
>fcontour("d3",xmin=-2,xmax=2,ymin=-2,ymax=2,hue=1,title="Titik Fermat");
>P=(A_B_C_A)'; plot2d(P[1],P[2],add=1,color=12);
>insimg;
```

![Gambar 34](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-033.png)

*Gambar 34*

Membuat gambar di atas menggunakan perangkat lunak geometri merupakan kegiatan yang menarik. Sebagai contoh, terdapat perangkat lunak berbasis Java yang memiliki perintah untuk menggambar garis kontur.

Semua hal di atas ditemukan oleh seorang hakim Prancis bernama Pierre de Fermat. Ia menulis surat kepada peminat matematika lainnya, seperti pastor Marin Mersenne dan Blaise Pascal yang bekerja di bidang perpajakan. Oleh karena itu, titik unik F yang meminimumkan FA+FB+FC disebut titik Fermat segitiga. Namun, tampaknya matematikawan Italia Torriccelli telah menemukan titik tersebut beberapa tahun sebelum Fermat. Secara tradisional, titik ini tetap dilambangkan dengan F.

### Empat Titik

Langkah berikutnya adalah menambahkan titik keempat D dan mencoba meminimumkan MA+MB+MC+MD. Bayangkan Anda adalah operator televisi kabel yang ingin menentukan lokasi antena untuk melayani empat desa dengan panjang kabel seminimal mungkin.

```text
>D=[1,1];
>function d4(x,y):=d3(x,y)+sqrt((x-D[1])^2+(y-D[2])^2)
>plot3d("d4",xmin=-1.5,xmax=1.5,ymin=-1.5,ymax=1.5):
```

![Gambar 35](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-034.png)

*Gambar 35*

```text
>fcontour("d4",xmin=-1.5,xmax=1.5,ymin=-1.5,ymax=1.5,hue=1);
>P=(A_B_C_D)'; plot2d(P[1],P[2],points=1,add=1,color=12);
>insimg;
```

![Gambar 36](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-035.png)

*Gambar 36*

Nilai minimum tetap ada dan tidak dicapai pada salah satu titik sudut A, B, C, maupun D.

```text
>function f(x):=d4(x[1],x[2])
>neldermin("f",[0.2,0.2])
```

```text
[0.142858,  0.142857]
```

Pada kasus ini, koordinat titik optimal tampaknya rasional atau mendekati bilangan rasional.

Jika ABCD merupakan persegi, titik optimal diperkirakan berada di pusat ABCD.

```text
>C=[-1,1];
>plot3d("d4",xmin=-1,xmax=1,ymin=-1,ymax=1):
```

![Gambar 37](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-036.png)

*Gambar 37*

```text
>fcontour("d4",xmin=-1.5,xmax=1.5,ymin=-1.5,ymax=1.5,hue=1);
>P=(A_B_C_D)'; plot2d(P[1],P[2],add=1,color=12,points=1);
>insimg;
```

![Gambar 38](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-037.png)

*Gambar 38*

## 8 Contoh 7: Bola Dandelin dengan Povray

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,u,g1,g2,gplane,P,distcone,distplane,sol);
```

Demonstrasi ini dapat dijalankan jika POV-Ray telah terpasang dan lokasi program pvengine.exe telah dikonfigurasi.

Pertama, hitung jari-jari bola-bola tersebut.

Pada gambar di bawah, terlihat bahwa kita memerlukan dua lingkaran yang menyinggung dua garis pembentuk kerucut serta satu garis yang merepresentasikan bidang pemotong kerucut.

Gunakan file geometry.e dari Euler untuk tujuan ini.

```text
>load geometry;
```

Pertama, tentukan dua garis pembentuk kerucut.

```text
>g1 &= lineThrough([0,0],[1,a])
```

```text
                             [- a, 1, 0]
```

```text
>g2 &= lineThrough([0,0],[-1,a])
```

```text
                            [- a, - 1, 0]
```

Kemudian tentukan garis ketiga.

```text
>gplane &= lineThrough([-1,0],[1,1])
```

```text
                             [- 1, 2, 1]
```

Gambarkan semua objek yang telah diperoleh sejauh ini.

```text
>setPlotRange(-1,1,0,2);
>color(black); plotLine(gplane(),"")
>a:=2; color(blue); plotLine(g1(),""), plotLine(g2(),""):
```

![Gambar 39](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-038.png)

*Gambar 39*

Sekarang ambil sebuah titik umum pada sumbu-y.

```text
>P &= [0,u]
```

```text
                                [0, u]
```

Hitung jaraknya ke g1.

```text
>distcone &= distance(P,projectToLine(P,g1)); &distcone
```

```text
                           2               2  2
                          a  u      2     a  u
                   sqrt((------ - u)  + ---------)
                          2               2     2
                         a  + 1         (a  + 1)
```

Hitung jaraknya ke g.

```text
>distplane &= distance(P,projectToLine(P,gplane)); &distplane
```

```text
                                                2
                         u + 2     2   (2 u - 1)
                   sqrt((----- - u)  + ----------)
                           5               25
```

Tentukan pusat kedua lingkaran ketika kedua jarak tersebut sama.

```text
>sol &= solve(distcone^2=distplane^2,u); &sol
```

```text
                             2           2
             - sqrt(5) sqrt(a  + 1) + 2 a  + 2
        [u = ---------------------------------, 
                            2
                         4 a  - 1
                                                    2           2
                                      sqrt(5) sqrt(a  + 1) + 2 a  + 2
                                  u = -------------------------------]
                                                    2
                                                 4 a  - 1
```

Terdapat dua solusi.

Evaluasi solusi simbolik untuk memperoleh kedua pusat dan kedua jaraknya.

```text
>u := sol()
```

```text
[0.333333,  1]
```

```text
>dd := distplane()
```

```text
[0.149071,  0.447214]
```

Gambarkan kedua lingkaran pada bidang gambar.

```text
>color(red);
>plotCircle(circleWithCenter([0,u[1]],dd[1]),"");
>plotCircle(circleWithCenter([0,u[2]],dd[2]),"");
>insimg;
```

![Gambar 40](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-039.png)

*Gambar 40*

### Visualisasi dengan POV-Ray

Selanjutnya gambarkan semua objek menggunakan POV-Ray. Anda dapat mengubah perintah pada rangkaian perintah POV-Ray berikut dan menjalankan kembali seluruh perintah dengan Shift-Enter.

Pertama, muat fungsi-fungsi POV-Ray.

```text
>load povray;
```

Opsional: sesuaikan lokasi POV-Ray dengan instalasi komputer Anda.

```text
>defaultpovray="E:\POPray\bin\pvengine64.exe"
```

```text
E:\POPray\bin\pvengine64.exe
```

Jika POV-Ray tidak tersedia, lewati bagian Visualisasi dengan POV-Ray hingga Contoh 8. Atur adegan visualisasi dengan tepat.

```text
>povstart(zoom=11,center=[0,0,0.5],height=10°,angle=140°);
```

Selanjutnya tuliskan kedua bola ke dalam file POV-Ray.

```text
>writeln(povsphere([0,0,u[1]],dd[1],povlook(red)));
>writeln(povsphere([0,0,u[2]],dd[2],povlook(red)));
```

Kemudian buat kerucut transparan.

```text
>writeln(povcone([0,0,0],0,[0,0,a],1,povlook(lightgray,1)));
```

Buat bidang yang dibatasi oleh kerucut.

```text
>gp=gplane();
>pc=povcone([0,0,0],0,[0,0,a],1,"");
>vp=[gp[1],0,gp[2]]; dp=gp[3];
>writeln(povplane(vp,dp,povlook(blue,0.5),pc));
```

Sekarang buat dua titik pada lingkaran tempat bola-bola menyinggung kerucut.

```text
>function turnz(v) := return [-v[2],v[1],v[3]]
>P1=projectToLine([0,u[1]],g1()); P1=turnz([P1[1],0,P1[2]]);
>writeln(povpoint(P1,povlook(yellow)));
>P2=projectToLine([0,u[2]],g1()); P2=turnz([P2[1],0,P2[2]]);
>writeln(povpoint(P2,povlook(yellow)));
```

Kemudian buat dua titik tempat bola-bola menyinggung bidang. Kedua titik ini adalah fokus elips.

```text
>P3=projectToLine([0,u[1]],gplane()); P3=[P3[1],0,P3[2]];
>writeln(povpoint(P3,povlook(yellow)));
>P4=projectToLine([0,u[2]],gplane()); P4=[P4[1],0,P4[2]];
>writeln(povpoint(P4,povlook(yellow)));
```

Selanjutnya hitung titik potong P1P2 dengan bidang.

```text
>t1=scalp(vp,P1)-dp; t2=scalp(vp,P2)-dp; P5=P1+t1/(t1-t2)*(P2-P1);
>writeln(povpoint(P5,povlook(yellow)));
```

Hubungkan titik-titik tersebut dengan ruas garis.

```text
>writeln(povsegment(P1,P2,povlook(yellow)));
>writeln(povsegment(P5,P3,povlook(yellow)));
>writeln(povsegment(P5,P4,povlook(yellow)));
```

Sekarang buat pita abu-abu pada bagian tempat bola-bola menyinggung kerucut.

```text
>pcw=povcone([0,0,0],0,[0,0,a],1.01);
>pc1=povcylinder([0,0,P1[3]-defaultpointsize/2],[0,0,P1[3]+defaultpointsize/2],1);
>writeln(povintersection([pcw,pc1],povlook(gray)));
>pc2=povcylinder([0,0,P2[3]-defaultpointsize/2],[0,0,P2[3]+defaultpointsize/2],1);
>writeln(povintersection([pcw,pc2],povlook(gray)));
```

Jalankan program POV-Ray.

```text
>povend();
```

![Gambar 41](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-040.png)

*Gambar 41*

Untuk memperoleh anaglif, masukkan semua objek ke dalam fungsi scene. Fungsi ini akan digunakan dua kali kemudian.

```text
>function scene () ...
$global a,u,dd,gplane,g1,defaultpointsize;
$writeln(povsphere([0,0,u[1]],dd[1],povlook(red)));
$writeln(povsphere([0,0,u[2]],dd[2],povlook(red)));
$writeln(povcone([0,0,0],0,[0,0,a],1,povlook(lightgray,1)));
$gp=gplane();
$pc=povcone([0,0,0],0,[0,0,a],1,"");
$vp=[gp[1],0,gp[2]]; dp=gp[3];
$writeln(povplane(vp,dp,povlook(blue,0.5),pc));
$P1=projectToLine([0,u[1]],g1()); P1=turnz([P1[1],0,P1[2]]);
$writeln(povpoint(P1,povlook(yellow)));
$P2=projectToLine([0,u[2]],g1()); P2=turnz([P2[1],0,P2[2]]);
$writeln(povpoint(P2,povlook(yellow)));
$P3=projectToLine([0,u[1]],gplane()); P3=[P3[1],0,P3[2]];
$writeln(povpoint(P3,povlook(yellow)));
$P4=projectToLine([0,u[2]],gplane()); P4=[P4[1],0,P4[2]];
$writeln(povpoint(P4,povlook(yellow)));
$t1=scalp(vp,P1)-dp; t2=scalp(vp,P2)-dp; P5=P1+t1/(t1-t2)*(P2-P1);
$writeln(povpoint(P5,povlook(yellow)));
$writeln(povsegment(P1,P2,povlook(yellow)));
$writeln(povsegment(P5,P3,povlook(yellow)));
$writeln(povsegment(P5,P4,povlook(yellow)));
$pcw=povcone([0,0,0],0,[0,0,a],1.01);
$pc1=povcylinder([0,0,P1[3]-defaultpointsize/2],[0,0,P1[3]+defaultpointsize/2],1);
$writeln(povintersection([pcw,pc1],povlook(gray)));
$pc2=povcylinder([0,0,P2[3]-defaultpointsize/2],[0,0,P2[3]+defaultpointsize/2],1);
$writeln(povintersection([pcw,pc2],povlook(gray)));
$endfunction
```

Gunakan kacamata merah-sian untuk melihat efek berikut.

```text
>povanaglyph("scene",zoom=11,center=[0,0,0.5],height=10°,angle=140°);
```

![Gambar 42](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-041.png)

*Gambar 42*

## 9 Contoh 8: Geometri Bumi

Mode Euler dipakai untuk perintah numerik dan simbolik (&).

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(a,u,x,y);
```

Pada notebook ini, kita melakukan beberapa perhitungan geometri bola. Fungsi-fungsinya terdapat dalam file spherical.e pada folder contoh. Muat file tersebut terlebih dahulu.

```text
>load "spherical.e";
```

Untuk memasukkan posisi geografis, gunakan vektor berisi dua koordinat dalam radian (lintang utara dan bujur timur; nilai negatif untuk lintang selatan dan bujur barat). Berikut adalah koordinat Kampus FMIPA UNY.

```text
>FMIPA=[rad(-7,-46.467),rad(110,23.05)]
```

```text
[-0.13569,  1.92657]
```

Posisi ini dapat ditampilkan dengan sposprint (fungsi pencetak posisi pada bola).

```text
>sposprint(FMIPA) // posisi garis lintang dan garis bujur FMIPA UNY
```

```text
S 7°46.467' E 110°23.050'
```

Tambahkan dua kota lagi, yaitu Solo dan Semarang.

```text
>Solo=[rad(-7,-34.333),rad(110,49.683)]; Semarang=[rad(-6,-59.05),rad(110,24.533)];
>sposprint(Solo), sposprint(Semarang),
```

```text
S 7°34.333' E 110°49.683'
S 6°59.050' E 110°24.533'
```

Pertama, hitung vektor dari satu posisi ke posisi lain pada bola ideal. Vektor ini berbentuk \[arah,jarak\] dalam radian. Untuk menghitung jarak di Bumi, kalikan dengan jari-jari Bumi pada lintang 7°.

```text
>br=svector(FMIPA,Solo); degprint(br[1]), br[2]*rearth(7°)->km // perkiraan jarak FMIPA-Solo
```

```text
65°20'26.60''
53.8945384608
```

Ini merupakan pendekatan yang baik. Fungsi-fungsi berikut menggunakan pendekatan yang lebih baik lagi. Untuk jarak yang pendek seperti ini, hasilnya hampir sama.

```text
>esdist(FMIPA,Semarang)->" km" // perkiraan jarak FMIPA-Semarang
```

```text
Commands must be separated by semicolon or comma!
Found:  // perkiraan jarak FMIPA-Semarang (character 32)
You can disable this in the Options menu.
Error in:
esdist(FMIPA,Semarang)->" km" // perkiraan jarak FMIPA-Semaran ...
                             ^
```

Terdapat fungsi untuk menentukan arah dengan memperhitungkan bentuk elipsoid Bumi. Hasilnya kembali ditampilkan dengan format yang lebih terperinci.

```text
>sdegprint(esdir(FMIPA,Solo))
```

```text
     65.34°
```

Jumlah sudut segitiga pada permukaan bola melebihi 180°.

```text
>asum=sangle(Solo,FMIPA,Semarang)+sangle(FMIPA,Solo,Semarang)+sangle(FMIPA,Semarang,Solo); degprint(asum)
```

```text
180°0'10.77''
```

Hal ini dapat digunakan untuk menghitung luas segitiga. Catatan: untuk segitiga kecil, hasilnya kurang akurat karena galat pengurangan pada asum-pi.

```text
>(asum-pi)*rearth(48°)^2->" km^2" // perkiraan luas segitiga FMIPA-Solo-Semarang
```

```text
Commands must be separated by semicolon or comma!
Found:  // perkiraan luas segitiga FMIPA-Solo-Semarang (character 32)
You can disable this in the Options menu.
Error in:
(asum-pi)*rearth(48°)^2->" km^2" // perkiraan luas segitiga FM ...
                                ^
```

Terdapat fungsi yang menggunakan lintang rata-rata segitiga untuk menghitung jari-jari Bumi serta menangani galat pembulatan pada segitiga yang sangat kecil.

```text
>esarea(Solo,FMIPA,Semarang)->" km^2", //perkiraan yang sama dengan fungsi esarea()
```

```text
2123.64310526 km^2
```

Vektor juga dapat ditambahkan ke posisi. Vektor berisi arah dan jarak, keduanya dalam radian. Gunakan svector untuk mendapatkan vektor dan saddvector untuk menambahkan vektor ke posisi.

```text
>v=svector(FMIPA,Solo); sposprint(saddvector(FMIPA,v)), sposprint(Solo),
```

```text
S 7°34.333' E 110°49.683'
S 7°34.333' E 110°49.683'
```

Fungsi-fungsi ini mengasumsikan bola ideal. Berikut perhitungan serupa pada Bumi.

```text
>sposprint(esadd(FMIPA,esdir(FMIPA,Solo),esdist(FMIPA,Solo))), sposprint(Solo),
```

```text
S 7°34.333' E 110°49.683'
S 7°34.333' E 110°49.683'
```

Selanjutnya, gunakan contoh dengan jarak lebih jauh, yaitu Tugu Jogja dan Monas Jakarta (menggunakan Google Earth untuk mencari koordinatnya).

```text
>Tugu=[-7.7833°,110.3661°]; Monas=[-6.175°,106.811944°];
>sposprint(Tugu), sposprint(Monas)
```

```text
S 7°46.998' E 110°21.966'
S 6°10.500' E 106°48.717'
```

Menurut Google Earth, jaraknya adalah 429,66 km. Kita memperoleh pendekatan yang baik.

```text
>esdist(Tugu,Monas)->" km" // perkiraan jarak Tugu Jogja - Monas Jakarta
```

```text
Commands must be separated by semicolon or comma!
Found:  // perkiraan jarak Tugu Jogja - Monas Jakarta (character 32)
You can disable this in the Options menu.
Error in:
esdist(Tugu,Monas)->" km" // perkiraan jarak Tugu Jogja - Mona ...
                         ^
```

Arahnya sama dengan arah yang dihitung dalam Google Earth.

```text
>degprint(esdir(Tugu,Monas))
```

```text
294°17'2.85''
```

Namun, posisi tujuan yang tepat tidak lagi diperoleh ketika arah dan jarak ditambahkan ke posisi awal. Hal ini terjadi karena fungsi invers tidak dihitung secara eksak, melainkan menggunakan pendekatan jari-jari Bumi sepanjang lintasan.

```text
>sposprint(esadd(Tugu,esdir(Tugu,Monas),esdist(Tugu,Monas)))
```

```text
S 6°10.500' E 106°48.717'
```

Meskipun demikian, galatnya tidak besar.

```text
>sposprint(Monas),
```

```text
S 6°10.500' E 106°48.717'
```

Tentu saja, kita tidak dapat berlayar dengan arah kompas yang tetap dari satu tujuan ke tujuan lain jika ingin menempuh lintasan terpendek. Bayangkan Anda terbang ke timur laut dari sembarang titik di Bumi. Anda akan bergerak secara spiral menuju Kutub Utara. Lingkaran besar tidak mengikuti arah kompas yang tetap.

Perhitungan berikut menunjukkan bahwa kita akan jauh menyimpang dari tujuan yang benar jika menggunakan arah kompas yang sama selama perjalanan.

```text
>dist=esdist(Tugu,Monas); hd=esdir(Tugu,Monas);
```

Sekarang tambahkan sepersepuluh jarak sebanyak 10 kali dengan menggunakan arah menuju Monas yang diperoleh di Tugu.

```text
>p=Tugu; loop 1 to 10; p=esadd(p,hd,dist/10); end;
```

Hasilnya jauh menyimpang.

```text
>sposprint(p), skmprint(esdist(p,Monas))
```

```text
S 6°11.250' E 106°48.372'
     1.529km
```

Sebagai contoh lain, ambil dua titik di Bumi dengan lintang yang sama.

```text
>P1=[30°,10°]; P2=[30°,50°];
```

Lintasan terpendek dari P1 ke P2 bukanlah lingkaran lintang 30°, melainkan lintasan yang lebih pendek dengan arah awal di P1 sebesar 10° lebih ke utara.

```text
>sdegprint(esdir(P1,P2))
```

```text
     79.69°
```

Namun, jika mengikuti arah kompas tersebut secara tetap, kita akan bergerak secara spiral menuju Kutub Utara. Oleh karena itu, arah harus disesuaikan sepanjang perjalanan. Untuk pendekatan kasar, sesuaikan arah setiap sepersepuluh jarak total.

```text
>p=P1;  dist=esdist(P1,P2); ...
>  loop 1 to 10; dir=esdir(p,P2); sdegprint(dir), p=esadd(p,dir,dist/10); end;
```

```text
     79.69°
     81.67°
     83.71°
     85.78°
     87.89°
     90.00°
     92.12°
     94.22°
     96.29°
     98.33°
```

Jarak yang diperoleh tidak tepat karena galat akan bertambah jika arah yang sama dipertahankan terlalu lama.

```text
>skmprint(esdist(p,P2))
```

```text
     0.203km
```

Pendekatan yang baik diperoleh jika arah disesuaikan setiap seperseratus jarak total dari Tugu ke Monas.

```text
>p=Tugu; dist=esdist(Tugu,Monas); ...
>  loop 1 to 100; p=esadd(p,esdir(p,Monas),dist/100); end;
>skmprint(esdist(p,Monas))
```

```text
     0.000km
```

Untuk keperluan navigasi, gunakan fungsi navigate untuk memperoleh rangkaian posisi GPS di sepanjang lingkaran besar menuju Monas.

```text
>load spherical; v=navigate(Tugu,Monas,10); ...
>  loop 1 to rows(v); sposprint(v[#]), end;
```

```text
S 7°46.998' E 110°21.966'
S 7°37.422' E 110°0.573'
S 7°27.829' E 109°39.196'
S 7°18.219' E 109°17.834'
S 7°8.592' E 108°56.488'
S 6°58.948' E 108°35.157'
S 6°49.289' E 108°13.841'
S 6°39.614' E 107°52.539'
S 6°29.924' E 107°31.251'
S 6°20.219' E 107°9.977'
S 6°10.500' E 106°48.717'
```

Tuliskan fungsi untuk menggambar Bumi, kedua posisi, dan posisi-posisi di antaranya.

```text
>function testplot ...
$useglobal;
$plotearth;
$plotpos(Tugu,"Tugu Jogja"); plotpos(Monas,"Tugu Monas");
$plotposline(v);
$endfunction
```

Sekarang gambarkan semuanya.

```text
>plot3d("testplot",angle=25, height=6,>own,>user,zoom=4):
```

![Gambar 43](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-042.png)

*Gambar 43*

Gunakan plot3d untuk mendapatkan tampilan anaglif. Efeknya terlihat sangat baik dengan kacamata merah-sian.

```text
>plot3d("testplot",angle=25,height=6,distance=5,own=1,anaglyph=1,zoom=4):
```

![Gambar 44](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-043.png)

*Gambar 44*

## 10 Latihan

1\. Gambarlah segi-n beraturan jika diketahui titik pusat O, n, dan jarak titik pusat ke titik-titik sudut segi-n tersebut (jari-jari lingkaran luar segi-n), r.

Petunjuk:

- Besar sudut pusat yang menghadap masing-masing sisi segi-n adalah (360/n).
- Titik-titik sudut segi-n merupakan perpotongan lingkaran luar segi-n dan garis-garis yang

melalui pusat dan saling membentuk sudut sebesar kelipatan (360/n).

- Untuk n ganjil, pilih salah satu titik sudut adalah di atas.
- Untuk n genap, pilih 2 titik di kanan dan kiri lurus dengan titik pusat.
- Anda dapat menggambar segi-3, 4, 5, 6, 7, dst beraturan.

### Jawaban Latihan 1: Segi-n beraturan

#### (1) Uraian materi (teori)

Segi-n beraturan mempunyai n sisi sama panjang dan n sudut dalam sama besar. Jika O=(h,k) adalah pusat dan r\>0 adalah jari-jari lingkaran luar, sudut pusat antara dua titik sudut berurutan adalah 2\*pi/n radian (360/n derajat). Titik sudut ke-j adalah (h+r\*cos(theta0+2\*pi\*j/n), k+r\*sin(theta0+2\*pi\*j/n)), untuk j=0,...,n-1. Untuk n ganjil digunakan theta0=pi/2, sedangkan untuk n genap theta0=0. Tambahkan j=n untuk menutup gambar.

#### (2) Penyelesaian masalah menggunakan EMT

Karena soal tidak menentukan nilai O, n, dan r, ambil O=(1,2), r=4. Contoh pertama n=5, kemudian n=6. Nilai n dapat diganti dengan bilangan bulat minimal 3.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>aspect(1); color(1);
>asO=[1,2]; asr=4; asn=5;
>asalpha=pi/2*(asn-2*floor(asn/2)); ast=asalpha+2*pi*(0:asn)/asn;
>asx=asO[1]+asr*cos(ast); asy=asO[2]+asr*sin(ast);
```

Tampilkan koordinat titik sudut dalam dua baris, tanpa mengulang titik pertama.

```text
>asx[1:asn], asy[1:asn]
```

```text
[1,  -2.80423,  -1.35114,  3.35114,  4.80423]
[6,  3.23607,  -1.23607,  -1.23607,  3.23607]
```

```text
>360/asn, 2*asr*sin(pi/asn)
```

```text
72
4.70228201834
```

```text
>setPlotRange(-5,7,-4,8); color(blue); plotCircle(circleWithCenter(asO,asr),"Lingkaran luar"); color(1);
>plot2d(asx,asy,>add); plotPoint(asO,"O"); plotPoint([asx[1],asy[1]],"V1"):
```

![Gambar 45](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-044.png)

*Gambar 45*

Periksa jarak setiap titik sudut ke pusat. Semua hasil harus sama dengan r.

```text
>sqrt((asx-asO[1])^2+(asy-asO[2])^2)
```

```text
[4,  4,  4,  4,  4,  4]
```

Contoh kedua: segi enam beraturan dengan pusat dan jari-jari yang sama.

```text
>asn=6; asalpha=pi/2*(asn-2*floor(asn/2)); ast=asalpha+2*pi*(0:asn)/asn;
>asx=asO[1]+asr*cos(ast); asy=asO[2]+asr*sin(ast);
>asx[1:asn], asy[1:asn]
```

```text
[5,  3,  -1,  -3,  -1,  3]
[2,  5.4641,  5.4641,  2,  -1.4641,  -1.4641]
```

```text
>360/asn, 2*asr*sin(pi/asn)
```

```text
60
4
```

```text
>setPlotRange(-5,7,-4,8); color(blue); plotCircle(circleWithCenter(asO,asr),"Lingkaran luar"); color(1);
>plot2d(asx,asy,>add); plotPoint(asO,"O"); plotPoint([asx[1],asy[1]],"V1"); plotPoint([asx[4],asy[4]],"V4"):
```

![Gambar 46](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-045.png)

*Gambar 46*

#### (3) Penjelasan hasil penyelesaian

Segi lima mempunyai sudut pusat 72 derajat dan panjang sisi 8\*sin(pi/5) (sekitar 4,7023). Titik sudut pertama (1,6) berada di atas pusat. Segi enam mempunyai sudut pusat 60 derajat dan panjang sisi 4. Titik sudut (5,2) dan (-3,2) berada di kanan dan kiri pusat. Semua titik sudut berjarak 4 satuan dari O. Rumus tersebut berlaku untuk setiap n bulat minimal 3.

2\. Gambarlah suatu parabola yang melalui 3 titik yang diketahui.

Petunjuk:

- Misalkan persamaan parabolanya y= ax^2+bx+c.
- Substitusikan koordinat titik-titik yang diketahui ke persamaan tersebut.
- Selesaikan SPL yang terbentuk untuk mendapatkan nilai-nilai a, b, c.

### Jawaban Latihan 2: Parabola melalui tiga titik

#### (1) Uraian materi (teori)

Parabola vertikal mempunyai bentuk y=a\*x^2+b\*x+c, dengan a tidak sama dengan nol. Substitusi tiga titik dengan absis berbeda menghasilkan sistem persamaan linear (SPL) dengan tiga variabel a, b, dan c. Jika hasil a=0, kurva yang diperoleh bukan parabola melainkan garis.

#### (2) Penyelesaian masalah menggunakan EMT

Ambil tiga titik A=(-1,6), B=(1,2), C=(3,6). Substitusi menghasilkan a-b+c=6, a+b+c=2, dan 9\*a+3\*b+c=6.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>aspect(1); color(1);
>asA=[-1,6]; asB=[1,2]; asC=[3,6];
>asM=[asA[1]^2,asA[1],1;asB[1]^2,asB[1],1;asC[1]^2,asC[1],1]; asY=[asA[2];asB[2];asC[2]];
>asM, asY
```

```text
            1            -1             1 
            1             1             1 
            9             3             1 
            6 
            2 
            6 
```

Operator backslash menyelesaikan SPL asM\*koefisien=asY secara numerik.

```text
>asCoef=asM\asY; asCoef
```

```text
            1 
           -2 
            3 
```

```text
>asa=asCoef[1,1]; asb=asCoef[2,1]; asc=asCoef[3,1];
```

Hitung puncak dan periksa nilai y pada masing-masing absis.

```text
>ash=-asb/(2*asa); ask=asa*ash^2+asb*ash+asc; asV=[ash,ask]; asV
```

```text
[1,  2]
```

```text
>asxx=[asA[1],asB[1],asC[1]]; asa*asxx^2+asb*asxx+asc
```

```text
[6,  2,  6]
```

```text
>ast=linspace(-2,4,300); plot2d(ast,asa*ast^2+asb*ast+asc,a=-3,b=5,c=0,d=12,square=1,title="Parabola melalui tiga titik");
>plotPoint(asA,"A"); plotPoint(asB,"B"); plotPoint(asC,"C"); plotPoint(asV,"V"):
```

![Gambar 47](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-046.png)

*Gambar 47*

#### (3) Penjelasan hasil penyelesaian

Koefisien yang diperoleh adalah a=1, b=-2, c=3. Persamaan parabolanya y=x^2-2\*x+3=(x-1)^2+2. Parabola membuka ke atas dengan puncak V=(1,2). Substitusi x=-1, 1, dan 3 menghasilkan y=6, 2, dan 6, sesuai ketiga titik yang diberikan.

3\. Gambarlah suatu segi-4 yang diketahui keempat titik sudutnya, misalnya A, B, C, D.

- Tentukan apakah segi-4 tersebut merupakan segi-4 garis singgung (sisi-sisinya

merupakan garis singgung lingkaran yang sama yakni lingkaran dalam segi-4 tersebut).

- Suatu segi-4 merupakan segi-4 garis singgung apabila keempat garis bagi sudutnya

bertemu di satu titik.

- Jika segi-4 tersebut merupakan segi-4 garis singgung, gambar lingkaran dalamnya.

- Tunjukkan bahwa syarat suatu segi-4 merupakan segi-4 garis singgung apabila hasil kali

panjang sisi-sisi yang berhadapan sama.

### Jawaban Latihan 3: Segi empat garis singgung

#### (1) Uraian materi (teori)

Segi empat cembung garis singgung mempunyai lingkaran dalam yang menyinggung keempat sisi. Pusat I adalah perpotongan garis bagi sudut dalam, dan jarak tegak lurus I ke semua sisi sama dengan jari-jari r. Catatan koreksi terhadap petunjuk soal: teorema Pitot menyatakan bahwa JUMLAH panjang sisi berhadapan sama, yaitu AB+CD=BC+DA, bukan hasil kali. Jika panjang dua ruas singgung dari A, B, C, D masing-masing p, q, s, t, maka AB=p+q, BC=q+s, CD=s+t, DA=t+p. Kedua jumlah sisi berhadapan sama dengan p+q+s+t. Ini membuktikan syarat yang benar untuk segi empat garis singgung.

#### (2) Penyelesaian masalah menggunakan EMT

Ambil trapesium cembung A=(0,0), B=(12,0), C=(4,6), D=(0,6). Contoh ini dipilih agar jumlah sisi berhadapan sama, tetapi hasil kalinya berbeda.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>aspect(1); color(1);
>asA=[0,0]; asB=[12,0]; asC=[4,6]; asD=[0,6];
>asAB=distance(asA,asB); asBC=distance(asB,asC); asCD=distance(asC,asD); asDA=distance(asD,asA);
>asAB, asBC, asCD, asDA
```

```text
12
10
4
6
```

```text
>asAB+asCD, asBC+asDA
```

```text
16
16
```

```text
>asAB*asCD, asBC*asDA
```

```text
48
60
```

Tentukan empat garis bagi sudut dalam. Argumen tengah angleBisector adalah titik sudut.

```text
>asga=angleBisector(asD,asA,asB); asgb=angleBisector(asA,asB,asC); asgc=angleBisector(asB,asC,asD); asgd=angleBisector(asC,asD,asA);
>asI=lineIntersection(asga,asgb); asI
```

```text
[3,  3]
```

Periksa apakah I juga berada pada dua garis bagi lainnya. Hasil jarak harus nol (hingga galat pembulatan).

```text
>distance(asI,projectToLine(asI,asgc)), distance(asI,projectToLine(asI,asgd))
```

```text
0
0
```

Tentukan titik singgung melalui proyeksi pusat ke keempat garis sisi.

```text
>asT1=projectToLine(asI,lineThrough(asA,asB)); asT2=projectToLine(asI,lineThrough(asB,asC)); asT3=projectToLine(asI,lineThrough(asC,asD)); asT4=projectToLine(asI,lineThrough(asD,asA));
>asT1, asT2, asT3, asT4
```

```text
[3,  0]
[4.8,  5.4]
[3,  6]
[0,  3]
```

```text
>asr=distance(asI,asT1); asr, distance(asI,asT2), distance(asI,asT3), distance(asI,asT4)
```

```text
3
3
3
3
```

Gambarkan segi empat dan garis bagi sudut.

```text
>setPlotRange(-2,14,-5,11); plotSegment(asA,asB,""); plotSegment(asB,asC,""); plotSegment(asC,asD,""); plotSegment(asD,asA,"");
>plotPoint(asA,"A"); plotPoint(asB,"B"); plotPoint(asC,"C"); plotPoint(asD,"D");
>color(blue); plotSegment(asA,asI,""); plotSegment(asB,asI,""); plotSegment(asC,asI,""); plotSegment(asD,asI,"");
>color(red); plotCircle(circleWithCenter(asI,asr),""); color(1); plotPoint(asI,"I");
>plotPoint(asT1,"T1"); plotPoint(asT2,"T2"); plotPoint(asT3,"T3"); plotPoint(asT4,"T4"):
```

![Gambar 48](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-047.png)

*Gambar 48*

#### (3) Penjelasan hasil penyelesaian

Panjang AB=12, BC=10, CD=4, DA=6. Jumlah sisi berhadapan adalah 16 dan 16, tetapi hasil kalinya adalah 48 dan 60. Keempat garis bagi sudut dalam bertemu di I=(3,3). Proyeksi I pada setiap sisi menghasilkan T1=(3,0), T2=(4,8;5,4), T3=(3,6), dan T4=(0,3); semuanya terletak pada ruas sisi masing-masing. Jarak keempat titik singgung dari I adalah 3. Jadi segi empat ini benar-benar merupakan segi empat garis singgung dengan persamaan lingkaran dalam (x-3)^2+(y-3)^2=9. Contoh ini sekaligus membantah syarat hasil kali pada soal.

4\. Gambarlah suatu elips jika diketahui kedua titik fokusnya, misalnya P dan Q. Ingat elips dengan fokus P dan Q adalah tempat kedudukan titik-titik yang jumlah jarak ke P dan ke Q selalu sama (konstan).

### Jawaban Latihan 4: Elips berdasarkan dua fokus

#### (1) Uraian materi (teori)

Elips adalah himpunan titik X dengan XP+XQ=2\*a, dengan 2\*a lebih besar daripada jarak P ke Q. Pusat O adalah titik tengah P dan Q, c=PQ/2, serta b=sqrt(a^2-c^2). Dua fokus saja belum menentukan satu elips; nilai 2\*a harus ditentukan. Untuk fokus dengan arah sembarang, vektor satuan u=(Q-P)/PQ sejajar sumbu mayor dan v=(-u\_y,u\_x) tegak lurusnya. Parameter titik elips adalah O+a\*cos(t)\*u+b\*sin(t)\*v.

#### (2) Penyelesaian masalah menggunakan EMT

Ambil P=(-3,-4), Q=(3,4), dan jumlah jarak tetap 26 satuan agar diperoleh elips dengan sumbu mayor miring.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>aspect(1); color(1);
>asP=[-3,-4]; asQ=[3,4]; asO=(asP+asQ)/2; asc=distance(asP,asQ)/2; asa=13; asb=sqrt(asa^2-asc^2);
>asO, asa, asb, asc
```

```text
[0,  0]
13
12
5
```

```text
>asu=(asQ-asP)/(2*asc); asv=[-asu[2],asu[1]]; asu, asv
```

```text
[0.6,  0.8]
[-0.8,  0.6]
```

```text
>ast=linspace(0,2*pi,360);
>asx=asO[1]+asa*cos(ast)*asu[1]+asb*sin(ast)*asv[1]; asy=asO[2]+asa*cos(ast)*asu[2]+asb*sin(ast)*asv[2];
>plot2d(asx,asy,a=-15,b=15,c=-15,d=15,square=1,title="Elips dengan sumbu mayor miring");
>plotPoint(asP,"P"); plotPoint(asQ,"Q"); plotPoint(asO,"O");
>color(blue); plotSegment(asO-asa*asu,asO+asa*asu,""); plotSegment(asO-asb*asv,asO+asb*asv,""); color(1):
```

![Gambar 49](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-048.png)

*Gambar 49*

Uji titik X=O+b\*v pada elips, lalu hitung jumlah jarak ke fokus.

```text
>asX=asO+asb*asv; asX
```

```text
[-9.6,  7.2]
```

```text
>distance(asX,asP), distance(asX,asQ), distance(asX,asP)+distance(asX,asQ)
```

```text
13
13
26
```

#### (3) Penjelasan hasil penyelesaian

O=(0,0), a=13, c=5, dan b=12. Vektor satuan sumbu mayor (3/5,4/5) dan sumbu minor (-4/5,3/5). Persamaan elips adalah ((3\*x+4\*y)/5)^2/169+((-4\*x+3\*y)/5)^2/144=1. Panjang sumbu mayor 26, sumbu minor 24. Titik uji X=(-9,6;7,2) mempunyai jarak 13 ke tiap fokus, sehingga jumlahnya 26 satuan, sesuai definisi.

5\. Gambarlah suatu hiperbola jika diketahui kedua titik fokusnya, misalnya P dan Q. Ingat elips dengan fokus P dan Q adalah tempat kedudukan titik-titik yang selisih jarak ke P dan ke Q selalu sama (konstan).

### Jawaban Latihan 5: Hiperbola berdasarkan dua fokus

#### (1) Uraian materi (teori)

Catatan: kata elips pada petunjuk soal nomor 5 seharusnya hiperbola. Hiperbola adalah himpunan titik X dengan nilai mutlak selisih jarak \|XP-XQ\|=2\*a. Untuk hiperbola tidak degenerat, 0\<2\*a\<PQ. Dua fokus saja belum menentukan satu hiperbola. Jika fokus mendatar, pusat O=(h,k), c=PQ/2, dan b=sqrt(c^2-a^2), persamaan baku hiperbola adalah (x-h)^2/a^2-(y-k)^2/b^2=1. Kedua cabang dapat digambar menggunakan parameter x=h+/-a\*cosh(t), y=k+b\*sinh(t).

#### (2) Penyelesaian masalah menggunakan EMT

Ambil fokus P=(-5,0), Q=(5,0), dan selisih jarak mutlak tetap 6 satuan.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>aspect(1); color(1);
>asP=[-5,0]; asQ=[5,0]; asO=(asP+asQ)/2; asc=distance(asP,asQ)/2; asa=3; asb=sqrt(asc^2-asa^2);
>asO, asa, asb, asc
```

```text
[0,  0]
3
4
5
```

```text
>ast=linspace(-1.6,1.6,320);
>plot2d(asO[1]+asa*cosh(ast),asO[2]+asb*sinh(ast),a=-12,b=12,c=-12,d=12,square=1,title="Hiperbola berdasarkan dua fokus");
>plot2d(asO[1]-asa*cosh(ast),asO[2]+asb*sinh(ast),>add);
>color(blue); plotLine([asb,-asa,0],""); plotLine([asb,asa,0],""); color(1);
>plotPoint(asP,"P"); plotPoint(asQ,"Q"); plotPoint(asO,"O"); plotPoint([asa,0],"V1"); plotPoint([-asa,0],"V2"):
```

![Gambar 50](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-049.png)

*Gambar 50*

Verifikasi titik pada masing-masing cabang. cosh(log(2))=1,25 dan sinh(log(2))=0,75.

```text
>asX=[asa*cosh(log(2)),asb*sinh(log(2))]; asW=[-asX[1],asX[2]]; asX, asW
```

```text
[3.75,  3]
[-3.75,  3]
```

```text
>distance(asX,asP), distance(asX,asQ), abs(distance(asX,asP)-distance(asX,asQ))
```

```text
9.25
3.25
6
```

```text
>distance(asW,asP), distance(asW,asQ), abs(distance(asW,asP)-distance(asW,asQ))
```

```text
3.25
9.25
6
```

#### (3) Penjelasan hasil penyelesaian

Pusat O=(0,0), a=3, b=4, c=5. Persamaan hiperbola adalah x^2/9-y^2/16=1, dengan puncak (+/-3,0), asimtot y=+/-4\*x/3, dan eksentrisitas 5/3. Pada titik X=(3,75;3), jarak ke P dan Q masing-masing 9,25 dan 3,25. Pada titik W=(-3,75;3), jaraknya terbalik. Selisih mutlak kedua jarak adalah 6 pada kedua cabang, sesuai definisi hiperbola.

Rujukan sintaks jawaban: dokumentasi EMT Geometry in Euler (<https://eumat.sourceforge.net/reference/geometry.html>), Solving Linear Systems (<https://eumat.sourceforge.net/reference/linalg.html>), dan 2D Graphics (<https://eumat.sourceforge.net/Programs/02%20-%202D%20Graphics.html>).

## 11 LATIHAN TAMBAHAN GEOMETRI ANALITIK DENGAN EMT

Bagian ini memuat sebelas latihan tambahan yang disusun menurut daftar topik tugas. Setiap latihan terdiri atas uraian materi, penyelesaian soal menggunakan EMT, dan penjelasan hasil. Jalankan perintah secara berurutan. Perintah numerik dan grafik menggunakan mode Euler; tidak diperlukan mode Maxima untuk perhitungan pada bagian ini. Nama variabel tambahan diawali lt untuk mengurangi benturan dengan variabel pada contoh sebelumnya.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry;
>reset; aspect(1); color(1);
```

Rujukan teori: OpenStax, Intermediate Algebra 2e, bagian 11.1 (jarak, titik tengah, dan lingkaran); OpenStax, Calculus Volume 2, bagian 7.5 (irisan kerucut). Rujukan fungsi: dokumentasi resmi EMT, Geometry in Euler. Buku pada Google Drive dosen belum diperiksa; uraian berikut menggunakan konsep geometri analitik standar.

### Latihan 1: Memanggil Program Geometri

#### (1) Uraian materi (teori)

Program geometry.e menyediakan fungsi geometri numerik dan simbolik. Dalam bidang Kartesius, titik direpresentasikan dengan vektor \[x,y\]. Fungsi distance menghitung jarak, sedangkan plotPoint menggambar titik. Fungsi lineThrough menghasilkan tiga koefisien \[a,b,c\] untuk persamaan ax+by=c.

#### (2) Penyelesaian masalah/soal menggunakan EMT

**a. Panggil program geometry.e.**

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load geometry
```

```text
Numerical and symbolic geometry.
```

**b. Tampilkan daftar fungsi. Tekan F1 untuk membuka jendela Help, ketik geometry.e pada kotak pencarian, lalu tekan Enter. Daftar beberapa fungsi utama juga ditampilkan melalui perintah berikut.**

```text
>"setPlotRange, plotPoint, plotSegment, plotLine, plotCircle"
```

```text
setPlotRange, plotPoint, plotSegment, plotLine, plotCircle
```

```text
>"lineThrough, lineIntersection, distance, areaTriangle, circleThrough"
```

```text
lineThrough, lineIntersection, distance, areaTriangle, circleThrough
```

```text
>"circleWithCenter, getCircleCenter, getCircleRadius, angleBisector, middlePerpendicular"
```

```text
circleWithCenter, getCircleCenter, getCircleRadius, angleBisector, middlePerpendicular
```

```text
>"perpendicular, projectToLine, lineCircleIntersections, circleCircleIntersections"
```

```text
perpendicular, projectToLine, lineCircleIntersections, circleCircleIntersections
```

**c. Definisikan titik A(2,3) dan B(6,5), lalu gunakan fungsi plotPoint dan lineThrough.**

```text
>ltA=[2,3]; ltB=[6,5]; ltA, ltB
```

```text
[2,  3]
[6,  5]
```

```text
>setPlotRange(-2,9,-2,8); plotPoint(ltA,"A"); plotPoint(ltB,"B"):
```

![Gambar 51](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-050.png)

*Gambar 51*

```text
>lineThrough(ltA,ltB)
```

```text
[-2,  4,  8]
```

#### (3) Penjelasan hasil penyelesaian

Titik A dan B terletak di kuadran I. Persamaan garis melalui keduanya adalah x-2y=-4, atau bentuk kelipatannya. Program geometry.e berhasil digunakan apabila fungsi tersebut menghasilkan grafik dan koefisien garis tanpa galat.

### Latihan 2: Pengaturan Bidang Koordinat

#### (1) Uraian materi (teori)

Bidang Kartesius terdiri atas dua sumbu yang saling tegak lurus. Rentang koordinat menentukan bagian bidang yang terlihat, tetapi tidak mengubah koordinat maupun jarak titik. Fungsi setPlotRange(xmin,xmax,ymin,ymax) mengatur batas bidang.

#### (2) Penyelesaian masalah/soal menggunakan EMT

**a. Atur sumbu X dari -10 sampai 10 dan sumbu Y dari -8 sampai 8.**

```text
>setPlotRange(-10,10,-8,8):
```

![Gambar 52](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-051.png)

*Gambar 52*

**b. Gambarkan A(-4,3), B(5,-2), dan C(2,6).**

```text
>ltA=[-4,3]; ltB=[5,-2]; ltC=[2,6];
>plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"):
```

![Gambar 53](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-052.png)

*Gambar 53*

**c. Ubah rentang kedua sumbu menjadi -15 sampai 15, kemudian gambar kembali titik yang sama.**

```text
>setPlotRange(-15,15,-15,15); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"):
```

![Gambar 54](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-053.png)

*Gambar 54*

#### (3) Penjelasan hasil penyelesaian

A berada di kuadran II, B di kuadran IV, dan C di kuadran I. Rentang kedua lebih luas sehingga titik tampak lebih dekat satu sama lain pada layar. Koordinat ketiganya tidak berubah.

### Latihan 3: Visualisasi Objek Geometri

#### (1) Uraian materi (teori)

Titik menyatakan posisi; ruas garis menghubungkan dua titik ujung, sedangkan garis memanjang tanpa batas. Segi banyak dibentuk oleh ruas garis tertutup. Lingkaran adalah himpunan titik yang berjarak tetap dari pusat. Elips memiliki jumlah jarak tetap terhadap dua fokus, parabola memiliki jarak yang sama ke fokus dan garis arah, sedangkan hiperbola memiliki selisih mutlak jarak tetap ke dua fokus.

#### (2) Penyelesaian masalah/soal menggunakan EMT

**a. Gambarkan titik A(3,4).**

```text
>setPlotRange(7); plotPoint([3,4],"A(3,4)"):
```

![Gambar 55](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-054.png)

*Gambar 55*

**b. Gambarkan ruas garis AB dengan A(-2,1), B(4,5).**

```text
>ltA=[-2,1]; ltB=[4,5]; setPlotRange(7); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotSegment(ltA,ltB,"AB"):
```

![Gambar 56](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-055.png)

*Gambar 56*

**c. Gambarkan garis y=2x-3, yaitu 2x-y=3.**

```text
>ltg=[2,-1,3]; setPlotRange(8); plotLine(ltg,"y=2x-3"):
```

![Gambar 57](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-056.png)

*Gambar 57*

**d. Gambarkan segi lima A(0,0), B(4,0), C(6,3), D(2,6), E(-2,3).**

```text
>ltA=[0,0]; ltB=[4,0]; ltC=[6,3]; ltD=[2,6]; ltE=[-2,3];
>setPlotRange(-4,8,-3,9); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"); plotPoint(ltD,"D"); plotPoint(ltE,"E");
>plotSegment(ltA,ltB,""); plotSegment(ltB,ltC,""); plotSegment(ltC,ltD,""); plotSegment(ltD,ltE,""); plotSegment(ltE,ltA,""):
```

![Gambar 58](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-057.png)

*Gambar 58*

**e. Gambarkan lingkaran (x-2)^2+(y-3)^2=16.**

```text
>ltO=[2,3]; ltr=4; ltc=circleWithCenter(ltO,ltr);
>setPlotRange(-5,9,-4,10); plotCircle(ltc,"Lingkaran"); plotPoint(ltO,"O"):
```

![Gambar 59](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-058.png)

*Gambar 59*

**f. Gambarkan elips x^2/25+y^2/9=1. Gunakan parameter x=5\*cos(t), y=3\*sin(t).**

```text
>ltt=linspace(0,2*pi,360); plot2d(5*cos(ltt),3*sin(ltt),a=-7,b=7,c=-7,d=7,square=1,title="Elips"):
```

![Gambar 60](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-059.png)

*Gambar 60*

**g. Gambarkan parabola y^2=8x. Ambil y=t dan x=t^2/8.**

```text
>ltt=linspace(-8,8,320); plot2d(ltt^2/8,ltt,a=-2,b=10,c=-9,d=9,square=1,title="Parabola y^2=8x"):
```

![Gambar 61](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-060.png)

*Gambar 61*

**h. Gambarkan hiperbola x^2/9-y^2/16=1. Gunakan x=+/-3\*cosh(t), y=4\*sinh(t).**

```text
>ltt=linspace(-1.5,1.5,300); plot2d(3*cosh(ltt),4*sinh(ltt),a=-11,b=11,c=-11,d=11,square=1,title="Hiperbola");
>plot2d(-3*cosh(ltt),4*sinh(ltt),add=1):
```

![Gambar 62](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-061.png)

*Gambar 62*

**i. Gambarkan daerah irisan dua lingkaran berjari-jari 4 dengan pusat O1(0,0) dan O2(4,0). Batas irisan terdiri dari dua busur dengan titik potong (2,+/-sqrt(12)).**

```text
>ltt=linspace(-pi/3,pi/3,180); ltu=linspace(2*pi/3,4*pi/3,180);
>ltxx=(4*cos(ltt))|(4+4*cos(ltu)); ltyy=(4*sin(ltt))|(4*sin(ltu));
>plot2d(ltxx,ltyy,a=-5,b=9,c=-7,d=7,square=1,filled=1,style="/",fillcolor=lightgray,title="Daerah irisan dua lingkaran");
>ltt=linspace(0,2*pi,360); plot2d(4*cos(ltt),4*sin(ltt),add=1); plot2d(4+4*cos(ltt),4*sin(ltt),add=1);
>plotPoint([0,0],"O1"); plotPoint([4,0],"O2"); plotPoint([2,sqrt(12)],"P"); plotPoint([2,-sqrt(12)],"Q"):
```

![Gambar 63](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-062.png)

*Gambar 63*

#### (3) Penjelasan hasil penyelesaian

Ruas AB memiliki dua ujung, sedangkan garis y=2x-3 melintasi batas bidang. Segi lima tertutup memiliki lima sisi. Lingkaran berpusat di (2,3) dengan jari-jari 4. Elips mempunyai setengah sumbu mayor 5 dan minor 3; parabola membuka ke kanan dengan puncak (0,0); hiperbola mempunyai dua cabang mendatar dengan puncak (+/-3,0). Daerah arsiran adalah himpunan titik di dalam kedua lingkaran sekaligus. Batasnya berpotongan di (2,2\*sqrt(3)) dan (2,-2\*sqrt(3)).

### Latihan 4: Titik Tengah dan Titik Potong

#### (1) Uraian materi (teori)

Titik tengah M dari A(x1,y1) dan B(x2,y2) adalah ((x1+x2)/2,(y1+y2)/2). Titik potong dua objek memenuhi persamaan kedua objek secara bersamaan. Dua garis tidak sejajar memiliki satu titik potong. Garis dan lingkaran atau dua lingkaran berbeda dapat memiliki nol, satu, atau dua titik potong.

#### (2) Penyelesaian masalah/soal menggunakan EMT

**a. Tentukan titik tengah A(-3,5) dan B(7,-1).**

```text
>ltA=[-3,5]; ltB=[7,-1]; ltM=(ltA+ltB)/2; ltM
```

```text
[2,  2]
```

```text
>distance(ltA,ltM), distance(ltM,ltB)
```

```text
5.83095189485
5.83095189485
```

```text
>setPlotRange(9); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotSegment(ltA,ltB,"AB"); plotPoint(ltM,"M"):
```

![Gambar 64](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-063.png)

*Gambar 64*

**b. Tentukan titik potong garis 2x+y=8 dan x-y=1.**

```text
>ltg=[2,1,8]; lth=[1,-1,1]; ltP=lineIntersection(ltg,lth); ltP
```

```text
[3,  2]
```

```text
>2*ltP[1]+ltP[2], ltP[1]-ltP[2]
```

```text
8
1
```

```text
>setPlotRange(8); plotLine(ltg,"g"); plotLine(lth,"h"); plotPoint(ltP,"P"):
```

![Gambar 65](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-064.png)

*Gambar 65*

**c. Tentukan titik potong y=x+1 dan x^2+y^2=25. Substitusi menghasilkan x^2+x-12=0.**

```text
>ltg=[1,-1,-1]; ltc=circleWithCenter([0,0],5);
>{ltP,ltQ,ltf}=lineCircleIntersections(ltg,ltc); ltP, ltQ
```

```text
[-4,  -3]
[3,  4]
```

```text
>setPlotRange(7); plotLine(ltg,"g"); plotCircle(ltc,"c"); plotPoint(ltP,"P"); plotPoint(ltQ,"Q"):
```

![Gambar 66](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-065.png)

*Gambar 66*

**d. Tentukan titik potong x^2+y^2=25 dan (x-6)^2+y^2=25. Pengurangan kedua persamaan memberikan x=3.**

```text
>ltc1=circleWithCenter([0,0],5); ltc2=circleWithCenter([6,0],5);
>{ltP,ltQ,ltf}=circleCircleIntersections(ltc1,ltc2); ltP, ltQ
```

```text
[3,  4]
[3,  -4]
```

```text
>setPlotRange(-6,12,-9,9); plotCircle(ltc1,"c1"); plotCircle(ltc2,"c2"); plotPoint(ltP,"P"); plotPoint(ltQ,"Q"):
```

![Gambar 67](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-066.png)

*Gambar 67*

#### (3) Penjelasan hasil penyelesaian

**a. M=(2,2), dan kedua bagian AB memiliki panjang sqrt(34). b. Kedua garis berpotongan di (3,2). c. Garis memotong lingkaran di (3,4) dan (-4,-3). d. Kedua lingkaran berpotongan di (3,4) dan (3,-4). Urutan titik P dan Q dapat berbeda tanpa mengubah hasil matematis.**

### Latihan 5: Persamaan Garis

#### (1) Uraian materi (teori)

Garis melalui A dan B dapat dituliskan sebagai ax+by=c; vektor \[a,b\] adalah vektor normal. Garis sumbu ruas garis melalui titik tengah dan tegak lurus ruas tersebut. Garis bagi sudut membagi sudut menjadi dua sudut sama besar. Garis berat menghubungkan titik sudut dengan titik tengah sisi di hadapannya. Garis tinggi melalui titik sudut dan tegak lurus sisi di hadapannya.

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui segitiga A(1,1), B(7,1), C(3,5). Setiap vektor garis \[a,b,c\] berikut mewakili ax+by=c.

```text
>ltA=[1,1]; ltB=[7,1]; ltC=[3,5]; ltM=(ltA+ltB)/2;
```

**a. Garis melalui A dan C.**

```text
>ltg1=lineThrough(ltA,ltC); ltg1
```

```text
[-4,  2,  -2]
```

**b. Garis sumbu AB.**

```text
>ltg2=middlePerpendicular(ltA,ltB); ltg2
```

```text
[-6,  0,  -24]
```

**c. Garis bagi sudut dalam di A. Argumen tengah pada angleBisector adalah titik sudut.**

```text
>ltg3=angleBisector(ltB,ltA,ltC); ltg3
```

```text
[3.31672,  -5.36656,  -2.04984]
```

**d. Garis berat dari C ke M.**

```text
>ltg4=lineThrough(ltC,ltM); ltg4
```

```text
[4,  1,  17]
```

**e. Garis tinggi dari B menuju AC.**

```text
>ltg5=perpendicular(ltB,ltg1); ltg5
```

```text
[-2,  -4,  -18]
```

```text
>ltH=projectToLine(ltB,ltg1); ltH
```

```text
[2.2,  3.4]
```

Gambar garis pada bidang yang sama dengan segitiga.

```text
>setPlotRange(-2,10,-3,9); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"); plotPoint(ltM,"M"); plotPoint(ltH,"H");
>plotSegment(ltA,ltB,""); plotSegment(ltB,ltC,""); plotSegment(ltC,ltA,"");
>color(blue); plotLine(ltg1,"AC"); color(red); plotLine(ltg2,"Sumbu AB"); color(green); plotLine(ltg3,"Bagi A");
>color(6); plotLine(ltg4,"Berat C"); color(7); plotLine(ltg5,"Tinggi B"):
```

![Gambar 68](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-067.png)

*Gambar 68*

```text
>color(1);
```

#### (3) Penjelasan hasil penyelesaian

Garis AC adalah y=2x-1. Garis sumbu AB adalah x=4. Gradien garis bagi dalam A adalah 2/(sqrt(5)+1)=(sqrt(5)-1)/2, sehingga y-1=((sqrt(5)-1)/2)\*(x-1). Garis berat melalui C dan M(4,1) mempunyai persamaan y=-4x+17. Garis tinggi dari B mempunyai persamaan x+2y=9, dan kaki tingginya H=(11/5,17/5). Koefisien EMT dapat berupa kelipatan dari persamaan ini.

### Latihan 6: Titik Pusat dan Jari-Jari Lingkaran

#### (1) Uraian materi (teori)

Bentuk baku lingkaran adalah (x-h)^2+(y-k)^2=r^2, dengan pusat (h,k) dan jari-jari r. Untuk bentuk umum x^2+y^2+Dx+Ey+F=0, pusatnya (-D/2,-E/2) dan r^2=(D^2+E^2)/4-F. Rumus tersebut diperoleh dengan melengkapkan kuadrat.

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui x^2+y^2-8x+6y-11=0. Tentukan bentuk baku, pusat, jari-jari, dan grafiknya.

```text
>ltD=-8; ltE=6; ltF=-11;
>ltO=[-ltD/2,-ltE/2]; ltr2=(ltD^2+ltE^2)/4-ltF; ltr=sqrt(ltr2); ltO, ltr2, ltr
```

```text
[4,  -3]
36
6
```

```text
>ltc=circleWithCenter(ltO,ltr); getCircleCenter(ltc), getCircleRadius(ltc)
```

```text
[4,  -3]
6
```

```text
>setPlotRange(-4,12,-11,5); plotCircle(ltc,"c"); plotPoint(ltO,"O"); plotSegment(ltO,ltO+[ltr,0],"r"):
```

![Gambar 69](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-068.png)

*Gambar 69*

#### (3) Penjelasan hasil penyelesaian

Dengan melengkapkan kuadrat, x^2-8x=(x-4)^2-16 dan y^2+6y=(y+3)^2-9. Jadi persamaan bakunya (x-4)^2+(y+3)^2=36. Pusat O=(4,-3) dan jari-jari r=6 satuan.

### Latihan 7: Persamaan Lingkaran Melalui Tiga Titik

#### (1) Uraian materi (teori)

Tiga titik berbeda yang tidak segaris menentukan satu lingkaran. Pusat lingkaran merupakan titik potong garis sumbu dua ruas garis yang menghubungkan ketiga titik. Jari-jari adalah jarak pusat terhadap salah satu titik.

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui A(1,1), B(5,1), C(3,5). Tentukan persamaan, pusat, jari-jari, verifikasi ketiga titik, dan grafik lingkaran.

```text
>ltA=[1,1]; ltB=[5,1]; ltC=[3,5];
>ltg=middlePerpendicular(ltA,ltB); lth=middlePerpendicular(ltB,ltC); ltO=lineIntersection(ltg,lth); ltO
```

```text
[3,  2.5]
```

```text
>ltc=circleThrough(ltA,ltB,ltC); getCircleCenter(ltc), getCircleRadius(ltc)
```

```text
[3,  2.5]
2.5
```

```text
>ltr=distance(ltO,ltA); ltr, ltr^2
```

```text
2.5
6.25
```

Koefisien D,E,F pada bentuk umum x^2+y^2+Dx+Ey+F=0.

```text
>[-2*ltO[1],-2*ltO[2],ltO[1]^2+ltO[2]^2-ltr^2]
```

```text
[-6,  -5,  9]
```

Verifikasi: ketiga kuadrat jarak dari pusat harus sama dengan r^2.

```text
>distanceSquared(ltO,ltA), distanceSquared(ltO,ltB), distanceSquared(ltO,ltC)
```

```text
6.25
6.25
6.25
```

```text
>setPlotRange(-1,7,-1,7); plotCircle(ltc,"c"); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"); plotPoint(ltO,"O"):
```

![Gambar 70](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-069.png)

*Gambar 70*

#### (3) Penjelasan hasil penyelesaian

Pusat O=(3,5/2) dan jari-jari 5/2. Persamaan baku adalah (x-3)^2+(y-5/2)^2=25/4, atau x^2+y^2-6x-5y+9=0. Ketiga kuadrat jarak dari pusat sama dengan 25/4, sehingga A, B, dan C terletak pada lingkaran.

### Latihan 8: Lingkaran Luar dan Lingkaran Dalam Segitiga

#### (1) Uraian materi (teori)

Lingkaran luar melalui ketiga titik sudut segitiga. Pusatnya merupakan perpotongan garis sumbu sisi-sisi. Lingkaran dalam menyinggung ketiga sisi segitiga. Pusatnya merupakan perpotongan garis bagi sudut dalam. Jari-jari lingkaran dalam adalah jarak tegak lurus pusat ke salah satu sisi, atau luas segitiga dibagi semikelilingnya.

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui A(0,0), B(8,0), C(0,6).

```text
>ltA=[0,0]; ltB=[8,0]; ltC=[0,6];
```

a-b. Pusat, jari-jari, dan persamaan lingkaran luar.

```text
>ltc1=circleThrough(ltA,ltB,ltC); ltO=getCircleCenter(ltc1); ltR=getCircleRadius(ltc1); ltO, ltR, ltR^2
```

```text
[4,  3]
5
25
```

c-d. Pusat, jari-jari, dan persamaan lingkaran dalam.

```text
>ltg=angleBisector(ltB,ltA,ltC); lth=angleBisector(ltA,ltB,ltC); ltI=lineIntersection(ltg,lth); ltI
```

```text
[2,  2]
```

```text
>ltr=distance(ltI,projectToLine(ltI,lineThrough(ltA,ltB))); ltr, ltr^2
```

```text
2
4
```

```text
>ltc2=circleWithCenter(ltI,ltr);
>lts=(distance(ltA,ltB)+distance(ltB,ltC)+distance(ltC,ltA))/2; areaTriangle(ltA,ltB,ltC)/lts
```

```text
2
```

**e. Gambarkan kedua lingkaran dan segitiga.**

```text
>setPlotRange(-3,11,-4,10); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C");
>plotSegment(ltA,ltB,""); plotSegment(ltB,ltC,""); plotSegment(ltC,ltA,"");
>color(blue); plotCircle(ltc1,"Luar"); plotPoint(ltO,"O"); color(red); plotCircle(ltc2,"Dalam"); plotPoint(ltI,"I"):
```

![Gambar 71](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-070.png)

*Gambar 71*

```text
>color(1);
```

#### (3) Penjelasan hasil penyelesaian

Segitiga siku-siku di A, dengan panjang sisi 8, 6, dan 10. Pusat lingkaran luar O=(4,3) berada di titik tengah hipotenusa, jari-jari R=5, sehingga (x-4)^2+(y-3)^2=25. Pusat lingkaran dalam I=(2,2), jari-jari r=2, sehingga (x-2)^2+(y-2)^2=4. Luas segitiga 24 dan semikeliling 12; hasil 24/12=2 memverifikasi jari-jari lingkaran dalam.

### Latihan 9: Parabola Berdasarkan Fokus dan Garis Arah

#### (1) Uraian materi (teori)

Parabola merupakan himpunan titik yang berjarak sama terhadap fokus dan garis arah (direktriks). Puncaknya terletak di tengah ruas dari fokus ke proyeksi tegak lurus fokus pada direktriks. Jika puncak (h,k), fokus (h+p,k), dan direktriks x=h-p, persamaannya (y-k)^2=4p(x-h).

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui fokus F(4,2) dan direktriks x=-2. Tentukan puncak, sumbu simetri, persamaan, serta grafik parabola.

```text
>ltF=[4,2]; ltg=[1,0,-2]; ltD=projectToLine(ltF,ltg); ltV=(ltF+ltD)/2; ltD, ltV
```

```text
[-2,  2]
[1,  2]
```

```text
>ltp=ltF[1]-ltV[1]; ltp, 4*ltp
```

```text
3
12
```

Sumbu simetri adalah garis horizontal melalui fokus dan puncak.

```text
>lth=lineThrough(ltV,ltF); lth
```

```text
[0,  3,  6]
```

Persamaan diperoleh dari (x-4)^2+(y-2)^2=(x+2)^2, sehingga (y-2)^2=12\*(x-1). Gunakan parameter y=t dan x=h+(t-k)^2/(4\*p).

```text
>ltt=linspace(-7,11,360); ltx=ltV[1]+(ltt-ltV[2])^2/(4*ltp);
>plot2d(ltx,ltt,a=-5,b=13,c=-7,d=11,square=1,title="Parabola berdasarkan fokus dan direktriks");
>color(red); plotLine(ltg,"Direktriks"); color(blue); plotLine(lth,"Sumbu"); color(1); plotPoint(ltF,"F"); plotPoint(ltV,"V"):
```

![Gambar 72](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-071.png)

*Gambar 72*

Verifikasi jarak untuk titik P dengan y=8.

```text
>ltP=[ltV[1]+(8-ltV[2])^2/(4*ltp),8]; ltP
```

```text
[4,  8]
```

```text
>distance(ltP,ltF), distance(ltP,projectToLine(ltP,ltg))
```

```text
6
6
```

#### (3) Penjelasan hasil penyelesaian

Puncak V=(1,2), parameter p=3 dan sumbu simetri y=2. Persamaan (y-2)^2=12(x-1) menunjukkan parabola membuka ke kanan. Titik P=(4,8) berjarak 6 satuan baik dari fokus maupun garis arah, sesuai definisi parabola.

### Latihan 10: Elips Berdasarkan Dua Titik Fokus

#### (1) Uraian materi (teori)

Elips adalah himpunan titik dengan jumlah jarak ke dua fokus sebesar 2a. Pusat elips merupakan titik tengah kedua fokus. Untuk elips mendatar berlaku c^2=a^2-b^2, eksentrisitas e=c/a, serta persamaan (x-h)^2/a^2+(y-k)^2/b^2=1. Dua fokus saja belum menentukan satu elips; diperlukan jumlah jarak tetap yang lebih besar daripada jarak kedua fokus.

#### (2) Penyelesaian masalah/soal menggunakan EMT

Diketahui F1(-3,2), F2(5,2), dan jumlah jarak ke kedua fokus 12 satuan. Tentukan pusat, panjang sumbu mayor/minor, eksentrisitas, persamaan, dan grafik.

```text
>ltF1=[-3,2]; ltF2=[5,2]; ltO=(ltF1+ltF2)/2; ltO
```

```text
[1,  2]
```

```text
>lta=12/2; ltc=distance(ltF1,ltF2)/2; ltb=sqrt(lta^2-ltc^2); lte=ltc/lta;
>2*lta, 2*ltb, lte
```

```text
12
8.94427191
0.666666666667
```

```text
>lta^2, ltb^2
```

```text
36
20
```

Parameter elips: x=h+a\*cos(t), y=k+b\*sin(t).

```text
>ltt=linspace(0,2*pi,360); plot2d(ltO[1]+lta*cos(ltt),ltO[2]+ltb*sin(ltt),a=-7,b=9,c=-6,d=10,square=1,title="Elips berdasarkan dua fokus");
>plotPoint(ltF1,"F1"); plotPoint(ltF2,"F2"); plotPoint(ltO,"O"):
```

![Gambar 73](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-072.png)

*Gambar 73*

Verifikasi salah satu titik pada elips.

```text
>ltP=ltO+[0,ltb]; distance(ltP,ltF1)+distance(ltP,ltF2)
```

```text
12
```

#### (3) Penjelasan hasil penyelesaian

Pusat O=(1,2), a=6, c=4, dan b=sqrt(20)=2\*sqrt(5). Panjang sumbu mayor 12, panjang sumbu minor 4\*sqrt(5), dan eksentrisitas 2/3. Persamaan elips adalah (x-1)^2/36+(y-2)^2/20=1. Jumlah jarak titik uji ke kedua fokus sama dengan 12, sesuai syarat soal.

### Latihan 11: Perhitungan Geometri

#### (1) Uraian materi (teori)

Jarak dua titik P dan Q dihitung dengan sqrt((x2-x1)^2+(y2-y1)^2). Keliling segitiga adalah jumlah panjang ketiga sisinya; luas segitiga adalah setengah hasil kali alas dan tinggi atau setengah nilai mutlak determinan dua vektor sisi. Luas lingkaran adalah pi\*r^2 dan kelilingnya 2\*pi\*r. Luas segi banyak sederhana dapat dihitung dengan rumus tali sepatu atau membaginya menjadi segitiga yang tidak tumpang tindih.

#### (2) Penyelesaian masalah/soal menggunakan EMT

**a. Tentukan jarak P(-2,3) dan Q(4,-5).**

```text
>ltP=[-2,3]; ltQ=[4,-5]; distance(ltP,ltQ)
```

```text
10
```

```text
>setPlotRange(7); plotPoint(ltP,"P"); plotPoint(ltQ,"Q"); plotSegment(ltP,ltQ,"PQ"):
```

![Gambar 74](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-073.png)

*Gambar 74*

**b. Tentukan luas dan keliling segitiga A(1,2), B(7,2), C(4,6).**

```text
>ltA=[1,2]; ltB=[7,2]; ltC=[4,6];
>lta=distance(ltB,ltC); ltb=distance(ltC,ltA); ltc=distance(ltA,ltB); lta, ltb, ltc
```

```text
5
5
6
```

```text
>areaTriangle(ltA,ltB,ltC), lta+ltb+ltc
```

```text
12
16
```

```text
>setPlotRange(-1,9,-1,9); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"); plotSegment(ltA,ltB,""); plotSegment(ltB,ltC,""); plotSegment(ltC,ltA,""):
```

![Gambar 75](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-074.png)

*Gambar 75*

**c. Tentukan luas dan keliling lingkaran (x-3)^2+(y+2)^2=49.**

```text
>ltO=[3,-2]; ltr=sqrt(49); pi*ltr^2, 2*pi*ltr
```

```text
153.938040026
43.9822971503
```

```text
>setPlotRange(-6,12,-11,7); plotCircle(circleWithCenter(ltO,ltr),"c"); plotPoint(ltO,"O"); plotSegment(ltO,ltO+[ltr,0],"r"):
```

![Gambar 76](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-075.png)

*Gambar 76*

**d. Tentukan luas dan keliling segi empat A(0,0), B(6,0), C(8,4), D(2,5).**

```text
>ltA=[0,0]; ltB=[6,0]; ltC=[8,4]; ltD=[2,5];
```

Diagonal AC membagi segi empat cembung menjadi dua segitiga.

```text
>ltL1=areaTriangle(ltA,ltB,ltC); ltL2=areaTriangle(ltA,ltC,ltD); ltL1, ltL2, ltL1+ltL2
```

```text
12
16
28
```

```text
>distance(ltA,ltB)+distance(ltB,ltC)+distance(ltC,ltD)+distance(ltD,ltA)
```

```text
21.9400632924
```

Periksa kembali luas menggunakan rumus tali sepatu.

```text
>abs(0*0+6*4+8*5+2*0-(0*6+0*8+4*2+5*0))/2
```

```text
28
```

```text
>setPlotRange(-2,10,-3,9); plotPoint(ltA,"A"); plotPoint(ltB,"B"); plotPoint(ltC,"C"); plotPoint(ltD,"D");
>plotSegment(ltA,ltB,""); plotSegment(ltB,ltC,""); plotSegment(ltC,ltD,""); plotSegment(ltD,ltA,""); color(blue); plotSegment(ltA,ltC,"AC"):
```

![Gambar 77](../images/EMT4Geometry_Indonesia_Latihan_Lengkap-076.png)

*Gambar 77*

```text
>color(1);
```

#### (3) Penjelasan hasil penyelesaian

a. Jarak PQ=10 satuan. b. Panjang sisi segitiga adalah 5, 5, dan 6, sehingga keliling 16 satuan dan luas 12 satuan persegi. c. Jari-jari lingkaran 7, luas 49\*pi (sekitar 153,938) satuan persegi dan keliling 14\*pi (sekitar 43,982) satuan. d. Luas segi empat adalah 12+16=28 satuan persegi, sedangkan kelilingnya 6+sqrt(20)+sqrt(37)+sqrt(29) satuan (sekitar 21,940). Rumus tali sepatu memberikan luas yang sama.

### Rujukan tambahan

- Euler Math Toolbox, Geometry in Euler: <https://eumat.sourceforge.net/reference/geometry.html>
- Euler Math Toolbox, 2D Graphics: <https://eumat.sourceforge.net/Programs/02%20-%202D%20Graphics.html>
- OpenStax, Intermediate Algebra 2e, 11.1 Distance and Midpoint Formulas; Circles: <https://openstax.org/books/intermediate-algebra-2e/pages/11-1-distance-and-midpoint-formulas-circles>
- OpenStax, Calculus Volume 2, 7.5 Conic Sections: <https://openstax.org/books/calculus-volume-2/pages/7-5-conic-sections>
