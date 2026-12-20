#!/usr/bin/env python3
"""Build RMFloppyEmulator-hardware.pdf: cover, schematic, PCB (silkscreen and fab), BOM and build guide.

Needs:
  * KiCad 10's kicad-cli (on PATH, in KICAD_CLI, or in the usual Windows install folder)
  * Chrome, Chromium or Edge for the HTML pages (on PATH, or in BROWSER)
  * Python packages: markdown, pypdf   (pip install -r tools/requirements.txt)

Usage:  python tools/build_hardware_pdf.py [-o RMFloppyEmulator-hardware.pdf]
Runs locally and in the GitHub Actions workflow (.github/workflows/hardware-pdf.yml).
"""
import argparse, datetime, glob, html, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
PROJ = ROOT / "RMFloppyEmulator"
SCH = PROJ / "RMFloppyEmulator.kicad_sch"
PCB = PROJ / "RMFloppyEmulator.kicad_pcb"
BOM = ROOT / "BOM.md"
REPO_URL = "https://github.com/drdpj/RMFloppyEmulator-Hardware"
TITLE = "RMFloppyEmulator hardware: schematic, PCB, BOM and build guide"
AUTHOR = "Daniel Jameson"


def find_tool(env, names, extra=()):
    if os.environ.get(env):
        return os.environ[env]
    for n in names:
        if shutil.which(n):
            return shutil.which(n)
    for pattern in extra:
        hits = sorted(glob.glob(pattern), reverse=True)  # newest version first
        if hits:
            return hits[0]
    sys.exit(f"Can't find {names[0]}: put it on PATH or set {env}")


def kicad_cli():
    return find_tool("KICAD_CLI", ["kicad-cli"], [r"C:\Program Files\KiCad\1*\bin\kicad-cli.exe",
                                                  "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"])


def browser():
    return find_tool("BROWSER", ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"],
                     [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                      r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                      "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"])


def run(*cmd):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], check=True)


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


CSS = """
@page { size: A4; margin: 18mm 17mm 18mm 17mm; }
* { box-sizing: border-box; }
body { font-family: "Segoe UI", "Noto Sans", "DejaVu Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.5;
       color: #1d1d1f; margin: 0; }
h1 { color: #0b3d5c; font-size: 20pt; margin: 0 0 6pt; }
h2 { color: #0b3d5c; font-size: 14pt; margin: 18pt 0 8pt; padding-bottom: 3pt; border-bottom: 1px solid #9fb3c2;
     break-after: avoid; }
h3 { color: #0b3d5c; font-size: 11.5pt; margin: 14pt 0 6pt; break-after: avoid; }
p { margin: 0 0 8pt; }
code { font-family: Consolas, "DejaVu Sans Mono", monospace; font-size: 8.5pt; background: #eef1f4;
       padding: 1px 3px; border-radius: 2px; }
a { color: #0b3d5c; text-decoration: none; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 9pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: #0b3d5c; color: #fff; text-align: left; font-weight: 700; padding: 5pt 6pt; }
td { padding: 5pt 6pt; border-bottom: 1px solid #d5dde3; vertical-align: top; }
ol, ul { margin: 0 0 8pt; padding-left: 20pt; }
li { margin-bottom: 4pt; }
img { max-width: 100%; display: block; margin: 8pt auto; }
.cover { padding-top: 120pt; }
.cover h1 { margin-bottom: 4pt; }
.cover .sub { color: #3b5566; font-size: 13pt; margin-bottom: 90pt; }
.cover .meta { color: #3b5566; font-size: 9.5pt; line-height: 1.6; margin-bottom: 18pt; }
.cover .licence { color: #3b5566; font-size: 8.8pt; border-left: 3px solid #0b3d5c; padding: 2pt 0 2pt 10pt; }
"""


def page(body, base):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><base href="{base.as_uri()}/">'
            f"<style>{CSS}</style></head><body>{body}</body></html>")


def cover_html():
    commit = git("rev-parse", "--short", "HEAD") or "unknown"
    dirty = " with local changes" if git("status", "--porcelain", "--untracked-files=no") else ""
    today = datetime.date.today().isoformat()
    licence = ("This source describes Open Hardware and is licensed under the CERN-OHL-S v2 or any later version. "
               "You may redistribute and modify this documentation and make products using it under the terms of the "
               "CERN-OHL-S v2 (https://ohwr.org/CERN-OHL-S-v2.pdf). This documentation is distributed WITHOUT ANY EXPRESS "
               "OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR "
               "PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions. The full licence text is in the "
               "repository's LICENSE file.")
    return page(f"""<div class="cover">
<h1>RMFloppyEmulator</h1>
<div class="sub">Hardware: schematic, PCB layout, bill of materials and build guide</div>
<div class="meta">Board: RMFloppyEmulator (KiCad project in <code>RMFloppyEmulator/</code>)<br>
Document generated {today} from the repository's current state (commit {html.escape(commit)}{dirty})<br>
Copyright {datetime.date.today().year} {AUTHOR}</div>
<div class="licence">{licence}</div></div>""", ROOT)


def bom_html():
    text = BOM.read_text(encoding="utf-8")
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])

    # links to other files in the repo point at GitHub, since the PDF travels without the repo
    def fix(m):
        url = m.group(2)
        if re.match(r"^(https?:|mailto:|#)", url) or url.endswith((".svg", ".png", ".jpg")):
            return m.group(0)
        return f'{m.group(1)}"{REPO_URL}/blob/main/{url}"'
    body = re.sub(r'(href=)"([^"]+)"', fix, body)
    return page(body, ROOT)


def html_to_pdf(chrome, html_text, out, work):
    src = work / (out.stem + ".html")
    src.write_text(html_text, encoding="utf-8")
    sandbox = ["--no-sandbox"] if sys.platform.startswith("linux") else []  # CI runners block Chrome's sandbox
    run(chrome, "--headless=new", "--disable-gpu", *sandbox, "--no-pdf-header-footer",
        "--run-all-compositor-stages-before-draw", "--virtual-time-budget=5000",
        f"--user-data-dir={work / 'chrome-profile'}", f"--print-to-pdf={out}", src.as_uri())
    for _ in range(60):  # Edge can return before the file is written
        if out.exists() and out.stat().st_size > 0:
            time.sleep(0.5)
            return
        time.sleep(0.5)
    sys.exit(f"The browser didn't write {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-o", "--output", default=str(ROOT / "RMFloppyEmulator-hardware.pdf"))
    out = Path(ap.parse_args().output).resolve()
    cli, chrome = kicad_cli(), browser()

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        parts = {k: work / f"{k}.pdf" for k in ("cover", "sch", "silk", "fab", "bom")}
        html_to_pdf(chrome, cover_html(), parts["cover"], work)
        run(cli, "sch", "export", "pdf", "--output", parts["sch"], SCH)
        run(cli, "pcb", "export", "pdf", "--mode-single", "--scale", "0", "--layers", "F.Silkscreen,Edge.Cuts",
            "--black-and-white",  # the theme's pale silkscreen colour is hard to read on paper
            "--output", parts["silk"], PCB)
        run(cli, "pcb", "export", "pdf", "--mode-single", "--scale", "0", "--layers", "F.Fab,Edge.Cuts",
            "--sketch-pads-on-fab-layers", "--output", parts["fab"], PCB)
        html_to_pdf(chrome, bom_html(), parts["bom"], work)

        writer = PdfWriter()
        for p in parts.values():
            writer.append(PdfReader(p))
        writer.add_metadata({"/Title": TITLE, "/Author": AUTHOR})
        with open(out, "wb") as f:
            writer.write(f)
    print(f"Wrote {out} ({len(PdfReader(out).pages)} pages)")


if __name__ == "__main__":
    main()
