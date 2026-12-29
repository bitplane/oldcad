# Volumes test data

Volumes, by Hervé Masson, *Science & Vie Micro* 9/86, Amstrad CPC 464. The program cannot save a model; the only file it writes is a picture of the screen, `IMAGE` (binary, 16384 bytes, load address &C000, mode 2). These were saved by the program in MAME's `cpc464`, recorded to tape and decoded (all block CRCs good).

| File | What it is |
|---|---|
| `cylinder.bin` | the 16384 bytes of `IMAGE` |
| `cylinder.cdt` | the same as a tape: 8 blocks. **Rebuilt** from the recording (same bytes; our own pulse lengths and a 5 s lead-in), not the raw recording |
| `cylinder.png` | `cylinder.bin` drawn as it looked on screen (byte offset 80, because the screen had scrolled) |
| `prism.bin`, `prism.cdt`, `prism.png` | the second of the pair |

**The pair differs in one input: meridians, 9 and 5.** Both: outline points (100,-70) and (100,70) as the program shows them (distance from axis, height); view angles default (20,-35,5); sweep 360; scale 1; ambient 4; lamp 12 at 500,300,300.

- `cylinder`: 9 meridians, an open 8-sided tube.
- `prism`: 5 meridians, an open square tube.

Each picture also holds the text `sauvegarde de l'image ? o`, in the bytes that only show at offset 80.

Reopened after a restart with `MODE 2:INK 0,0:INK 1,26:BORDER 5:LOAD"!image",&C000`: `cylinder.cdt` came back correctly in MAME (`cylinder-reopened.png` is drawn from the file at offset 0, which matches what MAME showed, without the BASIC prompt). `prism.cdt` showed its picture too, but stray keys from another window had been typed over the top of that screenshot, so it is kept in `../notes/` and not here.
