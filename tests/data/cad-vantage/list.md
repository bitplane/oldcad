# What is in each CAD Vantage drawing

Read from the files with a script that places every byte. Drawings 02 to 09, 11 to 13, 15, 22 and 23 were also compared with what was typed, and everything but the colours was checked and agreed. The program turns negative angles into positive ones, so -30 is 330.

- Objects are in the order that they are in the file.
- `col` is the colour as 0xBBGGRR.
- `type` is the line type: 0 solid, 1 dash, 2 dot, 3 dash-dot, 4 dash-dot-dot.
- `width` and `size` are in drawing units. A width of 0 is the thinnest line.
- An arc has its centre, radius, start and end in degrees, anticlockwise. The same start and end is a full circle.
- `shape` is the point's: 1 plus, 2 x, 3 circle, 4 box.
- `height` is in inches on paper. Multiplied by the plot scale (`scale`), it is in drawing units. It is the height of the font's cell, not of its letters.
- `just` is the part of the text that is on the position, in hexadecimal: 0 left, 6 centre or 2 right, plus 0 top, 0x18 baseline or 8 bottom.
- `font` is the number of a font at the end of the file. -1 means none, which the program shows in its System font.
- `view` is left, bottom, right, top.

## compass.dwg

The pocket compass from the film. It was drawn with the pointer, so most of its numbers are not round.

```
scale 20.0 view 0.0 0.0 133.88429752066116 100.41322314049587
POINT col0x000000 (50,42) shape0 size2
LINE col0x000000 (52.5021,69.9132) (52.6301,71.3756) type0 width0.3
LINE col0x000000 (64.0643,66.2405) (64.7983,67.5118) type0 width0.3
LINE col0x000000 (61.8981,67.374) (62.5185,68.7045) type0 width0.3
LINE col0x000000 (59.6413,68.3144) (60.1434,69.6939) type0 width0.3
LINE col0x000000 (57.3112,69.0546) (57.6911,70.4726) type0 width0.3
LINE col0x000000 (54.9254,69.5889) (55.1803,71.0346) type0 width0.3
LINE col0x000000 (63.0367,64.4606) (64.7983,67.5118) type0 width0.8
LINE col0x000000 (66.1235,64.9224) (66.9655,66.125) type0 width0.3
LINE col0x000000 (74.3003,55.9607) (75.5716,56.6947) type0 width0.3
LINE col0x000000 (72.991,58.0255) (74.1936,58.8675) type0 width0.3
LINE col0x000000 (71.5068,59.9683) (72.6314,60.9119) type0 width0.3
LINE col0x000000 (69.859,61.7744) (70.897,62.8124) type0 width0.3
LINE col0x000000 (68.0599,63.43) (69.0036,64.5545) type0 width0.3
LINE col0x000000 (72.5204,54.9331) (75.5716,56.6947) type0 width0.8
LINE col0x000000 (27.0776,58.1235) (25.875,58.9655) type0 width0.3
LINE col0x000000 (36.0393,66.3003) (35.3053,67.5716) type0 width0.3
LINE col0x000000 (33.9745,64.991) (33.1325,66.1936) type0 width0.3
LINE col0x000000 (32.0317,63.5068) (31.0881,64.6314) type0 width0.3
LINE col0x000000 (30.2256,61.859) (29.1876,62.897) type0 width0.3
LINE col0x000000 (28.57,60.0599) (27.4455,61.0036) type0 width0.3
LINE col0x000000 (37.0669,64.5204) (35.3053,67.5716) type0 width0.8
LINE col0x000000 (38.2103,67.4246) (37.5899,68.755) type0 width0.3
LINE col0x000000 (50.0598,70.025) (50.0598,71.493) type0 width0.3
LINE col0x000000 (47.617,69.9236) (47.4891,71.386) type0 width0.3
LINE col0x000000 (45.1924,69.6096) (44.9375,71.0554) type0 width0.3
LINE col0x000000 (42.8044,69.0856) (42.4244,70.5036) type0 width0.3
LINE col0x000000 (40.4711,68.3554) (39.969,69.7348) type0 width0.3
LINE col0x000000 (50.0598,67.9698) (50.0598,71.493) type0 width0.8
LINE col0x000000 (24.5754,30.2103) (23.245,29.5899) type0 width0.3
LINE col0x000000 (21.975,42.0598) (20.507,42.0598) type0 width0.3
LINE col0x000000 (22.0764,39.617) (20.614,39.4891) type0 width0.3
LINE col0x000000 (22.3904,37.1924) (20.9446,36.9375) type0 width0.3
LINE col0x000000 (22.9144,34.8044) (21.4964,34.4244) type0 width0.3
LINE col0x000000 (23.6446,32.4711) (22.2652,31.969) type0 width0.3
LINE col0x000000 (24.0302,42.0598) (20.507,42.0598) type0 width0.8
LINE col0x000000 (22.0868,44.5021) (20.6244,44.6301) type0 width0.3
LINE col0x000000 (25.7595,56.0643) (24.4882,56.7983) type0 width0.3
LINE col0x000000 (24.626,53.8981) (23.2955,54.5185) type0 width0.3
LINE col0x000000 (23.6856,51.6413) (22.3061,52.1434) type0 width0.3
LINE col0x000000 (22.9454,49.3112) (21.5274,49.6911) type0 width0.3
LINE col0x000000 (22.4111,46.9254) (20.9654,47.1803) type0 width0.3
LINE col0x000000 (27.5394,55.0367) (24.4882,56.7983) type0 width0.8
LINE col0x000000 (47.4979,14.0868) (47.3699,12.6244) type0 width0.3
LINE col0x000000 (35.9357,17.7595) (35.2017,16.4882) type0 width0.3
LINE col0x000000 (38.1019,16.626) (37.4815,15.2955) type0 width0.3
LINE col0x000000 (40.3587,15.6856) (39.8566,14.3061) type0 width0.3
LINE col0x000000 (42.6888,14.9454) (42.3089,13.5274) type0 width0.3
LINE col0x000000 (45.0746,14.4111) (44.8197,12.9654) type0 width0.3
LINE col0x000000 (36.9633,19.5394) (35.2017,16.4882) type0 width0.8
LINE col0x000000 (33.8765,19.0776) (33.0345,17.875) type0 width0.3
LINE col0x000000 (25.6997,28.0393) (24.4284,27.3053) type0 width0.3
LINE col0x000000 (27.009,25.9745) (25.8064,25.1325) type0 width0.3
LINE col0x000000 (28.4932,24.0317) (27.3686,23.0881) type0 width0.3
LINE col0x000000 (30.141,22.2256) (29.103,21.1876) type0 width0.3
LINE col0x000000 (31.9401,20.57) (30.9964,19.4455) type0 width0.3
LINE col0x000000 (27.4796,29.0669) (24.4284,27.3053) type0 width0.8
LINE col0x000000 (72.9224,25.8765) (74.125,25.0345) type0 width0.3
LINE col0x000000 (63.9607,17.6997) (64.6947,16.4284) type0 width0.3
LINE col0x000000 (66.0255,19.009) (66.8675,17.8064) type0 width0.3
LINE col0x000000 (67.9683,20.4932) (68.9119,19.3686) type0 width0.3
LINE col0x000000 (69.7744,22.141) (70.8124,21.103) type0 width0.3
LINE col0x000000 (71.43,23.9401) (72.5545,22.9964) type0 width0.3
LINE col0x000000 (62.9331,19.4796) (64.6947,16.4284) type0 width0.8
LINE col0x000000 (61.7897,16.5754) (62.4101,15.245) type0 width0.3
LINE col0x000000 (49.9402,13.975) (49.9402,12.507) type0 width0.3
LINE col0x000000 (52.383,14.0764) (52.5109,12.614) type0 width0.3
LINE col0x000000 (54.8076,14.3904) (55.0625,12.9446) type0 width0.3
LINE col0x000000 (57.1956,14.9144) (57.5756,13.4964) type0 width0.3
LINE col0x000000 (59.5289,15.6446) (60.031,14.2652) type0 width0.3
LINE col0x000000 (49.9402,16.0302) (49.9402,12.507) type0 width0.8
LINE col0x000000 (75.4246,53.7897) (76.755,54.4101) type0 width0.3
LINE col0x000000 (78.025,41.9402) (79.493,41.9402) type0 width0.3
LINE col0x000000 (77.9236,44.383) (79.386,44.5109) type0 width0.3
LINE col0x000000 (77.6096,46.8076) (79.0554,47.0625) type0 width0.3
LINE col0x000000 (77.0856,49.1956) (78.5036,49.5756) type0 width0.3
LINE col0x000000 (76.3554,51.5289) (77.7348,52.031) type0 width0.3
LINE col0x000000 (75.9698,41.9402) (79.493,41.9402) type0 width0.8
LINE col0x000000 (77.9132,39.4979) (79.3756,39.3699) type0 width0.3
LINE col0x000000 (74.2405,27.9357) (75.5118,27.2017) type0 width0.3
LINE col0x000000 (75.374,30.1019) (76.7045,29.4815) type0 width0.3
LINE col0x000000 (76.3144,32.3587) (77.6939,31.8566) type0 width0.3
LINE col0x000000 (77.0546,34.6888) (78.4726,34.3089) type0 width0.3
LINE col0x000000 (77.5889,37.0746) (79.0346,36.8197) type0 width0.3
LINE col0x000000 (72.4606,28.9633) (75.5118,27.2017) type0 width0.8
CIRCLE col0x004080 (50,42) r33.9713 type0 width8
CIRCLE col0x0080ff (50,42) r33.9713 type0 width6.6
ARC col0x80ffff (50,42) r34.0448 74.9014..195.045 type0 width2
ARC col0x80ffff (50,42) r34.0415 255.108..15.0097 type0 width2
LINE col0x004080 (50.0598,80.448) (50.0598,84.4117) type0 width7
CIRCLE col0x004080 (50.0598,91.0178) r4.9913 type0 width2.4
LINE col0x0080ff (50.0598,80.448) (50.0598,84.4117) type0 width5.6
CIRCLE col0x0080ff (50.0598,91.0178) r4.9913 type0 width1.4
LINE col0x404000 (58.2692,50.2687) (52.9329,41.992) type0 width1.3
LINE col0x404000 (52.9329,41.992) (58.2692,50.2687) type0 width1.3
LINE col0x404000 (58.2692,50.2687) (51.735,41.992) type0 width1.3
LINE col0x404000 (51.735,41.992) (58.2692,50.2687) type0 width1.3
LINE col0x404000 (58.2692,50.2687) (50.537,41.992) type0 width1.3
LINE col0x404000 (58.2692,50.2687) (49.9925,45.2046) type0 width0.3
LINE col0x404000 (46.7954,41.9925) (50,42) type0 width0.3
LINE col0x404000 (67.9909,41.9994) (53.1818,38.8007) type0 width1.3
LINE col0x404000 (53.1818,38.8007) (67.9909,41.9994) type0 width1.3
LINE col0x404000 (67.9909,41.9994) (51.8786,40.1039) type0 width1.3
LINE col0x404000 (51.8786,40.1039) (67.9909,41.9994) type0 width1.3
LINE col0x404000 (67.9909,41.9994) (50.5754,41.4071) type0 width1.3
LINE col0x404000 (67.9909,41.9994) (53.478,45.4944) type0 width0.3
LINE col0x404000 (53.478,45.4944) (50,42) type0 width0.3
LINE col0x404000 (41.7313,50.2692) (50.008,44.9329) type0 width1.3
LINE col0x404000 (50.008,44.9329) (41.7313,50.2692) type0 width1.3
LINE col0x404000 (41.7313,50.2692) (50.008,43.735) type0 width1.3
LINE col0x404000 (50.008,43.735) (41.7313,50.2692) type0 width1.3
LINE col0x404000 (41.7313,50.2692) (50.008,42.537) type0 width1.3
LINE col0x404000 (41.7313,50.2692) (46.7954,41.9925) type0 width0.3
LINE col0x404000 (50.0006,59.9909) (53.1993,45.1818) type0 width1.3
LINE col0x404000 (53.1993,45.1818) (50.0006,59.9909) type0 width1.3
LINE col0x404000 (50.0006,59.9909) (51.8961,43.8786) type0 width1.3
LINE col0x404000 (51.8961,43.8786) (50.0006,59.9909) type0 width1.3
LINE col0x404000 (50.0006,59.9909) (50.5929,42.5754) type0 width1.3
LINE col0x404000 (50.0006,59.9909) (46.5056,45.478) type0 width0.3
LINE col0x404000 (46.5056,45.478) (50,42) type0 width0.3
LINE col0x404000 (41.7308,33.7313) (47.0671,42.008) type0 width1.3
LINE col0x404000 (47.0671,42.008) (41.7308,33.7313) type0 width1.3
LINE col0x404000 (41.7308,33.7313) (48.265,42.008) type0 width1.3
LINE col0x404000 (48.265,42.008) (41.7308,33.7313) type0 width1.3
LINE col0x404000 (41.7308,33.7313) (49.463,42.008) type0 width1.3
LINE col0x404000 (41.7308,33.7313) (50.0075,38.7954) type0 width0.3
LINE col0x404000 (32.0091,42.0006) (46.8182,45.1993) type0 width1.3
LINE col0x404000 (46.8182,45.1993) (32.0091,42.0006) type0 width1.3
LINE col0x404000 (32.0091,42.0006) (48.1214,43.8961) type0 width1.3
LINE col0x404000 (48.1214,43.8961) (32.0091,42.0006) type0 width1.3
LINE col0x404000 (32.0091,42.0006) (49.4246,42.5929) type0 width1.3
LINE col0x404000 (32.0091,42.0006) (46.522,38.5056) type0 width0.3
LINE col0x404000 (46.522,38.5056) (50,42) type0 width0.3
LINE col0x404000 (58.2687,33.7308) (49.992,39.0671) type0 width1.3
LINE col0x404000 (49.992,39.0671) (58.2687,33.7308) type0 width1.3
LINE col0x404000 (58.2687,33.7308) (49.992,40.265) type0 width1.3
LINE col0x404000 (49.992,40.265) (58.2687,33.7308) type0 width1.3
LINE col0x404000 (58.2687,33.7308) (49.992,41.463) type0 width1.3
LINE col0x404000 (58.2687,33.7308) (53.2046,42.0075) type0 width0.3
LINE col0x404000 (49.9994,24.0091) (46.8007,38.8182) type0 width1.3
LINE col0x404000 (46.8007,38.8182) (49.9994,24.0091) type0 width1.3
LINE col0x404000 (49.9994,24.0091) (48.1039,40.1214) type0 width1.3
LINE col0x404000 (48.1039,40.1214) (49.9994,24.0091) type0 width1.3
LINE col0x404000 (49.9994,24.0091) (49.4071,41.4246) type0 width1.3
LINE col0x404000 (49.9994,24.0091) (53.4944,38.522) type0 width0.3
LINE col0x404000 (53.4944,38.522) (50,42) type0 width0.3
TEXT col0x000000 (50.0598,62.2445) font0 height0.416667 angle0 orient0 just0x1e len2 b'N\x00'
TEXT col0x000000 (29.801,41.9856) font0 height0.416667 angle90 orient0 just0x1e len2 b'W\x00'
TEXT col0x000000 (50.0598,21.7268) font0 height0.416667 angle180 orient0 just0x1e len2 b'S\x00'
TEXT col0x000000 (70.3186,41.9856) font0 height0.416667 angle270 orient0 just0x1e len2 b'E\x00'
LINE col0xff0000 (40.2672,20.1399) (51.3411,41.4029) type0 width0.9
LINE col0xff0000 (51.3411,41.4029) (40.2672,20.1399) type0 width0.9
LINE col0xff0000 (40.2672,20.1399) (50.6706,41.7014) type0 width0.9
LINE col0xff0000 (50.6706,41.7014) (40.2672,20.1399) type0 width0.9
LINE col0xff0000 (40.2672,20.1399) (50,42) type0 width0.9
LINE col0xff0000 (50,42) (40.2672,20.1399) type0 width0.9
LINE col0xff0000 (40.2672,20.1399) (49.1953,42.3583) type0 width0.9
LINE col0xff0000 (49.1953,42.3583) (40.2672,20.1399) type0 width0.9
LINE col0xff0000 (40.2672,20.1399) (48.5248,42.6568) type0 width0.9
LINE col0x0000ff (59.7328,63.8601) (48.6589,42.5971) type0 width0.9
LINE col0x0000ff (48.6589,42.5971) (59.7328,63.8601) type0 width0.9
LINE col0x0000ff (59.7328,63.8601) (49.3294,42.2986) type0 width0.9
LINE col0x0000ff (49.3294,42.2986) (59.7328,63.8601) type0 width0.9
LINE col0x0000ff (59.7328,63.8601) (50,42) type0 width0.9
LINE col0x0000ff (50,42) (59.7328,63.8601) type0 width0.9
LINE col0x0000ff (59.7328,63.8601) (50.8047,41.6417) type0 width0.9
LINE col0x0000ff (50.8047,41.6417) (59.7328,63.8601) type0 width0.9
LINE col0x0000ff (59.7328,63.8601) (51.4752,41.3432) type0 width0.9
CIRCLE col0x0080ff (50,42) r1.23432 type0 width2.4
POINT col0x000000 (50,42) shape2 size1.6
CIRCLE col0x0080ff (81.7692,88.8158) r1.76164 type0 width0.8
CIRCLE col0x0080ff (56.5191,92.9263) r1.76164 type0 width0.8
CIRCLE col0x0080ff (59.3084,93.2199) r1.76164 type0 width0.8
CIRCLE col0x0080ff (62.2445,93.5135) r1.76164 type0 width0.8
CIRCLE col0x0080ff (65.1805,93.3667) r1.76164 type0 width0.8
CIRCLE col0x0080ff (67.9698,93.2199) r1.76164 type0 width0.8
CIRCLE col0x0080ff (70.9058,92.7795) r1.76164 type0 width0.8
CIRCLE col0x0080ff (73.6951,92.0455) r1.76164 type0 width0.8
CIRCLE col0x0080ff (76.4843,91.1646) r1.76164 type0 width0.8
CIRCLE col0x0080ff (79.1268,90.137) r1.76164 type0 width0.8
CIRCLE col0x0080ff (84.2649,87.3478) r1.76164 type0 width0.8
CIRCLE col0x0080ff (86.6137,85.7329) r1.76164 type0 width0.8
CIRCLE col0x0080ff (88.9626,83.9713) r1.76164 type0 width0.8
CIRCLE col0x0080ff (91.1646,82.0629) r1.76164 type0 width0.8
CIRCLE col0x0080ff (93.0731,79.8608) r1.76164 type0 width0.8
CIRCLE col0x0080ff (94.8347,77.6588) r1.76164 type0 width0.8
CIRCLE col0x0080ff (96.5963,75.3099) r1.76164 type0 width0.8
CIRCLE col0x0080ff (98.0644,72.8143) r1.76164 type0 width0.8
CIRCLE col0x0080ff (99.3856,70.1718) r1.76164 type0 width0.8
CIRCLE col0x0080ff (100.413,67.5294) r1.76164 type0 width0.8
CIRCLE col0x0080ff (101.294,64.7401) r1.76164 type0 width0.8
CIRCLE col0x0080ff (102.028,61.9508) r1.76164 type0 width0.8
CIRCLE col0x0080ff (102.468,59.0148) r1.76164 type0 width0.8
CIRCLE col0x0080ff (102.762,56.2255) r1.76164 type0 width0.8
CIRCLE col0x0080ff (103.056,53.2895) r1.76164 type0 width0.8
CIRCLE col0x0080ff (103.349,50.3534) r1.76164 type0 width0.8
CIRCLE col0x0080ff (103.643,47.5642) r1.76164 type0 width0.8
CIRCLE col0x0080ff (103.79,44.6281) r1.76164 type0 width0.8
CIRCLE col0x0080ff (104.083,41.692) r1.76164 type0 width0.8
CIRCLE col0x0080ff (104.377,38.9028) r1.76164 type0 width0.8
CIRCLE col0x0080ff (104.671,35.9667) r1.76164 type0 width0.8
CIRCLE col0x0080ff (104.964,33.0307) r1.76164 type0 width0.8
FONT 0 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
```

## 01-empty.dwg

A new drawing, saved at once.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
```

## 02-lines.dwg

Line types, widths, and a joined run of lines.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,90) (60,90) type0 width0
LINE col0x000000 (10,82) (60,82) type1 width0
LINE col0x000000 (10,74) (60,74) type2 width0
LINE col0x000000 (10,66) (60,66) type3 width0
LINE col0x000000 (10,58) (60,58) type4 width0
LINE col0x000000 (70,90) (120,90) type0 width0.5
LINE col0x000000 (70,80) (120,80) type0 width1
LINE col0x000000 (70,70) (120,70) type0 width2.5
LINE col0x000000 (70,60) (120,60) type0 width5
LINE col0x000000 (70,45) (120,45) type1 width5
LINE col0x000000 (10,10) (40,40) type0 width0
LINE col0x000000 (40,40) (70,10) type0 width0
LINE col0x000000 (70,10) (100,40) type0 width0
LINE col0x000000 (100,40) (130,10) type0 width0
```

## 03-colors.dwg

The 48 basic colours of the colour box, in the same rows and columns.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x8080ff (5,90) (17,90) type0 width0
LINE col0x80ffff (21,90) (33,90) type0 width0
LINE col0x80ff80 (37,90) (49,90) type0 width0
LINE col0x80ff00 (53,90) (65,90) type0 width0
LINE col0xffff80 (69,90) (81,90) type0 width0
LINE col0xff8000 (85,90) (97,90) type0 width0
LINE col0xc080ff (101,90) (113,90) type0 width0
LINE col0xff80ff (117,90) (129,90) type0 width0
LINE col0x0000ff (5,75) (17,75) type0 width0
LINE col0x00ffff (21,75) (33,75) type0 width0
LINE col0x00ff80 (37,75) (49,75) type0 width0
LINE col0x40ff00 (53,75) (65,75) type0 width0
LINE col0xffff00 (69,75) (81,75) type0 width0
LINE col0xc08000 (85,75) (97,75) type0 width0
LINE col0xc08080 (101,75) (113,75) type0 width0
LINE col0xff00ff (117,75) (129,75) type0 width0
LINE col0x404080 (5,60) (17,60) type0 width0
LINE col0x4080ff (21,60) (33,60) type0 width0
LINE col0x00ff00 (37,60) (49,60) type0 width0
LINE col0x808000 (53,60) (65,60) type0 width0
LINE col0x804000 (69,60) (81,60) type0 width0
LINE col0xff8080 (85,60) (97,60) type0 width0
LINE col0x400080 (101,60) (113,60) type0 width0
LINE col0x8000ff (117,60) (129,60) type0 width0
LINE col0x000080 (5,45) (17,45) type0 width0
LINE col0x0080ff (21,45) (33,45) type0 width0
LINE col0x008000 (37,45) (49,45) type0 width0
LINE col0x408000 (53,45) (65,45) type0 width0
LINE col0xff0000 (69,45) (81,45) type0 width0
LINE col0xa00000 (85,45) (97,45) type0 width0
LINE col0x800080 (101,45) (113,45) type0 width0
LINE col0xff0080 (117,45) (129,45) type0 width0
LINE col0x000040 (5,30) (17,30) type0 width0
LINE col0x004080 (21,30) (33,30) type0 width0
LINE col0x004000 (37,30) (49,30) type0 width0
LINE col0x404000 (53,30) (65,30) type0 width0
LINE col0x800000 (69,30) (81,30) type0 width0
LINE col0x400000 (85,30) (97,30) type0 width0
LINE col0x400040 (101,30) (113,30) type0 width0
LINE col0x800040 (117,30) (129,30) type0 width0
LINE col0x000000 (5,15) (17,15) type0 width0
LINE col0x008080 (21,15) (33,15) type0 width0
LINE col0x408080 (37,15) (49,15) type0 width0
LINE col0x808080 (53,15) (65,15) type0 width0
LINE col0x808040 (69,15) (81,15) type0 width0
LINE col0xc0c0c0 (85,15) (97,15) type0 width0
LINE col0x400040 (101,15) (113,15) type0 width0
LINE col0xffffff (117,15) (129,15) type0 width0
```

## 04-circles-arcs.dwg

Circles and arcs, start centre end, going anticlockwise.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
CIRCLE col0x000000 (25,75) r20 type0 width0
CIRCLE col0x000000 (25,75) r10 type1 width0
CIRCLE col0x000000 (25,25) r15 type0 width2
ARC col0x000000 (70,75) r15 0..180 type0 width0
ARC col0x000000 (70,55) r15 180..0 type0 width0
ARC col0x0000ff (100,75) r10 0..90 type0 width0
ARC col0xff0000 (120,75) r10 90..0 type0 width0
ARC col0xff0000 (65,25) r15 0..90 type2 width0
ARC col0x008000 (115,25) r15 90..180 type0 width3
ARC col0x000000 (55,10) r5 0..63.4349 type0 width0
ARC col0x000000 (80,10) r10 0..0 type0 width0
```

## 05-points.dwg

Points: 4 shapes at 4 sizes, 4 in colour, a run of 4.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
POINT col0x000000 (10,85) shape1 size2
POINT col0x000000 (10,70) shape1 size5
POINT col0x000000 (10,50) shape1 size10
POINT col0x000000 (10,35) shape1 size0.5
POINT col0x000000 (25,85) shape2 size2
POINT col0x000000 (25,70) shape2 size5
POINT col0x000000 (25,50) shape2 size10
POINT col0x000000 (25,35) shape2 size0.5
POINT col0x000000 (40,85) shape3 size2
POINT col0x000000 (40,70) shape3 size5
POINT col0x000000 (40,50) shape3 size10
POINT col0x000000 (40,35) shape3 size0.5
POINT col0x000000 (55,85) shape4 size2
POINT col0x000000 (55,70) shape4 size5
POINT col0x000000 (55,50) shape4 size10
POINT col0x000000 (55,35) shape4 size0.5
POINT col0x0000ff (80,85) shape1 size6
POINT col0xff0000 (95,85) shape2 size6
POINT col0x00ff00 (110,85) shape3 size6
POINT col0x000080 (125,85) shape4 size6
POINT col0x000000 (80,10) shape1 size2
POINT col0x000000 (90,10) shape1 size2
POINT col0x000000 (100,10) shape1 size2
POINT col0x000000 (110,10) shape1 size2
```

## 06-text-justify.dwg

The 9 text positions, each with a red x at the point given.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
POINT col0x0000ff (20,85) shape2 size2
TEXT col0x000000 (20,85) font0 height0.25 angle0 orient0 just0x0 len9 b'left top\x00'
POINT col0x0000ff (65,85) shape2 size2
TEXT col0x000000 (65,85) font0 height0.25 angle0 orient0 just0x6 len11 b'center top\x00'
POINT col0x0000ff (110,85) shape2 size2
TEXT col0x000000 (110,85) font0 height0.25 angle0 orient0 just0x2 len10 b'right top\x00'
POINT col0x0000ff (20,55) shape2 size2
TEXT col0x000000 (20,55) font0 height0.25 angle0 orient0 just0x18 len14 b'left baseline\x00'
POINT col0x0000ff (65,55) shape2 size2
TEXT col0x000000 (65,55) font0 height0.25 angle0 orient0 just0x1e len16 b'center baseline\x00'
POINT col0x0000ff (110,55) shape2 size2
TEXT col0x000000 (110,55) font0 height0.25 angle0 orient0 just0x1a len15 b'right baseline\x00'
POINT col0x0000ff (20,25) shape2 size2
TEXT col0x000000 (20,25) font0 height0.25 angle0 orient0 just0x8 len12 b'left bottom\x00'
POINT col0x0000ff (65,25) shape2 size2
TEXT col0x000000 (65,25) font0 height0.25 angle0 orient0 just0xe len14 b'center bottom\x00'
POINT col0x0000ff (110,25) shape2 size2
TEXT col0x000000 (110,25) font0 height0.25 angle0 orient0 just0xa len13 b'right bottom\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 07-text-angle.dwg

Text at angles.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (70,50) font0 height0.25 angle0 orient0 just0x18 len6 b'0 deg\x00'
TEXT col0x000000 (67.07,57.07) font0 height0.25 angle45 orient0 just0x18 len7 b'45 deg\x00'
TEXT col0x000000 (60,60) font0 height0.25 angle90 orient0 just0x18 len7 b'90 deg\x00'
TEXT col0x000000 (52.93,57.07) font0 height0.25 angle135 orient0 just0x18 len8 b'135 deg\x00'
TEXT col0x000000 (50,50) font0 height0.25 angle180 orient0 just0x18 len8 b'180 deg\x00'
TEXT col0x000000 (52.93,42.93) font0 height0.25 angle225 orient0 just0x18 len8 b'225 deg\x00'
TEXT col0x000000 (60,40) font0 height0.25 angle270 orient0 just0x18 len8 b'270 deg\x00'
TEXT col0x000000 (67.07,42.93) font0 height0.25 angle315 orient0 just0x18 len8 b'315 deg\x00'
TEXT col0x000000 (5,95) font0 height0.25 angle330 orient0 just0x18 len9 b'minus 30\x00'
TEXT col0x000000 (95,10) font0 height0.25 angle22.5 orient0 just0x18 len5 b'22.5\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 08-fonts.dwg

Fonts, styles, sizes, underline and strikeout, text colours.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,96) font0 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x000080 (5,84) font1 height0.25 angle0 orient0 just0x0 len14 b'Arial Bold 18\x00'
TEXT col0x008000 (5,72) font2 height0.25 angle0 orient0 just0x0 len16 b'Arial Italic 18\x00'
TEXT col0x008080 (5,60) font3 height0.25 angle0 orient0 just0x0 len21 b'Arial Bold Italic 18\x00'
TEXT col0x800000 (5,48) font4 height0.25 angle0 orient0 just0x0 len23 b'Times New Roman Regula\x00'
TEXT col0x800080 (5,36) font5 height0.25 angle0 orient0 just0x0 len23 b'Times New Roman Bold 1\x00'
TEXT col0x808000 (5,24) font6 height0.25 angle0 orient0 just0x0 len23 b'Courier New Regular 18\x00'
TEXT col0x808080 (5,12) font7 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0xc0c0c0 (69,96) font8 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x0000ff (69,84) font9 height0.25 angle0 orient0 just0x0 len17 b'Arial Regular 18\x00'
TEXT col0x00ff00 (69,72) font0 height0.111111 angle0 orient0 just0x0 len7 b'Size 8\x00'
TEXT col0x00ffff (69,58) font0 height0.5 angle0 orient0 just0x0 len8 b'Size 36\x00'
TEXT col0xff0000 (69,48) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
TEXT col0xff00ff (69,36) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
TEXT col0xffff00 (69,24) font0 height0.138889 angle0 orient0 just0x0 len8 b'Size 10\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 1 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 2 h0 w0 esc0 ori0 wt400 it1 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 3 h0 w0 esc0 ori0 wt700 it1 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 4 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
FONT 5 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
FONT 6 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Courier New'
FONT 7 h0 w0 esc0 ori0 wt400 it0 ul1 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 8 h0 w0 esc0 ori0 wt400 it0 ul0 so1 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 9 h0 w0 esc0 ori0 wt400 it0 ul1 so1 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 09-scale-50.dwg

Plot scale 50.

```
scale 50.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.333333 angle0 orient0 just0x0 len12 b'Scale fifty\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 10-scale-10.dwg

09 with the plot scale then set to 10 and one more text. That text has font -1, because saving 09 made the program forget the font.

```
scale 10.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.333333 angle0 orient0 just0x0 len12 b'Scale fifty\x00'
TEXT col0x000000 (5,50) font-1 height0.333333 angle0 orient0 just0x0 len10 b'Scale ten\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 11-characters.dwg

Spaces, signs, accented letters, a long string.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (5,95) font0 height0.194444 angle0 orient0 just0x0 len2 b'x\x00'
TEXT col0x000000 (5,84) font0 height0.194444 angle0 orient0 just0x0 len7 b'a b  c\x00'
TEXT col0x000000 (5,73) font0 height0.194444 angle0 orient0 just0x0 len10 b'1/2" + 3\'\x00'
TEXT col0x000000 (5,62) font0 height0.194444 angle0 orient0 just0x0 len28 b'# % & * ( ) [ ] { } < > ? !\x00'
TEXT col0x000000 (5,51) font0 height0.194444 angle0 orient0 just0x0 len16 b'\xe9 \xfc \xf1 \xdf \xb0 \xb1 \xf8 \xa3\x00'
TEXT col0x000000 (5,40) font0 height0.194444 angle0 orient0 just0x0 len63 b'abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ\x00'
TEXT col0x000000 (5,29) font0 height0.194444 angle0 orient0 just0x0 len6 b'A & B\x00'
TEXT col0x000000 (5,18) font0 height0.194444 angle0 orient0 just0x0 len12 b'\\ ~ ` ^ | _\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 12-coordinates.dwg

Big, tiny and negative coordinates; Zoom Extents before saving.

```
scale 100.0 view -50.0 -45.25 2677696.867768595 2000000.25
LINE col0x000000 (-50,-20) (-10,-20) type0 width0
LINE col0x000000 (1e+06,2e+06) (1.0001e+06,2e+06) type0 width0
LINE col0x000000 (0.001,0.002) (0.123457,0.987654) type0 width0
LINE col0x000000 (-1e-06,0) (1e+06,0) type0 width0
CIRCLE col0x000000 (-30.5,-40.25) r5 type0 width0
```

## 13-view.dwg

A box, plain view.

```
scale 100.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (40,10) type0 width0
LINE col0x000000 (40,10) (40,30) type0 width0
LINE col0x000000 (40,30) (10,30) type0 width0
LINE col0x000000 (10,30) (10,10) type0 width0
```

## 14-view-zoomed.dwg

The same after Zoom Window 5,5 to 45,35.

```
scale 100.0 view 5.0 5.0 45.16528925619835 35.0
LINE col0x000000 (10,10) (40,10) type0 width0
LINE col0x000000 (40,10) (40,30) type0 width0
LINE col0x000000 (40,30) (10,30) type0 width0
LINE col0x000000 (10,30) (10,10) type0 width0
```

## 15-edit-before.dwg

A line, an arc, a circle, a text and a point, before editing.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 16-edit-pasted.dwg

After Copy at 10,10 and Paste at 60,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0x000000 (60,10) (80,10) type0 width0
ARC col0x000000 (70,20) r10 0..90 type0 width0
CIRCLE col0x000000 (70,20) r5 type0 width0
TEXT col0x000000 (60,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (60,30) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 17-edit-rotated.dwg

The pasted group turned by 30 degrees round 60,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 18-edit-scaled.dwg

The first group made 1.5 times bigger from 10,10.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (40,10) type0 width0
ARC col0x000000 (25,25) r15 0..90 type0 width0
CIRCLE col0x000000 (25,25) r7.5 type0 width0
TEXT col0x000000 (10,55) font0 height0.375 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,40) shape2 size3
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 19-edit-deleted.dwg

The first line deleted (picked with a box over its left end).

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
ARC col0x000000 (25,25) r15 0..90 type0 width0
CIRCLE col0x000000 (25,25) r7.5 type0 width0
TEXT col0x000000 (10,55) font0 height0.375 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,40) shape2 size3
LINE col0x000000 (60,10) (77.3205,20) type0 width0
ARC col0x000000 (63.6603,23.6603) r10 30..120 type0 width0
CIRCLE col0x000000 (63.6603,23.6603) r5 type0 width0
TEXT col0x000000 (45,35.9808) font0 height0.25 angle30 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (50,27.3205) shape2 size2
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## 20-changed.dwg

Two equal groups; the second then changed with Edit, Change.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (30,10) type0 width0
ARC col0x000000 (20,20) r10 0..90 type0 width0
CIRCLE col0x000000 (20,20) r5 type0 width0
TEXT col0x000000 (10,40) font0 height0.25 angle0 orient0 just0x0 len5 b'Edit\x00'
POINT col0x0000ff (10,30) shape2 size2
LINE col0xff0000 (60,10) (80,10) type1 width1.5
ARC col0xff0000 (70,20) r10 0..90 type1 width1.5
CIRCLE col0xff0000 (70,20) r5 type1 width1.5
TEXT col0x000000 (60,40) font1 height0.333333 angle20 orient0 just0xe len5 b'Edit\x00'
POINT col0x008000 (60,30) shape4 size5
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 1 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
```

## 21-snaps.dwg

Four objects, then three lines joined by snaps: end of line, centre of circle, end of arc, the point.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (50,10) type0 width0
CIRCLE col0x000000 (90,50) r10 type0 width0
POINT col0x0000ff (20,80) shape2 size2
ARC col0x000000 (100,20) r10 0..90 type0 width0
LINE col0x000000 (50,10) (90,50) type0 width0
LINE col0x000000 (90,50) (110,20) type0 width0
LINE col0x000000 (110,20) (20,80) type0 width0
```

## 22-orientation.dwg

Bitmap fonts, and text with an orientation as well as an angle.

```
scale 25.0 view 0.0 0.0 133.88429752066116 100.0
TEXT col0x000000 (10,20) font0 height0.25 angle0 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (35,20) font0 height0.25 angle0 orient30 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (60,20) font0 height0.25 angle90 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (85,20) font0 height0.25 angle45 orient45 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (110,20) font0 height0.25 angle30 orient330 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (10,60) font1 height0.25 angle0 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (35,60) font1 height0.25 angle0 orient30 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (60,60) font1 height0.25 angle90 orient0 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (85,60) font1 height0.25 angle45 orient45 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (110,60) font1 height0.25 angle30 orient330 just0x0 len7 b'Orient\x00'
TEXT col0x000000 (10,95) font2 height0.25 angle0 orient0 just0x0 len13 b'Courier font\x00'
TEXT col0x000000 (55,95) font3 height0.25 angle0 orient0 just0x0 len12 b'System font\x00'
TEXT col0x000000 (100,95) font4 height0.25 angle0 orient0 just0x0 len14 b'Fixedsys font\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'MS Sans Serif'
FONT 1 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
FONT 2 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Courier'
FONT 3 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'System'
FONT 4 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x31 b'Fixedsys'
```

## 23-metric.dwg

Made with Windows set to metric, plot scale then typed as 10 (units to 1 cm), 24 point text.

```
scale 25.4 view 0.0 0.0 133.88429752066116 100.0
LINE col0x000000 (10,10) (60,10) type0 width0
TEXT col0x000000 (10,50) font0 height0.333333 angle0 orient0 just0x0 len7 b'Metric\x00'
FONT 0 h0 w0 esc0 ori0 wt400 it0 ul0 so0 cs0 prec0,0 q0 pf0x22 b'Arial'
```

## practice-clock.dwg

Practice piece: a clock face. The hour marks are one line, copied and turned 11 times.

```
scale 10.0 view 0.0 0.0 133.88429752066116 100.41322314049587
CIRCLE col0xff0000 (65,50) r40 type0 width2.5
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (80.5,76.8468) (83,81.1769) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (65,81) (65,86) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (49.5,76.8468) (47,81.1769) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (38.1532,65.5) (33.8231,68) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (34,50) (29,50) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (38.1532,34.5) (33.8231,32) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (49.5,23.1532) (47,18.8231) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (65,19) (65,14) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (80.5,23.1532) (83,18.8231) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (91.8468,34.5) (96.1769,32) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (96,50) (101,50) type0 width1
CIRCLE col0xff0000 (65,50) r37 type0 width0
LINE col0x000000 (91.8468,65.5) (96.1769,68) type0 width1
TEXT col0x000000 (65,71) font0 height0.666667 angle0 orient0 just0x1e len3 b'12\x00'
TEXT col0x000000 (90,47.5) font0 height0.666667 angle0 orient0 just0x1e len2 b'3\x00'
TEXT col0x000000 (65,24) font0 height0.666667 angle0 orient0 just0x1e len2 b'6\x00'
TEXT col0x000000 (40,47.5) font0 height0.666667 angle0 orient0 just0x1e len2 b'9\x00'
LINE col0x000000 (65,50) (49,59) type0 width2
LINE col0x000000 (65,50) (82,72) type0 width1.2
LINE col0x0000ff (65,50) (65,18) type0 width0
CIRCLE col0x0000ff (65,50) r1.5 type0 width3
FONT 0 h0 w0 esc0 ori0 wt700 it0 ul0 so0 cs0 prec0,0 q0 pf0x12 b'Times New Roman'
```

## practice-boat.dwg

Practice piece: a sailing boat, drawn with the pointer, so its numbers are not round.

```
scale 10.0 view 2.192982456140349 5.411877769401039 122.0233918128655 94.91483784448587
LINE col0x000080 (29.9708,29.8246) (99.7076,29.8246) type0 width0.6
LINE col0x000080 (99.7076,29.8246) (89.7661,17.9825) type0 width0.6
LINE col0x000080 (89.7661,17.9825) (38.0117,17.9825) type0 width0.6
LINE col0x000080 (38.0117,17.9825) (29.9708,29.8246) type0 width0.6
LINE col0x000000 (61.8421,29.8246) (61.8421,89.6199) type0 width1
LINE col0xff0000 (59.9415,33.9181) (59.9415,87.5731) type0 width0
LINE col0xff0000 (59.9415,87.5731) (34.0643,33.9181) type0 width0
LINE col0xff0000 (34.0643,33.9181) (59.9415,33.9181) type0 width0
LINE col0xff0000 (63.8889,35.8187) (63.8889,79.6784) type0 width0
LINE col0xff0000 (63.8889,79.6784) (91.8129,35.8187) type0 width0
LINE col0xff0000 (91.8129,35.8187) (63.8889,35.8187) type0 width0
ARC col0xc08000 (8.04094,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (20.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (32.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (44.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (56.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (68.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (80.0409,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (92.0292,13.8889) r8.47701 225..315 type0 width0
ARC col0xc08000 (104.041,13.8889) r8.37427 225.707..315 type0 width0
ARC col0xc08000 (116.029,13.8889) r8.47701 225..315 type0 width0
```
