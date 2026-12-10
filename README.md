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
- `rmfloppyemulator_lid.stl` — lid, printed roof up (seam on the bed), with supports under the roof, rear bump, encoder pod and sleeves.

Features: rounded edges and corners; the board sits on pegs through its mounting holes, over a supported edge shelf; the lid pegs into the display's mounting holes to hold everything snug; a full-width bump at the rear clears the DIN socket, with a taller pod at its right-hand end that holds an EC11 rotary encoder and leaves room for its wires; openings for the DIN, micro-USB, display window and SD card. The lid clips on with six snap latches (two front, two rear, one each side): cantilever arms in the base wall whose hooks click into windows in the lid. To open, press the hooks in through the windows and lift the lid by the bump.

### Latch sizes

The latches follow the MIDI2M4000 enclosure's, which snap well in PETG. All are parameters near the top of the `.scad`:

| Parameter | Here | MIDI2M4000 | Notes |
| --- | --- | --- | --- |
| `HOOK_D` | 1.0 | `hook_d` 0.8 | Hook depth. Here the arm bends in, and the hook catches, by `HOOK_D` − 0.2 = 0.8 mm (MIDI: 0.55). |
| `TONGUE` (arm thickness) | 1.1 | `arm_t` 1.6 | Limited by the 2.6 mm wall. |
| `ARM_SLIT` | 0.6 | `latch_side` 0.6 | Slits each side of the arm, and here also behind it. |
| `WIN_CLR` | 0.25 | `latch_clr` 0.25 | Window clearance each side of the hook. |
| `LATCH_PLAY` | 0.4 | `latch_play` 0.15 | How far the lid can lift once latched. At 0.15 the printed hooks didn't quite catch. Raise it if they don't. |
| `HOOK_FACE` / `HOOK_RAMP` | 0.6 / 1.4 | 0.6 / 1.6 | Flat catch face and lead-in ramp. |
| `WIN_Z1` | just above the ramp | `win_extra` 1.0 | Window height above the hook, so the sprung hook can't push the lid up. |

The file `assert()`s that the arm stays under 2 % strain (it is 1.1 %), like the MIDI2M4000 one.

Render from the command line with, for example:

```
openscad -D 'part="base"' -o rmfloppyemulator_base.stl rmfloppyemulator_case.scad
```

Not yet test-printed: the snap latches, the DIN and USB openings against real plugs, and the encoder's orientation and 7.4 mm bushing hole may need adjusting (all are parameters at the top of the `.scad`).

## License

This source describes Open Hardware and is licensed under the CERN-OHL-S v2 or any later version. You may redistribute and modify this documentation and make products using it under the terms of the CERN-OHL-S v2 (https://ohwr.org/CERN-OHL-S-v2.pdf). This documentation is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

The full license text is in [LICENSE](LICENSE).
