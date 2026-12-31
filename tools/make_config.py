import json
from pathlib import Path
base = Path("aero_modeling")
files = {}
for ork in sorted(base.glob("*/*.ork")):
    ras = sorted(p for p in ork.parent.iterdir() if p.suffix.lower() == ".cdx1")
    files[ork.relative_to(base).as_posix()] = {"rasaero": ras[0].relative_to(base).as_posix()} if ras else {}
(base / "sim_config.json").write_text(json.dumps({"units": "imperial", "stability_units": "cal",
    "deterministic_wind": True, "seed": 1, "files": files}, indent=2))
