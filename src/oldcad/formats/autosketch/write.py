"""Turns a general drawing into an AutoSketch 5 file."""

import base64
import itertools
import math
import struct
import zlib
from dataclasses import replace

from oldcad.formats.autosketch import document as raw
from oldcad.formats.autosketch import own, tables
from oldcad.formats.autosketch.convert import CLOSED, FIRST, HIDDEN, LARGEST, MAIN, WIDE, convert, curve_points
from oldcad.formats.autosketch.document import Document, Entity, Group, Layer, Symbol
from oldcad.model import drawing
from oldcad.model.shapes import (
    BY_LAYER,
    Arc,
    Area,
    Bezier,
    BSpline,
    Dimension,
    Fill,
    Line,
    Outline,
    Pen,
    Reference,
    Text,
)
from oldcad.shared import extent
from oldcad.shared.extent import millimetre
from oldcad.shared.simplify import Limits, at_real_size, simplify, with_a_view
from oldcad.shared.typefaces import is_serif

LETTERS = 1000  # in a text
CORNERS = 10000  # of a poly
NAME = 100  # letters in the name of a layer or a symbol
MOST = 256  # colours that something can have by number
CURRENT, EDITABLE = 0, 1  # states of a layer
SHEETS = (8.5, 11), (17, 11), (22, 17), (34, 22), (44, 34)  # A to E, in inches
MARGIN = 0.5  # inches
CLOSE = 1e-3
# Settings that are lengths in the drawing, and grow when it's to a smaller scale.
LENGTHS = raw.SPACING, 0x61, 0x6E, 0x6F, 0x70, 0x71, 0x72, 0xBC, 0xCA, 0xD5, 0xEF
ON_PAPER = 0x27  # the same as the page, in inches on the paper
_TURN = math.pi / 4  # of the lines in most hatching
CORNER = 0xD3  # how far left and below 0, 0 the page starts, which it's put back to when it's saved
UP = struct.pack("<3d", 0, 0, 1)  # which way everything faces
# The settings of a new drawing, and then the red, green and blue of each colour in its palette.
_SIZE = 3275
_USUAL = """
c-oy-S!`8B82(Qexa{_Tw!nq<>aY}TQ8A_u$T<`qWP&yx8#OLf4AfMcd!e<WeHs&&7qzY>5b1-<_~gD<O~D0s#Vw-MilSn1t2>A?&di;$|M^X0
!X!86`)B>X@B7c3TM7XH1i@r5tpwpxgv-w?w70D-b3JB7*{Y60z8rOoH%o#5T#GYqY?6LXKwC{jcoM>s5uS?hG=wWmD&-~ah@FvthGX<kPxX&P
{y8JnKiaAcG1EQMgIONT_8{xQ91rHA466~YaoEhsIc!9ohvqEMzi}{jE8TkX&bHEATzt-tegDG4T(`)bZCqH4@;KGu@)aG0&dyaueQKy~+<IL4
?<uR%4yW0%k}|LT>8Ti?3DwFO76X_XX-4=ghfQ6b<1o|DbBlX1zxR10kMrGJqsRs5oEDVdg{gc-qKiD^<sEHn+Sia1E+!|m+1VM3FZIS>W@QTg
Q(o<4aXz*Awx~ej^(5XvlIcjryP{6A|K*5s7s6K{`WqcK(UqwGDuk~wH-MvaEyC9!e1n^RNGWwAI_sv?>pv3pxL1r8;?4d#aKBsrr;x{Lw-z-h
tEyYsd@wg0-A2mqb`sw~;$Ej=as7d4Q)+y7w3+bPLNvb<z1&+7?n8xg7s7YD_1CZ5%d5`b5#58v?nPK4e4pD_>F52f#7%nu;Rg|Z2;qkjek6T0
!=ogAjKq(V_z4m}>0f}SJb2oJeh;4U;8{}K&mn@_+{R06+Y@a^LOyScF0e)N0xGl@(fXHC@9+*cVrIQeZl703{Hj}7v7)`uxo&OE>O%gKn&llG
g^jO~d|xN`#v7@^8IIme#S`MU9PyH+%ibP^I~^=bYL+g0#|Qg$@b2iO_r~}vy^rXBkV<bP`jFJ=F7%=Kh}8VYZf?cCx~n&D+HlGs66_Q2*QZ3O
ArgN^ieWd}<a1xJx_yBPa1X*?I&8wP95(+QzIOX=*=*Wyv={C54Z_0+??d=o@`8Rx;_p%2{DAO}<Z>M$e19VG&m{hZ#J`gGH<HKi=)(O2;r-r#
1H{ok{lGyo@RuL>n+zQC1Bwh7(Su-$jjRVwgOXs>!_uHQX4aRXIpqkCL-WTYoI!X3!V?4ZpD!3K=E<mkN|4rRs*C5i3wjzl|A@d5tOyS8>k*>O
rjvtbprnpO_^2Q)W+jQM(A=45|5-lS+2o+Ci`RA5H6+`&MRQW|?r1I<uO{nj&>=ab>d^=vLy~03m3auyC-W8{G7E$B4OmO!MV{cX9vtUE9Xg^O
ZMoP_IG&t)0*Ox~oR^?YP6|f97Er8qC4~Nf$|MnStpBWX#`Js5!cfJa`h=_n*_w!I5KS=;f!8yZ0ah6*0ct?V1Z1~f2%;tC40r=$A+T(y20#r7
*$uKM5iKC{F>e6g$XFIwE>ue2K0->6G7%!?9JoDIFCI`Zq(rxb9+|WVSTEuR4vm~;8RS?f6bvYlNa&VHETBcij6(xwA%iRnV+DOm)JkZTNwt6`
5r-V=Im<Ap)M+UYI%x@sSsMcfrZZ*`nxR;zK9IGEYz0vrizeV9<MqHYA*(b3X+ByY%|~mb`RHslAFYw*qg7BtMg`epR1kTi0&g@bu$<wk*=n9r
#zGjLnyu!k*=i<3$}s7XhDlx+CXL)M$uX0w)<Wm1wb1EmEp)nC3!SdkB37bLL9I+$B~**JNkGV1J%<bnE19)aSxco(*ILT0rOaBYtfkUgDy*g4
TFR`Y%33O|rNUaut)<Lbs;s5bS}Lri+*-=4rOH|=MJ%kP+*-=4X+zeu9&1|On$~Dd%UN3ntS#NbQnk)BSZA`zQk9mfuvEFF$}H99=H{-huHN3>
{{H^K!9o2+`v>a1^&J
"""

LIMITS = Limits(
    program="AutoSketch 5",
    unit="in",
    paper=tables.WHITE,
    shapes=(Arc, Area, Line, Reference, Text),
    styles=tuple(dict.fromkeys(tables.LIBRARY.values())),
    dotted=tuple(dots for _, dots in tables.STYLES[1:]),
    weights=tables.WEIGHTS,
    # Hatching is first, as a pattern that isn't like either is better off as lines.
    fills=(Fill(BY_LAYER, lines=((math.pi / 4, 3),)), Fill(BY_LAYER)),
    layer_name=NAME,
    layers=1000,
    text=LETTERS,
    letters="cp1252",
    length_of=lambda text: tables.width(text, 1, "Arial"),
    line_spacing=tables.LINE_SPACING,
    points=CORNERS,
    wide_lines=True,
    furthest=raw.FURTHEST / 100,
)


def write(original):
    """The bytes of a file, and notes on what it couldn't hold.

    Whatever was read from a file like this and hasn't changed is written just as it was.
    """
    source = original.source if isinstance(original.source, Document) else None
    before = convert(source, tolerant=True) if source else None
    if before and before == original:
        return source.to_bytes(), []
    # A damaged one may be without its settings.
    source = source if source and raw.SETTINGS in source.parts and not source.problem else None
    before = before if source else None
    original = original if source else with_a_view(original)
    same = _unchanged(before, original) if before and before.unit == original.unit else []
    kept = _hatching(before) if before else []

    def keeps(shape):
        if isinstance(shape, Outline):
            return _bulges(shape) is not None
        if isinstance(shape, Arc):
            return bool(shape.pen and shape.pen.width) and shape.start != shape.end
        if isinstance(shape, Dimension):
            return isinstance(shape.style, own.Ours)
        return isinstance(shape, (BSpline, Bezier)) and curve_points(shape) is not None

    unit = original.unit if original.unit in tables.UNITS else "in"
    limits = replace(
        LIMITS,
        unit=unit,
        palette=_palette(original, source),
        keeps=keeps,
        keeps_fill=lambda fill: _hatch(fill) or any(_alike(fill, known) for known, _ in kept),
    )
    real = at_real_size(original)
    new = simplify(own.remade(real, same, millimetre(real), lambda name: _font(name, source)), limits, same=same)
    return _Writer(original, new, before, source, same, kept).run(), new.notes


def _palette(original, source):
    """The colours that a file can have. A new one gets the drawing's own in place of the usual ones."""
    plain = [rgb for _, rgb in tables.COLOURS]
    if source:
        # A layer can have a colour that isn't in the palette.
        known = [*plain, *(tuple(rgb[:3]) for rgb, _ in source.palette)]
        known += [(0, 0, 0)] * (MOST - len(known))
        layers = (layer.colour.rgb for layer in original.layers.values())
        return (*known, *dict.fromkeys(tuple(rgb) for rgb in layers if rgb and tuple(rgb) not in known))
    colours = {layer.colour: number for number, layer in original.layers.items()}
    for item in original.everything():
        for shape in item.picture:
            looks = getattr(shape, "pen", None), getattr(shape, "fill", None), shape
            colours.update((look.colour, None) for look in looks if hasattr(look, "colour"))
            if getattr(shape, "fill", None) and shape.fill.back:
                colours[shape.fill.back] = None
    known = dict.fromkeys(tuple(rgb) for rgb in map(original.rgb, colours) if rgb is not None)
    ours = [rgb for rgb in known if rgb not in plain][: raw.COLOURS]
    return (*plain, *ours, *_usual()[1][len(ours) :])


def _unchanged(before, original):
    """The numbers of the objects and symbols that are as they were in the file."""
    were = {item.id: item for item in before.everything()}
    named = {item.id for item in original.symbols if item.id in were and were[item.id].name == item.name}

    def whole(item):
        shapes = (shape for part in (item, *item.children) for shape in part.shapes)
        return were.get(item.id) == item and all(
            shape.target in named for shape in shapes if isinstance(shape, Reference)
        )

    symbols = [item for item in original.symbols if whole(item)]
    done = {item.id for item in symbols}
    inside = [child for item in original.symbols if item.id not in done for child in item.children]
    return [item.id for item in (*symbols, *filter(whole, (*original.objects, *inside)))]


def _hatching(before):
    """The patterns in a file, with an entity that has each."""
    return [
        (shape.fill, item.source)
        for item in before.everything()
        for shape in item.shapes
        if isinstance(shape, Area) and (shape.fill.marks or shape.fill.pattern)
    ]


def _alike(one, other):
    return (one.pattern, one.lines, one.marks) == (other.pattern, other.lines, other.marks)


def _hatch(fill):
    """The name of the program's own hatching that a fill is, with its spacing on paper and how far it's turned."""
    if fill.pattern or not (fill.lines or fill.marks):
        return None
    if fill.lines:
        first, last = fill.lines[0][0], fill.lines[-1][0]
        apart = {round(spacing, 6) for _, spacing in fill.lines}
        across = len(fill.lines) == 2 and len(apart) == 1 and abs(math.cos(last - first)) < CLOSE
        if len(fill.lines) > 1 and not across:
            return None
        return "Insulation" if across else "Iron", fill.lines[0][1], first - _TURN
    ours = [_mark(mark, fill.marks[0]) for mark in fill.marks]
    for name, lines in tables.HATCHES.items():
        way = math.atan2(-fill.marks[0].step[1], -fill.marks[0].step[0])
        angle = math.remainder(way - math.radians(lines[0][0]), math.tau)
        spacing = math.hypot(*fill.marks[0].row) / lines[0][2]
        marks = tables.hatching(name, spacing, angle, (0, 0), 1) if spacing else ()
        if len(marks) == len(ours) and all(map(_near, ours, (_mark(mark, marks[0]) for mark in marks))):
            return name, spacing, angle
    return None


def _mark(mark, first):
    """What matters about a mark: the way it goes, its length, the gap, its rows and how far it is from the first."""
    step, length = math.hypot(*mark.step), math.dist(mark.start, mark.end)
    way = [part / step for part in mark.step] if step else (0, 0)
    whole = math.isclose(step, length, rel_tol=1e-6)
    away = [there - start for there, start in zip(mark.start, first.start, strict=True)]
    turned = way[0] * first.step[1] - way[1] * first.step[0]
    # Only lines that go the same way have to be a certain distance from each other.
    across = 0 if abs(turned) > CLOSE * math.hypot(*first.step) else away[1] * way[0] - away[0] * way[1]
    return (*way, 0 if whole else length, 0 if whole else step, *mark.row, across)


def _near(one, other):
    return all(math.isclose(a, b, abs_tol=CLOSE) for a, b in zip(one, other, strict=True))


def _bulges(outline):
    """The corners of lines and arcs that are joined up, each with how much the line from there bulges."""
    corners, last = [], None
    for part in outline.parts:
        if isinstance(part, Line) and len(part.points) > 1 and not part.closed:
            pieces = [(a, b, 0) for a, b in itertools.pairwise(part.points)]
        elif isinstance(part, Arc) and part.radius > 0 and part.start != part.end:
            pieces = _halves(part)
        else:
            return None
        for a, b, bulge in pieces:
            if last and math.dist(last[:2], a[:2]) > CLOSE * (math.dist(a[:2], b[:2]) or 1):
                return None
            corners.append((a, bulge))
            last = b
    if not corners:
        return None
    size = max(math.dist(corners[0][0][:2], point[:2]) for point in (last, *(point for point, _ in corners)))
    if not outline.closed or math.dist(last[:2], corners[0][0][:2]) > size * CLOSE:
        corners.append((last, 0))
    return corners


def _halves(arc):
    """An arc in parts that aren't more than half a circle, as their ends and bulges."""
    count = max(1, math.ceil(abs(arc.end - arc.start) / math.pi - 1e-9))
    turn = (arc.end - arc.start) / count
    points = [
        (arc.centre[0] + arc.radius * math.cos(angle), arc.centre[1] + arc.radius * math.sin(angle))
        for angle in (arc.start + number * turn for number in range(count + 1))
    ]
    return [(a, b, math.tan(turn / 4)) for a, b in itertools.pairwise(points)]


class _Writer:
    def __init__(self, original, new, before, source, same, kept):
        self.original = original
        self.new = new
        self.before = before
        self.source = source
        self.same = set(same)
        self.kept = kept
        self.size = drawing.UNITS[new.unit] / drawing.UNITS["in"]
        real = at_real_size(original)
        views = [view.scale for view in original.views.values()] if real is not original else []
        scales = views or [layer.scale for layer in original.layers.values() if layer.scale]
        self.scale = scales[0] if scales else None  # how many times smaller it is on paper
        used = [item.number for group in self.source.groups for item in group.items] if source else []
        used += [item.number for symbol in self.source.symbols or [] for item in symbol.items] if source else []
        self.last = max(used, default=0)

    def run(self):
        new, document = self.new, Document()
        if self.source:
            old = self.source
            document = Document(
                dict(old.numbered), dict(old.parts), [], old.palette, None, [], old.version, list(old.order)
            )
        else:
            settings, _ = _usual()
            document.parts = {raw.SETTINGS: settings, raw.REPORT: bytes(4)}
            document.palette = [(bytes((*rgb, 0)), b"") for rgb in new.palette[FIRST:]]
            document.order = [raw.SETTINGS, raw.LAYERS, raw.PALETTE, raw.ENTITIES, raw.REPORT]
        self.left, self.bottom, self.right, self.top = self.box()
        size, scale, corner = self.paper()
        self.spacing = self.setting(document, raw.SPACING)
        self.paper_scale = scale
        if not self.source or self.before.front != self.original.front or self.before.views != self.original.views:
            self.settings(document, size, scale, corner)
            self.spacing = self.setting(document, raw.SPACING)
        document.layers = self.layers()
        self.names = self.symbol_names()
        symbols = [self.symbol(symbol) for symbol in self.symbols()]
        document.symbols = symbols
        if symbols and raw.SYMBOLS not in document.order:
            document.order.insert(document.order.index(raw.PALETTE), raw.SYMBOLS)
        elif not symbols and raw.SYMBOLS in document.order:
            document.order.remove(raw.SYMBOLS)
        items = [found for item in new.objects for found in self.items(item)]
        others = [group for group in self.source.groups if group.name != MAIN] if self.source else []
        document.groups = [Group(MAIN, 0, items), *others]
        self.patch(document, raw.NEXT, self.last)
        empty = not items
        box = (0,) * 6 if empty else (self.left, self.bottom, 0, self.right, self.top, 0)
        document.numbered.pop(raw.PREVIEW, None)
        document.numbered[raw.EXTENT] = struct.pack("<6d2I", *box, empty, 0)
        return document.to_bytes()

    def setting(self, document, number):
        return document.settings()[number][1]

    def patch(self, document, number, *values):
        """Put another number, or several, in place of a setting."""
        place, old = document.settings()[number]
        form = "<i" if isinstance(old, int) else f"<{len(values)}d"
        data = bytearray(document.parts[raw.SETTINGS])
        struct.pack_into(form, data, place, *values)
        document.parts[raw.SETTINGS] = bytes(data)

    def settings(self, document, size, scale, corner):
        settings = document.settings()
        old = settings[raw.SCALE][1][0]
        for number in LENGTHS:
            if number in settings and old:
                self.patch(document, number, settings[number][1] * scale / old)
        page = (*corner, 0, *(place + length * scale for place, length in zip(corner, size, strict=True)), 0)
        self.patch(document, raw.PAGE, *page)
        if CORNER in settings:
            self.patch(document, CORNER, *(-place for place in corner))
        self.patch(document, ON_PAPER, 0, 0, 0, *size, 0)
        self.patch(document, raw.PAPER, *size)
        self.patch(document, raw.SCALE, scale, scale)
        self.patch(document, raw.INVERSE, 1 / scale)
        if tables.UNITS[settings[raw.SHOWN_UNIT][1] % len(tables.UNITS)] != self.new.unit:
            self.patch(document, raw.SHOWN_UNIT, tables.UNITS.index(self.new.unit))

    def box(self):
        """The left, bottom, right and top of the drawing in inches, more or less."""
        points = []
        for found in self.new.walk():
            some = extent.points_of(found.shape)
            points += [found.place.point(point) for point in some] if found.place else some
        if not points:
            return 0, 0, 0, 0
        xs, ys = ([point[axis] * self.size for point in points] for axis in (0, 1))
        return min(xs), min(ys), max(xs), max(ys)

    def paper(self):
        """The size of the sheet in inches, how many times smaller things are on it, and where its corner is."""
        original = self.original
        if original.front:
            inch = drawing.UNITS[original.front.unit] / drawing.UNITS["in"]
            size = tuple(length * inch for length in original.front.size)
            if at_real_size(original) is original:
                return size, 1, (0, 0)
            (view,) = original.views.values()
            size_of_unit = drawing.UNITS.get(original.unit, 1) / drawing.UNITS["in"]
            corner = tuple(
                -start * size_of_unit - place * inch * view.scale
                for start, place in zip(view.origin, view.corner, strict=True)
            )
            if all(1 / LARGEST < length < LARGEST for length in (*size, view.scale)):
                return size, view.scale, corner
        wide, high = self.right - self.left, self.top - self.bottom

        def fits(size, scale):
            return all(length <= (room - 2 * MARGIN) * scale for length, room in zip((wide, high), size, strict=True))

        size, scale = SHEETS[1], self.scale
        if scale:
            size = next((size for size in SHEETS if fits(size, scale)), None)
            size = size or tuple(math.ceil(length / scale) + 2 for length in (wide, high))
        else:
            scale = 1
            if not fits(size, 1):
                steps = (step * 10**power for power in range(30) for step in (1, 2, 5))
                scale = next(step for step in steps if fits(size, step))
            while 0 < max(wide, high) < scale and scale > 1 / LARGEST:
                scale /= 10
        middle = (self.left + self.right) / 2, (self.bottom + self.top) / 2
        return size, scale, tuple(place - length * scale / 2 for place, length in zip(middle, size, strict=True))

    def layers(self):
        """The layers, and their names by number. The first one that can be seen is the one that's drawn on."""
        found, self.on = [], {}
        old = {layer.name: layer for layer in self.source.layers} if self.source else {}
        were = self.before.layers if self.before else {}
        used = {layer.name for layer in self.new.layers.values()}
        for number, layer in self.new.layers.items():
            name = layer.name
            for more in itertools.count(number):
                if name:
                    break
                name = f"Layer {more}"
                name = "" if name in used else name
            used.add(name)
            self.on[number] = name.encode("cp1252", "replace")
            was = were.get(number)
            made = old.get(was.name.encode("cp1252", "replace")) if was else None
            made = replace(made, name=self.on[number]) if made else Layer(self.on[number], state=EDITABLE)
            if not was or was.colour != layer.colour:
                number = layer.colour.number or 0
                made.colour = number if number < MOST else int.from_bytes(bytes(layer.colour.rgb), "little")
            if not was or was.visible != layer.visible:
                made.state = EDITABLE if layer.visible else HIDDEN
            found.append(made)
        had = not self.source or any(layer.state == CURRENT for layer in self.source.layers)
        if had and not any(layer.state == CURRENT for layer in found):
            next((layer for layer in found if layer.state == EDITABLE), found[0]).state = CURRENT
        return found

    def symbol_names(self):
        names, used = {}, set()
        for symbol in self.new.symbols:
            plain = symbol.name.encode("cp1252", "replace").strip()[:NAME] or b"Symbol"
            name = plain
            for number in itertools.count(2):
                if name.lower() not in used:
                    break
                name = plain + b"-%d" % number
            used.add(name.lower())
            names[symbol.id] = name
        return names

    def symbols(self):
        """The symbols, with the ones that are inside others first."""
        known = {symbol.id: symbol for symbol in self.new.symbols}
        done, order = set(), []
        left = [(symbol, False) for symbol in reversed(self.new.symbols)]
        while left:
            symbol, ready = left.pop()
            if ready:
                order.append(symbol)
            elif symbol.id not in done:
                done.add(symbol.id)
                left.append((symbol, True))
                shapes = (shape for item in symbol.children for shape in item.shapes)
                inside = {shape.target for shape in shapes if isinstance(shape, Reference)}
                left += [(known[number], False) for number in sorted(inside) if number in known]
        return order

    def symbol(self, symbol):
        if symbol.id in self.same:
            return symbol.source
        name = self.names[symbol.id]
        items = [found for item in symbol.children for found in self.items(item, True)]
        black = tables.COLOURS[0][0].encode()
        look = Entity("", next(iter(self.on.values())), 0, black)
        if isinstance(symbol.source, Symbol):
            return replace(symbol.source, name=name, items=items)
        return Symbol(name, look, items)

    def items(self, item, inside=False):
        """The entities for an object that's been cut down to the shapes that there are."""
        first = next(iter(self.new.layers))
        if item.id in self.same:
            return [item.source if inside else replace(item.source, layer=self.on[item.layer])]
        found = []
        for shape in item.shapes:
            number = item.layer if shape.layer is None else shape.layer
            self.layer = number if inside else None  # what's in a symbol goes on the layer that the symbol is on
            number = first if number is None else number
            made = self.entities(shape)
            for entity in made:
                self.last += 1
                entity.layer, entity.number = self.on[number], self.last
            found += made
        return found

    def entities(self, shape):
        if isinstance(shape, Text):
            return self.text(shape)
        if isinstance(shape, Reference):
            return [self.insert(shape)]
        if isinstance(shape, Area):
            return self.area(shape)
        if isinstance(shape, Dimension):
            return [self.dimension(shape)]
        if isinstance(shape, Line) and len(shape.points) == 2 and not shape.pen.width:
            made = self.look(raw.LINE, shape.pen)
            made.geometry = b"".join(self.place(point) for point in shape.points) + bytes(16) + UP[16:] + bytes(16)
            return [made]
        return [self.edge(shape, self.look(raw.POLY, shape.pen), shape.pen.width)]

    def edge(self, shape, made, width=0):
        """A line or curve, for an entity that has its look already."""
        if isinstance(shape, Arc) and not width:
            start, end = sorted((shape.start, shape.end))
            made.geometry = self.place(shape.centre) + struct.pack("<d", shape.radius * self.size)
            made.kind = raw.CIRCLE
            if end - start < math.tau - 1e-9:
                made.kind = raw.ARC
                # The end is always the bigger one, even if that's more than a full turn.
                made.geometry += struct.pack("<2d", start % math.tau, start % math.tau + end - start)
            made.geometry += UP + bytes(8) + struct.pack("<I", 1)
            return made
        made.kind = raw.POLY
        closed, bulges = getattr(shape, "closed", False), None
        bits, points = CLOSED if closed else 0, None
        if isinstance(shape, Arc):
            shape = Outline([shape], shape.pen, abs(shape.end - shape.start) >= math.tau - 1e-9)
        if isinstance(shape, Outline):
            corners = _bulges(shape)
            points, bulges = [point for point, _ in corners], [bulge for _, bulge in corners]
            bits = CLOSED if shape.closed else 0
        elif isinstance(shape, (BSpline, Bezier)):
            bits, points = curve_points(shape)
        else:
            points = shape.points
        if width or bulges:
            bits |= WIDE
        kind = (bits & CLOSED) | {8: 2, 0x10: 4}.get(bits & 0x18, 0)
        found = [struct.pack("<4d", 0, 0, 1, 0), struct.pack("<4I", 1, bits, kind, len(points)), bytes(12), b"\xff" * 4]
        found += [self.place(point) for point in points]
        if bits & WIDE:
            across = width * self.size
            found += [struct.pack("<4d", across, across, bulge, 0) for bulge in bulges or [0] * len(points)]
        made.geometry = b"".join(found)
        return made

    def area(self, shape):
        """An area, and the line round it if that needs its own entity."""
        fill, pen, edge = shape.fill, shape.pen, shape.boundaries[0]
        if isinstance(edge, list):
            edge = Line(edge, pen, True)
        hatched = bool(fill.lines or fill.marks)
        apart = pen and (shape.open or hatched and self.new.rgb(pen.colour) != self.new.rgb(fill.colour))
        look = (
            pen
            if pen and not apart
            else replace(pen or Pen(), colour=fill.colour, dots=(), dashes=(), name="", weight=1)
        )
        if pen is None and hatched:
            self.new.note("fill-changed: A hatched area has a line round it, as it can't be without one")
        made = self.look(raw.POLY, look)
        if hatched:
            made.fill = raw.HATCH
            known = next((item for old, item in self.kept if _alike(old, fill)), None)
            if known:
                made.fill_name, made.pattern, made.pattern_number = known.fill_name, known.pattern, known.pattern_number
            else:
                name, spacing, angle = _hatch(fill)
                size = spacing / tables.INCH * self.paper_scale / self.spacing
                made.fill_name, made.pattern = name.encode(), (size, angle, 0, 0, 0)
                made.pattern_number = list(tables.HATCHES).index(name) + 1
        else:
            made.fill = raw.SOLID
            _, made.fill_name, made.fill_rgb = self.colour(fill.colour, True)
        found = [self.edge(edge, made)]
        if apart:
            if isinstance(edge, Line):
                edge = replace(edge, closed=not shape.open)
            found.append(self.edge(edge, self.look(raw.POLY, pen)))
        return found

    def place(self, point):
        return struct.pack("<3d", point[0] * self.size, point[1] * self.size, 0)

    def colour(self, colour, real=False):
        """The number, name and four bytes of a colour. What fills an area has to be a real one."""
        if colour.by == "symbol" and not real:
            return raw.BY_SYMBOL, b"", bytes(4)
        if colour.by and self.layer is None and not real:
            return raw.BY_LAYER, b"", bytes(4)
        if colour.by:
            layer = self.new.layers.get(self.layer if self.layer is not None else next(iter(self.new.layers)))
            colour = layer.colour
        rgb = tuple(self.new.rgb(colour) or tables.COLOURS[0][1])
        plain = [known for _, known in tables.COLOURS]
        if rgb in plain:
            number = plain.index(rgb)
            return number, tables.COLOURS[number][0].encode(), bytes((*rgb, 0))
        palette = self.new.palette
        number = min(range(min(len(palette), MOST)), key=lambda place: math.dist(palette[place], rgb))
        return number, b"RGB(%d,%d,%d)" % rgb, bytes((*rgb, 0))

    def look(self, kind, pen):
        """An entity with a pen's colour, width and style, but nothing else yet."""
        made = Entity(kind)
        made.colour, made.colour_name, made.rgb = self.colour(pen.colour)
        made.width = tables.WEIGHTS.index(pen.weight) if pen.weight in tables.WEIGHTS else 0
        if pen.dots:
            made.style_number, name = next(
                (at, name) for at, (name, dots) in enumerate(tables.STYLES) if dots == pen.dots
            )
            made.style, made.style_scale = name.encode(), 1.0
        elif any(pen.dashes):
            made.style_number, name, made.style_scale = self.style(pen.dashes)
            made.style = name.encode()
        return made

    def style(self, dashes):
        """The style in the program's library that's most like some dashes: its number, its name and how much bigger it is."""
        whole = sum(dashes)

        def apart(style):
            if len(style) != len(dashes):
                return 1 + abs(len(style) - len(dashes))
            return round(sum(abs(a / whole - b / sum(style)) for a, b in zip(dashes, style, strict=True)), 6)

        sizes = {name: whole * self.size / sum(style) for name, style in tables.LIBRARY.items()}
        name = min(tables.LIBRARY, key=lambda name: (apart(tables.LIBRARY[name]), abs(math.log(sizes[name]))))
        return len(tables.STYLES) + list(tables.LIBRARY).index(name), name, sizes[name]

    def insert(self, shape):
        place = shape.place
        (across, up), angle = place.scale, place.angle
        if place.mirrored:
            across, angle = -across, angle + math.pi
        made = Entity(raw.INSERT)
        made.colour, made.colour_name, made.rgb = self.colour(shape.colour)
        numbers = struct.pack("<4d", across, up, 1, angle % math.tau)
        made.geometry = self.place(place.origin) + numbers + UP + raw.text(self.names[shape.target])
        return made

    def text(self, shape):
        if not shape.text.strip() or not shape.height:
            return []
        lines = shape.text.split("\n")
        font = _font(shape.font, self.source)
        longest = max(tables.width(line, 1, font) for line in lines)
        letter = shape.length / longest if shape.length and longest else shape.width
        # The place in the file is where its last line is.
        down = (len(lines) - 1) * tables.LINE_SPACING * shape.height
        x, y = shape.position[:2]
        place = x + down * math.sin(shape.angle), y - down * math.cos(shape.angle)
        made = self.look(raw.TEXT, shape.pen)
        angle = shape.angle % math.tau
        made.geometry = b"".join(
            [
                self.place(place),
                struct.pack("<5d", letter * self.size, shape.height * self.size, angle, angle, 0),
                raw.text(font.encode("cp1252", "replace")),
                raw.text("\r\n".join(lines).encode("cp1252", "replace")),
                struct.pack("<I", tables.ALIGNS.index(shape.align)),
            ]
        )
        return [made]

    def dimension(self, shape):
        kind = shape.style.kind
        made = self.look(own.KIND.get(kind, own.STRAIGHT), shape.pen)
        made.codes = 0, kind
        made.geometry = own.geometry(shape, self.size)
        return made


def _font(name, source):
    """A font that Windows has, for one from another program."""
    if source and name:
        return name
    if "courier" in name.lower():
        return "Courier New"
    return "Times New Roman" if is_serif(name) or name.lower().endswith(" serif") else "Arial"


def _usual():
    """The settings of a new drawing, and its palette."""
    data = zlib.decompress(base64.b85decode("".join(_USUAL.split())))
    return data[:_SIZE], [tuple(rgb) for rgb in zip(*[iter(data[_SIZE:])] * 3, strict=True)]
