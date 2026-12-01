#!/usr/bin/env python3
"""Generate KiCad footprint, symbol and STEP model for the MSP2806 2.8" SPI TFT module.

Coordinates taken from the MSP2806 LCM outline drawing (V1.0, 2024-04-11).
Front-view coordinates (fx, fy): origin at PCB top-left, looking at the display,
y downward. The footprint origin is J2 pin 1 (fx=8.49, fy=84.00).
"""
import os
import uuid
import cadquery as cq

OUT = "/home/claude/work/out"
LIB = "MSP2806"
NAME = "MSP2806_2.8in_TFT_SPI"
os.makedirs(f"{OUT}/{LIB}.pretty", exist_ok=True)
os.makedirs(f"{OUT}/{LIB}.3dshapes", exist_ok=True)

P1X, P1Y = 8.49, 84.00   # J2 pin 1 in front-view coords
PITCH = 2.54
PCB_W, PCB_H, PCB_T = 50.0, 86.0, 1.6
HOLES = [(3.0, 3.0), (47.0, 3.0), (3.0, 79.08), (47.0, 79.08)]
HOLE_D = 3.2
LCD = dict(x=0.0, y=6.40, w=50.0, h=69.20, t=2.40)      # backlight / glass outline
AA = dict(x=3.40, y=9.30, w=43.20, h=57.60)              # active area
TAPE_T = 0.50
SD_T = 3.00                                              # SD socket height below the module PCB (caliper, 2026-12-01)
J4_X0, J4_Y = 50.0 - 21.19 - 3 * PITCH, 3.00            # SD header pin 1 (SD_CS)
# SD slot opening, measured by caliper from underneath (2026-12-01): 26.1 mm from the display-end edge and 34.8 mm from
# the header-end edge of the 86 mm PCB, so 25.1 mm wide (about +/-0.7 mm: the calipers can't reach the edge exactly).
SD_SLOT_Y0, SD_SLOT_Y1 = 26.1, 86.0 - 34.8               # front-view y of the opening
SD_WALL = 0.30                                           # metal shell thickness (assumed)
SD_CARD_W, SD_CARD_L, SD_CARD_T = 24.0, 32.0, 2.10       # full-size SD card
SD_CARD_OUT = 17.7                                       # card sticks out this far beyond the PCB edge (measured)
SD_CARD_BELOW_TOP = 6.90                                 # card bottom this far below the display's top surface (measured)
SPACER = 2.54                                            # header plastic height
SOCKET_H = 8.5                                           # female header socket body height on host
SOCKET_TAIL = 3.0                                        # socket tail length below host board top

MAIN_PINS = ["VCC", "GND", "CS", "RESET", "DC", "SDI(MOSI)", "SCK", "LED",
             "SDO(MISO)", "T_CLK", "T_CS", "T_DIN", "T_DO", "T_IRQ"]
SD_PINS = ["SD_CS", "SD_MOSI", "SD_MISO", "SD_SCK"]


def fp(fx, fy):
    """front-view -> footprint coords (mm, y down)"""
    return round(fx - P1X, 4), round(fy - P1Y, 4)


def u():
    return str(uuid.uuid4())


# ---------------------------------------------------------------- footprint
def line(layer, a, b, w):
    return (f'\t(fp_line (start {a[0]} {a[1]}) (end {b[0]} {b[1]})\n'
            f'\t\t(stroke (width {w}) (type solid)) (layer "{layer}") (uuid "{u()}"))\n')


def rect(layer, a, b, w):
    return (f'\t(fp_rect (start {a[0]} {a[1]}) (end {b[0]} {b[1]})\n'
            f'\t\t(stroke (width {w}) (type solid)) (fill no) (layer "{layer}") (uuid "{u()}"))\n')


def circle(layer, c, r, w):
    return (f'\t(fp_circle (center {c[0]} {c[1]}) (end {round(c[0] + r, 4)} {c[1]})\n'
            f'\t\t(stroke (width {w}) (type solid)) (fill no) (layer "{layer}") (uuid "{u()}"))\n')


def text(kind, val, pos, layer, size=1.0, hide=False):
    h = " (hide yes)" if hide else ""
    return (f'\t(property "{kind}" "{val}" (at {pos[0]} {pos[1]} 0) (layer "{layer}"){h} (uuid "{u()}")\n'
            f'\t\t(effects (font (size {size} {size}) (thickness {round(size * 0.15, 3)}))))\n')


def ftext(val, pos, layer, size=1.0):
    return (f'\t(fp_text user "{val}" (at {pos[0]} {pos[1]} 0) (layer "{layer}") (uuid "{u()}")\n'
            f'\t\t(effects (font (size {size} {size}) (thickness {round(size * 0.15, 3)}))))\n')


def tht_pad(num, pos, shape):
    return (f'\t(pad "{num}" thru_hole {shape} (at {pos[0]} {pos[1]}) (size 1.7 1.7) (drill 1.0)\n'
            f'\t\t(layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{u()}"))\n')


def footprint():
    tl, br = fp(0, 0), fp(PCB_W, PCB_H)
    s = (f'(footprint "{NAME}"\n\t(version 20241229)\n\t(generator "pcbnew")\n\t(generator_version "9.0")\n'
         f'\t(layer "F.Cu")\n'
         f'\t(descr "MSP2806 2.8in 240x320 ILI9341 SPI TFT module with XPT2046 touch and SD socket, '
         f'50x86mm, 1x14 2.54mm header J2 (+ optional 1x04 SD header J4), plugged into 8.5mm female sockets, 4x M3 holes 44.00x76.08mm, '
         f'https://www.lcdwiki.com/2.8inch_SPI_Module_ILI9341_SKU:MSP2807")\n'
         f'\t(tags "TFT LCD display module ILI9341 SPI 2.8 MSP2806 MSP2807")\n')
    s += text("Reference", "DS**", (tl[0] + PCB_W / 2, tl[1] - 1.2), "F.SilkS")
    s += text("Value", NAME, (tl[0] + PCB_W / 2, br[1] + 1.2), "F.Fab")
    s += text("Datasheet", "https://www.lcdwiki.com/2.8inch_SPI_Module_ILI9341_SKU:MSP2807", (0, 0), "F.Fab", hide=True)
    s += text("Description", "2.8in 240x320 SPI TFT module (ILI9341, XPT2046 touch, SD)", (0, 0), "F.Fab", hide=True)
    s += '\t(attr through_hole)\n'

    # Fab: PCB, LCD backlight outline, active area
    s += rect("F.Fab", tl, br, 0.1)
    s += rect("F.Fab", fp(LCD['x'], LCD['y']), fp(LCD['x'] + LCD['w'], LCD['y'] + LCD['h']), 0.1)
    s += rect("F.Fab", fp(AA['x'], AA['y']), fp(AA['x'] + AA['w'], AA['y'] + AA['h']), 0.1)
    s += ftext("${REFERENCE}", fp(PCB_W / 2, AA['y'] + AA['h'] / 2), "F.Fab", 2.0)
    s += ftext("Active area", fp(PCB_W / 2, AA['y'] + AA['h'] / 2 + 4), "F.Fab", 1.5)
    # pin-1 chamfer marker on fab

    # Silk: module outline offset 0.11, pin 1 marker
    o = 0.11
    s += rect("F.SilkS", (round(tl[0] - o, 3), round(tl[1] - o, 3)), (round(br[0] + o, 3), round(br[1] + o, 3)), 0.12)
    s += line("F.SilkS", (-1.27, 1.6), (1.27, 1.6), 0.12)  # under pin 1 inside? keep simple marker below
    s += line("F.SilkS", (-1.6, -1.27), (-1.6, 1.27), 0.12)

    # Courtyard
    c = 0.5
    s += rect("F.CrtYd", (round(tl[0] - c, 2), round(tl[1] - c, 2)), (round(br[0] + c, 2), round(br[1] + c, 2)), 0.05)

    # J2 main header
    for i, name in enumerate(MAIN_PINS):
        s += tht_pad(i + 1, (round(i * PITCH, 4), 0), "rect" if i == 0 else "circle")
    # J4 SD header (optional)
    for i, name in enumerate(SD_PINS):
        s += tht_pad(15 + i, fp(J4_X0 + i * PITCH, J4_Y), "rect" if i == 0 else "circle")
    s += ftext("SD", fp(J4_X0 + 1.5 * PITCH, J4_Y + 2.2), "F.Fab", 1.0)
    # Mounting holes (NPTH, M3) with 4.7mm keep-out circles on fab
    for h in HOLES:
        s += (f'\t(pad "" np_thru_hole circle (at {fp(*h)[0]} {fp(*h)[1]}) (size {HOLE_D} {HOLE_D}) '
              f'(drill {HOLE_D}) (layers "*.Cu" "*.Mask") (uuid "{u()}"))\n')
        s += circle("F.Fab", fp(*h), 2.35, 0.1)

    s += (f'\t(embedded_fonts no)\n'
          f'\t(model "${{KIPRJMOD}}/{LIB}.3dshapes/{NAME}.step"\n'
          f'\t\t(offset (xyz 0 0 0)) (scale (xyz 1 1 1)) (rotate (xyz 0 0 0)))\n)\n')
    with open(f"{OUT}/{LIB}.pretty/{NAME}.kicad_mod", "w") as f:
        f.write(s)


# ---------------------------------------------------------------- symbol
def symbol():
    # left side: power + display SPI; right side: touch + SD
    left = [(1, "VCC", "power_in"), (2, "GND", "power_in"), None,
            (3, "CS", "input"), (4, "RESET", "input"), (5, "DC", "input"),
            (6, "SDI(MOSI)", "input"), (7, "SCK", "input"), (9, "SDO(MISO)", "tri_state"),
            (8, "LED", "input")]
    right = [(10, "T_CLK", "input"), (11, "T_CS", "input"), (12, "T_DIN", "input"),
             (13, "T_DO", "tri_state"), (14, "T_IRQ", "output"), None,
             (15, "SD_CS", "input"), (16, "SD_MOSI", "input"), (17, "SD_MISO", "tri_state"),
             (18, "SD_SCK", "input")]
    n = max(len(left), len(right))
    top = 2.54 * ((n - 1) // 2 + 1)
    W = 12.7
    pins = ""
    for side, lst in (("L", left), ("R", right)):
        for i, p in enumerate(lst):
            if p is None:
                continue
            num, nm, typ = p
            y = round(top - 2.54 * (i + 1), 2)
            x, ang = (-(W + 5.08), 0) if side == "L" else (W + 5.08, 180)
            pins += (f'\t\t\t(pin {typ} line (at {x} {y} {ang}) (length 5.08)\n'
                     f'\t\t\t\t(name "{nm}" (effects (font (size 1.27 1.27))))\n'
                     f'\t\t\t\t(number "{num}" (effects (font (size 1.27 1.27)))))\n')
    bot = round(top - 2.54 * (n + 1), 2)
    prop = lambda k, v, x, y, hide=False, j="": (
        f'\t\t(property "{k}" "{v}" (at {x} {y} 0)\n\t\t\t(effects (font (size 1.27 1.27)){j}'
        f'{" (hide yes)" if hide else ""}))\n')
    s = ('(kicad_symbol_lib\n\t(version 20241209)\n\t(generator "kicad_symbol_editor")\n\t(generator_version "9.0")\n'
         f'\t(symbol "{NAME}"\n\t\t(exclude_from_sim no) (in_bom yes) (on_board yes)\n')
    s += prop("Reference", "DS", -W, top + 1.27, j=" (justify left)")
    s += prop("Value", NAME, -W, bot - 1.27, j=" (justify left)")
    s += prop("Footprint", f"{LIB}:{NAME}", 0, bot - 3.81, hide=True)
    s += prop("Datasheet", "https://www.lcdwiki.com/2.8inch_SPI_Module_ILI9341_SKU:MSP2807", 0, bot - 6.35, hide=True)
    s += prop("Description", "2.8in 240x320 TFT module, ILI9341 4-wire SPI, XPT2046 resistive touch, SD card socket", 0, bot - 8.89, hide=True)
    s += prop("ki_keywords", "TFT LCD display ILI9341 XPT2046 SPI touch MSP2806", 0, 0, hide=True)
    s += (f'\t\t(symbol "{NAME}_0_1"\n'
          f'\t\t\t(rectangle (start {-W} {top}) (end {W} {bot})\n'
          f'\t\t\t\t(stroke (width 0.254) (type default)) (fill (type background))))\n'
          f'\t\t(symbol "{NAME}_1_1"\n{pins}\t\t)\n'
          f'\t\t(embedded_fonts no)\n\t)\n)\n')
    with open(f"{OUT}/{LIB}.kicad_sym", "w") as f:
        f.write(s)


# ---------------------------------------------------------------- 3D model
def m(fx, fy):
    """front-view -> model coords (x right, y up), origin at J2 pin 1"""
    return fx - P1X, P1Y - fy


def box(x0, y0, x1, y1, z0, z1):
    """front-view rectangle (x0,y0)-(x1,y1), z range"""
    ax, ay = m(x0, y0)
    bx, by = m(x1, y1)
    return (cq.Workplane("XY").box(abs(bx - ax), abs(by - ay), z1 - z0, centered=False)
            .translate((min(ax, bx), min(ay, by), z0)))


def model():
    z0 = SOCKET_H                   # male header plastic sits on top of the female sockets
    z_pcb0 = z0 + SPACER            # module PCB back face sits on header plastic
    z_pcb1 = z_pcb0 + PCB_T
    z_tape1 = z_pcb1 + TAPE_T
    z_lcd1 = z_tape1 + LCD['t']

    pcb = box(0, 0, PCB_W, PCB_H, z_pcb0, z_pcb1)
    for h in HOLES + [(J4_X0 + i * PITCH, J4_Y) for i in range(4)]:
        d = HOLE_D if h in HOLES else 1.0
        x, y = m(*h)
        pcb = pcb.cut(cq.Workplane("XY").circle(d / 2).extrude(PCB_T + 1).translate((x, y, z_pcb0 - 0.5)))
    for i in range(14):
        x, y = m(P1X + i * PITCH, P1Y)
        pcb = pcb.cut(cq.Workplane("XY").circle(0.5).extrude(PCB_T + 1).translate((x, y, z_pcb0 - 0.5)))

    tape = box(LCD['x'] + 0.5, LCD['y'] + 0.5, LCD['x'] + LCD['w'] - 0.5, LCD['y'] + LCD['h'] - 0.5, z_pcb1, z_tape1)
    lcd = box(LCD['x'], LCD['y'], LCD['x'] + LCD['w'], LCD['y'] + LCD['h'], z_tape1, z_lcd1 - 0.05)
    # glass + active area as a thin top layer
    glass = box(LCD['x'] + 0.6, LCD['y'] + 0.4, LCD['x'] + LCD['w'] - 0.6, LCD['y'] + 61.5, z_lcd1 - 0.05, z_lcd1)
    aa = box(AA['x'], AA['y'], AA['x'] + AA['w'], AA['y'] + AA['h'], z_lcd1, z_lcd1 + 0.01)
    fpc = box(14.0, LCD['y'] + LCD['h'] - 4.5, 36.0, LCD['y'] + LCD['h'], z_lcd1 - 0.05, z_lcd1)

    # SD card socket on the back (outline from drawing back view; height measured: PCB + screen 4.5 mm, 7.5 mm overall)
    sd = box(0.9, 24.6, 19.9, 53.9, z_pcb0 - SD_T, z_pcb0)
    # the card slot: open at the board-edge side (front-view x = 0.9), closed at the far end
    sd_cav = box(0.5, SD_SLOT_Y0, 19.9 - SD_WALL, SD_SLOT_Y1, z_pcb0 - SD_T + SD_WALL, z_pcb0 - 0.2)
    sd = sd.cut(sd_cav)
    # a full-size card sticking out SD_CARD_OUT past the board edge
    card_z0 = z_lcd1 - SD_CARD_BELOW_TOP
    card_x1 = SD_CARD_L - SD_CARD_OUT
    card_yc = (SD_SLOT_Y0 + SD_SLOT_Y1) / 2
    card = box(card_x1 - SD_CARD_L, card_yc - SD_CARD_W / 2, card_x1, card_yc + SD_CARD_W / 2, card_z0, card_z0 + SD_CARD_T)
    # a few back-side SMD parts are omitted (all < 2.2 mm)

    # J2 (1x14) and J4 (1x04 SD) headers: plastic + pins (long tail toward host board)
    def header(fx0, fy, n):
        hx0, hy = m(fx0 - 1.27, fy - 1.27)
        body = (cq.Workplane("XY").box(n * PITCH, PITCH, SPACER, centered=False)
                .translate((hx0, hy - PITCH, z0)).edges("|Z").chamfer(0.25))
        pp = None
        for i in range(n):
            x, y = m(fx0 + i * PITCH, fy)
            p = (cq.Workplane("XY").rect(0.64, 0.64).extrude(5.84 + (z_pcb1 - z0) + 1.19)
                 .translate((x, y, z0 - 5.84)).faces("<Z").chamfer(0.2))
            pp = p if pp is None else pp.union(p)
        return body, pp

    # female sockets on the host board for J2 and J4
    def socket(fx0, fy, n):
        hx0, hy = m(fx0 - 1.27, fy - 1.27)
        body = (cq.Workplane("XY").box(n * PITCH, PITCH, SOCKET_H, centered=False)
                .translate((hx0, hy - PITCH, 0)))
        tails = None
        for i in range(n):
            x, y = m(fx0 + i * PITCH, fy)
            body = body.cut(cq.Workplane("XY").rect(1.0, 1.0).extrude(6.5)
                            .translate((x, y, SOCKET_H - 6.5)))
            t = (cq.Workplane("XY").rect(0.6, 0.3).extrude(SOCKET_TAIL + 0.5)
                 .translate((x, y, -SOCKET_TAIL)))
            tails = t if tails is None else tails.union(t)
        return body, tails

    plastic, pins = header(P1X, P1Y, 14)
    sd_plastic, sd_pins = header(J4_X0, J4_Y, 4)
    plastic = plastic.union(sd_plastic)
    pins = pins.union(sd_pins)
    sock, stails = socket(P1X, P1Y, 14)
    sd_sock, sd_stails = socket(J4_X0, J4_Y, 4)
    sock = sock.union(sd_sock)
    stails = stails.union(sd_stails)

    a = cq.Assembly(name=NAME)
    a.add(pcb, name="pcb", color=cq.Color(0.70, 0.08, 0.08))
    a.add(tape, name="tape", color=cq.Color(0.1, 0.1, 0.1))
    a.add(lcd, name="backlight", color=cq.Color(0.85, 0.85, 0.85))
    a.add(glass, name="glass", color=cq.Color(0.25, 0.25, 0.28))
    a.add(aa, name="active_area", color=cq.Color(0.05, 0.05, 0.08))
    a.add(fpc, name="fpc", color=cq.Color(0.80, 0.55, 0.15))
    a.add(sd, name="sd_socket", color=cq.Color(0.75, 0.75, 0.78))
    a.add(card, name="sd_card", color=cq.Color(0.10, 0.10, 0.45))
    a.add(plastic, name="header_body", color=cq.Color(0.1, 0.1, 0.1))
    a.add(pins, name="header_pins", color=cq.Color(0.85, 0.75, 0.35))
    a.add(sock, name="socket_body", color=cq.Color(0.12, 0.12, 0.12))
    a.add(stails, name="socket_tails", color=cq.Color(0.85, 0.75, 0.35))
    a.save(f"{OUT}/{LIB}.3dshapes/{NAME}.step")
    # combined solid also as STL for quick preview
    comp = a.toCompound()
    cq.exporters.export(cq.Workplane().add(comp), "/home/claude/work/preview.stl")


footprint()
symbol()
model()
print("done")
