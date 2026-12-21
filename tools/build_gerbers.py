#!/usr/bin/env python3
"""Regenerate the JLCPCB Gerbers and drill files in RMFloppyEmulator/jlcpcb/, and their zip.

Writes the same files, with the same names and settings, as the JLCPCB Tools plugin did:
  jlcpcb/gerber/RMFloppyEmulator-{CuTop,CuBottom,MaskTop,...}.gbr, -PTH.drl, -NPTH.drl and their PDF drill maps
  jlcpcb/production_files/GERBER-RMFloppyEmulator.zip   (what you upload to JLCPCB)
Gerber X2 with netlist attributes, 4.6 mm; Excellon in inches, decimal, PTH and NPTH in separate files.
Zones are refilled first if they are out of date.

A file whose only change is its creation date is left alone, so an unchanged board gives no diff.
The plugin's BOM and CPL files (for JLCPCB assembly) are not touched.

Usage:  python tools/build_gerbers.py      (needs KiCad 10's kicad-cli; see build_hardware_pdf.py)
"""
import re, sys, tempfile, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_hardware_pdf import kicad_cli, run, PCB, PROJ  # noqa: E402

NAME = PCB.stem
GERBER_DIR = PROJ / "jlcpcb" / "gerber"
ZIP = PROJ / "jlcpcb" / "production_files" / f"GERBER-{NAME}.zip"
LAYERS = {  # KiCad layer: the plugin's file name
    "F.Cu": "CuTop", "B.Cu": "CuBottom", "F.Paste": "PasteTop", "B.Paste": "PasteBottom",
    "F.Silkscreen": "SilkTop", "B.Silkscreen": "SilkBottom", "F.Mask": "MaskTop", "B.Mask": "MaskBottom",
    "Edge.Cuts": "EdgeCuts",
}
# lines that only carry the date, or the KiCad build that wrote the file
VOLATILE = re.compile(rb"CreationDate|^G04 Created by KiCad|^; DRILL file KiCad|GenerationSoftware|"
                      rb"^%TF\.ProjectId|/CreationDate|/ModDate|/ID \[|/Producer|/Creator")


def same(a: Path, b: Path):
    if not b.exists():
        return False
    if a.suffix == ".pdf":   # drill maps: PDF streams are compressed, so compare the drawn content
        import pymupdf as fitz  # optional: without it, the maps are always replaced
        da, db = fitz.open(a), fitz.open(b)
        return len(da) == len(db) and all(pa.get_text() == pb.get_text() and
                                          pa.get_drawings() == pb.get_drawings() for pa, pb in zip(da, db))
    strip = lambda p: [l for l in p.read_bytes().replace(b"\r\n", b"\n").split(b"\n") if not VOLATILE.search(l)]
    return strip(a) == strip(b)


def main():
    cli = kicad_cli()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        run(cli, "pcb", "export", "gerbers", "--check-zones", "--no-protel-ext", "--precision", "6",
            "--layers", ",".join(LAYERS), "--output", work, PCB)
        run(cli, "pcb", "export", "drill", "--format", "excellon", "--excellon-units", "in",
            "--excellon-zeros-format", "decimal", "--excellon-oval-format", "alternate", "--excellon-separate-th",
            "--drill-origin", "absolute", "--generate-map", "--map-format", "pdf", "--output", f"{work}/", PCB)

        new = {}
        for layer, short in LAYERS.items():
            new[f"{NAME}-{short}.gbr"] = work / f"{NAME}-{layer.replace('.', '_')}.gbr"
        for kind in ("PTH", "NPTH"):
            new[f"{NAME}-{kind}.drl"] = work / f"{NAME}-{kind}.drl"
            new[f"{NAME}-{kind}-drl_map.pdf"] = work / f"{NAME}-{kind}-drl_map.pdf"
        missing = [str(p) for p in new.values() if not p.exists()]
        if missing:
            sys.exit("kicad-cli didn't write: " + ", ".join(missing))

        GERBER_DIR.mkdir(parents=True, exist_ok=True)
        changed = []
        for name, src in new.items():
            try:
                keep = same(src, GERBER_DIR / name)
            except ImportError:
                keep = False
            if not keep:
                data = src.read_bytes()
                if src.suffix != ".pdf":  # LF everywhere, so a Windows build matches the CI's
                    data = data.replace(b"\r\n", b"\n")
                (GERBER_DIR / name).write_bytes(data)
                changed.append(name)
        for stale in set(p.name for p in GERBER_DIR.iterdir()) - set(new):
            print(f"Note: {stale} is in {GERBER_DIR.name}/ but isn't generated any more")

    if changed or not ZIP.exists():
        ZIP.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
            for name in sorted(new):
                z.write(GERBER_DIR / name, name)
        print(f"Updated {len(changed)} file(s): {', '.join(changed)}; rebuilt {ZIP.name}")
    else:
        print("Gerbers unchanged apart from their dates; left as they are")


if __name__ == "__main__":
    main()
