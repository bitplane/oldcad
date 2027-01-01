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


def looks(colour):
    """How a material shines, after its name."""
    return struct.pack("<3I", 1, 100, 0) + bytes(level // 2 for level in colour) + bytes(colour) + bytes(5)


def empty():
    """A plan with two storeys and nothing on them."""
    return Document.parse(HEAD + zlib.compress(zlib.decompress(base64.b85decode(EMPTY))))
