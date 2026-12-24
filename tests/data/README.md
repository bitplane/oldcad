# Test drawings

These were all drawn for these tests, in X-CAD 2000 on an emulated Amiga. `xcad/commands`
has the commands that drew them.

- `xcad/*.xdr`: the drawings, as X-CAD saved them.
- `xcad/plain`: some of them again, saved with `nographics`, so without strokes.
- `xcad/printed`: what X-CAD prints for each one on an Epson printer, at 72 dots to the
  inch, with a pixel for each dot. It sometimes leaves out a blank row between things.
- `xcad/screen`: what X-CAD shows for each one, from its own `plot iff`, cut down to the
  sheet. Its pixels are about twice as tall as they are wide.

Other drawings are made by the tests themselves, with `tests/xcad/build.py`. X-CAD 2000
was used to check how it treats files like them.
