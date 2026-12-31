"""What's in the DXF files that Micro CADAM wrote itself, as simple tuples."""


def entities(path):
    """Everything that's drawn in the file, blocks included: a name and its numbers, in the drawing's units."""
    lines = path.read_text("latin-1").split("\n")
    found, section, last = [], "", None
    for code, value in zip(lines[::2], lines[1::2], strict=False):
        code, value = int(code), value.strip("\r")
        if code == 0:
            last = {0: value.strip(), "section": section}
            found.append(last)
        elif last:
            if last[0] == "SECTION" and code == 2:
                section = value.strip()
            last.setdefault(code, value)
    plain = []
    for entity in found:
        if entity["section"] not in ("BLOCKS", "ENTITIES") or entity.get(8, "").strip() == "999":
            continue
        kind, numbers = entity[0], {code: value for code, value in entity.items() if code not in (0, "section")}

        def number(code, usual=0, numbers=numbers):
            return float(numbers.get(code, usual))

        if kind == "LINE":
            plain.append(("line", (number(10), number(20)), (number(11), number(21))))
        elif kind == "CIRCLE":
            if entity["section"] == "BLOCKS" and (number(10), number(20), number(40)) == (0, 0, 1):
                continue  # which ellipses are made of
            plain.append(("circle", (number(10), number(20)), number(40)))
        elif kind == "ARC":
            plain.append(("arc", (number(10), number(20)), number(40), number(50), number(51)))
        elif kind == "TEXT":
            text = numbers.get(1, "").strip().replace("%%D", "°")
            plain.append(("text", (number(10), number(20)), number(40), number(50), text))
        elif kind == "INSERT":
            plain.append(("insert", (number(10), number(20)), number(41, 1), number(50)))
        elif kind == "POLYLINE":
            plain.append(("poly", []))
        elif kind == "VERTEX":
            plain[-1][1].append((number(10), number(20)))
    return plain
