# Easymodel 2.1: finer test files

Made by us in Easymodel 2.1 (beta, J. Thesing, 2000) under Wine. `NAME.png` is the file opened (or, for .obq, imported into an empty scene) after a restart, except `TRI-reopened-*.png`, which are the four exports of the triangle imported again. For a .cfg the picture shows the program started with it, a box drawn, Settings open.

Coordinates are Easymodel's own. "The box" is x 320-400, y 300-360, z 330-370, red, not selected: 12 faces, 1 object. "Box 2" is the same at x 420-500.

## Scenes (.emd)

| File | Contents |
|---|---|
| BOX | the box |
| BOXSEL | as BOX, Select all |
| PTSEL | as BOX, Select area > Points round the top left corner: only the vertices at x 320, y 300 are selected |
| FACESEL | as BOX, Select area > Face, one front triangle selected |
| BLUEBOX | the box drawn with blue (0,0,255) chosen beforehand |
| TURN1 | BOXSEL with Turn selected faces once (vertex order reversed) |
| TURN2 | turned twice |
| REFNORM, REFMIN | BOXSEL with Reflection Normal (face +88 = 1), Min (2) |
| MIRRBOX | BOXSEL mirrored: now x 500-580 (centre position x 450), inside out |
| OBJ3 | box, box 2 and a triangle (520,300) (600,300) (520,360): 3 objects, 25 faces |
| OBJ1 | OBJ3 after Select all, Collect selected faces into new object: 1 object |
| OBJDEL | as OBJ3 but the first box selected and deleted: 2 objects |
| TEXFLAT | BOXSEL with material C:\em\wood16t[1].jpg, Flat |
| TEXBIG | TEXFLAT, then Material > Resize > Larger (10 %) |
| TEXRIGHT, TEXDOWN | TEXFLAT, then Material > Move > Right, Down |
| TEXWRAP, WRAPW, WRAPH | as TEXFLAT but Wrap around: Width && height, Width, Height |
| TWOTEXB | box with wood16t (texture 1), box 2 with metal27t (texture 2); box 2 left selected |
| OBQIMP | TEXOBJ.obq imported into an empty scene: the texture is gone |
| TRI | one triangle (320,300) (420,300) (320,380), z 370 |

The texture images ship with the program and are not copied here.

## Exports of TRI

TRI.dxf, TRI-v1.wrl (VRML 1), TRI-v2.wrl (VRML 2), TRI.3ds. Axes and corner order per format: notes/format.md, "additions".

## Object files (.obq: File > Save selection as object)

| File | Contents |
|---|---|
| TEXOBJ | the box with wood16t, Flat |
| TWOOBJ | box and box 2, both selected: 24 faces |

## Settings files (.cfg: easymodel.cfg written by Settings > Save settings; copy to that name to use)

Each differs in one setting from the one named.

| File | Setting | Differs from |
|---|---|---|
| BASE | Degrees 15, Grid 5, path C:\, selection orange (255,128,0), background (212,212,212), survey rotation X 0, Y 0, Z 30, scale 0.30 | |
| DEG45 | Degrees 45 | BASE |
| GRID50 | Grid 50 | BASE |
| XROT10, YROT20, ZROT45 | survey view X-rotation 10, Y-rotation 20, Z-rotation 45 | BASE |
| SSCALE05 | survey view Scale 0.50 | BASE |
| SELBLUE | selection colour (0,0,255) | BASE |
| BACKGRN | background (0,255,0) | SELBLUE |
| PATHEM | default search path C:\em\ (file is 3 bytes longer) | BACKGRN |
