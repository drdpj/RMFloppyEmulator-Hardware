# Enclosure

This folder holds a snap-together case for the full board, designed for PETG:

- `rmfloppyemulator_case.scad` — parametric OpenSCAD source. Set `part` to `"base"`, `"lid"`, `"assembly"`, `"base_asm"` or `"lid_asm"`; `with_board = true` shows `../RMFloppyEmulator.stl` in the assembly views; `fine = true` gives the high-resolution render (a few seconds per part with the Manifold backend; several minutes with OpenSCAD 2021.01's CGAL).
- `rmfloppyemulator_base.stl` — base, printed floor down with no supports.
- `rmfloppyemulator_lid.stl` — lid, printed roof up (seam on the bed), with supports under the roof, rear bump, encoder pod and sleeves.

Features: rounded edges and corners; the board sits on pegs through its mounting holes, over a supported edge shelf; the lid's sleeves stop just above the display's PCB, with short pegs into its mounting holes to keep it in place; a full-width bump at the rear clears the DIN socket, with a taller pod at its right-hand end that holds an EC11 rotary encoder and leaves room for its wires; openings for the DIN, micro-USB, display window and SD card. The lid clips on with six snap latches (two front, two rear, one each side): cantilever arms in the base wall whose hooks click into windows in the lid. To open, press the hooks in through the windows and lift the lid by the bump.

## Printing

Print both parts in **PETG**, at 0.2 mm layers, with 20–25 % infill.

| | Base | Lid |
| --- | --- | --- |
| Orientation | Floor down | Roof up, seam on the bed, as it is assembled |
| Supports | None | Under the roof, the rear bump, the encoder pod and the four sleeves |
| Walls | 3 perimeters, so the 1.1 mm latch arms print as solid plastic | 3 perimeters |

**Supports for the lid** (PrusaSlicer names; other slicers have the same settings). PETG bonds hard to its own supports, so the gap is what matters:

- **Support on build plate only: on.** The inside of the lid is open to the bed, so nothing needs support standing on the lid itself. This keeps supports off the inner walls and out of the latch windows.
- **Style: Organic.** It's the easiest to remove, and it leaves the thin pegs alone. Snug gives a cleaner ceiling if you prefer.
- **Top contact Z distance: 0.25 mm** for 0.2 mm layers. Try 0.3 mm if the supports still stick.
- **Top interface layers: 2**, with **interface pattern spacing 0.3 mm**.
- **XY separation between object and support: 0.8 mm**, so supports don't fuse to the sides of the sleeves and pegs.
- **Cooling:** bridges fan 100 %. Leave the normal fan at the PETG default (max about 50 %), as more cooling weakens the layers.
- With a multi-material printer, a **PLA support interface** barely bonds to PETG, so the supports almost fall off. You can then set the contact Z distance to 0.

Removing the supports: take the ones round the pegs last, and peel them sideways, away from each peg. The pegs are 2.7 mm thick and snap if twisted.

**Before printing, in the slicer preview:**

- **Base:** check the 0.6 mm slits round each latch arm (side and back) stay open, and aren't filled with a single extrusion. The hook on each arm is a 1 mm overhang. It prints without support, but a little droop is why `LATCH_PLAY` is 0.4 mm.
- **Lid:** check the ceiling over the display and the pod both get support interface layers.
- **Both:** if your printer has much elephant's foot, turn on elephant foot compensation (about 0.2 mm). The lid's seam is on the bed, and the joint has only 0.2 mm clearance.

**Assembly:** fit the board on the base's pegs; plug in the display; fit the encoder through the pod's roof with its nut; then press the lid straight down until all six hooks click. To open, press each hook in through its window with a small screwdriver and lift the lid by the bump.

## Fitting it to your build

All of these are near the top of the `.scad`. Re-export only the part named.

| Problem | Parameter | Part |
| --- | --- | --- |
| The lid presses on the display, or won't close over it | `DISP_LIFT` (1.6): how much higher the display stands than in the KiCad 3D model. Measure from the base's rim to the top of the display PCB (6.3 mm here) and to its highest point (9.1 mm here). | Lid |
| The roof touches the glass | `ROOF_GAP` (0.8) | Lid |
| The sleeves press on the display PCB, or it rattles | `SLEEVE_GAP` (0.5) | Lid |
| The hooks don't click into their windows | Raise `LATCH_PLAY` (0.4) | Lid |
| The lid rattles once latched | Lower `LATCH_PLAY` | Lid |
| The latches are too stiff, or too weak | `HOOK_D` (1.3) | Base |
| The encoder's bushing is tight in its hole | `ENC_HOLE` (7.4) | Lid |
| More or less room for the encoder's wires | `POD_H` (5.0); 0 removes the pod | Lid |

## Choosing an encoder

The case is fitted to a common EC11-style encoder with an M7x0.75 threaded bushing, which the 7.4 mm hole (`ENC_HOLE`) takes. EC11s vary, so check yours against these before printing the lid. All the values are near the top of the `.scad`, and only the lid changes.

| Check | Parameter | Here | Notes |
| --- | --- | --- | --- |
| Bushing diameter | `ENC_HOLE` | 7.4 | Some encoders have a 6 mm bushing, or a different thread. Set the hole a little over the thread's outside diameter. |
| Locating lug | `ENC_LUG_W`, `ENC_LUG_REACH` | 1.8, 4.7 | The slot for the lug on the front of the body, which stops it turning. Its width, and its distance from the shaft's centre, differ between makes. Set `ENC_LUG_W` to 0 for none, or if your encoder has no lug. |
| Body size | `ENC_BASE_X`, `ENC_BASE_Y` | 18.7, 16.2 | The pod's room for the body under the roof. Check it against the datasheet's body dimensions, with the pins and any bracket. |
| Thread length | `ROOF` | 2.4 | The bushing's thread has to stand through the roof (2.4 mm) with enough left for the nut. Short-thread encoders may need a thinner roof around the hole. |
| Shaft | - | 15 mm, 6 mm | The knob decides this: match the knob to the shaft's diameter, flat or knurl, and its length. |
| Height under the pod | `POD_H` | 5.0 | The room for the wires. A taller body needs a higher pod. |

## Latch sizes

The latches follow the MIDI2M4000 enclosure's, which snap well in PETG. All are parameters near the top of the `.scad`:

| Parameter | Here | MIDI2M4000 | Notes |
| --- | --- | --- | --- |
| `HOOK_D` | 1.3 | `hook_d` 0.8 | Hook depth. Here the arm bends in, and the hook catches, by `HOOK_D` − 0.2 = 1.1 mm (MIDI: 0.55). At 1.0 the printed hooks did not come forward far enough. The tip must stay inside the lid's outer face: `TONGUE` + `HOOK_D` must be under `WALL` (2.6). |
| `TONGUE` (arm thickness) | 1.1 | `arm_t` 1.6 | Limited by the 2.6 mm wall. |
| `ARM_SLIT` | 0.6 | `latch_side` 0.6 | Slits each side of the arm, and here also behind it. |
| `WIN_CLR` | 0.25 | `latch_clr` 0.25 | Window clearance each side of the hook. |
| `LATCH_PLAY` | 0.4 | `latch_play` 0.15 | How far the lid can lift once latched. At 0.15 the printed hooks didn't quite catch. Raise it if they don't. |
| `HOOK_FACE` / `HOOK_RAMP` | 0.6 / 1.4 | 0.6 / 1.6 | Flat catch face and lead-in ramp. |
| `WIN_Z1` | just above the ramp | `win_extra` 1.0 | Window height above the hook, so the sprung hook can't push the lid up. |

The file `assert()`s that the arm stays under 2 % strain (it is 1.5 %), like the MIDI2M4000 one.

Render from the command line with, for example:

```
openscad --backend=manifold -D 'part="base"' -o rmfloppyemulator_base.stl rmfloppyemulator_case.scad
```

`--backend=manifold` needs an OpenSCAD development snapshot (2023 or later); leave it out on 2021.01.

Test-printed with the STLs in this folder: the base and lid clip together properly and securely with `HOOK_D` 1.3 and `LATCH_PLAY` 0.4, and the lid closes over the display (`DISP_LIFT`). Earlier prints showed the hooks didn't come far enough forward at `HOOK_D` 1.0, and didn't quite catch at `LATCH_PLAY` 0.15. The DIN and USB openings fit real plugs, and the encoder fits its hole.

Back to the [hardware repository](../../README.md). The parts list and build guide are in the [BOM](../../BOM.md), and the firmware is in the [main project](https://github.com/drdpj/RMFloppyEmulator).
