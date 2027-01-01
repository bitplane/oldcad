"""The start of every new plan, and of the things that the writer adds to one."""

import base64
import struct
import zlib

from oldcad.formats.floorplan3d.document import SHAPES, Document

VERSION = b'FloorPlan3D (cr: "7.0.289"; mod: "7.0.289") '
HEAD = struct.pack("<2I", 8, len(VERSION)) + VERSION + struct.pack("<2I", 1, 0)
# Two storeys, how each of them and the model are looked at, and a type of wall.
EMPTY = (
    b"c-muRfB+64cFHMDRS3?mWCF5TfS3)4*`aJ!AZ7$Y6(~&|2sI311qApxFwg~j*pJ4yCrVq#;R7f%Lfip`Mgk2jdIzDjBg~IHK+?S^zcepJAuT"
    b"6AzX+z51sWBj!A`Sa4^B<aM-O&>Am)JvH#0bNXd3h|a-;=6%-^5_W-HY5ys+Q}A`2yj@Wh-Pay@6jjzfZx5sxk=Xi3LLwLs<sV$Zyi)S^s83"
    b"S)SDehr*WJ*&8Y*tG)9s(n+_85pT*6&o~<I3*URCgmp<rNAVXG&q3+kos1I6lLb3NYKuz@Wjl#;^h1iI#}hLk(gPeP?VUNgT*QqJO-Qr0iIx"
    b"oG%(O~fMp{HKk@*ScHrSaSjY~|Zm_g~tI~m(z1ZOeUs5{Pf%y(FK1e?|lKu>+*##VkN($Y4<kA)Fq`ajLxXkB7GyeqC{0khAge`?;KB%Y&&M"
    b"Zk)@X1e3EXmBzgJ>23OR{pp3=@Gn44(h7<<MyV(vsrLl+;*sNq96IxqASGMu<BQ5O+WmKY%XIN@hBG&50Vltk7ft3nnh8IwMe8vx*5Q%1<v!"
    b"%vEs9%t<X)(5SF5(~R--4fc$21I153PGX*dv5P{Pd5lwHa&~C}*d#{kl};cKTw0Wtn4F3bIC0_x4GKc6R{j6~pGH<;f(FzY1rp(J9bhy@-j;"
    b"=C7;yUZOA?5%eB$J=Z1xd_4YT47bb@jjGbAb6K%)}`K-nG^dZ2cS1Bub>lAm0fo0?Zr90N@J1*Ii=Nx21#NEM_W#Jvvna2fy$iSN+"
)

PLACED, OWN = (6, 0), (0xFFFF, 73)  # something that was put down, and a type with shapes from a file
PLACED_HEAD = struct.pack("<4IB8xB", 6, 1, 0, 0, 1, 1)
TYPE_HEAD = b"\0\xff\xffI"
TYPE_SIZES = struct.pack("<I21xBB11x", 0x730, 1, 1) + bytes(20)  # the last of which would be words about it
SHAPE_HEAD = SHAPES + struct.pack("<IHHIII", 2, *OWN, 0, 2, 0)
MATERIAL_HEAD = struct.pack("<2I70x", 6, 1)

PIECE = (3, 1)  # of a wall, between two places where others meet it
HINGED, SASHED = (1, 19), (1, 18)  # a door, and a window
FRAME = 38  # millimetres across the one of a door
WALL_HEAD, FITTING_HEAD = b"\1\1\0\1", b"\1\1\0\x13"
RAIL, RAIL_OUT = 3 * 25.4, 12.7  # of the parts along a wall, which the program only shows if they're asked for
# The sizes of what we made in the program ourselves, without the last ones of a wall, which are where its two sides are.
PIECE_HEAD = bytes([10]) + bytes(51) + struct.pack("<4d", *[RAIL, RAIL_OUT] * 2)
WALL = struct.pack("<I24x2d2I", 4, RAIL, RAIL_OUT, 1, 2)
DOOR = bytes.fromhex(
    "020000000f00000001000000010000000100000000000000000000000000000000000000030000000000000000208c4000000000"
    "0004a040666666666666594000000000000043400000000000a07940000000000000394066666666666669406666666666665940"
    "66666666666659400000000000dc91400000000000c05f40cccccccccc0c534002000000020000000000000000c0724000000000"
    "000059400000000000003e400000000000003e400000000000805140000000000000244003000000020000000000000000000000"
    "00000000000000000000000000003e400000000000003e4000000000008051400000000000002440030000000200000000000000"
    "0000000000000000000000000000000000003e400000000000003e40000000000080514000000000000024400300000002000000"
)
WINDOW = bytes.fromhex(
    "020000004e4e000000000000000000d08740cccccccccc0c9340cdcccccccc0c43406666666666665940cdcccccccc0c4340cdcc"
    "cccccc0c5340cdcccccccc0c43400000000000000000000000000000000066666666666619406666666666662940010000000200"
    "00000300000002000000"
)


def looks(colour):
    """How a material shines, after its name."""
    return struct.pack("<3I", 1, 100, 0) + bytes(level // 2 for level in colour) + bytes(colour) + bytes(5)


def empty():
    """A plan with two storeys and nothing on them."""
    return Document.parse(HEAD + zlib.compress(zlib.decompress(base64.b85decode(EMPTY))))
