# RMFloppyEmulator Hardware

Hardware for the RMFloppyEmulator, a Raspberry Pi Pico 2 replacement for the MD1 disk unit of the Research Machines 480Z. The 480Z talks to its disk unit over a serial link, so the board emulates the unit at the protocol level and serves floppy disc images (IMD, HFE and raw IMG) from an SD card. A 2.8" TFT and a rotary encoder choose each drive's image and show what the drives are doing, and the Pico 2's USB socket carries the unit's second serial port.

This repository holds the board and its case. The firmware, the protocol documentation and the tools are in the main project: **[drdpj/RMFloppyEmulator](https://github.com/drdpj/RMFloppyEmulator)**.

## Who made what

The schematic and the PCB layout were designed by hand by Daniel Jameson, not by AI. Claude (Anthropic's AI assistant) helped with the enclosure, the KiCad model, symbol and footprint of the MSP2806 display, and the documentation (this README, the BOM and the cable diagram). Everything was reviewed and tested by the author on real hardware.

## Where to start

- **[BOM.md](BOM.md)**: the parts list with suggested UK suppliers, the soldering order, and the wiring for the cable to the 480Z.
- **[Enclosure](RMFloppyEmulator/Enclosure/README.md)**: the 3D-printable snap-together case, with print settings, fitting notes and the OpenSCAD source.
- **[Firmware repository](https://github.com/drdpj/RMFloppyEmulator)**: what the unit does, how to set up the SD card, the pin plan and the protocol.

## Contents

- `RMFloppyEmulator/`: the KiCad project (schematic, PCB, custom footprints and 3D models for the DIN socket and the MSP2806 display, the display's symbol and generator script) and the JLCPCB production files in `jlcpcb/`: the Gerbers and drill files in `gerber/`, and `production_files/GERBER-RMFloppyEmulator.zip`, which is the file to upload to JLCPCB.
- `RMFloppyEmulator/Enclosure/`: the case.
- `BOM.md` and `cable.svg`: the parts, build guide and cable diagram.
- `RMFloppyEmulator-hardware.pdf`: the schematic, PCB layout, BOM and build guide in one printable file. GitHub Actions rebuilds it, and the Gerbers, drill files and Gerber zip in `RMFloppyEmulator/jlcpcb/`, whenever the schematic, PCB or BOM change on `main` (`.github/workflows/hardware-pdf.yml`). To build them yourself: `pip install -r tools/requirements.txt`, then `python tools/build_hardware_pdf.py` (needs KiCad 10 and Chrome or Edge) and `python tools/build_gerbers.py` (needs KiCad 10). The BOM and CPL files in `jlcpcb/production_files/`, for JLCPCB assembly, are not rebuilt.

## License

The hardware is Open Hardware, under the CERN-OHL-S v2 or any later version. The "S" means strongly reciprocal. In short:

- **Building one for yourself** needs nothing more.
- **Passing on or selling a unit, built from this design or a modified one,** means giving each recipient the complete source for it (the KiCad files and the enclosure's `.scad`), or telling them where to get it, for example a link in the documentation or on the packaging.
- **Modifying the design** (including using it as part of a larger design) means the result is licensed under the same CERN-OHL-S, as a whole. Keep the existing copyright and licence notices, and add a notice saying that you changed it, when, and briefly how.
- **Parts of the design that are not yours** (library parts, off-the-shelf components) keep their own licences.
- **Don't imply endorsement:** don't use the names of the licensor or CERN to suggest they back your version.

That is a summary, not the licence: the full text, which is what applies, is in [LICENSE](LICENSE). The firmware is a separate work, under the GPL-3.0-or-later (see the [firmware repository](https://github.com/drdpj/RMFloppyEmulator)).

This source describes Open Hardware and is licensed under the CERN-OHL-S v2 or any later version. You may redistribute and modify this documentation and make products using it under the terms of the CERN-OHL-S v2 (https://ohwr.org/CERN-OHL-S-v2.pdf). This documentation is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.
