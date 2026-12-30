# Madori Windows 1.42 test plans

Made in the program, one `.MDW` each (its only format; Shift-JIS text). The `.png` beside each is the plan opened again in a freshly started program. Program by 中西貴之 (Takayuki Nakanishi). Positions are the part's top-left corner in twips; the comment is the file's own.

| File | Comment | Contents |
|---|---|---|
| ROOM6 | 六畳の和室 one 6-mat room | 6-mat Japanese room (part 2) at 1600,2300 |
| ROOM6R | one 6-mat room, turned once | as ROOM6 but turned sideways (part 3) |
| MOVED | 6-mat room moved right | ROOM6's room picked up and set down at 2200,2900 (right and down) |
| DOOR | 6-mat room with a door | ROOM6 + inside door (196) at 1600,2700 |
| WINDOW | 6-mat room with a window | ROOM6 + window, 1 ken (901) at 1600,2500 |
| TWOROOM | 6-mat room and western room | ROOM6 + 6-mat Western room (8) at 2600,2300 |
| DELETED | two rooms, the first one deleted | TWOROOM with the Japanese room deleted: slot 1 is `0,20000,20000`, the Western room stays in slot 2 |
| TEXT | 6-mat room and a text label | ROOM6 + free text (999) `南向きの和室 south room` at 1600,3800 |
| TWOFLOOR | two storeys side by side | left: room 2, U stair (267), text `1階`; right: room 8, stair, text `2階` |
| SETT | one 6-mat room, comments hidden, area in tsubo | ROOM6 opened, settings changed (notes hidden, unit 坪), saved. The settings are not in the file: it opens showing notes and 畳. Empty slots are `0,20000,20000`; takes about 40 s to open |
| MA | Ma's house out back | the film's house, 15 parts: rooms 3 (labelled Ma) and 7 (Den), hallway 98 twice, toilet 52 (WC), bath 167 (Tub), kitchen 152, closets 172 and 176, entrance 232, door 198, bay window 913, windows 902 and 901, porch 193 (Porch); the other slots are empty or deleted parts. MA.png is it reopened after a restart |

SETT differs from ROOM6 only in comment and in how empty slots are written.
