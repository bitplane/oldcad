# Design Your Own Home: Landscape: test drawings (Apple IIGS, ProDOS $C5/$C006)
Made by us in the program (Abracadata, by Rodger Smith; "Rob Turner" is also in the program file) on an empty
disk copy in MAME, 29 December 2026. Files are named NAME#C5C006. "Default house" = 60 x 40 x 14 ft.
Pictures in pictures/: `-reopened` = opened again after an emulator restart; `-saved` = the screen right after saving
(TULIP has only this one). All others were opened again after a restart.

| file | holds | pair |
|---|---|---|
| HOUSE | default house, nothing else | HOUSE50 |
| HOUSE50 | house 50 ft wide instead of 60 | HOUSE |
| APPLE15 | one Apple, age 15, centre | APPLE30 (age), APMOVED (place) |
| APPLE30 | the same Apple aged to 30 (full size) | APPLE15 |
| APMOVED | one Apple, age 15, dragged to the house's upper left corner | APPLE15 |
| TULIP | one Tulip Tree, age 50, centre | APPLE15 (kind) |
| PORCH | one porch below the house | HOUSE |
| CUSTOM1 | custom L-shaped house (about 49'2" x 39', 14 ft high) and one Apple, age 15, added before a second save (the picture was taken before the Apple) | HOUSE |
| FRECTRED | finishing tools: house outline 49'2" x 39' (size left from CUSTOM1) and one rectangle, red fill | FLINE |
| FLINE | finishing tools: the same house and one thin black line | FRECTRED |
| GARDEN | the guide's worked example: house 60 x 40 x 14, Pin Oak (25), Apple (15), porch, two Spireas | GARDEN.FIN |
| GARDEN.FIN | its front view with a 10 degree slope and red text FRONT YARD, finishing tools | GARDEN |
| GPAINT | the same picture (oak flipped) from Save Paint File: type $C1, 32768 bytes, plain super hi-res screen | GARDEN.FIN |
| SHADEOAK | the drawing of the film: house 36 x 24 x 12, Pin Oak 24 ft from the left wall, Flowering Crabapple on the right, porch, two Spireas, all set to age 26; in the front view two windows and a door | SHADEOAK.FIN |
| SHADEOAK.FIN | the same front view with red text OAK 24 FT OUT, finishing tools | SHADEOAK |
| SHADEPIC | the same from Save Paint File: type $C1, 32768 bytes | SHADEOAK.FIN |
| FIN1 | finishing tools on a front view: Apple (30) with a Pin Oak (12) and American Holly (25) behind it, house, red rectangle, black oval, black triangle, text FRONT YARD | |

FIN1-plantlist.imagewriter: what Print Info List sends to the printer. FIN1-page.imagewriter: File > Print with plant
number labels on, black only; pictures/FIN1-printed.png is our rendering (notes/tools/iwrender.py).

pictures/SHADEPIC.png and GPAINT.png are decoded from the $C1 files themselves; all other pictures are the program's screen.
