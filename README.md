# RMFloppyEmulator Hardware

Hardware for the RMFloppyEmulator, a Raspberry Pi Pico 2 replacement for the MD1 disk unit of the Research Machines 480Z. The 480Z talks to its disk unit over a serial link, so the board emulates the unit at the protocol level and serves floppy disc images (IMD, HFE and raw IMG) from an SD card. A 2.8" TFT and a rotary encoder choose each drive's image and show what the drives are doing, and the Pico 2's USB socket carries the unit's second serial port.

This repository holds the board and its case. The firmware, the protocol documentation and the tools are in the main project: **[drdpj/RMFloppyEmulator](https://github.com/drdpj/RMFloppyEmulator)**.

## Where to start

- **[BOM.md](BOM.md)**: the parts list with suggested UK suppliers, the soldering order, and the wiring for the cable to the 480Z.
- **[Enclosure](RMFloppyEmulator/Enclosure/README.md)**: the 3D-printable snap-together case, with print settings, fitting notes and the OpenSCAD source.
- **[Firmware repository](https://github.com/drdpj/RMFloppyEmulator)**: what the unit does, how to set up the SD card, the pin plan and the protocol.

## Contents

- `RMFloppyEmulator/`: the KiCad project (schematic, PCB, custom footprints and 3D models for the DIN socket and the MSP2806 display, the display's symbol and generator script) and the JLCPCB production files in `jlcpcb/`.
- `RMFloppyEmulator/Enclosure/`: the case.
- `BOM.md` and `cable.svg`: the parts, build guide and cable diagram.

## License


This source describes Open Hardware and is licensed under the CERN-OHL-S v2 or any later version. You may redistribute and modify this documentation and make products using it under the terms of the CERN-OHL-S v2 (https://ohwr.org/CERN-OHL-S-v2.pdf). This documentation is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

The full license text is in [LICENSE](LICENSE).
