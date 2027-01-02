"""The letters of programs that draw them with lines or dots. Each goes into `lettering.KNOWN` by its name."""

# Where each font is, so that it's only loaded when a text has it.
PLACES = {
    name: place
    for place, names in {
        "oldcad.formats.arcade.letters": ("ARCADE",),
        "oldcad.shared.fonts.autosketch": (
            "AutoSketch txt",
            "AutoSketch monotxt",
            "AutoSketch romans",
            "AutoSketch romanc",
            "AutoSketch italicc",
            "AutoSketch scriptc",
        ),
        "oldcad.shared.fonts.caddraw": ("CAD/DRAW",),
        "oldcad.shared.fonts.atari": (
            "Atari 6x6",
            "Atari 8x8",
            "Atari 8x16",
        ),
        "oldcad.shared.fonts.risccad": (
            "RiscCAD",
            "RiscCAD with a plain zero",
        ),
        "oldcad.formats.aegisdraw.letters": ("Aegis Draw",),
        "oldcad.formats.bcad.letters": ("bCAD",),
        "oldcad.formats.beckercad.letters": tuple(
            f"BeckerCAD {name}{kind}"
            for name in ("Standard", "Antiqua", "Draft", "Script", "Greek")
            for kind in ("", " Proportional")
        ),
        "oldcad.formats.campus.letters": ("Campus CAD",),
        "oldcad.formats.gfadraft.letters": ("GFA-Draft", "GFA-Draft plus 3"),
        "oldcad.formats.jil2d.letters": ("JIL2D",),
        "oldcad.formats.cycas.letters": ("RundProp",),
        "oldcad.formats.cadstd.letters": ("CadStd", "CadStd with slashed zeros"),
        "oldcad.formats.cadkey.letters": ("CADKEY BOX", "CADKEY BOLD"),
        "oldcad.formats.cycas.fonts": ("Simpel", "Freihand", "Rund", "SimpelProp", "Outline"),
        "oldcad.formats.desi.letters": ("DESI-III",),
        "oldcad.formats.dynacadd.letters": ("DynaCADD", "DynaCADD proportional"),
        "oldcad.shared.fonts.mcad": ("mCAD",),
        "oldcad.formats.genericcadd.letters": ("Generic CADD ENGINEER", "Generic CADD ENGINEER monospaced"),
        "oldcad.formats.homebuilders.letters": ("Topaz 8",),
        "oldcad.formats.homeplandos.letters": ("Home Plan",),
        "oldcad.formats.keycad.letters": ("Key CAD Complete",),
        "oldcad.formats.microcad.letters": (
            "5x7",
            "8x14",
        ),
        "oldcad.formats.maxoncad.letters": (
            "MaxonCAD Standard",
            "MaxonCAD Standard Proportional",
            "MaxonCAD Complex",
        ),
        "oldcad.formats.megacad.letters": tuple(f"tfont{number}.vft" for number in range(1, 11)),
        "oldcad.formats.multicad.letters": (
            "MultiCAD Line",
            "MultiCAD CADja",
            "MultiCAD Filled",
            "MultiCAD Filled, inside",
            "MultiCAD Stencil",
            "Atari",
        ),
        "oldcad.formats.minidraft.letters": (
            "MiniDraft Filled",
            "MiniDraft Line",
            "MiniDraft Filled, inside",
        ),
        "oldcad.formats.pcdraftcad.letters": ("PC-Draft-CAD SIMPLEX",),
        "oldcad.formats.protocad.letters": ("ProtoCAD 3D",),
        "oldcad.formats.tsquare.letters": (
            "T-Square 1",
            "T-Square 2",
            "T-Square 3",
        ),
        "oldcad.formats.turbodraw.letters": (
            "TurboDraw regular",
            "TurboDraw small",
            "TurboDraw large",
        ),
        "oldcad.formats.versacad.letters": (
            "VersaCAD Block",
            "VersaCAD Slant",
        ),
        "oldcad.formats.versacadmac.letters": (
            "VersaCAD Stick",
            "VersaCAD Round",
        ),
        "oldcad.formats.zpcad.letters": (
            "ZPCAD Isonorm",
            "ZPCAD Roman",
            "ZPCAD Gothic",
            "ZPCAD Math",
            "ZPCAD Greek",
        ),
    }.items()
    for name in names
}
