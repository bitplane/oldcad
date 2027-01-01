# oldcad

Opens drawings from old CAD programs, and saves them in formats that today's programs can read.

[![A wind pump from the front and the side, with dimensions](https://bitplane.net/dev/python/oldcad/windpump.png)](https://youtu.be/cnmJWEe4sgk)

*Drawn in X-CAD 2000 on an Amiga, and opened with oldcad. Click it for the film.*

```bash
pip install oldcad[pillow]

oldcad plan.xdr plan.dxf     # for a modern CAD program
oldcad plan.xdr plan.png     # or svg, or glb for 3D
oldcad --info plan.xdr
```

```python
import oldcad

drawing = oldcad.read("plan.xdr")
for note in oldcad.write(drawing, "plan.dch"):
    print(note)  # what the other format couldn't keep
```

It reads files from the Amiga, Atari ST, DOS, Windows, the Macintosh and a few more, and can save
most of them too. Curves, text, layers and symbols stay what they are, at their real size.

- [Formats](https://bitplane.net/dev/python/oldcad/formats.html): which files it opens and saves, and what gets lost
- [Using oldcad](https://bitplane.net/dev/python/oldcad/library.html): the library, the command and the Pillow plugin
- [Manuals](https://bitplane.net/dev/python/oldcad/programs.html): how to use the old programs, with films of each
- [API](https://bitplane.net/dev/python/oldcad/pydoc/): every module

How the files work is written up in [bitplane/formats](https://github.com/bitplane/formats).
