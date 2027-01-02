"""Every format that oldcad reads or writes. None of them is loaded until it's needed."""

from importlib import import_module

from oldcad.format import Format

# The first that says a file is its own gets to read it, so the ones that are surest come first.
FORMATS = {
    format.name: format
    for format in (
        Format("xcad", "X-CAD", "X-CAD 2D drawing or symbol", (".xdr", ".sym"), uses_others=True),
        Format("draftchoice", "DraftChoice", "DraftChoice drawing", (".dch", ".dcw", ".sym")),
        Format("minicad", "MiniCAD+", "MiniCAD+ 1.0 drawing", (".mcd",)),
        Format("clariscad", "Claris CAD", "Claris CAD 2 drawing", (".cad", ".cst")),
        Format("deltacad", "DeltaCad 2.4", "DeltaCad 2.4 drawing or symbols", (".dc", ".sym")),
        Format("powercadd", "Professional Power CADD", "Professional Power CADD drawing", (".dwg", ".prt", ".sym")),
        Format("protocad", "ProtoCAD 3D 2.0", "ProtoCAD 3D drawing", (".pcf",)),
        Format("macdraft", "MacDraft", "MacDraft 1.2 drawing", (".mdft",)),
        Format("allycad", "AllyCAD", "AllyCAD drawing", (".drg",), uses_others=True),
        Format("autosketch", "AutoSketch 5", "AutoSketch 5 drawing or template", (".skf", ".skt")),
        Format("felixcad", "FelixCAD", "FelixCAD drawing", (".flx",), sheets=True),
        Format("tigercad", "TigerCad", "TigerCad drawing", (".tgc",)),
        Format("megacad", "MegaCAD 1.5", "MegaCAD drawing or symbol", (".prt", ".mac")),
        Format("ocad", "OCAD 6", "OCAD map", (".ocd",)),
        Format("cadstd", "CadStd Lite", "CadStd drawing", (".cad",)),
        Format("cadkey", "CADKEY 7", "CADKEY part or pattern", (".prt", ".ptn")),
        Format("technobox", "Technobox CAD4", "Technobox CAD4 drawing", (".tcd", ".tcb")),
        Format("turbocad", "TurboCAD 4", "TurboCAD 4 drawing or template", (".tcw", ".tct")),
        Format("risccad", "RiscCAD", "RiscCAD drawing", (",020",)),
        Format("autosketch2", "AutoSketch 2.0", "AutoSketch 2.0 drawing", (",de9",)),
        Format("microcadam", "Micro CADAM", "Micro CADAM drawing", (".xxx",)),
        Format("drafix", "Drafix 1", "Drafix 1 drawing or symbol", (".dwg", ".sym")),
        Format("gem", "GEM metafile", "GEM metafile or Easy-Draw drawing", (".gem",)),
        Format(
            "magnificad", "MagnifiCAD 1.2", "MagnifiCAD 1.2 drawing or symbol", (".cd2", ".symbol"), uses_others=True
        ),
        Format("malzkassner", "Malz++Kassner CAD", "Malz++Kassner CAD drawing", (".t4g", ".t4l")),
        Format(
            "versacadmac",
            "VersaCAD",
            "VersaCAD 2.1 drawing, library or model for the Macintosh",
            (".vcad", ".vcadlib", ".3d"),
        ),
        Format("versacad", "VersaCAD Design 5.3", "VersaCAD drawing or library for DOS", (".2d", ".2dl")),
        Format("microcad", "MicroCAD 2.0", "MicroCAD 2.0 diagram", (".001",)),
        Format("justcad", "JustCad 4.00", "JustCad 4.00 drawing", (".jcd", ".jca", ".jch", ".jcm")),
        Format("keycad", "Key CAD Complete 6.0", "Key CAD Complete drawing", (".kcf", ".lib")),
        Format("homeplan", "Home Plan Pro 5", "Home Plan Pro 5 drawing", (".pln", ".clp"), uses_others=True),
        Format("homeplandos", "Home Plan 3.1", "Home Plan 3.1 plan", (".pln",)),
        Format("turbodraw", "TurboDraw", "TurboDraw (EZCAD) drawing", (".drw",)),
        Format("multicad", "MultiCAD 1.30", "MultiCAD drawing or block", (".mdf", ".blk"), uses_others=True),
        Format("minidraft", "MiniDraft 1.10", "MiniDraft drawing", (".dbd", ".blk")),
        Format("studentcad", "STudent-CAD2 3.5", "STudent-CAD2 drawing", (".zei",)),
        Format("cadprofessional", "CAD project 1.3", "CAD project drawing", (".cad",)),
        Format("stcad", "ST CAD 1.2 (Kidron)", "ST CAD drawing by Yaron Kidron's program", (".cad",)),
        Format("beckercad", "BeckerCAD US-1.29", "BeckerCAD drawing or symbol", (".cad", ".sym"), writes=(".cad",)),
        Format(
            "campus",
            "Campus CAD 1.2",
            "Campus CAD, Campus Draft or Technobox Drafter drawing",
            (".cad", ".dra", ".tdr", ".tpl", ".plt", ".sym", ".tsy"),
            versions=("cad", "dra", "tdr"),
        ),
        Format(
            "dynacadd",
            "DynaCADD 2",
            "DynaCADD drawing, part, figure or exchange file",
            (".def", ".dpt", ".prt", ".fig", ".dwg"),
            versions=("def", "dpt", "prt", "fig"),
            uses_others=True,
            sheets=True,
        ),
        Format("cad3d", "CAD-3D 1.0", "CAD-3D model", (".3d", ".ani"), writes=(".3d",)),
        Format(
            "stcadkrutz", "ST-CAD 1.63 (Krutz)", "ST-CAD drawing by Matthias Krutz's program", (".dvg", ".ptp", ".sym")
        ),
        Format("anim8or", "Anim8or 0.9", "Anim8or 0.9 model", (".an8",), uses_others=True),
        Format(
            "metasequoia", "Metasequoia LE 2.1", "Metasequoia model or materials", (".mqo", ".mqm"), uses_others=True
        ),
        Format("bcad", "bCAD 1.00", "bCAD drawing", (".bdf", ".mcr")),
        Format("cycas", "CYCAS 2", "CYCAS drawing", ("",)),
        Format("cycasamiga", "CYCAS 1.78", "CYCAS 1.78 drawing, symbol or part", (".cyc", ".sym", ".part")),
        Format(
            "maxoncad",
            "MaxonCAD 2.5",
            "MaxonCAD drawing or symbol library",
            (".mcdraw", ".mclib"),
            writes=(".mcdraw",),
            uses_others=True,
        ),
        Format("aegisdraw", "Aegis Draw Plus 2", "Aegis Draw drawing or part", ("", ".part"), writes=("",)),
        Format("solvespace", "SolveSpace 2.0", "SolveSpace sketch", (".slvs",)),
        Format("thinking2d", "Thinking2D 3.0", "Thinking2D 3.0 drawing", (".2d",)),
        Format("northcad", "NorthCAD-3D", "NorthCAD-3D drawing", (".n3d",)),
        Format("mcad", "mCAD 1.2.5", "mCAD 1.2.5 drawing", (".cad",)),
        Format("jwcad", "Jw_cad 2", "Jw_cad drawing or figure", (".jwc", ".jwk")),
        Format(
            "gfadraft",
            "GFA-Draft plus 3.13",
            "GFA-Draft or GFA-Draft plus drawing or symbol",
            (".000", *(f".{number:03}" for number in range(1, 10)), ".sym", ""),
            versions=("3.13", "1.5", "2.0"),
            uses_others=True,
        ),
        Format(
            "jil2d",
            "JIL2D 1b",
            "JIL2D drawing, figure, font or library",
            (".dwg", ".fig", ".lib", ".fnt"),
            uses_others=True,
        ),
        Format("mtcad", "MTcad 2.22", "MTcad drawing or part", (".dra", ".par"), uses_others=True),
        Format("visualcadd", "Visual CADD", "Visual CADD drawing or symbol", (".vcd", ".vcs")),
        Format("winrail", "WinRail 5.0", "WinRail 5.0 track plan", (".ral",)),
        Format("cadintosh", "CADintosh", "CADintosh drawing", (".cad", ".bib")),
        Format(
            "fastcad",
            "FastCAD 32",
            "FastCAD 32 drawing or symbol catalogue",
            (".fcw", ".fsc", ".fct"),
            uses_others=True,
            sheets=True,
        ),
        Format("easycad", "EasyCAD", "EasyCAD for Windows drawing", (".ecw",)),
        Format("designcad", "DesignCAD", "DesignCAD drawing", (".dc3", ".dc2", ".dcd", ".dc"), versions=("dc3", "dc2")),
        Format("designworkshop", "DesignWorkshop 1.8", "DesignWorkshop model", (".dw",)),
        Format("radcad", "Rad CAD 1.01", "Rad CAD 1.01 drawing", (".cad",)),
        Format("firstcadd", "First CADD 1.0", "First CADD 1.0 drawing, component or font", (".dwg", ".cmp", ".fnt")),
        Format("genericcadd", "Generic CADD 6", "Generic CADD drawing, component or font", (".gcd", ".cmp", ".fnt")),
        Format("caddraw", "CAD/DRAW 1", "CAD/DRAW drawing", (".mpg", ".tvl"), uses_others=True),
        Format("floorplan3d", "FloorPlan 3D", "FloorPlan 3D plan", (".bmf",)),
        Format("floorplanplus", "FloorPlan Plus 2.0", "FloorPlan Plus 2.0 drawing", (".fp2",)),
        Format("landscape", "3D Landscape 1.0", "3D Landscape 1.0 garden", (".lnd",)),
        Format("landdesigner", "Sierra LandDesigner 3D 7.0", "Sierra LandDesigner 3D garden", (".3dl",)),
        Format("cadvantage", "CAD Vantage 1.00", "CAD Vantage 1.00 drawing", (".dwg",)),
        Format("pcdraftcad", "PC-Draft-CAD 3.06g", "PC-Draft-CAD drawing or library", (".dwg", ".lib", ".cav")),
        Format("desi", "DESI-III 6.03", "DESI-III drawing", (".din", ".bin"), pillow="DESI3"),
        Format("arcade", "ARCADE 1.2", "ARCADE layer, drawing or symbols", (".bid", ".zng", ".smd"), uses_others=True),
        Format("supercad", "SuperCAD", "SuperCAD drawing, layer or symbols", (".zng", ".bid", ".smd")),
        Format("mastercad", "Master CAD 1.00", "Master CAD 1.00 model", (".obj", ".prf")),
        Format("tsquare", "T-Square 2.3", "T-Square drawing or symbol", (".drw", ".seg"), uses_others=True),
        Format("sunsetcad", "SunsetCAD 1.00", "SunsetCAD 1.00 drawing", (".ssd",)),
        Format("arcon", "ArCon+ 5", "ArCon+ 5 project", (".acp",)),
        Format("zpcad", "ZPCAD 1.00", "ZPCAD drawing", (".zng",)),
        Format("easymodel", "Easymodel 2.1", "Easymodel 2.1 model", (".emd", ".obq"), uses_others=True),
        Format(
            "cobra",
            "3D Studio (Cobra Soft)",
            "3D Studio (Cobra Soft, Amstrad CPC) object",
            (".obj", ".ani"),
            pillow="COBRA3DSTUDIO",
        ),
        Format("cadgem", "CAD GEM", "CAD GEM drawing", (".seq",)),
        Format("cadm", "CAD-M", "CAD-M drawing", (".seq",)),
        Format("gigacad", "Giga-CAD 1.0", "Giga-CAD 1.0 object", (".seq",)),
        Format(
            "epanet",
            "EPANET 2",
            "EPANET 2 map of water pipes",
            (".net", ".inp", ".map"),
            writes=(".net", ".inp", ".map"),
            versions=("net", "inp", "map"),
            uses_others=True,
        ),
        Format("xtrkcad", "XTrkCad 1.1.2", "XTrkCad 1.1.2 track plan", (".xtc", ".xti", ".xtp")),
        Format(
            "homearchitect", "3D Home Architect", "3D Home Architect plan", (".pl1", ".pl0", ".pl2", ".pl3", ".pl4")
        ),
        Format("tcady", "T-CAD-Y", "T-CAD-Y sheet", (".tex", ".pex", ".pol", ".mat"), versions=("sheet", "part")),
        Format(
            "sailcut",
            "Sailcut CAD 1.2",
            "Sailcut CAD sail, panels or rig",
            (".sail3d", ".sailrig", ".saildef", ".sp4", ".txt"),
            writes=(".sail3d", ".sailrig"),
            versions=("sail3d", "sailrig"),
        ),
        Format("quikgrid", "QuikGrid 3.1 and 5.4", "QuikGrid surface", (".qg", ".grd")),
        Format(
            "homebuilders", "Home Builders CAD 2.0", "Home Builders CAD project", (".coordinates",), uses_others=True
        ),
        Format(
            "dxf", "DXF", "Drawing exchange file", (".dxf",), versions=("r12", "2007"), uses_others=True, sheets=True
        ),
        Format("svg", "SVG", "SVG picture", (".svg",), reads=False, shows=True),
        Format(
            "gltf",
            "glTF",
            "glTF 3D model",
            (".glb", ".gltf"),
            writes=(".glb", ".gltf"),
            versions=("glb", "gltf"),
            reads=False,
            sheets=True,
        ),
    )
}
# Each of these belongs to many programs, whose files have nothing else in common.
SHARED_EXTENSIONS = (".cad", ".drw", ".dwg", ".mpg", ".obj", ".pln")


def __getattr__(name):
    """A format's own module, such as `oldcad.formats.dxf`, which is loaded when somebody asks for it."""
    if name in FORMATS:
        return import_module(f"{__name__}.{name}")
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
