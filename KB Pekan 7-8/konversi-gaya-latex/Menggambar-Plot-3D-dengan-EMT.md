<h1 align="center">Menggambar Plot 3D dengan EMT</h1>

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

This is an introduction to 3D plots in Euler. We need a 3D plot to visualize a function of two variables.

Euler draws such functions using a sorting algorithm to hide parts in the background. In general, Euler uses a central projection. The default is from the positive x-y quadrant towards the origin x=y=z=0, but angle=0° looks from into the direction of the y-axis. The view angle and height can be changed.

Euler can plot

- surfaces with shading and level lines or level ranges,
- clouds of points,
- parametric curves,
- implicit surfaces.

A 3D plot of a function uses plot3d. The easiest way is to plot an expression in x and y. The parameter r set the range of the plot around (0,0).

```text
>aspect(1.5); plot3d("x^2+sin(y)",-5,5,0,6*pi):
```

![Gambar 1](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-001.png)

*Gambar 1*

```text
>plot3d("x^2+x*sin(y)",-5,5,0,6*pi):
```

![Gambar 2](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-002.png)

*Gambar 2*

Silakan lakukan modifikasi agar gambar "talang bergelombang" tersebut tidak lurus melainkan melengkung/melingkar, baik melingkar secara mendatar maupun melingkar turun/naik (seperti papan peluncur pada kolam renang. Temukan rumusnya.

## 1 Functions of two Variables

For the graph of a function, use

- a simple expression in x and y,
- the name of a function of two variablesl
- or data matrices.

The default is a filled wire grid with different colors on both sides. Note that the default number of grid intervals is 10, but the plot uses the default number of 40x40 rectangles to construct the surface. This can be changed.

- n=40, n=\[40,40\]: number of grid lines in each direction
- grid=10, grid=\[10,10\]: number of grid lines in each direction.

We use the default n=40 and grid=10.

```text
>plot3d("x^2+y^2"):
```

![Gambar 3](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-003.png)

*Gambar 3*

User interaction is possible with the \>user parameter. The user can press the following keys.

- left,right,up,down: turn the viewing angle
- +,-: zoom in or out
- a: produce an anaglyph (see below)
- l: toggle turning the light source (see below)
- space: reset to default
- return: end interaction

```text
>plot3d("exp(-x^2+y^2)",>user, ...
>  title="Turn with the vector keys (press return to finish)"):
```

![Gambar 4](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-004.png)

*Gambar 4*

The plot range for functions can be specified with

- a,b: the x-range
- c,d: the y-range
- r: a symmetric square around (0,0).
- n: number of subintervals for the plot.

There are some parameters to scale the function or change the look of the graph.

fscale: scales to function values (default is \<fscale). scale: number or 1x2 vector to scale into x- and y-direction. frame: type of frame (default 1).

```text
>plot3d("exp(-(x^2+y^2)/5)",r=10,n=80,fscale=4,scale=1.2,frame=3,>user):
```

![Gambar 5](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-005.png)

*Gambar 5*

The view can be changed in many different ways.

- distance: the viewing distance to the plot.
- zoom: the zoom value.
- angle: the angle to the negative y-axis in radians.
- height: the height of the view in radians.

The default values can be inspected or changed with the function view(). It returns the parameters in the order above.

```text
>view
```

```text
[5,  2.6,  2,  0.4]
```

A closer distance needs less zoom. The effect is more like a wide angle lens.

In the following example, angle=0 and height=0 look from the negative y-axis. The axis labels for y are hidden in this case.

```text
>plot3d("x^2+y",distance=3,zoom=1,angle=pi/2,height=0):
```

![Gambar 6](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-006.png)

*Gambar 6*

The plot looks always to the center of the plot cube. You can move the center with the center parameter.

```text
>plot3d("x^4+y^2",a=0,b=1,c=-1,d=1,angle=-20°,height=20°, ...
>  center=[0.4,0,0],zoom=5):
```

![Gambar 7](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-007.png)

*Gambar 7*

The plot is scaled to fit into a unit cube for viewing. So there is no need to change the distance or zoom depending on the size of the plot. The labels refer to the actual size, however.

If you turn this off with scale=false, you need to take care, that the plot still fits into the plotting window, by changing the viewing distance or zoom, and moving the center.

```text
>plot3d("5*exp(-x^2-y^2)",r=2,<fscale,<scale,distance=13,height=50°, ...
>  center=[0,0,-2],frame=3):
```

![Gambar 8](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-008.png)

*Gambar 8*

A polar plot is also available. The parameter polar=true draws a polar plot. The function must still be a function of x and y. The parameter "fscale" scales the function with an own scale. Otherwise the function is scaled to fit into a cube.

```text
>plot3d("1/(x^2+y^2+1)",r=5,>polar, ...
>fscale=2,>hue,n=100,zoom=4,>contour,color=blue):
```

![Gambar 9](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-009.png)

*Gambar 9*

```text
>function f(r) := exp(-r/2)*cos(r); ...
>plot3d("f(x^2+y^2)",>polar,scale=[1,1,0.4],r=pi,frame=3,zoom=4):
```

![Gambar 10](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-010.png)

*Gambar 10*

The parameter rotate rotates a function in x around the x-axis.

- rotate=1: Uses the x-axis
- rotate=2: Uses the z-axis

```text
>plot3d("x^2+1",a=-1,b=1,rotate=true,grid=5):
```

![Gambar 11](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-011.png)

*Gambar 11*

```text
>plot3d("x^2+1",a=-1,b=1,rotate=2,grid=5):
```

![Gambar 12](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-012.png)

*Gambar 12*

```text
>plot3d("sqrt(25-x^2)",a=0,b=5,rotate=1):
```

![Gambar 13](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-013.png)

*Gambar 13*

```text
>plot3d("x*sin(x)",a=0,b=6pi,rotate=2):
```

![Gambar 14](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-014.png)

*Gambar 14*

Here is a plot with three functions.

```text
>plot3d("x","x^2+y^2","y",r=2,zoom=3.5,frame=3):
```

![Gambar 15](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-015.png)

*Gambar 15*

## 2 Contour Plots

For the plot, Euler adds grid lines. Instead it is possible to use level lines and a one-color hue or a spectral colored hue. Euler can draw the heights of functions on a plot with shading. In all 3D plots Euler can produce red/cyan anaglyphs.

- \>hue: Turns on light shading instead of wires.
- \>contour: Plots automatic contour lines on a plot.
- level=... (or levels): A vector of values for the contour lines.

The default is level="auto", which computes some level lines automatically. As you see in the plot, the levels are in fact ranges of levels.

The default style can be changed. For the following contour plot, we use a finer grid fo 100x100 points, scale the function and the plot, and use different angle of view.

```text
>plot3d("exp(-x^2-y^2)",r=2,n=100,level="thin", ...
> >contour,>spectral,fscale=1,scale=1.1,angle=45°,height=20°):
```

![Gambar 16](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-016.png)

*Gambar 16*

```text
>plot3d("exp(x*y)",angle=100°,>contour,color=green):
```

![Gambar 17](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-017.png)

*Gambar 17*

The default shading uses a gray color. But a spectral range of colors is also available.

- \>spectral: Used the default spectral scheme
- color=...: Uses special colors or spectral schemes

For the following plot, we use the default spectral scheme and increase the number of points to get a very smooth look.

```text
>plot3d("x^2+y^2",>spectral,>contour,n=100):
```

![Gambar 18](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-018.png)

*Gambar 18*

Instead of automatic level lines, we can also set values of the level lines. This will produce thin level lines instead of ranges of levels.

```text
>plot3d("x^2-y^2",0,5,0,5,level=-1:0.1:1,color=redgreen):
```

![Gambar 19](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-019.png)

*Gambar 19*

In the following plot, we use two very broad level bands from -0.1 to 1, and from 0.9 to 1. This is entered as a matrix with level bounds as columns.

Moreover, we overlay a grid with 10 intervals in each direction.

```text
>plot3d("x^2+y^3",level=[-0.1,0.9;0,1], ...
>  >spectral,angle=30°,grid=10,contourcolor=gray):
```

![Gambar 20](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-020.png)

*Gambar 20*

In the following example, we plot the set, where

$$
f(x,y) = x^y-y^x = 0
$$

We use a single thin line for the level line.

```text
>plot3d("x^y-y^x",level=0,a=0,b=6,c=0,d=6,contourcolor=red,n=100):
```

![Gambar 21](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-021.png)

*Gambar 21*

It is possible to show a contour plane below the plot. A color and distance to the plot can be specified.

```text
>plot3d("x^2+y^4",>cp,cpcolor=green,cpdelta=0.2):
```

![Gambar 22](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-022.png)

*Gambar 22*

Here are a few more styles. We always turn off the frame, and use various color schemes for the plot and the grid.

```text
>figure(2,2); ...
>expr="y^3-x^2"; ...
>figure(1);  ...
>  plot3d(expr,<frame,>cp,cpcolor=spectral); ...
>figure(2);  ...
>  plot3d(expr,<frame,>spectral,grid=10,cp=2); ...
>figure(3);  ...
>  plot3d(expr,<frame,>contour,color=gray,nc=5,cp=3,cpcolor=greenred); ...
>figure(4);  ...
>  plot3d(expr,<frame,>hue,grid=10,>transparent,>cp,cpcolor=gray); ...
>figure(0):
```

![Gambar 23](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-023.png)

*Gambar 23*

There are some other spectral schemes, numbered from 1 to 9. But you can also use the color=value, where value

- spectral: for a range from blue to red
- white: for a fainter range
- yellowblue,purplegreen,blueyellow,greenred
- blueyellow, greenpurple,yellowblue,redgreen

```text
>figure(3,3); ...
>for i=1:9;  ...
>  figure(i); plot3d("x^2+y^2",spectral=i,>contour,>cp,<frame,zoom=4);  ...
>end; ...
>figure(0):
```

![Gambar 24](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-024.png)

*Gambar 24*

The light source can be changed with l and the cursor keys during the user interaction. It can also be set with parameters.

- light: a direction for the light
- amb: ambient light between 0 and 1

Note that the program does not make a difference between the sides of the plot. There are no shadows. For this you would need Povray.

```text
>plot3d("-x^2-y^2", ...
>  hue=true,light=[0,1,1],amb=0,user=true, ...
>  title="Press l and cursor keys (return to exit)"):
```

![Gambar 25](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-025.png)

*Gambar 25*

The color parameter changes the color of the surface. The color of the level lines can also be changed.

```text
>plot3d("-x^2-y^2",color=rgb(0.2,0.2,0),hue=true,frame=false, ...
>  zoom=3,contourcolor=red,level=-2:0.1:1,dl=0.01):
```

![Gambar 26](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-026.png)

*Gambar 26*

The color 0 gives a special rainbow effect.

```text
>plot3d("x^2/(x^2+y^2+1)",color=0,hue=true,grid=10):
```

![Gambar 27](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-027.png)

*Gambar 27*

The surface can also be transparent.

```text
>plot3d("x^2+y^2",>transparent,grid=10,wirecolor=red):
```

![Gambar 28](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-028.png)

*Gambar 28*

## 3 Implicit Plots

There are also implicit plots in three dimensions. Euler generates cuts through the objects. The features of plot3d include implicit plots. These plots show the zero set of a function in three variables. The solutions of

$$
f(x,y,z) = 0
$$

can be visualized in cuts parallel to the x-y-, the x-z- and the y-z-plane.

- implicit=1: cut parallel to the y-z-plane
- implicit=2: cut parallel to the x-z-plane
- implicit=4: cut parallel to the x-y-plane

Add these values, if you like. In the example we plot

$$
M = \{ (x,y,z) : x^2+y^3+zy=1 \}
$$

```text
>plot3d("x^2+y^3+z*y-1",r=5,implicit=3):
```

![Gambar 29](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-029.png)

*Gambar 29*

Parameter c=1 dan d=1 dimasukkan langsung ke fungsi agar tidak berbenturan dengan parameter plot3d.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>function bentukImplisit3D(x,y,z) := ((x^2+y^2-1)^2+(z^2-1)^2)*((y^2+z^2-1)^2+(x^2-1)^2)*((z^2+x^2-1)^2+(y^2-1)^2)-1;
>plot3d("bentukImplisit3D(x,y,z)",r=2,<frame,implicit=1,>user):
```

![Gambar 30](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-030.png)

*Gambar 30*

```text
>plot3d("x^2+y^2+4*x*z+z^3",>implicit,r=2,zoom=2.5):
```

![Gambar 31](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-031.png)

*Gambar 31*

## 4 Plotting 3D Data

Just as plot2d, plot3d accepts data. For 3D objects, you need to provide a matrix of x-, y- and z-values, or three functions or expressions fx(x,y), fy(x,y), fz(x,y).

$$
\gamma(t,s) = (x(t,s),y(t,s),z(t,s))
$$

Since x,y,z are matrices, we assume that (t,s) run through a square grid. As a result, you can plot images of rectangles in space.

You can use the Euler matrix language to produce the coordinates effectively.

In the following example, we use a vector of t values and a column vector of s values to parameterize the surface of the ball. In the drawing we can mark regions, in our case the polar region.

```text
>t=linspace(0,2pi,180); s=linspace(-pi/2,pi/2,90)'; ...
>x=cos(s)*cos(t); y=cos(s)*sin(t); z=sin(s); ...
>plot3d(x,y,z,>hue, ...
>color=blue,<frame,grid=[10,20], ...
>values=s,contourcolor=red,level=[90°-24°;90°-22°], ...
>scale=1.4,height=50°):
```

![Gambar 32](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-032.png)

*Gambar 32*

Here is an example, which is the graph of a function.

```text
>t=-1:0.1:1; s=(-1:0.1:1)'; plot3d(t,s,t*s,grid=10):
```

![Gambar 33](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-033.png)

*Gambar 33*

However, we can make all sorts of surfaces. Here is the same surface as a function

$$
x = y \, z
$$

```text
>plot3d(t*s,t,s,angle=180°,grid=10):
```

![Gambar 34](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-034.png)

*Gambar 34*

With more effort, we can produce many surfaces.

In the following example we make a shaded view of a distorted ball. The usual coordinates for the ball are

$$
\gamma(t,s) = (\cos(t)\cos(s),\sin(t)\sin(s),\cos(s))
$$

with

$$
0 \le t \le 2\pi, \quad \frac{-\pi}{2} \le s \le \frac{\pi}{2}.
$$

We distored this with a factor

$$
d(t,s) = \frac{\cos(4t)+\cos(8s)}{4}.
$$

```text
>t=linspace(0,2pi,320); s=linspace(-pi/2,pi/2,160)'; ...
>d=1+0.2*(cos(4*t)+cos(8*s)); ...
>plot3d(cos(t)*cos(s)*d,sin(t)*cos(s)*d,sin(s)*d,hue=1, ...
>  light=[1,0,1],frame=0,zoom=5):
```

![Gambar 35](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-035.png)

*Gambar 35*

Of course, a point cloud is also possible. To plot point data in the space, we need three vectors for the coordinates of the points.

The styles are just as in plot2d with points=true;

```text
>n=500;  ...
>  plot3d(normal(1,n),normal(1,n),normal(1,n),points=true,style="."):
```

![Gambar 36](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-036.png)

*Gambar 36*

It is also possible to plot a curve in 3D. In this case, it is easier to precompute the points of the curve. For curves in the plane we use a sequence of coordinates and the parameter wire=true.

```text
>t=linspace(0,8pi,500); ...
>plot3d(sin(t),cos(t),t/10,>wire,zoom=3):
```

![Gambar 37](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-037.png)

*Gambar 37*

```text
>t=linspace(0,4pi,1000); plot3d(cos(t),sin(t),t/2pi,>wire, ...
>linewidth=3,wirecolor=blue):
```

![Gambar 38](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-038.png)

*Gambar 38*

```text
>X=cumsum(normal(3,100)); ...
> plot3d(X[1],X[2],X[3],>anaglyph,>wire):
```

![Gambar 39](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-039.png)

*Gambar 39*

EMT can also plot in anaglyph mode. To view such a plot, you need red/cyan glasses.

```text
> plot3d("x^2+y^3",>anaglyph,>contour,angle=30°):
```

![Gambar 40](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-040.png)

*Gambar 40*

Often, a spectral color scheme is used for plots. This emphasizes the heights of the function.

```text
>plot3d("x^2*y^3-y",>spectral,>contour,zoom=3.2):
```

![Gambar 41](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-041.png)

*Gambar 41*

Euler can plot parameterized surfaces too, when the parameters are the x-, y-, and z-values of an image of a rectangular grid in the space.

For the following demo, we setup u- and v- parameters, and generate space coordinates from these.

```text
>u=linspace(-1,1,10); v=linspace(0,2*pi,50)'; ...
>X=(3+u*cos(v/2))*cos(v); Y=(3+u*cos(v/2))*sin(v); Z=u*sin(v/2); ...
>plot3d(X,Y,Z,>anaglyph,<frame,>wire,scale=2.3):
```

![Gambar 42](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-042.png)

*Gambar 42*

Here is a more complicated example, which is majestic with red/cyan glasses.

```text
>u:=linspace(-pi,pi,160); v:=linspace(-pi,pi,400)';  ...
>x:=(4*(1+.25*sin(3*v))+cos(u))*cos(2*v); ...
>y:=(4*(1+.25*sin(3*v))+cos(u))*sin(2*v); ...
> z=sin(u)+2*cos(3*v); ...
>plot3d(x,y,z,frame=0,scale=1.5,hue=1,light=[1,0,-1],zoom=2.8,>anaglyph):
```

![Gambar 43](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-043.png)

*Gambar 43*

## 5 Statistical Plots

Bar plots are possible too. For this, we have to provide

- x: row vector with n+1 elements
- y: column vector with n+1 elements
- z: nxn matrix of values.

z can be larger, but only nxn values will be used.

In the example, we first compute the values. Then we adjust x and y, so that the vectors center at the values used.

```text
>x=-1:0.1:1; y=x'; z=x^2+y^2; ...
>xa=(x|1.1)-0.05; ya=(y_1.1)-0.05; ...
>plot3d(xa,ya,z,bar=true):
```

![Gambar 44](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-044.png)

*Gambar 44*

It is possible to split the plot of a surface in two or more parts.

```text
>x=-1:0.1:1; y=x'; z=x+y; d=zeros(size(x)); ...
>plot3d(x,y,z,disconnect=2:2:20):
```

![Gambar 45](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-045.png)

*Gambar 45*

If load or generate a data matrix M from a file and need to plot it in 3D you can either scale the matrix to \[-1,1\] with scale(M), or scale the matrix with \>zscale. This can be combined with individual scaling factors which are applied additionally.

```text
>i=1:20; j=i'; ...
>plot3d(i*j^2+100*normal(20,20),>zscale,scale=[1,1,1.5],angle=-40°,zoom=1.8):
```

![Gambar 46](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-046.png)

*Gambar 46*

```text
>Z=intrandom(5,100,6); v=zeros(5,6); ...
>loop 1 to 5; v[#]=getmultiplicities(1:6,Z[#]); end; ...
>columnsplot3d(v',scols=1:5,ccols=[1:5]):
```

![Gambar 47](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-047.png)

*Gambar 47*

## 6 Permukaan Benda Putar

```text
>plot2d("(x^2+y^2-1)^3-x^2*y^3",r=1.3, ...
>style="#",color=red,<outline, ...
>level=[-2;0],n=100):
```

![Gambar 48](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-048.png)

*Gambar 48*

Bersihkan nilai simbolik sebelum mendefinisikan persamaan hati.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,y,r,a,ekspresi);
>maximamode off
```

```text
Maxima mode is off
```

```text
>ekspresi &= (x^2+y^2-1)^3-x^2*y^3; &ekspresi
```

```text
                          2    2     3    2  3
                        (y  + x  - 1)  - x  y
```

We wish to turn the heart curve around the y-axis. Here is the expression, which defines the heart:

$$
f(x,y)=(x^2+y^2-1)^3-x^2.y^3.
$$

Next we set

$$
x=r.cos(a),\quad y=r.sin(a).
$$

Fungsi simbolik &= harus didefinisikan dalam mode Euler agar dapat digunakan secara numerik oleh bisect.

```text
>function fr(r,a) &= ekspresi with [x=r*cos(a),y=r*sin(a)] | trigreduce; &fr(r,a)
```

```text
                                                         5
             2     3   (sin(5 a) - sin(3 a) - 2 sin(a)) r
           (r  - 1)  + -----------------------------------
                                       16
```

This allows to define a numerical function, which solves for r, if a is given. With that function we can plot the turned heart as a parametric surface.

```text
>function map f(a) := bisect("fr",0,2;a); ...
>t=linspace(-pi/2,pi/2,100); r=f(t);  ...
>s=linspace(pi,2pi,100)'; ...
>plot3d(r*cos(t)*sin(s),r*cos(t)*cos(s),r*sin(t), ...
>>hue,<frame,color=red,zoom=4,amb=0,max=0.7,grid=12,height=50°):
```

![Gambar 49](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-049.png)

*Gambar 49*

The following is a 3D plot of the figure above rotated around the z-axis. We define the function, which describes the object.

```text
>function f(x,y,z) ...
$r=x^2+y^2;
$return (r+z^2-1)^3-r*z^3;
$ endfunction
>plot3d("f(x,y,z)", ...
>xmin=0,xmax=1.2,ymin=-1.2,ymax=1.2,zmin=-1.2,zmax=1.4, ...
>implicit=1,angle=-30°,zoom=2.5,n=[10,100,60],>anaglyph):
```

![Gambar 50](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-050.png)

*Gambar 50*

## 7 Special 3D Plots

The plot3d function is nice to have, but it does not satisfy all needs. Besides more basic routines, it is possible to get a framed plot of any object you like.

Though Euler is not a 3D program, it can combine some basic objects. We try to visualize a paraboloid and its tangent.

```text
>function myplot ...
$  y=-1:0.01:1; x=(-1:0.01:1)';
$  plot3d(x,y,0.2*(x-0.1)/2,<scale,<frame,>hue, ..
$    hues=0.5,>contour,color=orange);
$  h=holding(1);
$  plot3d(x,y,(x^2+y^2)/2,<scale,<frame,>contour,>hue);
$  holding(h);
$endfunction
```

Now framedplot() provides the frames, and sets the views.

```text
>framedplot("myplot",[-1,1,-1,1,0,1],height=0,angle=-30°, ...
>  center=[0,0,-0.7],zoom=3):
```

![Gambar 51](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-051.png)

*Gambar 51*

In the same way, you can plot the contour plane manually. Note that plot3d() sets the window to fullwindow() by default, but plotcontourplane() assumes that.

```text
>x=-1:0.02:1.1; y=x'; z=x^2-y^4;
>function myplot (x,y,z) ...
$  zoom(2);
$  wi=fullwindow();
$  plotcontourplane(x,y,z,level="auto",<scale);
$  plot3d(x,y,z,>hue,<scale,>add,color=white,level="thin");
$  window(wi);
$  reset();
$endfunction
>myplot(x,y,z):
```

![Gambar 52](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-052.png)

*Gambar 52*

## 8 Animation

Euler can use frames to pre-compute the animation.

One function, which makes use of this technique is rotate. It can change the angle of view and redraw a 3D plot. The function calls addpage() for each new plot. Finally it animates the plots.

Please study the source of rotate to see more details.

```text
>function testplot () := plot3d("x^2+y^3"); ...
>rotate("testplot"); testplot():
```

![Gambar 53](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-053.png)

*Gambar 53*

## 9 Menggambar Povray

With the help of the Euler file povray.e, Euler can generate Povray files. The results are very nice to look at.

You need to install Povray (32bit or 64bit) from <http://www.povray.org/>, and put the sub-directory "bin" of Povray into the environment path, or set the variable "defaultpovray" with full path pointing to "pvengine.exe".

The Povray interface of Euler generates Povray files in the home directory of the user, and calls Povray to parse these files. The default file name is current.pov, and the default directory is eulerhome(), usually c:\\Users\\Username\\Euler. Povray generates a PNG file, which can be loaded by Euler into a notebook. To clean up these files, use povclear().

The pov3d function is in the same spirit as plot3d. It can generate the graph of a function f(x,y), or a surface with coordinates X,Y,Z in matrices, including optional level lines. This function starts the raytracer automatically, and loads the scene into the Euler notebook.

Besides pov3d(), there are many functions, which generate Povray objects. These functions return strings, containing the Povray code for the objects. To use these functions, start the Povray file with povstart(). Then use writeln(...) to write the objects to the scene file. Finally, end the file with povend(). By default, the raytracer will start, and the PNG will be inserted into the Euler notebook.

The object functions have a parameter called "look", which needs a string with Povray code for the texture and the finish of the object. The function povlook() can be used to produce this string. It has parameters for the color, the transparency, Phong Shading etc.

Note that the Povray universe has another coordinate system. This interface translates all coordinates to the Povray system. So you can keep thinking in the Euler coordinate system with z pointing vertically upwards,a nd x,y,z axes in right hand sense. You need to load the povray file.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load povray;
```

Make sure, the Povray bin directory is in the path. If it is not edit the following variable so that it contains the path to the povray executable.

```text
>defaultpovray="E:\POPray\bin\pvengine64.exe"
```

```text
E:\POPray\bin\pvengine64.exe
```

For a first impression, we plot a simple function. The following command generates a povray file in your user directory, and runs Povray for ray tracing this file.

If you start the following command, the Povray GUI should open, run the file, and close automatically. Due to security reasons, you will be asked, if you want to allow the exe file to run. You can press cancel to stop further questions. You may have to press OK in the Povray window to acknowledge the start-up dialog of Povray.

```text
>plot3d("x^2+y^2",zoom=2):
```

![Gambar 54](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-054.png)

*Gambar 54*

```text
>pov3d("x^2+y^2",zoom=3);
```

![Gambar 55](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-055.png)

*Gambar 55*

We can make the function transparent and add another finish. We can also add level lines to the function plot.

```text
>pov3d("x^2+y^3",axiscolor=red,angle=-45°,>anaglyph, ...
>  look=povlook(cyan,0.2),level=-1:0.5:1,zoom=3.8);
```

![Gambar 56](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-056.png)

*Gambar 56*

Sometimes it is necessary to prevent the scaling of the function, and scale the function by hand.

We plot the set of points in the complex plane, where the product of the distances to 1 and -1 is equal to 1.

```text
>pov3d("((x-1)^2+y^2)*((x+1)^2+y^2)/40",r=2, ...
>  angle=-120°,level=1/40,dlevel=0.005,light=[-1,1,1],height=10°,n=50, ...
>  <fscale,zoom=3.8);
```

![Gambar 57](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-057.png)

*Gambar 57*

## 10 Plotting with Coordinates

Instead of functions, we can plot with coordinates. As in plot3d, we need three matrices to define the object.

In the example we turn a function around the z-axis.

```text
>function f(x) := x^3-x+1; ...
>x=-1:0.01:1; t=linspace(0,2pi,50)'; ...
>Z=x; X=cos(t)*f(x); Y=sin(t)*f(x); ...
>pov3d(X,Y,Z,angle=40°,look=povlook(red,0.1),height=50°,axis=0,zoom=4,light=[10,5,15]);
```

![Gambar 58](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-058.png)

*Gambar 58*

In the following example, we plot a damped wave. We generate the wave with the matrix language of Euler.

We also show, how an additional object can be added to a pov3d scene. For the generation of objects, see the following examples. Note that plot3d scales the plot, so that it fits into the unit cube.

```text
>r=linspace(0,1,80); phi=linspace(0,2pi,80)'; ...
>x=r*cos(phi); y=r*sin(phi); z=exp(-5*r)*cos(8*pi*r)/3;  ...
>pov3d(x,y,z,zoom=6,axis=0,height=30°,add=povsphere([0.5,0,0.25],0.15,povlook(red)), ...
>  w=500,h=300);
```

![Gambar 59](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-059.png)

*Gambar 59*

With the advanced shading method of Povray, very few points can produce very smooth surfaces. Only at the boundaries and in shadows the trick might become obvious.

For this, we need to add normal vectors in each matrix point. Bersihkan nilai Maxima, lalu kembali ke Euler untuk ekspresi simbolik yang akan dievaluasi numerik.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,y,Z,dx,dy,N,NX,NY,NZ);
>maximamode off
```

```text
Maxima mode is off
```

```text
>Z &= x^2*y^3
```

```text
                                 2  3
                                x  y
```

The equation of the surface is \[x,y,Z\]. We compute the two derivatives to x and y of this and take the cross product as the normal.

```text
>dx &= diff([x,y,Z],x); dy &= diff([x,y,Z],y);
```

We define the normal as the cross product of these derivatives, and define coordinate functions.

```text
>N &= crossproduct(dx,dy); NX &= N[1]; NY &= N[2]; NZ &= N[3]; N,
```

```text
                               3       2  2
                       [- 2 x y , - 3 x  y , 1]
```

We use only 25 points.

```text
>x=-1:0.5:1; y=x';
>pov3d(x,y,Z(x,y),angle=10°, ...
>  xv=NX(x,y),yv=NY(x,y),zv=NZ(x,y),<shadow);
```

![Gambar 60](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-060.png)

*Gambar 60*

The following is the Trefoil knot done by A. Busser in Povray. There is an improved version of this in the examples.

See: Examples\\Trefoil Knot \| Trefoil Knot

For a good look with not too many points, we add normal vectors here. We use Maxima to compute the normals for us. First, the three functions for the coordinates as symbolic expressions. Pisahkan ekspresi simbolik baru dari permukaan sebelumnya.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,y,X,Y,Z,dx,dy,dn);
>maximamode off
```

```text
Maxima mode is off
```

```text
>X &= ((4+sin(3*y))+cos(x))*cos(2*y); ...
>Y &= ((4+sin(3*y))+cos(x))*sin(2*y); ...
>Z &= sin(x)+2*cos(3*y);
```

Then the two derivative vectors to x and y.

```text
>dx &= diff([X,Y,Z],x); dy &= diff([X,Y,Z],y);
```

Now the normal, which is the cross product of the two derivatives.

```text
>dn &= crossproduct(dx,dy);
```

We now evaluate all this numerically.

```text
>x:=linspace(-%pi,%pi,40); y:=linspace(-%pi,%pi,100)';
```

The normal vectors are evaluations of the symbolic expressions dn\[i\] for i=1,2,3. The syntax for this is &"expression"(parameters). This is an alternative to the method in the previous example, where we defined symbolic expressions NX, NY, NZ first.

```text
>pov3d(X(x,y),Y(x,y),Z(x,y),>anaglyph,axis=0,zoom=5,w=450,h=350, ...
>  <shadow,look=povlook(blue), ...
>  xv=&"dn[1]"(x,y), yv=&"dn[2]"(x,y), zv=&"dn[3]"(x,y));
```

![Gambar 61](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-061.png)

*Gambar 61*

We can also generate a grid in 3D.

```text
>povstart(zoom=4); ...
>x=-1:0.5:1; r=1-(x+1)^2/6; ...
>t=(0°:30°:360°)'; y=r*cos(t); z=r*sin(t); ...
>writeln(povgrid(x,y,z,d=0.02,dballs=0.05)); ...
>povend();
```

![Gambar 62](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-062.png)

*Gambar 62*

With povgrid(), curves are possible.

```text
>povstart(center=[0,0,1],zoom=3.6); ...
>t=linspace(0,2,1000); r=exp(-t); ...
>x=cos(2*pi*10*t)*r; y=sin(2*pi*10*t)*r; z=t; ...
>writeln(povgrid(x,y,z,povlook(red))); ...
>writeAxis(0,2,axis=3); ...
>povend();
```

![Gambar 63](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-063.png)

*Gambar 63*

## 11 Povray Objects

Above, we used pov3d to plot surfaces. The povray interface in Euler can also generate Povray objects. These objects are stored as strings in Euler, and need to be written to a Povray file.

We start the output with povstart().

```text
>povstart(zoom=4);
```

First we define the three cylinders, and store them in strings in Euler.

The functions povx() etc. simply returns the vector \[1,0,0\], which could be used instead.

```text
>c1=povcylinder(-povx,povx,1,povlook(red)); ...
>c2=povcylinder(-povy,povy,1,povlook(yellow)); ...
>c3=povcylinder(-povz,povz,1,povlook(blue)); ...
```

The strings contain Povray code, which we need not understand at that point.

```text
>c2
```

```text
cylinder { <0,0,-1>, <0,0,1>, 1
 texture { pigment { color rgb <0.941176,0.941176,0.392157> }  } 
 finish { ambient 0.2 } 
 }
```

As you see, we added texture to the objects in three different colors.

That is done by povlook(), which returns a string with the relevant Povray code. We can use the default Euler colors, or define our own color. We can also add transparency, or change the ambient light.

```text
>povlook(rgb(0.1,0.2,0.3),0.1,0.5)
```

```text
 texture { pigment { color rgbf <0.101961,0.2,0.301961,0.1> }  } 
 finish { ambient 0.5 } 
```

Now we define an intersection object, and write the result to the file.

```text
>writeln(povintersection([c1,c2,c3]));
```

The intersection of three cylinders is hard to visualize, if you never saw it before.

```text
>povend;
```

![Gambar 64](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-064.png)

*Gambar 64*

The following functions generate a fractal recursively.

The first function shows, how Euler handles simple Povray objects. The function povbox() returns a string, containing the box coordinates, the texture and the finish.

```text
>function onebox(x,y,z,d) := povbox([x,y,z],[x+d,y+d,z+d],povlook());
>function fractal (x,y,z,h,n) ...
$ if n==1 then writeln(onebox(x,y,z,h));
$ else
$   h=h/3;
$   fractal(x,y,z,h,n-1);
$   fractal(x+2*h,y,z,h,n-1);
$   fractal(x,y+2*h,z,h,n-1);
$   fractal(x,y,z+2*h,h,n-1);
$   fractal(x+2*h,y+2*h,z,h,n-1);
$   fractal(x+2*h,y,z+2*h,h,n-1);
$   fractal(x,y+2*h,z+2*h,h,n-1);
$   fractal(x+2*h,y+2*h,z+2*h,h,n-1);
$   fractal(x+h,y+h,z+h,h,n-1);
$ endif;
$endfunction
>povstart(fade=10,<shadow);
>fractal(-1,-1,-1,2,4);
>povend();
```

![Gambar 65](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-065.png)

*Gambar 65*

Differences allow cutting off one object from another. Like intersections, there are part of the CSG objects of Povray.

```text
>povstart(light=[5,-5,5],fade=10);
```

For this demonstration, we define an object in Povray, instead of using a string in Euler. Definitions are written to the file immediately.

A box coordinate of -1 just means \[-1,-1,-1\].

```text
>povdefine("mycube",povbox(-1,1));
```

We can use this object in povobject(), which returns a string as usual.

```text
>c1=povobject("mycube",povlook(red));
```

We generate a second cube, and rotate and scale it a bit.

```text
>c2=povobject("mycube",povlook(yellow),translate=[1,1,1], ...
>  rotate=xrotate(10°)+yrotate(10°), scale=1.2);
```

Then we take the difference of the two objects.

```text
>writeln(povdifference(c1,c2));
```

Now add three axes.

```text
>writeAxis(-1.2,1.2,axis=1); ...
>writeAxis(-1.2,1.2,axis=2); ...
>writeAxis(-1.2,1.2,axis=4); ...
>povend();
```

![Gambar 66](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-066.png)

*Gambar 66*

## 12 Implicit Functions

Povray can plot the set where f(x,y,z)=0, just like the implicit parameter in plot3d. The results looks much better, however.

The syntax for the functions is a bit different. You cannot use the output of Maxima or Euler expressions.

$$
\begin{aligned}&((x^2+y^2-c^2)^2+(z^2-1)^2)*((y^2+z^2-c^2)^2+(x^2-1)^2)\\ &\quad *((z^2+x^2-c^2)^2+(y^2-1)^2)=d\end{aligned}
$$

POV-Ray tidak membaca variabel Euler c dan d. Gunakan c=0.1 (c^2=0.01) dan d=0.1 langsung dalam rumus.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>povstart(angle=70°,height=50°,zoom=4);
>writeln(povsurface("(pow(pow(x,2)+pow(y,2)-0.01,2)+pow(pow(z,2)-1,2))*(pow(pow(y,2)+pow(z,2)-0.01,2)+pow(pow(x,2)-1,2))*(pow(pow(z,2)+pow(x,2)-0.01,2)+pow(pow(y,2)-1,2))-0.1",povlook(red),povbox(-2,2,""),maxgradient=100));
>povend();
```

![Gambar 67](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-067.png)

*Gambar 67*

Jika POV-Ray masih melaporkan error, ulangi pembuatan scene dan jalankan povend(\<exit) agar pesan POV-Ray terlihat.

```text
>povstart(angle=25°,height=10°); 
>writeln(povsurface("pow(x,2)+pow(y,2)*pow(z,2)-1",povlook(blue),povbox(-2,2,"")));
>povend();
```

![Gambar 68](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-068.png)

*Gambar 68*

```text
>povstart(angle=70°,height=50°,zoom=4);
```

Create the implicit surface. Note the different syntax in the expression.

```text
>writeln(povsurface("pow(x,2)*y-pow(y,3)-pow(z,2)",povlook(green))); ...
>writeAxes(); ...
>povend();
```

![Gambar 69](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-069.png)

*Gambar 69*

## 13 Mesh Object

In this example, we show how to create a mesh object, and draw it with additional information.

We like to maximize xy under the condition x+y=1 and demonstrate the tangential touching of the level lines.

```text
>povstart(angle=-10°,center=[0.5,0.5,0.5],zoom=7);
```

We cannot store the object in a string as before, since is too large. So we define the object in a Povray file using #declare. The function povtriangle() does this automatically. It can accept normal vectors just like pov3d().

The following defines the mesh object, and writes it immediately into the file.

```text
>x=0:0.02:1; y=x'; z=x*y; vx=-y; vy=-x; vz=1;
>mesh=povtriangles(x,y,z,"",vx,vy,vz);
```

Now we define two discs, which will be intersected with the surface.

```text
>cl=povdisc([0.5,0.5,0],[1,1,0],2); ...
>ll=povdisc([0,0,1/4],[0,0,1],2);
```

Write the surface minus the two discs.

```text
>writeln(povdifference(mesh,povunion([cl,ll]),povlook(green)));
```

Write the two intersections.

```text
>writeln(povintersection([mesh,cl],povlook(red))); ...
>writeln(povintersection([mesh,ll],povlook(gray)));
```

Write a point at the maximum.

```text
>writeln(povpoint([1/2,1/2,1/4],povlook(gray),size=2*defaultpointsize));
```

Add axes and finish.

```text
>writeAxes(0,1,0,1,0,1,d=0.015); ...
>povend();
```

![Gambar 70](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-070.png)

*Gambar 70*

## 14 Anaglyphs in Povray

To generate an anaglyph for a red/cyan glasses, Povray must run twice from different camera positions. It generates two Povray files and two PNG files, which are loaded with the function loadanaglyph().

Of course, you need red/cyan glasses to view the following examples properly.

The function pov3d() has a simple switch to generate anaglyphs.

```text
>pov3d("-exp(-x^2-y^2)/2",r=2,height=45°,>anaglyph, ...
>  center=[0,0,0.5],zoom=3.5);
```

![Gambar 71](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-071.png)

*Gambar 71*

If you create a scene with objects, you need to put the generation of the scene into a function, and run it twice with different values for the anaglyph parameter.

```text
>function myscene ...
$  s=povsphere(povc,1);
$  cl=povcylinder(-povz,povz,0.5);
$  clx=povobject(cl,rotate=xrotate(90°));
$  cly=povobject(cl,rotate=yrotate(90°));
$  c=povbox([-1,-1,0],1);
$  un=povunion([cl,clx,cly,c]);
$  obj=povdifference(s,un,povlook(red));
$  writeln(obj);
$  writeAxes();
$endfunction
```

The function povanaglyph() does all this. The parameters are like in povstart() and povend() combined.

```text
>povanaglyph("myscene",zoom=4.5);
```

![Gambar 72](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-072.png)

*Gambar 72*

## 15 Defining own Objects

The povray interface of Euler contains a lot of objects. But you are not restricted to these. You can create own objects, which combine other objects, or are completely new objects.

We demonstrate a torus. The Povray command for this is "torus". So we return a string with this command and its parameters. Note that the torus is always centered at the origin. Muat ulang pustaka POV-Ray sebelum contoh objek mandiri ini.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load povray;
>defaultpovray="E:\POPray\bin\pvengine64.exe"
```

```text
E:\POPray\bin\pvengine64.exe
```

```text
>function povdonat (r1,r2,look="") ...
$  return "torus {"+r1+","+r2+look+"}";
$endfunction
```

Here is our first torus.

```text
>t1=povdonat(0.8,0.2)
```

```text
torus {0.8,0.2}
```

Let us use this object to create a second torus, translated and rotated.

```text
>t2=povobject(t1,rotate=xrotate(90°),translate=[0.8,0,0])
```

```text
object { torus {0.8,0.2}
 rotate 90 *x 
 translate <0.8,0,0>
 }
```

Now we place these objects into a scene. For the look, we use Phong Shading.

```text
>povstart(center=[0.4,0,0],angle=0°,zoom=3.8,aspect=1.5); ...
>writeln(povobject(t1,povlook(green,phong=1))); ...
>writeln(povobject(t2,povlook(green,phong=1))); ...
>povend(h=320,w=480);
```

![Gambar 73](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-073.png)

*Gambar 73*

If rendering fails, recreate the scene and use povend(h=320,w=480,\<exit) to inspect the POV-Ray window. Here is a more elaborate example. We solve

$$
Ax \le b, \quad x \ge 0, \quad c.x \to \text{Max.}
$$

and show the feasible points and the optimum in a 3D plot.

```text
>A=[10,8,4;5,6,8;6,3,2;9,5,6];
>b=[10,10,10,10]';
>c=[1,1,1];
```

First, let us check, if this example has a solution at all.

```text
>x=simplex(A,b,c,>max,>check)'
```

```text
[0,  1,  0.5]
```

Yes, it has.

Next we define two objects. The first is the plane

$$
a \cdot x \le b
$$

```text
>function oneplane (a,b,look="") ...
$  return povplane(a,b,look)
$endfunction
```

Then we define the intersection of all half spaces and a cube.

```text
>function adm (A, b, r, look="") ...
$  ol=[];
$  loop 1 to rows(A); ol=ol|oneplane(A[#],b[#]); end;
$  ol=ol|povbox([0,0,0],[r,r,r]);
$  return povintersection(ol,look);
$endfunction
```

We can now plot the scene.

```text
>povstart(angle=120°,center=[0.5,0.5,0.5],zoom=3.5); ...
>writeln(adm(A,b,2,povlook(green,0.4))); ...
>writeAxes(0,1.3,0,1.6,0,1.5); ...
```

The following is a circle around the optimum.

```text
>writeln(povintersection([povsphere(x,0.5),povplane(c,c.x')], ...
>  povlook(red,0.9)));
```

And an error in the direction of the optimum.

```text
>writeln(povarrow(x,c*0.5,povlook(red)));
```

We add text to the screen. Text is just a 3D object. We need to place and turn it according to our view.

```text
>writeln(povtext("Linear Problem",[0,0.2,1.3],size=0.05,rotate=5°)); ...
>povend();
```

![Gambar 74](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-074.png)

*Gambar 74*

## 16 More Examples

You can find some more examples for Povray in Euler in the following files.

See: Examples/Dandelin Spheres

See: Examples/Donat Math

See: Examples/Trefoil Knot

See: Examples/Optimization by Affine Scaling

## 17 LATIHAN TOPIK 1–15: VISUALISASI GRAFIK 3D DENGAN EMT

```text
>maximamode off
```

```text
Maxima mode is off
```

Daftar latihan: 1. Ekspresi Langsung 2. Variabel Ekspresi 3. Fungsi Numerik 4. Fungsi Simbolik 5. Data x, y, z dalam Ruang 3D 6. Grafik 3D Interaktif dan Animasi 7. Fungsi Parametrik 3D 8. Fungsi Implisit 3D 9. Titik pada Ruang 3D 10. Tampilan, Warna, dan Sudut Pandang Grafik 3D 11. Kontur dan Bidang Kontur Permukaan 3D 12. Grafik 3D dalam Modus Anaglif 13. Diagram Batang Tiga Dimensi 14. Permukaan Benda Putar 15. Grafik 3D dengan POV-Ray di EMT

Bagian ini memuat lima belas latihan yang telah disusun pada notebook sumber. Setiap latihan terdiri atas uraian materi, penyelesaian dengan EMT, serta penjelasan hasil. Jalankan setiap perintah menggunakan ENTER dan simpan hasil plot di EMT. Hasil yang dijelaskan merupakan hasil matematis yang diharapkan; grafik harus diperiksa setelah eksekusi.

### LATIHAN 01 — EKSPRESI LANGSUNG

Grafik fungsi dua variabel menggunakan ekspresi langsung.

#### 1.1 Uraian Materi (Teori)

Fungsi dua variabel mengaitkan setiap pasangan (x,y) di domain D dengan tepat satu bilangan real z. Grafiknya adalah himpunan titik (x,y,z) dengan z=f(x,y). Perintah plot3d("...") menerima rumus yang mengandung x dan y secara langsung, tanpa perlu mendefinisikan variabel baru.

$$
z=f(x,y)=\cos(x)\sin(y),\qquad -\pi\leq x\leq\pi,\;-\pi\leq y\leq\pi.
$$

#### 1.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 1.2.a Contoh soal (Kalkulus multivariabel)

Gambarkan permukaan z=cos(x)sin(y) pada bidang x-y dengan batas -pi sampai pi. Tentukan kisaran nilai z serta jelaskan gelombang dan titik ekstrem permukaan.

##### 1.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>plot3d("cos(x)*sin(y)",a=-pi,b=pi,c=-pi,d=pi,n=60,>hue):
```

![Gambar 75](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-075.png)

*Gambar 75*

##### 1.2.c Contoh variasi dan hubungan dengan persamaan panas (opsional)

Fungsi u(x,y,t)=exp(-2t)cos(x)sin(y) memenuhi persamaan panas dua dimensi u\_t=u\_xx+u\_yy apabila koefisien difusi panas sama dengan 1.

$$
u(x,y,t)=e^{-2t}\cos(x)\sin(y),\qquad \frac{\partial u}{\partial t}=\frac{\partial^2u}{\partial x^2}+\frac{\partial^2u}{\partial y^2}.
$$

Gambar pada t=1. Bandingkan tinggi gelombangnya dengan permukaan pada t=0.

```text
>plot3d("exp(-2)*cos(x)*sin(y)",a=-pi,b=pi,c=-pi,d=pi,n=60,>hue):
```

![Gambar 76](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-076.png)

*Gambar 76*

#### 1.3 Penjelasan Hasil Penyelesaian

##### 1.3.a Hasil contoh utama

Permukaan bergelombang pada arah x dan y karena cos(x) dan sin(y) bersifat periodik. Karena -1\<=cos(x)\<=1 dan -1\<=sin(y)\<=1, nilai fungsi berada pada interval \[-1,1\]. Sebagai contoh, f(0,pi/2)=1 dan f(0,-pi/2)=-1. Perpotongan dengan bidang z=0 terjadi jika cos(x)=0 atau sin(y)=0. Parameter hue menambahkan gradasi pencahayaan. Gambar dihasilkan langsung oleh EMT sesudah kode dijalankan; simpan hasilnya dalam notebook.

##### 1.3.b Penjelasan hasil variasi

Penjelasan variasi: bentuk dan letak puncak tidak berubah, tetapi amplitudo turun dari 1 menjadi e^(-2), kira-kira 0.1353. Perubahan ini menggambarkan peluruhan suhu.

### LATIHAN 02 — VARIABEL EKSPRESI

Grafik fungsi dua variabel dengan rumus dalam variabel ekspresi.

#### 2.1 Uraian Materi (Teori)

Variabel ekspresi adalah variabel yang menyimpan teks/string rumus, misalnya "cos(x)\*sin(y)". plot3d kemudian mengambil teks tersebut untuk membentuk permukaan. Perbedaannya dari subtopik 1 hanya cara menyimpan rumus; bentuk grafik tetap sama selama rumus dan domain sama.

$$
z=f(x,y)=\cos(x)\sin(y),\qquad (x,y)\in[-\pi,\pi]^2.
$$

#### 2.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 2.2.a Contoh soal

Simpan fungsi z=cos(x)sin(y) di dalam variabel rumusGelombang, kemudian gambarkan grafiknya pada domain \[-pi,pi\] x \[-pi,pi\].

##### 2.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>rumusGelombang="cos(x)*sin(y)";
>plot3d(rumusGelombang,a=-pi,b=pi,c=-pi,d=pi,n=60,>hue):
```

![Gambar 77](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-077.png)

*Gambar 77*

##### 2.2.c Variasi: kalikan amplitudo permukaan dengan faktor 2.

```text
>rumusGelombang="2*cos(x)*sin(y)";
>plot3d(rumusGelombang,a=-pi,b=pi,c=-pi,d=pi,n=60,>hue):
```

![Gambar 78](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-078.png)

*Gambar 78*

#### 2.3 Penjelasan Hasil Penyelesaian

##### 2.3.a Hasil contoh utama

Hasil plot sama dengan subtopik 1: permukaan sinusoidal dengan nilai z dalam \[-1,1\]. Manfaat variabel ekspresi: rumus bisa dipakai lagi tanpa mengetik ulang pada setiap plot. Untuk membuktikan bahwa variabel dapat diedit, jalankan variasi berikut.

##### 2.3.b Penjelasan hasil variasi

Hasil variasi: tinggi maksimum menjadi 2 dan minimum menjadi -2, sedangkan letak puncak, lembah, serta pola gelombang tetap sama.

### LATIHAN 03 — FUNGSI NUMERIK

Grafik fungsi dua variabel dengan definisi fungsi numerik.

#### 3.1 Uraian Materi (Teori)

Fungsi numerik menerima input angka x dan y, lalu menghitung suatu nilai f(x,y). Definisi function nama(x,y) := ... membuat fungsi yang dapat dihitung untuk nilai tertentu. Untuk memplot fungsi yang telah didefinisikan, plot3d menerima nama fungsi sebagai string.

$$
g:\mathbb{R}^2\to\mathbb{R},\qquad g(x,y)=\cos(x)\sin(y).
$$

#### 3.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 3.2.a Contoh soal

Definisikan g(x,y)=cos(x)sin(y) sebagai fungsi numerik, periksa nilai g(0,pi/2), dan tampilkan grafik permukaannya pada \[-pi,pi\] x \[-pi,pi\].

##### 3.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>function gelombangNumerik(x,y) := cos(x)*sin(y);
>gelombangNumerik(0,pi/2)
```

```text
1
```

Hasil yang diharapkan untuk pemanggilan fungsi: 1.

```text
>plot3d("gelombangNumerik",a=-pi,b=pi,c=-pi,d=pi,n=60,>hue):
```

![Gambar 79](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-079.png)

*Gambar 79*

#### 3.3 Penjelasan Hasil Penyelesaian

##### 3.3.a Hasil contoh utama

Grafik yang muncul identik dengan subtopik 1 dan plot pertama subtopik 2. Berbeda dengan variabel ekspresi yang menyimpan teks, fungsi numerik dapat dievaluasi secara langsung, misalnya g(0,pi/2)=1 dan g(0,0)=0. Pendekatan ini sesuai untuk fungsi yang digunakan berulang kali atau menerima parameter.

##### 3.3.b Kesimpulan perbandingan

Cara 1: plot3d("cos(x)\*sin(y)") memasukkan rumus secara langsung. Cara 2: rumusGelombang="cos(x)\*sin(y)" menyimpan rumus dalam variabel ekspresi. Cara 3: function gelombangNumerik(x,y) := ... mendefinisikan fungsi yang bisa dihitung. Ketiganya memvisualisasikan permukaan matematika yang sama jika rumus dan domainnya sama. Untuk laporan akhir, ambil tangkapan layar hasil di EMT dan tempelkan pada dokumen Word.

### LATIHAN 04 — FUNGSI SIMBOLIK

Grafik fungsi dua variabel dengan definisi fungsi simbolik.

#### 4.1 Uraian Materi (Teori)

Fungsi simbolik didefinisikan menggunakan operator &=, sehingga rumusnya dapat diproses oleh Maxima dan dipakai untuk perhitungan maupun pembuatan grafik. Perintah plot3d menggambar permukaan dari nilai fungsi pada setiap pasangan (x,y). Sebagai contoh, dipilih model peluruhan suhu yang melibatkan fungsi eksponensial dan kosinus. Di sini y mewakili waktu t, sedangkan x menyatakan posisi.

$$
z=u(x,y)=e^{-y}\cos(x),\qquad -\pi\leq x\leq\pi,\;0\leq y\leq4.
$$

Model ini menyelesaikan persamaan panas satu dimensi u\_t=u\_xx dengan koefisien difusi 1. Besaran u adalah selisih suhu dari keadaan setimbang.

$$
\frac{\partial u}{\partial t}=\frac{\partial^2u}{\partial x^2},\qquad u(x,0)=\cos(x).
$$

#### 4.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 4.2.a Contoh soal (Kalkulus dan persamaan panas)

Definisikan u(x,y)=exp(-y)\*cos(x) sebagai fungsi simbolik. Gambarkan permukaannya pada -pi\<=x\<=pi dan 0\<=y\<=4. Tentukan u(0,0) dan u(0,1), serta jelaskan pengaruh waktu terhadap amplitudo grafik. Periksa bahwa u\_y=u\_xx.

##### 4.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>&remvalue(x,y);
>function panasSimbolik(x,y) &= exp(-y)*cos(x);
>panasSimbolik(0,0)
```

```text
1
```

```text
>panasSimbolik(0,1)
```

```text
0.367879441171
```

Hasil yang diharapkan: u(0,0)=1 dan u(0,1)=e^(-1), sekitar 0.3679.

```text
>plot3d("panasSimbolik",a=-pi,b=pi,c=0,d=4,n=60,>hue):
```

![Gambar 80](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-080.png)

*Gambar 80*

Jalankan perintah plot3d di EMT untuk menghasilkan grafik dan menyimpannya. Untuk memeriksa hubungan persamaan panas secara simbolik, hitung turunan berikut.

```text
>maximamode on
```

```text
Maxima mode is on (compatibility mode)
```

```text
>remvalue(x,y);
>diff(panasSimbolik(x,y),y)
```

```text
                                      - y
                            - cos(x) E
```

```text
>diff(panasSimbolik(x,y),x,2)
```

```text
                                      - y
                            - cos(x) E
```

```text
>maximamode off
```

```text
Maxima mode is off
```

Kedua hasil turunan diharapkan sama, yaitu -exp(-y)\*cos(x).

##### 4.2.c Variasi: peluruhan lebih cepat

Jika koefisien difusi diubah menjadi 2, penyelesaian u\_t=2\*u\_xx dengan kondisi awal cos(x) adalah u(x,t)=exp(-2t)\*cos(x).

$$
u(x,t)=e^{-2t}\cos(x),\qquad \frac{\partial u}{\partial t}=2\frac{\partial^2u}{\partial x^2}.
$$

```text
>function panasSimbolikCepat(x,y) &= exp(-2*y)*cos(x);
>plot3d("panasSimbolikCepat",a=-pi,b=pi,c=0,d=4,n=60,>hue):
```

![Gambar 81](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-081.png)

*Gambar 81*

#### 4.3 Penjelasan Hasil Penyelesaian

##### 4.3.a Hasil contoh utama

Pada y=0, penampang grafik berbentuk gelombang kosinus dengan amplitudo 1. Pada y=1, amplitudo berkurang menjadi e^(-1), sekitar 0.3679, dan pada y=4 menjadi e^(-4), sekitar 0.0183. Posisi puncak dan lembah tidak berubah, tetapi seluruh permukaan semakin mendekati bidang z=0 seiring waktu. Hasil turunan u\_y=u\_xx menunjukkan bahwa model ini memenuhi persamaan panas. Nilai negatif pada grafik menunjukkan suhu di bawah titik setimbang.

##### 4.3.b Penjelasan hasil variasi

Pada y=1, amplitudo menjadi e^(-2), sekitar 0.1353. Bandingkan dengan grafik sebelumnya: bentuk gelombang tetap sama, tetapi peredamannya lebih cepat. Jalankan kedua grafik di EMT agar perbedaannya terlihat pada hasil plot 3D.

### LATIHAN 05 — DATA X, Y, Z DALAM RUANG 3D

Menggambar permukaan 3D menggunakan data koordinat x, y, dan z.

#### 5.1 Uraian Materi (Teori)

Data dalam ruang tiga dimensi dinyatakan sebagai pasangan tiga koordinat (x,y,z). Untuk menggambar permukaan, nilai x dan y disusun sebagai vektor baris dan vektor kolom, sehingga seluruh pasangan pada kisi dapat digunakan menghitung z. Perintah plot3d(x,y,z) menerima data koordinat ini; pada contoh di bawah, t menyatakan koordinat x, s menyatakan koordinat y, dan t\*s menyatakan z.

$$
z=f(x,y)=xy,\qquad -1\leq x\leq1,\;-1\leq y\leq1.
$$

#### 5.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 5.2.a Contoh soal (Kalkulus multivariabel)

Buatlah permukaan z=xy menggunakan tiga kumpulan data koordinat (x,y,z), bukan memasukkan string rumus "x\*y" ke plot3d. Tentukan nilai z di keempat titik sudut domain dan jelaskan mengapa permukaan disebut bidang pelana.

##### 5.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>t=-1:0.1:1;
>s=(-1:0.1:1)';
>plot3d(t,s,t*s,grid=10):
```

![Gambar 82](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-082.png)

*Gambar 82*

Perintah t membentuk vektor baris berisi nilai x dari -1 sampai 1. Transpos (') pada s mengubahnya menjadi vektor kolom berisi nilai y. Perkalian t\*s menghasilkan matriks nilai z=xy untuk setiap titik pada kisi. Jalankan plot3d di EMT untuk melihat permukaan 3D dan simpan hasilnya.

##### 5.2.c Variasi: perubahan skala ketinggian

Kalikan semua nilai z dengan 2 untuk membandingkan bentuk permukaan.

$$
z=2xy,\qquad -1\leq x\leq1,\;-1\leq y\leq1.
$$

```text
>plot3d(t,s,2*t*s,grid=10):
```

![Gambar 83](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-083.png)

*Gambar 83*

#### 5.3 Penjelasan Hasil Penyelesaian

##### 5.3.a Hasil contoh utama

Grafik z=xy disebut paraboloid hiperbolik atau permukaan pelana. Di titik asal (0,0,0), permukaan naik pada satu arah dan turun pada arah lain. Sepanjang y=x, nilai z=x^2 membentuk parabola yang terbuka ke atas. Sepanjang y=-x, nilai z=-x^2 membentuk parabola yang terbuka ke bawah. Nilai z di (1,1) dan (-1,-1) adalah 1, sedangkan di (1,-1) dan (-1,1) adalah -1. Pada sumbu x atau sumbu y, nilai z=0. Dengan demikian, titik asal bukan maksimum atau minimum lokal, melainkan titik pelana. Penggunaan data t, s, dan t\*s membedakan topik ini dari penulisan ekspresi fungsi secara langsung pada subtopik 1.

##### 5.3.b Penjelasan hasil variasi

Bentuk pelana dan letak titik asal tetap sama, sedangkan nilai z maksimum pada domain naik dari 1 menjadi 2 dan nilai minimumnya turun dari -1 menjadi -2. Perhatikan perubahan skala vertikal pada kedua grafik.

### LATIHAN 06 — GRAFIK 3D INTERAKTIF DAN ANIMASI

Membuat permukaan tiga dimensi yang dapat diputar secara manual dan dianimasikan.

#### 6.1 Uraian Materi (Teori)

Grafik 3D interaktif memungkinkan pengamat mengganti sudut pandang tanpa mengubah rumus fungsi. Pada EMT, opsi \>user membuka mode interaktif. Gunakan tombol panah kiri/kanan/atas/bawah untuk memutar sudut pandang, tombol + atau - untuk memperbesar atau memperkecil tampilan, tombol spasi untuk kembali ke tampilan awal, dan ENTER untuk mengakhiri interaksi. Animasi berbeda dengan interaksi manual: perintah rotate("namaFungsi") mengubah sudut pandang secara bertahap, menggambar sejumlah bingkai, kemudian memainkan rangkaian bingkai itu sebagai animasi. Contoh ini memakai permukaan pelana dari topik 5, tetapi menuliskan persamaannya langsung agar setiap perintah pada topik 6 dapat dijalankan sendiri.

$$
z=f(x,y)=xy,\qquad -2\leq x\leq2,\;-2\leq y\leq2.
$$

#### 6.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 6.2.a Contoh soal (visualisasi Kalkulus multivariabel)

Gambarkan permukaan pelana z=xy secara interaktif. Putar grafik untuk mengamati bahwa penampang y=x terbuka ke atas, sedangkan penampang y=-x terbuka ke bawah. Selanjutnya buat animasi rotasi dari permukaan yang sama.

##### 6.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

##### 6.2.b.1 Grafik interaktif: sesudah jendela grafik muncul, tekan tombol panah

beberapa kali, lalu akhiri mode interaktif dengan ENTER.

```text
>plot3d("x*y",a=-2,b=2,c=-2,d=2,grid=10,>user):
```

![Gambar 84](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-084.png)

*Gambar 84*

##### 6.2.b.2 Animasi: definisikan fungsi penggambar terlebih dahulu, kemudian

panggil rotate untuk membuat dan memainkan bingkai rotasi.

```text
>function plotPelana () := plot3d("x*y",a=-2,b=2,c=-2,d=2,grid=10); ...
>rotate("plotPelana"); plotPelana():
```

![Gambar 85](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-085.png)

*Gambar 85*

Kedua contoh menggunakan permukaan yang sama; perbedaannya terletak pada cara sudut pandang diubah. Jalankan perintah-perintah tersebut di EMT.

##### 6.2.c Variasi: permukaan pelana dengan ketinggian diperbesar

Bandingkan visualisasi interaktif z=xy dan z=2xy pada domain yang sama.

$$
z=2xy,\qquad -2\leq x\leq2,\;-2\leq y\leq2.
$$

```text
>plot3d("2*x*y",a=-2,b=2,c=-2,d=2,grid=10,>user):
```

![Gambar 86](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-086.png)

*Gambar 86*

#### 6.3 Penjelasan Hasil Penyelesaian

##### 6.3.a Hasil contoh utama

Pada grafik interaktif, tombol panah mengubah arah pandang, bukan nilai x, y, atau z. Ketika grafik diputar, bentuk pelana terlihat lebih jelas: permukaan naik pada arah y=x karena z=x^2, tetapi turun pada arah y=-x karena z=-x^2. Titik (0,0,0) tetap merupakan titik pelana. Pada animasi, EMT menampilkan rangkaian tampilan dari sudut berbeda. Animasi rotasi bukan perubahan bentuk permukaan terhadap waktu: persamaan z=xy tetap sama untuk semua bingkai. Untuk laporan, simpan beberapa gambar dari sudut pandang berbeda dan jelaskan bahwa gambar statis tidak dapat memperlihatkan gerak animasinya.

##### 6.3.b Penjelasan hasil variasi

Ketika koefisien berubah dari 1 menjadi 2, ketinggian dan kedalaman menjadi dua kali lipat, tetapi titik pelana dan arah cekung penampang tidak berubah. Putar kedua grafik untuk membandingkan kemiringannya.

### LATIHAN 07 — FUNGSI PARAMETRIK 3D

Menggambar kurva ruang berbentuk heliks dengan tiga fungsi parameter.

#### 7.1 Uraian Materi (Teori)

Kurva parametrik dalam ruang dinyatakan oleh tiga fungsi dari parameter t, yaitu x=x(t), y=y(t), dan z=z(t). Setiap nilai t menunjukkan satu titik pada kurva. Pada heliks, pasangan (x,y) bergerak melingkar, sedangkan koordinat z berubah secara teratur sehingga kurva naik sepanjang sumbu z.

$$
\mathbf{r}(t)=(\cos t,\sin t,\frac{t}{2\pi}),\qquad 0\leq t\leq4\pi.
$$

#### 7.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 7.2.a Contoh soal (Kalkulus parametrik)

Gambarkan heliks berjari-jari 1 dengan dua putaran penuh. Tentukan titik awal, titik akhir, dan pertambahan ketinggian setiap putaran.

##### 7.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>t7=linspace(0,4*pi,400);
>plot3d(cos(t7),sin(t7),t7/(2*pi),>wire,linewidth=3,wirecolor=blue):
```

![Gambar 87](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-087.png)

*Gambar 87*

Vektor t7 berisi 400 nilai parameter. Opsi \>wire meminta EMT menggambar kurva, bukan permukaan yang terbentang pada suatu kisi.

##### 7.2.c Variasi: menambah jumlah putaran menjadi empat

Perpanjang domain parameter sampai 8\*pi dengan rumus yang sama.

$$
\mathbf{r}(t)=(\cos t,\sin t,\frac{t}{2\pi}),\qquad 0\leq t\leq8\pi.
$$

```text
>t7=linspace(0,8*pi,800);
>plot3d(cos(t7),sin(t7),t7/(2*pi),>wire,linewidth=3,wirecolor=blue):
```

![Gambar 88](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-088.png)

*Gambar 88*

#### 7.3 Penjelasan Hasil Penyelesaian

##### 7.3.a Hasil contoh utama

Identitas cos(t)^2+sin(t)^2=1 menjamin proyeksi kurva ke bidang x-y berupa lingkaran satuan. Titik awal saat t=0 adalah (1,0,0), sedangkan titik akhir saat t=4\*pi adalah (1,0,2). Setiap kenaikan t sebesar 2\*pi menghasilkan satu putaran dan kenaikan z sebesar 1. Karena x dan y berulang tetapi z terus bertambah, grafik berbentuk spiral ruang. Grafik ini adalah kurva satu dimensi di ruang 3D, bukan permukaan 3D.

##### 7.3.b Penjelasan hasil variasi

Heliks sekarang mempunyai empat putaran dan mencapai z=4. Jari-jari serta pertambahan tinggi per putaran tetap sama.

### LATIHAN 08 — FUNGSI IMPLISIT 3D

Menggambar irisan permukaan bola yang didefinisikan oleh persamaan implisit.

#### 8.1 Uraian Materi (Teori)

Permukaan implisit merupakan himpunan titik (x,y,z) yang memenuhi F(x,y,z)=0. Berbeda dengan grafik z=f(x,y), persamaan implisit tidak harus dipecahkan menjadi satu nilai z untuk setiap pasangan (x,y). Persamaan x^2+y^2+z^2=R^2 menggambarkan bola berjari-jari R yang berpusat pada titik asal. EMT dapat memperlihatkannya melalui irisan sejajar bidang koordinat dengan parameter implicit.

$$
F(x,y,z)=x^2+y^2+z^2-4=0,\qquad R=2.
$$

#### 8.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 8.2.a Contoh soal (Geometri analitik ruang)

Gambarkan himpunan titik yang memenuhi x^2+y^2+z^2=4 dan jelaskan bentuk irisan permukaan apabila z bernilai konstan.

##### 8.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>plot3d("x^2+y^2+z^2-4",r=2.5,implicit=7):
```

![Gambar 89](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-089.png)

*Gambar 89*

implicit=1 menampilkan irisan sejajar bidang y-z; implicit=2 irisan sejajar bidang x-z; implicit=4 irisan sejajar bidang x-y. Jumlah 1+2+4=7 meminta ketiga keluarga irisan sekaligus. Opsi ini menggambar irisan permukaan, bukan membuat bola padat.

##### 8.2.c Variasi: bola berjari-jari 3

Ubah konstanta 4 menjadi 9 dan sesuaikan batas tampilan menjadi 3.5.

```text
>plot3d("x^2+y^2+z^2-9",r=3.5,implicit=7):
```

![Gambar 90](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-090.png)

*Gambar 90*

#### 8.3 Penjelasan Hasil Penyelesaian

##### 8.3.a Hasil contoh utama

Pada penampang z=c, persamaan menjadi x^2+y^2=4-c^2. Untuk -2\<c\<2, penampang merupakan lingkaran berjari-jari sqrt(4-c^2). Ketika c=0, lingkaran paling besar berjari-jari 2. Pada c=2 atau c=-2, penampang menyusut menjadi satu titik. Tidak ada titik permukaan apabila \|c\|\>2. Irisan pada bidang x-z dan y-z mengikuti prinsip serupa karena persamaannya simetris. Grafik EMT diharapkan memperlihatkan rangkaian irisan melingkar.

$$
x^2+y^2=4-c^2,\qquad -2\leq c\leq 2.
$$

##### 8.3.b Penjelasan hasil variasi

Radius meningkat dari 2 menjadi 3; pusat bola tetap (0,0,0). Bandingkan diameter penampang terbesar pada kedua grafik.

### LATIHAN 09 — TITIK PADA RUANG 3D

Menggambar beberapa titik terpisah berdasarkan tiga koordinatnya.

#### 9.1 Uraian Materi (Teori)

Titik pada ruang tiga dimensi mempunyai koordinat (x,y,z). Ketiga bilangan menunjukkan posisi sepanjang tiga sumbu yang saling tegak lurus. Berbeda dengan topik 5, input sekarang berisi titik-titik terpisah, bukan data kisi yang digabung menjadi permukaan.

$$
A=(1,2,3),\quad B=(-1,1,2),\quad C=(0,-2,1).
$$

#### 9.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 9.2.a Contoh soal (Geometri analitik)

Gambarkan titik A, B, dan C pada ruang 3D. Tentukan jarak tiap titik dari titik asal O(0,0,0), lalu jelaskan kedudukannya relatif terhadap sumbu.

##### 9.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>xp=[1,-1,0];
>yp=[2,1,-2];
>zp=[3,2,1];
>plot3d(xp,yp,zp,points=true,style="."):
```

![Gambar 91](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-091.png)

*Gambar 91*

Ketiga vektor mempunyai tiga elemen. Elemen dengan indeks sama membentuk satu titik. EMT menampilkan penanda titik, sedangkan nama A, B, dan C dicocokkan dari urutan data di atas.

##### 9.2.c Variasi: refleksi terhadap bidang y-z

Refleksi terhadap bidang y-z mengubah x menjadi -x, sedangkan koordinat y dan z tetap. Bandingkan dengan grafik pertama.

```text
>plot3d(-xp,yp,zp,points=true,style="."):
```

![Gambar 92](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-092.png)

*Gambar 92*

#### 9.3 Penjelasan Hasil Penyelesaian

##### 9.3.a Hasil contoh utama

Titik A berada pada x\>0,y\>0,z\>0; B memiliki x\<0,y\>0,z\>0; dan C berada pada bidang y-z karena x=0. Jarak dari O diperoleh dengan rumus d=sqrt(x^2+y^2+z^2). Oleh karena itu OA=sqrt(14), OB=sqrt(6), dan OC=sqrt(5). Titik-titik berdiri sendiri dan tidak dihubungkan menjadi permukaan. Opsi points=true menghindari interpretasi ketiga vektor sebagai kisi.

$$
OA=\sqrt{14},\qquad OB=\sqrt{6},\qquad OC=\sqrt{5}.
$$

##### 9.3.b Penjelasan hasil variasi

A berpindah ke (-1,2,3), B ke (1,1,2), dan C tetap (0,-2,1). Jarak setiap titik dari O tidak berubah akibat refleksi.

### LATIHAN 10 — TAMPILAN, WARNA, DAN SUDUT PANDANG GRAFIK 3D

Mengatur cara melihat permukaan paraboloid tanpa mengubah rumusnya.

#### 10.1 Uraian Materi (Teori)

Graf fungsi z=f(x,y) memiliki sifat matematis yang tetap, tetapi penampilannya dapat diatur melalui cahaya, warna, garis kisi, sudut horizontal (angle), sudut vertikal (height), serta zoom. Pilihan tersebut mengubah penyajian visual, bukan lokasi titik pada permukaan atau nilai fungsi yang dihitung.

$$
z=x^2+y^2,\qquad -2\leq x\leq2,\;-2\leq y\leq2.
$$

#### 10.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 10.2.a Contoh soal (Kalkulus multivariabel)

Tampilkan paraboloid z=x^2+y^2 dengan dua pengaturan visual yang berbeda. Bandingkan warna, garis kisi, dan arah pengamatan.

##### 10.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

##### 10.2.b.1 Tampilan dengan pencahayaan dan kisi permukaan.

```text
>plot3d("x^2+y^2",a=-2,b=2,c=-2,d=2,>hue,grid=12,angle=30°,height=20°):
```

![Gambar 93](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-093.png)

*Gambar 93*

##### 10.2.b.2 Tampilan dengan skema warna spektral dan sudut pandang berbeda.

```text
>plot3d("x^2+y^2",a=-2,b=2,c=-2,d=2,>spectral,grid=12,angle=60°,height=45°):
```

![Gambar 94](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-094.png)

*Gambar 94*

##### 10.2.c Variasi: warna permukaan dan garis kontur

Ubah warna dasar menjadi biru dan tambahkan garis ketinggian.

```text
>plot3d("x^2+y^2",a=-2,b=2,c=-2,d=2,color=blue,>contour,angle=45°,height=30°):
```

![Gambar 95](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-095.png)

*Gambar 95*

#### 10.3 Penjelasan Hasil Penyelesaian

##### 10.3.a Hasil contoh utama

Kedua plot adalah paraboloid eliptik yang terbuka ke atas dengan titik minimum di (0,0,0). Perpotongan dengan bidang z=c, untuk c\>=0, menghasilkan lingkaran x^2+y^2=c. Pada kedua gambar, titik tertinggi dalam domain kotak berada di sudut-sudut (x,y)=(+/-2,+/-2) dengan z=8. Perbedaan warna dan sudut pandang tidak mengubah persamaan fungsi.

##### 10.3.b Penjelasan hasil variasi

Garis kontur menunjukkan kumpulan titik dengan nilai z yang sama, sedangkan pilihan warna hanya memengaruhi tampilan grafik.

### LATIHAN 11 — KONTUR DAN BIDANG KONTUR PERMUKAAN 3D

Menampilkan garis ketinggian dan proyeksinya pada bidang di bawah grafik.

#### 11.1 Uraian Materi (Teori)

Kurva kontur fungsi dua variabel merupakan himpunan titik (x,y) yang memiliki nilai fungsi konstan, yaitu f(x,y)=c. Pada permukaan Gaussian, garis-garis kontur berbentuk lingkaran yang berpusat di O. EMT mendukung \>contour untuk garis kontur pada permukaan dan \>cp untuk menampilkan bidang kontur di bawah permukaan.

$$
z=e^{-(x^2+y^2)},\qquad -2\leq x,y\leq2.
$$

#### 11.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 11.2.a Contoh soal (Kalkulus multivariabel)

Gambarkan permukaan Gaussian dan kurva kontur pada level z=0.2, 0.4, 0.6, dan 0.8. Kemudian tambahkan bidang kontur bawahnya.

##### 11.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

##### 11.2.b.1 Garis-garis kontur pada permukaan.

```text
>plot3d("exp(-x^2-y^2)",r=2,n=80,>contour,>spectral,level=0.2:0.2:0.8):
```

![Gambar 96](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-096.png)

*Gambar 96*

##### 11.2.b.2 Proyeksi kontur ke sebuah bidang di bawah permukaan.

```text
>plot3d("exp(-x^2-y^2)",r=2,n=80,>contour,>cp,cpcolor=green,cpdelta=0.2):
```

![Gambar 97](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-097.png)

*Gambar 97*

##### 11.2.c Variasi: mengubah warna dan jarak bidang kontur

```text
>plot3d("exp(-x^2-y^2)",r=2,n=80,>cp,cpcolor=red,cpdelta=0.3,angle=45°,height=25°):
```

![Gambar 98](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-098.png)

*Gambar 98*

#### 11.3 Penjelasan Hasil Penyelesaian

##### 11.3.a Hasil contoh utama

Permukaan membentuk bukit yang puncaknya z=1 ketika x=y=0. Jika posisi semakin jauh dari pusat, nilai z menurun mendekati nol. Untuk 0\<c\<=1, persamaan kontur z=c sama dengan x^2+y^2=-ln(c); jari-jarinya adalah sqrt(-ln(c)). Level yang semakin tinggi memiliki lingkaran kontur lebih kecil. Bidang kontur membantu memperlihatkan posisi horizontal dari cincin-cincin ketinggian tanpa mengubah bentuk bukit itu sendiri.

$$
z=c\iff x^2+y^2=-\ln(c),\qquad 0<c\leq1.
$$

##### 11.3.b Penjelasan hasil variasi

cpcolor memilih warna bidang kontur; cpdelta mengatur jarak relatif bidang itu terhadap rentang ketinggian permukaan.

### LATIHAN 12 — GRAFIK 3D DALAM MODUS ANAGLIF

Menampilkan efek kedalaman stereoskopik menggunakan dua warna.

#### 12.1 Uraian Materi (Teori)

Anaglif merupakan teknik menampilkan dua proyeksi objek dari sudut pandang mata kiri dan kanan, umumnya menggunakan warna merah dan sian. Dengan kacamata merah-sian, kedua tampilan dapat diolah sebagai kesan kedalaman. Opsi \>anaglyph tersedia di plot3d. Fitur ini mengubah cara melihat grafik, bukan persamaan matematikanya.

$$
z=x^2-y^2,\qquad -2\leq x\leq2,\;-2\leq y\leq2.
$$

#### 12.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 12.2.a Contoh soal (Visualisasi permukaan kuadratik)

Gambarkan paraboloid hiperbolik z=x^2-y^2 dalam modus anaglif. Jelaskan arah lengkungan pada bidang y=0 dan x=0.

##### 12.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>plot3d("x^2-y^2",a=-2,b=2,c=-2,d=2,>anaglyph,>contour,angle=30°):
```

![Gambar 99](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-099.png)

*Gambar 99*

Untuk menilai efek kedalaman, gunakan kacamata merah-sian. Tanpa kacamata khusus, gambar tetap dapat tampak sebagai dua warna yang bergeser dan tidak perlu terlihat seperti objek padat.

##### 12.2.c Variasi: tampilan anaglif dengan garis rangka

```text
>plot3d("x^2-y^2",a=-2,b=2,c=-2,d=2,>anaglyph,>wire,angle=60°):
```

![Gambar 100](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-100.png)

*Gambar 100*

#### 12.3 Penjelasan Hasil Penyelesaian

##### 12.3.a Hasil contoh utama

Jika y=0, diperoleh z=x^2: penampang berupa parabola yang terbuka ke atas. Jika x=0, diperoleh z=-y^2: penampang berupa parabola yang terbuka ke bawah. Titik asal merupakan titik pelana. Perbedaan dua proyeksi pada keluaran anaglif memberi kesan kedalaman, tetapi nilai maksimum dan minimum tidak berubah: pada domain \[-2,2\] x \[-2,2\], nilainya berturut-turut 4 dan -4.

##### 12.3.b Penjelasan hasil variasi

Opsi \>wire menonjolkan garis-garis kerangka, sementara angle mengubah sudut pandang. Bandingkan keluaran dengan plot pertama.

### LATIHAN 13 — DIAGRAM BATANG TIGA DIMENSI

Menyajikan data nilai pada sebuah kisi sebagai batang vertikal.

#### 13.1 Uraian Materi (Teori)

Diagram batang 3D merupakan visualisasi data diskret dengan tinggi setiap batang sebanding nilai z pada pasangan (x,y). Agar EMT membuat batang pada lokasi pusat yang benar, diperlukan nilai tepi kisi x dan y yang jumlah elemennya satu lebih banyak daripada banyaknya nilai di tiap arah pada matriks z. Berbeda dengan grafik permukaan, setiap batang mewakili satu sel data.

$$
z_{ij}=x_i^2+y_j^2,\qquad x_i,y_j\in\{-1,-0.5,0,0.5,1\}.
$$

#### 13.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 13.2.a Contoh soal (Statistika dan fungsi dua variabel)

Hitung matriks data z=x^2+y^2 pada kisi berjarak 0.5 dan gambarkan nilainya sebagai diagram batang tiga dimensi. Tentukan nilai tertinggi dan terendah dalam data tersebut.

##### 13.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>x=-1:0.5:1;
>y=x';
>z=x^2+y^2;
>xa=(x|1.5)-0.25;
>ya=(y_1.5)-0.25;
>plot3d(xa,ya,z,bar=true):
```

![Gambar 101](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-101.png)

*Gambar 101*

x dan y masing-masing memiliki 5 koordinat pusat; matriks z berukuran 5x5. Penambahan koordinat tepi menghasilkan vektor 6 elemen pada tiap arah. Setiap batang mengikuti nilai matriks z pada satu sel kisi.

##### 13.2.c Variasi: semua tinggi batang menjadi dua kali lipat

```text
>plot3d(xa,ya,2*z,bar=true):
```

![Gambar 102](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-102.png)

*Gambar 102*

#### 13.3 Penjelasan Hasil Penyelesaian

##### 13.3.a Hasil contoh utama

Data z tidak negatif. Nilai terkecil adalah 0 ketika x=y=0, sedangkan nilai terbesar adalah 2 pada keempat pasangan sudut (+/-1,+/-1). Semakin jauh titik kisi dari pusat, semakin besar tinggi batangnya. Hasilnya berupa 25 batang diskret, bukan paraboloid halus, walaupun keduanya berasal dari fungsi yang sama.

##### 13.3.b Penjelasan hasil variasi

Nilai minimum tetap 0 dan maksimum menjadi 4; posisi dasar batang tidak berubah. Bandingkan skala sumbu vertikal kedua diagram.

### LATIHAN 14 — PERMUKAAN BENDA PUTAR

Menggambar permukaan bola dengan memutar setengah lingkaran.

#### 14.1 Uraian Materi (Teori)

Permukaan benda putar dibentuk dengan memutar kurva pada bidang mengelilingi suatu sumbu. Bila kurva y=f(x), y\>=0, diputar mengelilingi sumbu x, setiap titik menghasilkan lingkaran berjari-jari f(x). Seluruh lintasan putarnya membentuk suatu permukaan di ruang. Pada EMT, parameter rotate=1 memilih sumbu x.

$$
y=\sqrt{4-x^2},\quad -2\leq x\leq2,\quad y\geq0.
$$

#### 14.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 14.2.a Contoh soal (Kalkulus integral dan geometri)

Putar setengah lingkaran atas yang berjari-jari 2 terhadap sumbu x. Tentukan persamaan permukaan dan jari-jari benda putar tersebut.

##### 14.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

```text
>plot3d("sqrt(4-x^2)",a=-2,b=2,rotate=1,grid=16):
```

![Gambar 103](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-103.png)

*Gambar 103*

EMT memperlakukan nilai fungsi sebagai jarak radial terhadap sumbu x. Seluruh sudut rotasi menghasilkan keliling lingkaran pada tiap x.

##### 14.2.c Variasi: permukaan bola berjari-jari 3

```text
>plot3d("sqrt(9-x^2)",a=-3,b=3,rotate=1,grid=16):
```

![Gambar 104](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-104.png)

*Gambar 104*

#### 14.3 Penjelasan Hasil Penyelesaian

##### 14.3.a Hasil contoh utama

Untuk posisi x tetap, penampang tegak lurus sumbu x berupa lingkaran dengan radius sqrt(4-x^2). Jika koordinat kedua arah radial disebut y dan z, maka y^2+z^2=4-x^2. Akibatnya seluruh permukaan memenuhi x^2+y^2+z^2=4, yaitu bola berjari-jari 2 berpusat di (0,0,0). Di x=0 radius penampang adalah 2, sedangkan di x=+/-2 penampang mengecil menjadi titik ujung bola.

$$
x^2+y^2+z^2=4.
$$

##### 14.3.b Penjelasan hasil variasi

Mengubah 4 menjadi 9 memperbesar radius bola dari 2 menjadi 3. Bandingkan diameter dan luas permukaan kedua benda putar.

### LATIHAN 15 — GRAFIK 3D DENGAN POV-RAY DI EMT

Membandingkan plot biasa dengan hasil perenderan ray tracing.

#### 15.1 Uraian Materi (Teori)

Perintah plot3d menggambar permukaan melalui fasilitas grafik EMT. POV-Ray adalah perender berbasis ray tracing yang dapat memberikan pencahayaan, bayangan, serta penampilan bahan yang lebih realistis. EMT menyediakan antarmuka povray.e dengan perintah pov3d. Program POV-Ray harus terpasang dan dapat dijalankan oleh EMT.

$$
z=x^2+y^2,\qquad -2\leq x\leq2,\;-2\leq y\leq2.
$$

#### 15.2 Penyelesaian Masalah/Soal Menggunakan EMT

##### 15.2.a Contoh soal (Visualisasi matematis)

Gambarkan paraboloid z=x^2+y^2 menggunakan plot3d terlebih dahulu, lalu render fungsi yang sama memakai POV-Ray. Jelaskan perbedaan hasil dari sudut pencahayaan, kehalusan, dan media keluaran.

##### 15.2.b Penyelesaian menggunakan EMT

Jalankan baris perintah berikut dengan menekan ENTER.

##### 15.2.b.1 Grafik standar EMT.

```text
>plot3d("x^2+y^2",r=2,zoom=2):
```

![Gambar 105](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-105.png)

*Gambar 105*

##### 15.2.b.2 Pastikan POV-Ray terpasang dan path programnya telah dikonfigurasi.

Jika instalasi tidak ditemukan, sesuaikan variabel defaultpovray dengan lokasi executable pada komputer Anda sebelum menjalankan pov3d.

```text
>maximamode off
```

```text
Maxima mode is off
```

```text
>load povray;
>defaultpovray="E:\POPray\bin\pvengine64.exe"
```

```text
E:\POPray\bin\pvengine64.exe
```

```text
>pov3d("x^2+y^2",r=2,zoom=3);
```

![Gambar 106](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-106.png)

*Gambar 106*

Perintah pov3d meminta POV-Ray merender gambar; proses dapat meminta izin menjalankan aplikasi eksternal. Hasil tidak otomatis muncul apabila POV-Ray belum terpasang atau konfigurasi path belum benar.

##### 15.2.c Variasi: sudut kamera dan bahan permukaan pada POV-Ray

```text
>pov3d("x^2+y^2",r=2,zoom=3,angle=40°,height=30°,look=povlook(blue,0.2));
```

![Gambar 107](../images/25030630087_EMT4Plot3D_Latihan_1-15_fixed-107.png)

*Gambar 107*

#### 15.3 Penjelasan Hasil Penyelesaian

##### 15.3.a Hasil contoh utama

Kedua gambar merepresentasikan paraboloid eliptik yang sama: titik puncak (0,0,0), terbuka ke atas, dan z\>=0. Perbedaan ada pada proses visualisasinya. plot3d membuat tampilan grafis langsung di EMT, sedangkan pov3d menggunakan perenderan POV-Ray dengan model pencahayaan dan material yang berbeda. Efek warna atau bayangan tidak mengubah persamaan z=x^2+y^2. Simpan hasil kedua grafik dari EMT untuk perbandingan dalam laporan.

##### 15.3.b Penjelasan hasil variasi

Parameter angle dan height mengubah sudut pandang, sedangkan povlook mengatur tampilan bahan. Jalankan bila POV-Ray siap digunakan.

Referensi teknis penggunaan perintah: tutorial resmi Euler Math Toolbox,

<https://eumat.sourceforge.net/Programs/03%20-%203D%20Graphics.html>

<https://eumat.sourceforge.net/Programs/03%20-%20Povray%20in%20Euler.html>
