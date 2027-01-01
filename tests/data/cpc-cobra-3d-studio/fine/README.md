# 3D Studio (Jean Biron, Cobra Soft, Amstrad CPC, 1987): finer test drawings
Made 31 Dec 2026 in the program itself (Caprice32, CPC 6128, a copy of the French disk), by typing coordinates and point letters. The numbers below are the typed ones (computed ones for images and whole-object changes); tools/obj3d.py reads every .OBJ back to them.

Files:
- `.OBJ` the program's object file, as on the disk (whole 128-byte records; left-over bytes after the data). `.BAK` the older save.
- `.txt` "Impression des données" of the same file, printed after a restart and reload: the program's own reading of every number (printer bytes, starts ESC @).
- `.prn` COPY of its drawing (Epson-style screen dump), from the same reload.
- `.ANI` computed animation (2D pictures, not the object), with its 128-byte AMSDOS header; tools/ani3d.py reads it. Its picture is one frame, frozen while playing after a restart. The angle step is the total angle divided by the number of pictures.
- `pictures/` the screen after reload: cavalière, origine fixe, hidden edges dotted for objects with faces and visible otherwise. A file with no edge cannot be drawn, so its picture is the Points list.

Default maxima (30 points, 40 edges, 20 faces, 8 per face) unless said.

| File | Contents | Pair with / what differs | Picture | Opened again |
|---|---|---|---|---|
| point.OBJ | one point: a(1,2,3) | - | yes | yes |
| points-two.OBJ | two points, no edge: a(0,0,0) b(1,0,0) | line: no edge | yes | yes |
| line.OBJ | one edge: the base: a(0,0,0) b(1,0,0); edges ab | - | yes | yes |
| line-reversed.OBJ | same edge typed as ba: a(0,0,0) b(1,0,0); edges ba | line: order of the two ends | yes | yes |
| line-y.OBJ | edge along y: a(0,0,0) b(0,1,0); edges ab | line: b | yes | yes |
| line-z.OBJ | edge along z: a(0,0,0) b(0,0,1); edges ab | line: b | yes | yes |
| polyline-open.OBJ | open chain of three edges: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0); edges ab bc cd | - | yes | yes |
| polyline-closed.OBJ | closed chain: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0); edges ab bc cd da | polyline-open: one edge more | yes | yes |
| face-square.OBJ | one face (it made its own edges): a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0); faces abcd | polyline-closed: one face more | yes | yes |
| face-square-reversed.OBJ | same square, corners the other way round: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0); faces adcb | face-square: direction | yes | yes |
| face-triangle.OBJ | three-cornered face: a(0,0,0) b(1,0,0) c(0,1,0); faces abc | - | yes | yes |
| face-octagon.OBJ | face with 8 corners, the default maximum: a(1,0,0) b(2,0,0) c(3,1,0) d(3,2,0) e(2,3,0) f(1,3,0) g(0,2,0) h(0,1,0); faces abcdefgh | - | yes | yes |
| faces-two.OBJ | square and triangle sharing edge cd; the triangle is padded with 0: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0) e(0.5,1.5,0); faces abcd dce | - | yes | yes |
| faces-one-deleted.OBJ | faces-two after deleting face 1: its edges stay: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0) e(0.5,1.5,0); faces dce | faces-two | yes | yes |
| edge-deleted.OBJ | closed square after deleting edge cd: a(0,0,0) b(1,0,0) c(1,1,0) d(0,1,0); edges ab bc da | polyline-closed | yes | yes |
| point-delete-before.OBJ | three points, edge ac: a(0,0,0) b(1,0,0) c(2,0,0); edges ac | - | yes | yes |
| point-deleted.OBJ | the unused point b deleted: points renumbered: a(0,0,0) c(2,0,0); edges ac | point-delete-before | yes | yes |
| point-names.OBJ | point names a, A, 1, 9: case matters: a(0,0,0) A(1,0,0) 1(0,1,0) 9(0,0,1); edges aA a1 a9 | - | yes | yes |
| numbers-negative.OBJ | negative numbers: a(-1,-2,-3) b(1,2,3) c(-10,0.5,-0.25); edges ab bc | - | yes | yes |
| numbers-large.OBJ | large whole numbers: a(1000000,0,0) b(0,123456789,0) c(0,0,-987654321); edges ab bc ca | - | yes | yes |
| numbers-fraction.OBJ | fractions: a(0.001,1e-06,1e-08) b(0.333333333,3.14159265,-0.1); edges ab | - | yes | yes |
| numbers-exponent.OBJ | numbers printed with exponents: a(1e+20,0,0) b(0,1.5e-20,0) c(0,0,-2.5e+10); edges ab bc | - | yes | yes |
| numbers-fraction-dec9.OBJ | same, with Déc set to 9 before saving: the file does not change: a(0.001,1e-06,1e-08) b(0.333333333,3.14159265,-0.1); edges ab | numbers-fraction: Déc only | yes | yes |
| solid-tetrahedron.OBJ | tetrahedron: a(0,0,0) b(2,0,0) c(0,3,0) d(0,0,4); faces acb abd adc bcd | - | yes | yes |
| solid-pyramid.OBJ | square pyramid: faces of 4 and 3 corners: a(0,0,0) b(2,0,0) c(2,2,0) d(0,2,0) e(1,1,2); faces adcb abe bce cde dae | - | yes | yes |
| solid-hexagonal-prism.OBJ | hexagonal prism: a(2,0,0) b(1,2,0) c(-1,2,0) d(-2,0,0) e(-1,-2,0) f(1,-2,0) g(2,0,3) h(1,2,3) i(-1,2,3) j(-2,0,3) k(-1,-2,3) l(1,-2,3); faces fedcba ghijkl abhg bcih cdji dekj eflk fagl | - | yes | yes |
| shape-with-hole.OBJ | square ring with a square hole, as four faces (a face itself cannot have a hole): a(0,0,0) b(4,0,0) c(4,4,0) d(0,4,0) e(1,1,0) f(3,1,0) g(3,3,0) h(1,3,0); faces abfe bcgf cdhg daeh | - | yes | yes |
| point-midpoint.OBJ | m made with Milieu d'un segment ab: a(0,0,0) b(2,4,7) m(1,2,3.5); edges am | - | yes | yes |
| point-image-translation.OBJ | b made as image of a by translation (0,2,3): a(1,0,0) b(1,2,3); edges ab | - | yes | yes |
| point-image-homothety.OBJ | b made as image of a by homothétie, centre o, rapport 2.5: o(0,0,0) a(1,2,3) b(2.5,5,7.5); edges ab | - | yes | yes |
| point-image-rotation.OBJ | b made as image of a by rotation Oz 30°: a(1,0,0) b(0.866025404,0.5,0); edges ab | - | yes | yes |
| point-image-affinity.OBJ | b made as image of a by affinité Ox, rapport -2: a(1,2,3) b(-2,2,3); edges ab | - | yes | yes |
| tetrahedron-translated.OBJ | whole object: Translation (-1.25, 2.5, 10): a(-1.25,2.5,10) b(0.75,2.5,10) c(-1.25,5.5,10) d(-1.25,2.5,14); faces acb abd adc bcd | solid-tetrahedron | yes | yes |
| tetrahedron-rotated-x90.OBJ | whole object: Rotation Ox 90°: a(0,-0,0) b(2,-0,0) c(0,-0,3) d(0,-4,0); faces acb abd adc bcd | solid-tetrahedron | yes | yes |
| tetrahedron-rotated-y45.OBJ | whole object: Rotation Oy 45°: a(0,0,0) b(1.41421356,0,-1.41421356) c(0,3,0) d(2.82842712,0,2.82842712); faces acb abd adc bcd | solid-tetrahedron | yes | yes |
| tetrahedron-mirrored-z.OBJ | whole object: Affinité Oz rapport -1 (a mirror; face order unchanged): a(0,0,-0) b(2,0,-0) c(0,3,-0) d(0,0,-4); faces acb abd adc bcd | solid-tetrahedron | yes | yes |
| tetrahedron-half-width-x.OBJ | whole object: Affinité Ox rapport 0.5: a(0,0,0) b(1,0,0) c(0,3,0) d(0,0,4); faces acb abd adc bcd | solid-tetrahedron | yes | yes |
| line-other-maxima.OBJ | maxima set to 25 faces, 50 edges, 36 points, 6 per face: a(0,0,0) b(1,0,0); edges ab | line: header only | yes | yes |
| grid-49-points.OBJ | large file: 7 x 7 points at x = 0..6, y = 0..6, z = 0, maxima 36 faces, 84 edges, 49 points, 4 per face. Square faces were typed for all 36 cells but keystrokes were lost: the file holds 19 faces (some of 3 corners) and 71 edges, as listed in grid-49-points.txt | - | yes | yes |
| everything-house.OBJ | a bit of everything: house with roof (faces of 4 and 5 corners), door face klmn, q = midpoint of kp, loose edges lp pq: a(0,0,0) b(4,0,0) c(4,6,0) d(0,6,0) e(0,0,3) f(4,0,3) g(4,6,3) h(0,6,3) i(2,0,5) j(2,6,5) k(4,2,0) l(4,3,0) m(4,3,2) n(4,2,2) p(6,3,0) q(5,2.5,0); faces adcb abfie dhjgc bcgf daeh fgji ijhe klmn | - | yes | yes |
| corner-open.OBJ | three edges, along x, y and z: the object of the animations: a(0,0,0) b(3,0,0) c(3,2,0) d(3,2,1); edges ab bc cd | - | yes | yes |
| save-twice.OBJ | saved twice under one name: a b and edge ab, then c and edge bc added: a(0,0,0) b(1,0,0) c(1,1,0); edges ab bc | - | yes | yes |
| save-twice.BAK | the first save kept by the program: a(0,0,0) b(1,0,0), edge ab | save-twice.OBJ | - | not tried |

## Animations
| File | Contents | Pair with / what differs | Picture | Opened again |
|---|---|---|---|---|
| turn-z-360-4pics.ANI | Oz +, 360°, 4 pictures, centrée, cavalière, hidden invisible: the base | - | pictures/turn-z-360-4pics.png | yes |
| turn-z-360-8pics.ANI | as base, 8 pictures | base: picture count | pictures/turn-z-360-8pics.png | yes |
| turn-z-90-4pics.ANI | as base, total angle 90° | base: angle | pictures/turn-z-90-4pics.png | yes |
| turn-x-360-4pics.ANI | as base, about Ox | base: axis | pictures/turn-x-360-4pics.png | yes |
| turn-tetrahedron-hidden-invisible.ANI | solid-tetrahedron, Oz 360°, 4 pictures, hidden edges invisible | - | pictures/turn-tetrahedron-hidden-invisible.png | yes |
| turn-tetrahedron-hidden-visible.ANI | the same, hidden edges visibles | turn-tetrahedron-hidden-invisible | pictures/turn-tetrahedron-hidden-visible.png | yes |

## Pictures that come out the same
The program scales each drawing to fit the screen and draws only edges, so these groups are identical pictures of different files:
- line, line-reversed, line-other-maxima, point-delete-before, point-deleted (a single edge along x, whatever its length), and numbers-exponent (its x value dwarfs the others);
- face-square, face-square-reversed, polyline-closed (same outline);
- faces-two, faces-one-deleted (deleting a face leaves its edges);
- numbers-fraction, numbers-fraction-dec9 (same contents).

## Not here, and why
- Empty drawing: an object with no points cannot be saved.
- The program has no colours, line styles, layers, text, dimensions, hatching, symbols, groups, circles, arcs or curves: only points, straight edges and flat faces.
- A large object with all its faces: see grid-49-points; typing 36 faces lost keystrokes.
- Projection views (Dessin en projection) were not captured: they make no file of their own.
- Animations of the whole set: each one damages the program disk and needs a fresh copy, so only the pairs above.
