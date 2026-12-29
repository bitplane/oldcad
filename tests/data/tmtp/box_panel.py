# box_panel.py - a small tmtp design: one panel with a dart, a curved hem and a notch.
# Measurements used: hip_circumference, length, dart_width, dart_length
from tmtpl.constants import *
from tmtpl.pattern import *
from tmtpl.document import *
from pysvg.shape import path


class PatternDesign():

    def __init__(self):
        self.styledefs = {}      # mkpattern fills these two in
        self.markerdefs = {}

    def pattern(self):
        cd = self.cd             # the measurements, already in drawing units

        # title block and test grid (group 'notes'), 5 cm border
        doc = setupPattern(self, cd, '36" wide carriage plotter',
                           'Example Studio', 'Example Designer', 'Box Panel', '1')
        layout = Pattern('layout')
        doc.add(layout)
        # both lines are needed before anything is drawn
        layout.styledefs.update(self.styledefs)
        layout.markerdefs.update(self.markerdefs)

        piece = PatternPiece('pattern', 'panel', letter='A', fabric=2)
        layout.add(piece)

        width = cd.hip_circumference / 4
        length = cd.length

        # corner points (shown in the 'reference' group)
        a = rPoint(piece, 'a', 0, 0)
        b = rPoint(piece, 'b', width, 0)
        c = rPoint(piece, 'c', width, length)
        d = rPoint(piece, 'd', 0, length)

        # notch: a small V pointing out of the right side, half way down
        n1 = rPoint(piece, 'n1', width, length / 2 - 0.5 * CM)
        n2 = rPoint(piece, 'n2', width + 0.5 * CM, length / 2)
        n3 = rPoint(piece, 'n3', width, length / 2 + 0.5 * CM)

        # control points for the curved hem
        c1 = cPoint(piece, 'c1', width * 2 / 3, length + 4 * CM)
        c2 = cPoint(piece, 'c2', width / 3, length + 4 * CM)

        outline = path()
        addToPath(outline, 'M', a, 'L', b, 'L', n1, 'L', n2, 'L', n3, 'L', c,
                  'C', c1, c2, d, 'L', a)
        addCuttingLine(piece, outline)

        # dart in the top edge
        left = rPoint(piece, 'dart_left', width / 2 - cd.dart_width / 2, 0)
        apex = rPoint(piece, 'dart_apex', width / 2, cd.dart_length)
        right = rPoint(piece, 'dart_right', width / 2 + cd.dart_width / 2, 0)
        dart = path()
        addToPath(dart, 'M', left, 'L', apex, 'L', right)
        addDartLine(piece, dart)

        # grain line with arrow heads
        addGrainLine(piece, pPoint(width / 4, length / 4),
                     pPoint(width / 4, length * 3 / 4))

        # where the piece's label text starts
        piece.label_x = width / 3
        piece.label_y = length * 2 / 3

        doc.draw()
