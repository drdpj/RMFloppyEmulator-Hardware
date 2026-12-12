# Bill of materials (one unit, excluding the PCB)

Prices are indicative UK prices inc. VAT, not checked live. "Have" = already on your invoices (Nov-Dec 2026).

## Electronics

| Ref | Qty | Part | Suggested UK source | Approx £ | Have? |
| --- | --- | --- | --- | --- | --- |
| A1 | 1 | Raspberry Pi **Pico 2** (RP2350), plain, no headers: the board uses the castellated SMD pads. The original Pico (RP2040) will not work. | Pimoroni, The Pi Hut, Kitronik, Farnell, RS | 4-5 | No |
| U2, U3 | 2 | Texas Instruments MAX3232CD, SOIC-16 | RS 528258 | 0.86 each | Yes: 10 (RS inv. 2224093029 and 2224184727) |
| C1-C10 | 10 | 100 nF, 50 V, X7R, ±10% ceramic. Built and tested with 0603 (Yageo CS0603KRX7R9BB104); 0805 also fits (see note 1) | RS 1988211 (0603); RS 205-3307 (KEMET C0805J104K5RACAUTO, 0805, pack of 25, £4.05 ex VAT) | 0.03-0.20 each | Yes: 100 x 0603 |
| D1 | 1 | Schottky diode: schematic says MBR0520LT1G, SOD-123 | RS | 0.19 each | Substitute: 10 x onsemi MBR130LSFT1G, RS 7737715 (see note 2) |
| J5 | 1 | 8-pin 262° DIN socket, PCB mount, Lumberg-style (FM6728 footprint) | Switch Electronics 553363 | 1.26 each | Yes: 5 (inv. 2883748) |
| DS1 | 1 | MSP2806 2.8" 240x320 SPI TFT, with SD socket. The controller can be ILI9341 or ST7789. The touch panel is not used. | AliExpress | 6-9 | No |
| SW1 | 1 | EC11 rotary encoder with push switch, 15 mm shaft, M7 bushing, locating lug. Suggested: Bourns PEC11R-4215F-S0024 (24 detents), or Alps EC11E15244G1. | Farnell, RS, Mouser UK, Rapid | 1.50-3 | No |
| - | 1 | Knob for the EC11's 6 mm shaft (check D-flat or knurled to match the shaft) | Farnell, RS, Rapid, eBay | 1-2 | No |
| - | 5 | Short flexible wires and a little heatshrink, from the encoder's five pins to the SW1 header | Any | 1 | Probably |
| - | 1 | Micro-USB cable (Pico 2 power and data) | Anywhere | 2 | Probably |
| - | 1 | microSD card (the display's socket) | Anywhere | 5 | Probably |

| - | 2 | 8-pin DIN plug (262°, 8-way), solder cup, for the 480Z lead. Or reuse RM's own disc unit lead, which is wired the same way. | Switch Electronics, Farnell, RS | 2-3 each | No |
| - | 1m | Multicore cable, at least 7 cores (pins 1-5, 7 and 8) with an overall screen if you can | Farnell, RS, Rapid | 3-5 | No |

The 480Z lead is a plug-to-plug crossover: see [Cable](#cable).

## Headers (eBay, 2.54 mm pitch, single row)

| Ref | Qty | Pins | Overall length | Notes |
| --- | --- | --- | --- | --- |
| SW1 | 1 | 1x5 | 12.70 mm | Male pin header. **Required**. The encoder's five wires are soldered to its pins and heatshrinked, and it is then soldered into SW1. |
| DS1 | 1 | 1x14 | 35.56 mm | **Female** socket, for the display's main header (display and power; the touch lines on it are not connected). The pads span 33.02 mm. |
| DS1 | 1 | 1x4 | 10.16 mm | **Female** socket, for the display's SD card header. The pads span 7.62 mm, 81 mm from the 14-way. |
| J1 DEBUG | 1 | 1x6 | 15.24 mm | Male pin header. *Optional*: only for debug connectivity. |
| J2 RS232 | 1 | 1x7 | 17.78 mm | Male pin header. *Optional*. |
| J3 OLED | 1 | 1x4 | 10.16 mm | Male pin header. *Optional*. |

All the pads are 1.7 mm with 1.0 mm drills, so standard 0.64 mm square pins fit. The case's `DISP_LIFT` of 1.6 mm assumes the display stands that much higher than the KiCad 3D model.

## Cable

The board's DIN socket is wired the way the back of the MD1 was, so it takes RM's own disc unit lead: a symmetric null modem, 1-5, 2-7, 3-8, 4-4, with pin 6 not connected. It is the same lead either way round.

![Cable wiring](cable.svg)

| Unit plug pin | Carries | 480Z plug pin |
| --- | --- | --- |
| 1 | CTS to the 480Z | 5 |
| 2 | DCD to the 480Z | 7 |
| 3 | RxD to the 480Z | 8 |
| 4 | Signal earth | 4 |
| 5 | RTS from the 480Z | 1 |
| 7 | DTR from the 480Z | 2 |
| 8 | TxD from the 480Z | 3 |

The plug's pin face is the mirror image of the socket's, so go by the numbers moulded on the connectors and check with a meter before connecting. Details: the firmware repo's `docs/hardware.md`.

## Soldering order

Work from the lowest parts to the tallest, so the board sits flat on the bench.

1. **ICs (U2, U3):** MAX3232CD, SOIC-16. Tack one corner pin, check the pin 1 dot and alignment, then do the rest (drag-solder or flux plus a fine tip).
2. **Capacitors (C1-C10):** 100 nF. Tin one pad, tack one end, then the other.
3. **Diode (D1):** the white bar (cathode) faces the Pico.
4. **Pico 2 (A1):** solder it by its castellated pads, checking it is flat and aligned first. Tack opposite corners, then do the rest. Match the USB socket end to the Pico outline on the silkscreen.
5. **Headers:** the 1x5 for SW1 (required), then the 1x14 and 1x4 female sockets for DS1. Fit the display while soldering the sockets, so the two rows are aligned with its pins. Add J1, J2 and J3 only if you want debug connectivity.
6. **DIN socket (J5):** last, as the tallest part (21.3 mm). Hold it flat to the board while you tack two pins, then do the rest and the shield tabs.

Before closing the case, solder the encoder's five wires to the SW1 header's pins and heatshrink each joint, then fit the encoder through the lid's pod with its nut.

## Enclosure

| Qty | Part | Source | Approx £ |
| --- | --- | --- | --- |
| ~60 g | PETG filament (base and lid, see README for print settings) | Any UK filament seller | 1-2 |
| 1 | M7x0.75 nut for the encoder bushing (normally supplied with the encoder) | With the encoder | - |

The case has no screws, because the board sits on pegs and the lid snaps on.

## Notes

1. The footprint for C1-C10 is 0805, but 0603 capacitors hand-solder across the pads fine, and that is what the prototype uses, but they are more fiddly than 0805, which is the better choice for a first build. Any 100 nF 0805 or 0603 will do, as long as it is X7R (it holds its capacitance over temperature and voltage, unlike Y5V or Z5U) and rated 16 V or more. The 0805 suggestion is the KEMET above, since the common Yageo CC0805KRX7R9BB104 (RS 669-8842) is only sold as a reel of 4000.
2. D1 is SOD-123 (MBR0520LT1G: 0.5 A, 20 V). The MBR130LSFT1G you bought is SOD-123FL (1 A, 30 V). It is electrically a drop-in and should hand-solder onto the SOD-123 pads, as the flat-lead package is a little wider. Check that the footprint fits when you build the first one.
3. The unit cost is about £17-25, depending on the display and encoder.
