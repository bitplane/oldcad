# Madori Windows 1.42: one of each

Made in Madori Windows (まどりWindows) 1.42 by 中西貴之 (Takayuki Nakanishi), under Wine, by script (pointer and keys). Its only format is `.mdw` (Shift-JIS text); it has no export and no older versions. The plain first set is one folder up; this one does not repeat it.

Positions are a part's top-left corner in twips (15 to a screen pixel), as stored. Every picture is of the file opened again in a freshly started program (window 667 x 533; the title bar shows the file). The program draws parts from its own bitmaps.

| File (.mdw) | What is in it | Pair of | Picture | Opened again |
|---|---|---|---|---|
| empty | nothing placed | - | pictures/empty.png | yes |
| room-base | 3-mat Western room (part 222, label 洋室３畳) at 1600,2300 | empty | pictures/room-base.png | yes |
| resaved | room-base opened and saved again: empty slots change from `,,20000` to `,0,20000` | room-base | pictures/resaved.png | yes |
| room-x | the room at x = 1700 (one grid step right) | room-base | pictures/room-x.png | yes |
| room-y | the room at y = 2400 | room-base | pictures/room-y.png | yes |
| note-abc | note `ABC` | room-base | pictures/note-abc.png | yes |
| note-none | note box emptied | room-base | pictures/note-none.png | yes |
| note-comma | note `a,b,c` (not quoted in the file). **The program cannot read it back**: opening it gives 型が一致しません (type mismatch), and OK closes the program. The picture shows the error | room-base | pictures/note-comma.png | **no** (error) |
| note-quote | note `say "c" here`: opens as typed | room-base | pictures/note-quote.png | yes |
| note-sjis | note `表示能力ソ予ｱｲｳ①\` (cp932 characters with 0x5C inside, half-width kana, NEC ①) | room-base | pictures/note-sjis.png | yes |
| note-long | note of 98 characters: A-Z 0-9 a-z 0-9 A-Z | room-base | pictures/note-long.png | yes |
| comment-none | empty file comment | room-base | pictures/comment-none.png | yes |
| comment-comma | comment `one, two "three"` | room-base | pictures/comment-comma.png | yes |
| comment-jp | long Japanese comment | room-base | pictures/comment-jp.png | yes |
| part-topleft | the room at 100,500 | room-base | pictures/part-topleft.png | yes |
| part-far | the room at 9000,6000 | room-base | pictures/part-far.png | yes |
| toilet-up | toilet, ▲ button: part 51, at 1600,2300, empty note | - | pictures/toilet-up.png | yes |
| toilet-down | ▼ button: part 50 | toilet-up | pictures/toilet-down.png | yes |
| toilet-left | < button: part 53 | toilet-up | pictures/toilet-left.png | yes |
| toilet-right | > button: part 52 | toilet-up | pictures/toilet-right.png | yes |
| concrete-up | concrete A, ▲: part 100, at 1600,2300 | - | pictures/concrete-up.png | yes |
| concrete-right | > button: part 101 (a different size) | concrete-up | pictures/concrete-right.png | yes |
| held-unplaced | 3-mat room chosen in the selector, then saved without setting it down: part 222 kept in slot 1 at 20000,20000; nothing drawn, yet the area box says 3 畳 after opening | room-base | pictures/held-unplaced.png | yes |
| two-base | the 3-mat room (slot 1) and a 6-mat Japanese room (part 2) at 4000,2300 (slot 2) | room-base | pictures/two-base.png | yes |
| two-swapped | the same two placed in the other order | two-base | pictures/two-swapped.png | yes |
| overlap-jpn-top | 3-mat room, then the 6-mat room at 1200,1800 over it (slot 2 on top) | two-base | pictures/overlap-jpn-top.png | yes |
| overlap-west-top | the same positions, Japanese room in slot 1, Western on top | overlap-jpn-top | pictures/overlap-west-top.png | yes |
| move-one | the 3-mat room picked up and set down at 1600,4300 | two-base | pictures/move-one.png | yes |
| delete-one | the 3-mat room picked up and deleted by right click | two-base | pictures/delete-one.png | yes |
| three-base | two-base plus a corridor (part 92) at 1600,5000, slot 3 | two-base | pictures/three-base.png | yes |
| delete-selection | both rooms selected by a rectangle and cut with scissors: slots 1, 2 are part 0 but keep prefix and note | three-base | pictures/delete-selection.png | yes |
| delete-undone | the same cut, then Undo | delete-selection | pictures/delete-undone.png | yes |
| slot-reuse | delete-one, then a corridor: it takes the free slot 1 | delete-one | pictures/slot-reuse.png | yes |
| move-block | both rooms selected and moved together: 2600,4300 and 5000,4300 | two-base | pictures/move-block.png | yes |
| undo-place | Undo straight after placing one room: every slot `,,0,0,,` (the program's own broken state; nothing drawn) | room-base | pictures/undo-place.png | yes |
| new-then-place | two-base, then New, then a corridor at 1600,5000: other slots `,0,10000,10000` | two-base | pictures/new-then-place.png | yes |

## One of every part

The note on each part is the program's own (often empty). Part numbers by category: `../../notes/format.md`.

| File (.mdw) | What is in it | Pair of | Picture | Opened again |
|---|---|---|---|---|
| cat-entrance | entrance, 3 parts of the category in list order, four across: x = 300, 2800, 5300, 7800; y = 1000, 3600, 6200; each part keeps its own note | - | pictures/cat-entrance.png | yes |
| cat-japanese | Japanese rooms 3 to 12 mats and alcove, 7 parts | - | pictures/cat-japanese.png | yes |
| cat-western-1 | Western rooms 3 to 8 mats with and without walls, 8 parts | - | pictures/cat-western-1.png | yes |
| cat-western-2 | Western rooms 10, 12 (slots 1, 2), 12.5 (slot 3) and 12 without walls (slot 4), at x = 300, 2800, 5300, 7800, y = 1000 | - | pictures/cat-western-2.png | yes |
| cat-western-3 | Western rooms 14, 15, 16, 17.5 mats | - | pictures/cat-western-3.png | yes |
| cat-corridor | 4 corridor parts | - | pictures/cat-corridor.png | yes |
| cat-stairs | 7 stairs | - | pictures/cat-stairs.png | yes |
| cat-windows | 4 windows and the inside door | - | pictures/cat-windows.png | yes |
| cat-storage | 6 storage parts | - | pictures/cat-storage.png | yes |
| cat-kitchen | 6 kitchen and LDK parts | - | pictures/cat-kitchen.png | yes |
| cat-bath | 6 bath and washroom parts | - | pictures/cat-bath.png | yes |
| cat-outside | 5 outside works | - | pictures/cat-outside.png | yes |
| cat-other | 2 terraces, 6 voids, free text (999) with its empty note | - | pictures/cat-other.png | yes |
| cat-photos-1 | 9 photographs (parts 1000+N), three across: x = 300, 3700, 7100; y = 1000, 3700, 6400 | - | pictures/cat-photos-1.png | yes |
| cat-photos-2 | 9 photographs, same places | - | pictures/cat-photos-2.png | yes |
| cat-photos-3 | 8 photographs, same places | - | pictures/cat-photos-3.png | yes |
| parts-99 | 99 half-ken cupboards (part 174), 11 across x = 300 to 9300 step 900, rows y = 900,1600,2400,3100,3900,4600,5400,6100,6900: every slot used | - | pictures/parts-99.png | yes |
| everything | two-storey house side by side, 25 parts: free text labels `1階 Ground floor`, `2階 Upper floor`; rooms, corridor, LDK, entrance, toilet, stairs, bath, washroom, storage, windows, door, carport, terrace, void, a photograph; notes 居間, Study, LDK, Entrance, Child, WC photo | - | pictures/everything.png | yes |

## Not here

- The program has no lines, dimensions, colours, layers, line styles, symbols of one's own, scale, units or 3D: a plan is only its ready-made parts.
- Settings (notes hidden, area unit, ken length) are not stored in the file: see `../SETT.MDW`.
- A 100th part shows on screen but is not saved: the file was the same as parts-99 but for the comment, so it is not kept.
- Pictures of cat-photos-1 to 3: the bottom row runs below the program window. cat-other: the free text with an empty note is only a speck.
- What the reader cannot tell: the meaning of lines 2 to 10 (always 1,0,0,0,0,0,0,0,0).
