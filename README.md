# RMFloppyEmulator Hardware

KiCad hardware design files for RMFloppyEmulator, the RM 480Z disk unit replacement.

## Contents

- `RMFloppyEmulator/` — full project (KiCad project, schematic, PCB, custom footprints and 3D models, JLCPCB production files).
- `RMFloppyEmulator - Lite/` — Lite variant of the same design.

- `RMFloppyEmulator/Enclosure/` — 3D-printable two-part case for the full board (see below).

Each folder contains its own KiCad project (`.kicad_pro`), schematic (`.kicad_sch`), and PCB (`.kicad_pcb`), plus local library folders (`*.pretty`, `*.3dshapes`) and the MSP2806 display symbol and generator script.

## Enclosure

`RMFloppyEmulator/Enclosure/` holds a snap-together case for the full board, designed for PETG:

- `rmfloppyemulator_case.scad` — parametric OpenSCAD source. Set `part` to `"base"`, `"lid"`, `"assembly"`, `"base_asm"` or `"lid_asm"`; `with_board = true` shows `../RMFloppyEmulator.stl` in the assembly views; `fine = true` gives the high-resolution render (2–3.5 minutes per part with the CLI).
- `rmfloppyemulator_base.stl` — base, printed floor down with no supports.
- `rmfloppyemulator_lid.stl` — lid, printed roof up (seam on the bed), with supports under the roof, rear bump and screw sleeves.

Features: rounded edges and corners; the board sits on pegs through its mounting holes, over a supported edge shelf; the lid pegs into the display's mounting holes to hold everything snug; a full-width bump at the rear clears the DIN socket and holds an EC11 rotary encoder beside it; openings for the DIN, micro-USB, display window and SD card. The lid snaps on over eight ridges and has two pry notches to open it.

Render from the command line with, for example:

```
openscad -D 'part="base"' -o rmfloppyemulator_base.stl rmfloppyemulator_case.scad
```

Not yet test-printed: the snap-fit ridge sizes, the DIN and USB openings against real plugs, and the encoder's orientation and 7.4 mm bushing hole may need adjusting (all are parameters at the top of the `.scad`).

## License

This source describes Open Hardware and is licensed under the CERN-OHL-S v2 or any later version. You may redistribute and modify this documentation and make products using it under the terms of the CERN-OHL-S v2 (https://ohwr.org/CERN-OHL-S-v2.pdf). This documentation is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

The full license text is in [LICENSE](LICENSE).
