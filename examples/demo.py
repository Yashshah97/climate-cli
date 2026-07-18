"""Demo for Climate Command-Line Tool."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import climate_cli

print("Climate Command-Line Tool", "v" + climate_cli.__version__)
print("modules:", [m for m in dir(climate_cli) if not m.startswith('_')])
