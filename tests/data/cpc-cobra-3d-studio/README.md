# 3D Studio (Jean Biron, Cobra Soft, Amstrad CPC): test objects made in the program
Files are as read from the disk (AMSDOS user 1, 128-byte records; bytes after the last face are left-over buffer data).

| File | Contents |
|---|---|
| CARRE.BAK | square: points a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0), edges ab bc cd da, one face abcd. First save |
| CARRE.OBJ | the same square after a perspective drawing with "Origine centrée": x and y shifted by -0.5. Saved by Dim |
| CUBE.OBJ | unit cube: a-d as CARRE.OBJ, e-h the same at z=1; 12 edges; faces abcd abfe bcgf cdhg daeh efgh |

Maxima in all: 30 points, 40 edges, 20 faces, 8 points per face.
Pictures: CARRE-reopened.png (CARRE.OBJ loaded after a restart, cavalière, hidden edges invisible). CUBE-conique.png (cube, conique, hidden edges dotted, drawn before the restart). There is no separate picture of CARRE.BAK.

## Set of 29 Dec (one square, one change per file; maxima 30/40/20/8)
| File | Contents |
|---|---|
| TR.OBJ | square a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0): the centred square moved by translation (0.5, 0.5, 0) |
| RO.OBJ | TR turned 90° about Oz: (0,0,0) (0,1,0) (-1,1,0) (-1,0,0) |
| AF.OBJ | RO with affinity along Oy, ratio 2: (0,0,0) (0,2,0) (-1,2,0) (-1,0,0) |
| AF-drawn.png | AF in memory, just after saving: cavalière, origine fixe (not a reload) |
| AF-copy.prn | COPY of that drawing: Epson-style printer stream (320x203 dots) |
TR.OBJ and RO.OBJ have no picture.

## Animation (29 Dec)
| File | Contents |
|---|---|
| CUBE.ANI | the cube of CUBE.OBJ turning 360° about Ox in 6 pictures; cavalière, origine centrée, hidden edges invisible. Saved by the program to an empty data disk (user 2); 128-byte AMSDOS header + 256 bytes |
| CUBE-anim.png | CUBE.ANI loaded from that disk after a restart, one moment of the playing |

## Two-step plant stand (30 Dec, made for the film)
| File | Contents |
|---|---|
| STAND.OBJ | stepped block in inches: a(0,0,0) b(0,24,0) c(0,24,18) d(0,12,18) e(0,12,9) f(0,0,9), g-l their copies at x=20; 12 points, 18 edges, faces abcdef ghijkl abhg bcih cdji dekj eflk fagl. Saved before any drawing, so the coordinates are as typed. Maxima 30/40/20/8 |
| STAND-reopened.png | STAND.OBJ loaded after a restart and drawn: cavalière, origine centrée, hidden edges invisible |
| STAND-copy.prn | COPY of that drawing before the restart: Epson-style printer stream |
The film also computes an 18-picture turn about Oz (STAND.ANI); that file was not kept.
