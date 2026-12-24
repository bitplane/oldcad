"""Pillow is an optional extra, so nothing but oldcad.pillow may need it."""

import pkgutil
import subprocess
import sys

import oldcad

NO_PILLOW = "import sys; sys.modules['PIL'] = None; "


def test_every_other_module_imports_without_pillow():
    names = [module.name for module in pkgutil.walk_packages(oldcad.__path__, "oldcad.")]
    names = ["oldcad", *(name for name in names if name != "oldcad.pillow")]

    subprocess.run([sys.executable, "-c", NO_PILLOW + "import " + ", ".join(names)], check=True)
