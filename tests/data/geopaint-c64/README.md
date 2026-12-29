# geoPaint 2.0 test files (our own drawings; program by Jim DeFrisco, Doug Fults, Gia Ferry, Cheng-Yew Tan; Berkeley Softworks)

`.cvt` = GEOS Convert form. `NAME.png` = drawn by `../notes/tools/geopaint2png.py` from the file. `NAME-screen.png` = the program's screen.

| File | Contents |
|---|---|
| savetest.cvt | one rectangle outline, one sloping line (from the save test; reopened after a restart, see ../try/reopened.png) |
| rect.cvt | one rectangle outline, black (a line drawn beside it was removed with edit > cut). |
| redline.cvt | one sloping line in red paint (colour byte), nothing else. |
| tools.cvt | mixed sheet: line in an inverted box, patterned fill, filled rectangle partly erased, ellipses (one with a gap), brush, pencil, spray, stretched pasted ellipse, BSW/California bold italic text, red grid-pattern rectangle, gaps left by erasing grid lines. |
| oneline.cvt | one sloping black line |
| twolines.cvt | the same line and a second one to its right: with oneline.cvt a pair that differs in one line |
| fillblack.cvt | one filled rectangle, solid |
| fillpat.cvt | the same rectangle filled with a grid pattern: with fillblack.cvt a pair that differs in the pattern |
| photoscrap.cvt | the Photo Scrap: the last thing cut (the sloping line's area from rect) |
| album.cvt | photo album with one picture (an ellipse outline) |
| tools-print.png | tools.cvt printed to a file through VICE (MPS-803) |

The reader (`../notes/tools/geopaint2png.py`) reads all the documents here; it does not read the Photo Scrap or the album. savetest.png is the save test.

oneline, twolines, fillblack and fillpat were opened again after a restart; their `-screen.png` shows that. They were taken off the disk image with `../notes/tools/d64cvt.py`, since c1541 doesn't match their names. The reader's picture agrees with the program's screen for all four.
