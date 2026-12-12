// RMFloppyEmulator enclosure (full board with the MSP2806 TFT): base and lid, printable in PETG without supports.
// Copyright (C) 2026 Daniel Jameson. Licensed under the CERN-OHL-S v2 or any later version (see ../../LICENSE).
//
// Frame: the same as ../RMFloppyEmulator.stl (x as KiCad's X, y = -KiCad Y, z up with the board's underside at z = 0).
// Render one part:  openscad -D 'part="base"' -o base.stl rmfloppyemulator_case.scad   (or "lid"; "assembly" for a preview)
//
// How it goes together
//  * The base holds the main PCB on four short pegs through its mounting holes, over pillars and a shelf under its
//    edges (the pin tails hang in the gap between).
//  * The lid's four sleeves press on the display module's PCB, with a short peg each through the display's own
//    mounting holes, so the display is held down and the plug-in header joint is not left carrying the load.
//  * A lap joint (the base's inner tongue inside the lid's outer skin), held by six snap latches: cantilever arms
//    cut free from the inner part of the base wall, each with a hook that clicks into a window through the lid's
//    skin: two at the front, two at the rear, one in the middle of each side. To open: press the hooks in through
//    the windows and lift the lid by the bump.
//  * The roof is low over the display (0.8 mm over its measured highest point) with a raised bump across the full width at the rear,
//    over the DIN socket, which is the tallest part (21.3 mm). A taller pod on the bump's right-hand end holds the EC11
//    encoder in its roof, with room under it for the encoder's wires to the SW1 header.
// Print: base floor down, no supports. Lid roof up, as assembled (the bump can't be printed roof-down), with supports
//    under the roof, the bump, the pod and the four sleeves.

part = "assembly";       // "base", "lid" or "assembly" (base_asm and lid_asm: one part, in the assembled position)
with_board = true;       // in the assembly view, also show the PCB and display from ../RMFloppyEmulator.stl
fine = true;             // true: smooth curves for the final STLs; false: quick preview
$fn = fine ? 128 : 48;
CURVE = fine ? 64 : 24;  // segments in the edge roundings

// ---- the board (KiCad coordinates: X right, Y down; y = -Y in this file's frame) -------------------------------
BX0 = 35.814; BX1 = 123.19;           // board outline
BY0 = 20.32;  BY1 = 94.488;           // KiCad Y of the rear and front edges
HOLES = [[39.624, 46.99], [115.697, 46.99], [115.697, 90.932], [39.624, 90.932]];   // M3 holes (KiCad X, Y)
HOLE_D = 3.2;
PCB_T = 1.6;                           // main PCB: z 0 .. 1.6
DISP_LIFT = 1.6;                       // the real display stands this much higher than in the 3D model (on its header):
                                       // measured 14.2 (PCB) and 17.3 (glass) above the main PCB's top face, 9.1 above the seam
DISP_Z0 = 12.64 + DISP_LIFT; DISP_Z1 = 14.24 + DISP_LIFT;   // display module PCB (its holes line up with the main board's)
GLASS_TOP = 17.14 + DISP_LIFT;         // the display's highest point (18.7 measured in the printed base)
WIN_X0 = 44.7; WIN_X1 = 104.7; WIN_Y0 = 46.1; WIN_Y1 = 91.7;     // window: the active area plus 1.2 mm
DIN_X = 84.8; DIN_Z = 11.59; DIN_BARREL = 14.0;                  // DIN-8 socket, at the rear
USB_X = 58.6; USB_Z = 4.0;                                       // the Pico's micro-USB, at the rear
CARD_X0 = 63.25; CARD_X1 = 87.25; CARD_Z0 = 10.23 + DISP_LIFT; CARD_Z1 = 12.34 + DISP_LIFT;   // SD card (in the display's socket) sticking out of the front
ENC_X = 107.25; ENC_Y = 29.0;          // EC11 shaft: between the DIN (to X 95.5) and the SW1 header (from X 119)
ENC_HOLE = 7.4;                          // bushing hole (M7x0.75): raise for more tolerance
ENC_LUG_W = 1.8; ENC_LUG_REACH = 4.7;    // lug slot width and reach from the shaft centre; ENC_LUG_W = 0 omits it
ENC_BASE_X = 18.7; ENC_BASE_Y = 16.2;  // its base, kept clear below the lid

// ---- the case ---------------------------------------------------------------------------------------------------
GAP = 1.0;                             // clearance round the board
INX0 = BX0 - GAP; INX1 = BX1 + GAP;    // interior, X
INY0 = BY0 - 1.32; INY1 = BY1 + GAP;   // interior, KiCad Y (the DIN and USB stand 0.7 mm behind the board's edge)
WALL = 2.6; ROOF = 2.4; FLOOR = 2.0;
R_IN = 2.0; R_OUT = R_IN + WALL;       // vertical corner radii
RE = 2.0;                              // radius of the rounded top and bottom edges
Z_FLOOR = -3.0;                        // the pin tails reach -2.1
Z_BOT = Z_FLOOR - FLOOR;
ROOF_GAP = 0.8;                        // under the roof, over that highest point (the printed roofs came out 0.1 mm low)
Z_ROOF = GLASS_TOP + ROOF_GAP;         // under the low roof
Z_TOP = Z_ROOF + ROOF;
// the bump over the DIN socket (X 74.1 .. 95.5, to Y 37.0, top at z 21.3), across the whole width of the case
BUMP_W = 2.4;
BUMP_IN_Y1 = 39.0;                     // its room runs from the rear wall to this KiCad Y (the DIN ends at Y 37.0)
Z_ROOF_B = 22.2;                       // under the bump's roof
Z_TOP_B = Z_ROOF_B + ROOF;
// the encoder pod: the right-hand end of the bump, raised for the encoder's wires; the EC11 mounts in its roof
POD_X0 = ENC_X - ENC_BASE_X / 2 - WALL;  // its outer left face (the room inside starts at the encoder's base)
POD_H = 5.0;                           // how much higher than the bump; 0 for no pod
Z_ROOF_P = Z_ROOF_B + POD_H;           // under the pod's roof
Z_TOP_P = Z_ROOF_P + ROOF;
assert(POD_X0 > DIN_X + 17.5 / 2, "the pod must stand clear of the DIN opening");
assert(Z_TOP_B - Z_TOP > 1.5, "the bump must stand clear of the low roof");
Z_SEAM = 9.6;                          // under the SD card (CARD_Z0), so the card slot is a notch in the lid

// lap joint
LAP = 1.3;                             // the lid's outer skin
CLR = 0.2;                             // clearance between tongue and skin
TONGUE = WALL - LAP - CLR;             // 1.1 mm
TONGUE_H = 4.0;

// snap latches (as in the MIDI2M4000 case): an arm of the tongue's thickness, cut from the inner part of the base
// wall from ARM_Z0 up, with a hook on its outer face that springs out into a window in the lid's skin.
// The MIDI2M4000 values, which print and snap well in PETG, and what they became here:
//   hook_d 0.8 (deflection 0.55 past latch_clr) -> HOOK_D 1.3 (deflection and catch 1.1: the printed hooks at 1.0 did not come forward far enough)
//   arm_t 1.6                                   -> 1.1, the tongue's thickness (WALL is only 2.6 mm)
//   latch_side 0.6 (slit beside the arm)        -> ARM_SLIT 0.6, also behind the arm
//   latch_clr 0.25 (arm in its lid pocket)      -> WIN_CLR 0.25, the window either side of the hook
//   latch_play 0.15                             -> LATCH_PLAY 0.4 (at 0.15 the printed hooks didn't quite catch)
//   hook_face 0.6, hook_ramp 1.6                -> HOOK_FACE 0.6, HOOK_RAMP 1.4 (up to the tongue's top)
//   win_extra 1.0 (window above the hook face)  -> WIN_Z1: the window runs to just above the ramp's top
//   strain < 2 % (150 * t * d / L^2)            -> the same assert
ARM_W = 10.0;                          // arm width, along the wall
ARM_Z0 = 0.5;                          // the arm's root: slits free it from the wall above this
ARM_SLIT = 0.6;                        // slits each side of and behind the arm
HOOK_D = 1.3;                          // hook depth past the arm (it overlaps the skin by HOOK_D - CLR)
HOOK_Z = Z_SEAM + 2.0;                 // the hook's flat catch face (its underside)
HOOK_FACE = 0.6;                       // the hook's vertical face
ARM_TOP = Z_SEAM + TONGUE_H;           // the arm ends with the tongue
HOOK_RAMP = ARM_TOP - HOOK_Z - HOOK_FACE;   // the lead-in on top of the hook
WIN_CLR = 0.25;                        // window wider than the arm, per side
LATCH_PLAY = 0.4;                      // the lid can lift this much before the hooks catch (0.15 didn't let the printed hooks in)
WIN_Z1 = ARM_TOP + 0.1;                // window top: above the ramp, so the sprung hook can't push the lid up
ARM_DEFL = HOOK_D - CLR;               // how far the arm bends in as the lid goes on
echo(latch_arm_len = HOOK_Z - ARM_Z0, latch_strain_pct = 150 * TONGUE * ARM_DEFL / pow(HOOK_Z - ARM_Z0, 2));
assert(150 * TONGUE * ARM_DEFL / pow(HOOK_Z - ARM_Z0, 2) < 2.0, "latch arm strain too high for PETG");
assert(TONGUE + HOOK_D < WALL - 0.05, "the hook tip would poke out through the lid skin");
assert(WALL - TONGUE - ARM_SLIT >= 0.8, "the base wall behind the arm is too thin");

// pegs and sleeves
PEG_D = 2.9; PILLAR_D = 6.4; PEG_TOP = PCB_T + 0.8;
SLEEVE_D = 5.8; LIDPEG_BOT = DISP_Z0 - 0.4;
SLEEVE_GAP = 0.5;                      // sleeve ends stop this far above the display PCB
LIDPEG_D = 2.7;                        // the lid's pegs, slimmer than the base's: the display's holes gripped 2.9 mm pegs

// ---- helpers ----------------------------------------------------------------------------------------------------
function Y(k) = -k;                    // KiCad Y -> this frame
module rr2d(x0, y0, x1, y1, r) { translate([x0 + r, y0 + r]) offset(r = r) square([x1 - x0 - 2*r, y1 - y0 - 2*r]); }
module cav2d(off = 0) offset(r = off) rr2d(INX0, Y(INY1), INX1, Y(INY0), R_IN);
OX0 = INX0 - WALL; OX1 = INX1 + WALL; OY0 = Y(INY1) - WALL; OY1 = Y(INY0) + WALL;
module outer_full(zt) hull() for (cx = [OX0 + R_OUT, OX1 - R_OUT], cy = [OY0 + R_OUT, OY1 - R_OUT], zz = [Z_BOT + RE, zt - RE])
    translate([cx, cy, zz]) rotate_extrude() translate([R_OUT - RE, 0]) circle(RE, $fn = CURVE);
module slab(z0, z1) translate([OX0 - 5, OY0 - 5, z0]) cube([OX1 - OX0 + 10, OY1 - OY0 + 10, z1 - z0]);

// a feature on a wall: profile (n = outward from the interior face, z), length len along the wall, centred at pos
// side: "L","R","F","B"
module on_wall(side, pos, len, pts) {
    // local x = n, y = tangent, z = z
    m = side == "R" ? [[1,0,0,INX1],[0,1,0,pos],[0,0,1,0],[0,0,0,1]]
      : side == "L" ? [[-1,0,0,INX0],[0,1,0,pos],[0,0,1,0],[0,0,0,1]]
      : side == "F" ? [[0,1,0,pos],[-1,0,0,Y(INY1)],[0,0,1,0],[0,0,0,1]]
      :               [[0,1,0,pos],[1,0,0,Y(INY0)],[0,0,1,0],[0,0,0,1]];
    multmatrix(m) rotate([90, 0, 0]) linear_extrude(height = len, center = true) polygon(pts);
}
// latch positions: [side, position along the wall]  (the rear ones clear the USB opening and the DIN)
LATCHES = [["L", Y(57)], ["R", Y(57)],
           ["B", 43], ["B", 112], ["F", 45], ["F", 112]];
hook_pts = [[TONGUE - 0.05, HOOK_Z], [TONGUE + HOOK_D, HOOK_Z], [TONGUE + HOOK_D, HOOK_Z + HOOK_FACE],
            [TONGUE - 0.05, ARM_TOP]];
module latch_slits(side, pos) {       // free the arm: a slit each side, from the cavity out past its back, and one behind it
    for (k = [-1, 1]) on_wall(side, pos + k * (ARM_W + ARM_SLIT) / 2, ARM_SLIT,
        [[-1, ARM_Z0], [TONGUE + ARM_SLIT, ARM_Z0], [TONGUE + ARM_SLIT, ARM_TOP + 1], [-1, ARM_TOP + 1]]);
    on_wall(side, pos, ARM_W + 2 * ARM_SLIT, [[TONGUE, ARM_Z0], [TONGUE + ARM_SLIT, ARM_Z0], [TONGUE + ARM_SLIT, Z_SEAM + 0.01], [TONGUE, Z_SEAM + 0.01]]);
}
module latch_window(side, pos) on_wall(side, pos, ARM_W + 2 * WIN_CLR,
    [[TONGUE, HOOK_Z - LATCH_PLAY], [WALL + 1, HOOK_Z - LATCH_PLAY], [WALL + 1, WIN_Z1], [TONGUE, WIN_Z1]]);
// the hook's ramp must be inside the skin's inner face (n = TONGUE + CLR) at the window's top edge
assert(TONGUE + HOOK_D * (ARM_TOP - WIN_Z1) / HOOK_RAMP <= TONGUE + CLR, "latch ramp presses on the window top");

// ---- cut-outs through the walls --------------------------------------------------------------------------------
module rear_cuts() {
    // DIN: a round hole, 17.5 mm for the plug's shell
    translate([DIN_X, Y(INY0) + WALL + 1, DIN_Z]) rotate([90, 0, 0]) cylinder(d = 17.5, h = WALL + 1.0);
    // USB: a stadium, 15 x 8.6 mm (the plug's moulding)
    hull() for (dx = [-3.35, 3.35]) translate([USB_X + dx, Y(INY0) + WALL + 1, USB_Z]) rotate([90, 0, 0]) cylinder(d = 8.6, h = WALL + 1.0);
}
module front_cut(zt) {   // the card slot, open at the seam so there is no bridge in the lid
    cx = (CARD_X0 + CARD_X1) / 2; w = 27.4;
    translate([cx - w/2, Y(INY1) - WALL - 1, Z_SEAM - 0.01]) cube([w, WALL + 1.01, zt - Z_SEAM]);
}

// ---- the base ---------------------------------------------------------------------------------------------------
SHELF_OPEN = [38.0, 22.6, 121.4, 86.5];     // KiCad X0, Y0, X1, Y1: the open area under the board (tails at X 38.5..120.8, Y 23.2..85.8)
module base() difference() {
    union() {
        difference() {
            intersection() { outer_full(Z_TOP); slab(Z_BOT - 1, Z_SEAM); }
            translate([0, 0, Z_FLOOR]) linear_extrude(Z_SEAM - Z_FLOOR + 1) cav2d(0);
        }
        // the tongue
        translate([0, 0, Z_SEAM - 0.01]) linear_extrude(TONGUE_H + 0.01) difference() { cav2d(TONGUE); cav2d(0); }
        for (l = LATCHES) on_wall(l[0], l[1], ARM_W, hook_pts);
        // shelf under the board's edges
        translate([0, 0, Z_FLOOR - 0.01]) linear_extrude(-Z_FLOOR + 0.01) intersection() {
            cav2d(0.01);
            difference() { translate([OX0, OY0]) square([OX1 - OX0, OY1 - OY0]);
                           translate([SHELF_OPEN[0], Y(SHELF_OPEN[3])]) square([SHELF_OPEN[2] - SHELF_OPEN[0], SHELF_OPEN[3] - SHELF_OPEN[1]]); }
        }
        // pillars and pegs
        for (h = HOLES) translate([h[0], Y(h[1]), 0]) {
            translate([0, 0, Z_FLOOR - 0.01]) cylinder(d = PILLAR_D, h = -Z_FLOOR + 0.01);
            cylinder(d = PEG_D, h = PEG_TOP - 0.4);
            translate([0, 0, PEG_TOP - 0.4]) cylinder(d1 = PEG_D, d2 = PEG_D - 0.8, h = 0.4);
        }
    }
    for (l = LATCHES) latch_slits(l[0], l[1]);
    rear_cuts();
    front_cut(Z_SEAM + TONGUE_H + 1);
}

// ---- the lid ----------------------------------------------------------------------------------------------------
// The lid's outer shape: a "core" (the outline pulled in by 2 mm, with the stepped roof profile) inflated by a 2 mm sphere,
// so every edge is rounded, the step included: a convex round on the bump's top front edge and a concave fillet where it
// meets the low roof.  KiCad Y values below; the core is 2 mm inside the finished surface.
RB = 2.0;
STEP_FACE = BUMP_IN_Y1 + BUMP_W;               // the finished step face
RC = 1.0; RF = Z_TOP_B - Z_TOP - RC;           // core radii: finished 3.0 convex; the concave one fills the rest of the step
function core_profile() = let(
        ta = STEP_FACE - RB - RC, zb = Z_TOP_B - RB, zm = Z_TOP - RB, n = CURVE / 2,
        top = [for (i = [0:n]) let(a = 90 * i / n) [ta + RC * sin(a), zb - RC + RC * cos(a)]],
        fil = [for (i = [0:n]) let(a = 90 * i / n) [ta + RC + RF - RF * cos(a), zb - RC - RF * sin(a)]]
    ) concat([[-20, Z_SEAM - 4], [-20, zb]], top, fil, [[130, zm], [130, Z_SEAM - 4]]);
module lid_outer() minkowski() {
    intersection() {
        translate([0, 0, Z_SEAM - 4]) linear_extrude(Z_TOP_B + 10) rr2d(OX0 + RB, OY0 + RB, OX1 - RB, OY1 - RB, R_OUT - RB);
        translate([OX0 - 1, 0, 0]) rotate([90, 0, 90]) linear_extrude(OX1 - OX0 + 2) polygon([for (p = core_profile()) [Y(p[0]), p[1]]]);
    }
    sphere(RB, $fn = CURVE);
}
// the pod's outer shape: a box out to the rear and right faces, rounded by the same 2 mm sphere, so it meets the lid's
// own rear and right faces flush
module pod_outer() if (POD_H > 0) minkowski() {
    intersection() {
        translate([0, 0, Z_SEAM - 4]) linear_extrude(Z_TOP_P - RB - (Z_SEAM - 4)) rr2d(OX0 + RB, OY0 + RB, OX1 - RB, OY1 - RB, R_OUT - RB);
        translate([POD_X0 + RB, Y(STEP_FACE - RB), Z_SEAM - 5]) cube([OX1 - POD_X0, OY1 - Y(STEP_FACE - RB) + 5, Z_TOP_P + 10]);
    }
    sphere(RB, $fn = CURVE);
}
module pod_room() intersection() {
    bump_room();
    translate([POD_X0 + WALL, Y(INY0) - 60]) square([OX1 - POD_X0, 70]);
}
module bump_room() intersection() {
    cav2d(0);
    translate([INX0 - 5, Y(BUMP_IN_Y1)]) square([INX1 - INX0 + 10, Y(INY0) + 5 - Y(BUMP_IN_Y1)]);
}

module lid() difference() {
    union() {
        difference() {
            intersection() { union() { lid_outer(); pod_outer(); } slab(Z_SEAM, max(Z_TOP_B, Z_TOP_P) + 1); }
            // the room under the roof, the room under the bump, and the rebate for the tongue
            translate([0, 0, Z_SEAM - 1]) linear_extrude(Z_ROOF - Z_SEAM + 1) cav2d(0);
            translate([0, 0, Z_SEAM - 1]) linear_extrude(Z_ROOF_B - Z_SEAM + 1) bump_room();
            if (POD_H > 0) translate([0, 0, Z_SEAM - 1]) linear_extrude(Z_ROOF_P - Z_SEAM + 1) pod_room();
            translate([0, 0, Z_SEAM - 1]) linear_extrude(1 + TONGUE_H + 0.4) cav2d(WALL - LAP);
        }
        // sleeves on the display's PCB, with a short peg through each of its mounting holes
        for (h = HOLES) translate([h[0], Y(h[1]), 0]) {
            translate([0, 0, DISP_Z1 + SLEEVE_GAP]) cylinder(d = SLEEVE_D, h = Z_ROOF - DISP_Z1 - SLEEVE_GAP + 0.01);
            translate([0, 0, LIDPEG_BOT + 0.4]) cylinder(d = LIDPEG_D, h = DISP_Z1 + SLEEVE_GAP - LIDPEG_BOT - 0.4 + 0.01);
            translate([0, 0, LIDPEG_BOT]) cylinder(d1 = LIDPEG_D - 0.8, d2 = LIDPEG_D, h = 0.4);
        }
    }
    for (l = LATCHES) latch_window(l[0], l[1]);
    rear_cuts();
    front_cut(CARD_Z1 + 1.0);
    // the display window, with a chamfer on the outside
    translate([0, 0, Z_ROOF - 1]) linear_extrude(ROOF + 2) rr2d(WIN_X0, Y(WIN_Y1), WIN_X1, Y(WIN_Y0), 2);
    hull() {
        translate([0, 0, Z_TOP - 1.0]) linear_extrude(0.001) rr2d(WIN_X0, Y(WIN_Y1), WIN_X1, Y(WIN_Y0), 2);
        translate([0, 0, Z_TOP + 0.001]) linear_extrude(0.001) rr2d(WIN_X0 - 1.0, Y(WIN_Y1) - 1.0, WIN_X1 + 1.0, Y(WIN_Y0) + 1.0, 3);
    }
    // the EC11: a hole for its M7 bushing, and an optional slot for the anti-rotation lug (towards the rear)
    translate([ENC_X, Y(ENC_Y), (POD_H > 0 ? Z_ROOF_P : Z_ROOF_B) - 1]) { cylinder(d = ENC_HOLE, h = ROOF + 2);
        if (ENC_LUG_W > 0) translate([-ENC_LUG_W / 2, 0, 0]) cube([ENC_LUG_W, ENC_LUG_REACH, ROOF + 2]); }
}

// ---- output -----------------------------------------------------------------------------------------------------
if (part == "base") translate([0, 0, -Z_BOT]) base();
else if (part == "lid") translate([0, 0, -Z_SEAM]) lid();      // roof up, with the seam on the bed
else if (part == "base_asm") base();       // in the assembled position, for checking against the board
else if (part == "lid_asm") lid();
else if (part == "assembly") {   // any other value draws nothing, for use from another file
    base();
    color("steelblue", 0.6) lid();
    if (with_board) color("seagreen") import("../RMFloppyEmulator.stl");   // the board and display, in place
}
