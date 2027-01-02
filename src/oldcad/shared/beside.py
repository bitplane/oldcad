"""Finds the other files that some drawings need, as programs often kept parts of them apart.

Whatever finds them is called with a name, and gives the bytes in that file, or None if there isn't one. It doesn't
matter what capitals a name has. It can be in a folder, as in `Figures/ROOF.FG`, or in the one that the drawing's folder
is in, as in `../Figures/ROOF.FG`. And `*.mpi` is whatever the drawing itself is called, but ending in `.mpi`. In
`../*.prt` it's what the drawing's folder is called.
"""

from pathlib import Path

NOT_HERE = "picture-lost: There's only a frame for a picture, as its file isn't beside the drawing"
BIGGEST = 1 << 24  # bytes, which is far more than any of these programs had room for


def beside(path):
    """What finds the files that are beside a drawing on a disk."""
    drawing = Path(path).absolute()

    def find(name):
        up, *parts = name.split("/")
        place = drawing.parent.parent if up == ".." else drawing.parent
        parts = parts if up == ".." else [up, *parts]
        if not all(parts) or {".", ".."} & {*parts}:
            return None
        *folders, last = parts
        called = drawing.parent.name if up == ".." else drawing.stem
        last = called + last[1:] if last.startswith("*.") else last
        try:
            for folder in folders:
                place = next((other for other in _called(place, folder) if other.is_dir()), None)
                if place is None:
                    return None
            found = next((other for other in _called(place, last) if other.is_file()), None)
            return found.read_bytes() if found and found.stat().st_size <= BIGGEST else None
        except OSError:
            return None

    return find


def stays(name):
    """Whether a name that was in a drawing is only that, or a path further in, and doesn't lead anywhere else."""
    return not {"", ".", ".."} & {*name.split("/")} and not any(sign in name for sign in "\\:*\0")


def linked(beside, name):
    """What's in a file that a drawing names, or None if it isn't there.

    The name can be a whole path on the computer that the drawing was made on. The file is looked for in
    the drawing's own folder and in the ones below it that the path ends with, and nowhere else.
    """
    parts = name.replace("\\", "/").split("/")
    parts = parts[1:] if ":" in parts[0] and len(parts) > 1 else parts
    if not stays("/".join(parts)):
        return None
    return next(filter(None, (beside("/".join(parts[start:])) for start in range(len(parts)))), None)


def nothing(name):
    """For a drawing that's on its own."""
    return


def _called(folder, name):
    return (other for other in sorted(folder.iterdir()) if other.name.lower() == name.lower())
