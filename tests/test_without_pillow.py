"""Pillow is an optional extra, so only the modules that make pictures may need it."""

import pkgutil
import subprocess
import sys

import oldcad

PICTURES = {"oldcad.pillow", "oldcad.shared.pictures", "oldcad.shared.raster"}
NO_PILLOW = "import sys; sys.modules['PIL'] = None; "


def test_every_other_module_imports_without_pillow():
    names = [module.name for module in pkgutil.walk_packages(oldcad.__path__, "oldcad.")]
    names = ["oldcad", *(name for name in names if name not in PICTURES)]

    subprocess.run([sys.executable, "-c", NO_PILLOW + "import " + ", ".join(names)], check=True)
