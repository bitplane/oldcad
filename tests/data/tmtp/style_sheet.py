# style_sheet.py - one line in each line style, plus a text block and a few line-end markers
from tmtpl.constants import *
from tmtpl.pattern import *
from tmtpl.document import *
from pysvg.shape import path


class PatternDesign():

    def __init__(self):
        self.styledefs = {}
        self.markerdefs = {}

    def pattern(self):
        doc = setupPattern(self, self.cd, '36" wide carriage plotter',
                           'Example Studio', 'Example Designer', 'Style Sheet', '2')
        layout = Pattern('layout')
        doc.add(layout)
        layout.styledefs.update(self.styledefs)
        layout.markerdefs.update(self.markerdefs)
        piece = PatternPiece('pattern', 'sheet', letter='S')
        layout.add(piece)

        styles = ['default', 'cuttingline_style', 'seamline_style', 'dartline_style',
                  'foldline_style', 'hemline_style', 'markingline_style', 'placement_style',
                  'buttonhole_style', 'line_style', 'gridline_style', 'reference_path_style',
                  'grainline_style']
        y = 1 * CM
        for n, style in enumerate(styles):
            p = path()
            addToPath(p, 'M', pPoint(0, y), 'L', pPoint(15 * CM, y))
            piece.add(Path('pattern', 'row%02d' % n, style, p, style))
            piece.add(TextBlock('pattern', 'name%02d' % n, '', 16 * CM, y, [style]))
            y = y + 1.5 * CM

        for n, marker in enumerate(['Arrow2M', 'DotM', 'SquareM', 'DiamondM', 'StopM']):
            p = path()
            addToPath(p, 'M', pPoint(0, y), 'L', pPoint(7 * CM, y), 'L', pPoint(15 * CM, y))
            line = Path('pattern', 'mark%d' % n, marker, p, 'seamline_style')
            piece.add(line)
            line.setMarker(marker, start=True, end=True, mid=False)
            piece.add(TextBlock('pattern', 'mname%d' % n, '', 16 * CM, y, [marker]))
            y = y + 1.5 * CM

        piece.label_x = 0
        piece.label_y = y + 1 * CM
        doc.draw()
