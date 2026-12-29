# Test drawings, Spectrum C.A.D. (G. Leusch, Profisoft, 1984; ZX Spectrum 48K)

Drawn in the program and saved by it to tape (`S`, then `k`). Each `.tzx` holds one CODE file, named like the tape file, loading at 32976. All were loaded again after restarting the emulator; `pictures/` shows each one reopened, in the program's axonometric view. Coordinates are (right, up, deep). `../notes/tools/spectrum_cad.py *.tzx` lists them.

| File | Contents |
|---|---|
| empty | nothing: 0 points, 0 lines |
| point | one point (40,40,40), no line. Nothing is visible |
| dot | one point (40,40,40) and a line from it to itself (1-1) |
| line-x | one line (40,40,40)-(120,40,40), to the right |
| line-up | the same, but upwards: to (40,120,40) |
| line-deep | the same, but into depth: to (40,40,120) |
| square | 4 points (40,40,40) (120,40,40) (120,120,40) (40,120,40), lines 1-2 2-3 3-4 1-4 |
| square-3 | as square, without line 1-4 |
| sq-erased | as square, then lines 3-4 and 1-4 erased: point 4 stays, unused |
| sq-turned | square, then turned once with `w`: (140,40,40) (140,40,120) (140,120,120) (140,120,40) |
| cube | 8 points, 12 lines, from (40,40,40) to (120,120,120) |
| cube-moved | as cube, then moved 5 to the right with →All |
