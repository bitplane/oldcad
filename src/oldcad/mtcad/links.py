"""Finds the files that a drawing is linked to, as it only has their names."""

from pathlib import Path

BIGGEST = 10_000_000  # bytes, which is far more than one needs


def load(folder, name):
    """What's in a file that a drawing names, or None if it isn't there.

    The name can be a whole path on the computer that the drawing was made on. The file is looked for in
    the drawing's own folder and in the ones below it that the path ends with, and nowhere else.
    """
    parts = name.replace("\\", "/").split("/")
    parts = parts[1:] if ":" in parts[0] and len(parts) > 1 else parts
    if not all(parts) or {".", ".."} & {*parts} or any("\0" in part or ":" in part for part in parts):
        return None
    try:
        for start in range(len(parts)):
            path = _inside(Path(folder), parts[start:])
            if path:
                return path.read_bytes() if path.stat().st_size <= BIGGEST else None
    except OSError:
        pass
    return None


def _inside(folder, parts):
    """The file with a path in a folder, whatever capitals it has."""
    for number, part in enumerate(parts, 1):
        last = number == len(parts)
        there = (path for path in sorted(folder.iterdir()) if path.name.lower() == part.lower())
        folder = next((path for path in there if (path.is_file() if last else path.is_dir())), None)
        if folder is None:
            return None
    return folder
