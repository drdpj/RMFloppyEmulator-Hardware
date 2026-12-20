# Bill of materials and build guide

For one unit, without the PCB (order that from the Gerbers in `RMFloppyEmulator/jlcpcb/`).

## Electronics

| Ref | Qty | Part | Suggested UK source |
| --- | --- | --- | --- |
| A1 | 1 | Raspberry Pi **Pico 2** (RP2350), plain, no headers: the board uses its castellated pads. The original Pico (RP2040) will not work. | Pimoroni, The Pi Hut, Kitronik, Farnell, RS |
| U2, U3 | 2 | Texas Instruments MAX3232CD, SOIC-16 | RS 528258 |
| C1-C10 | 10 | 100 nF, 50 V, X7R, ±10% ceramic, 0805 or 0603 (see note 1). 0603: Yageo CS0603KRX7R9BB104, RS 1988211. 0805: KEMET C0805J104K5RACAUTO, RS 205-3307. | RS |
| D1 | 1 | Schottky diode, SOD-123: MBR0520LT1G, or the onsemi MBR130LSFT1G (SOD-123FL, 1 A 30 V), RS 7737715, which also fits the pads | RS |
| J5 | 1 | 8-pin 262° DIN socket, PCB mount: the FM6728 type, or Deltron 671-0801 (see note 2) | Switch Electronics 553363; Deltron 671-0801: Mouser |
| DS1 | 1 | MSP2806 2.8" 240x320 SPI TFT with SD socket, **ILI9341 controller**, **PCB 50 x 86 mm** (see note 4). The active area is 43.2 x 57.6 mm. The touch panel is not used. | AliExpress |
| SW1 | 1 | EC11-type rotary encoder with push switch: 6 mm D-flat shaft (15 or 20 mm long), M7 bushing, locating lug. The prototype uses a generic 20-detent EC11. Options and the one setting that depends on the part are in note 3. | eBay, Amazon, AliExpress; Farnell, RS, Mouser UK |
| - | 1 | Knob for the EC11's 6 mm shaft (match D-flat or knurled to the shaft) | Farnell, RS, Rapid, eBay |
| - | 5 | Short flexible wires and a little heatshrink, from the encoder's five pins to the SW1 header | Any |
| - | 1 | Micro-USB cable (Pico 2 power and data) | Anywhere |
| - | 1 | microSD card in a microSD-to-SD adapter, for the display's full-size SD slot (a full-size SD card works too, but they are harder to find now) | Anywhere |

### Headers (2.54 mm pitch, single row)

| Ref | Qty | Pins | Overall length | Notes |
| --- | --- | --- | --- | --- |
| SW1 | 1 | 1x5 | 12.70 mm | Male pin header. **Required**: it takes the encoder's wires. |
| DS1 | 1 | 1x14 | 35.56 mm | **Female** socket, for the display's main header (display and power; the touch lines on it are not connected). The pads span 33.02 mm. |
| DS1 | 1 | 1x4 | 10.16 mm | **Female** socket, for the display's SD card header. The pads span 7.62 mm, 81 mm from the 14-way. |
| J1 DEBUG | 1 | 1x6 | 15.24 mm | Male pin header. *Optional*: only for debug connectivity. |
| J2 RS232 | 1 | 1x7 | 17.78 mm | Male pin header. *Optional*. |
| J3 OLED | 1 | 1x4 | 10.16 mm | Male pin header. *Optional*. |

All the pads are 1.7 mm with 1.0 mm drills, so standard 0.64 mm square pins fit.

### The 480Z lead

| Qty | Part | Suggested UK source |
| --- | --- | --- |
| 2 | 8-pin DIN plug (262°), solder cup. Or reuse RM's own disc unit lead, which is wired the same way. | Switch Electronics, Farnell, RS |
| 1 m | Multicore cable, at least 7 cores (pins 1-5, 7 and 8), screened if possible | Farnell, RS, Rapid |

How to wire it is under [Cable](#cable), below.

### Enclosure

| Qty | Part | Source |
| --- | --- | --- |
| ~60 g | PETG filament (base and lid; print settings are in the [enclosure notes](RMFloppyEmulator/Enclosure/README.md)) | Any UK filament seller |
| 1 | M7x0.75 nut for the encoder bushing (normally supplied with the encoder) | With the encoder |

The case has no screws: the board sits on pegs and the lid snaps on.

Total: about £17-25 per unit, depending on the display and encoder.

## Soldering order

Work from the lowest parts to the tallest, so the board sits flat on the bench.

1. **ICs (U2, U3):** MAX3232CD, SOIC-16. Tack one corner pin, check the pin 1 dot and alignment, then do the rest (drag-solder, or flux and a fine tip).
2. **Capacitors (C1-C10):** 100 nF. Tin one pad, tack one end, then the other.
3. **Diode (D1):** the white bar (cathode) faces the Pico.
4. **Pico 2 (A1):** solder it by its castellated pads. Check it is flat and aligned first, tack opposite corners, then do the rest. Match the USB socket end to the Pico outline on the silkscreen.
5. **Headers:** the 1x5 for SW1, then the 1x14 and 1x4 female sockets for DS1. Plug the display into the sockets while soldering them, so the two rows line up with its pins. Fit J1 only if you want debug connectivity. Fit J2 if you wish to wire a cable directly to the board, and J3 if you wish to use an OLED display and separate SD reader connected to the 4-pin header of DS1.
6. **DIN socket (J5):** last, as it is the tallest part (21.3 mm). Hold it flat to the board while you tack two pins, then do the rest and the shield tabs.

Before closing the case, solder the encoder's five wires to the SW1 header's pins and heatshrink each joint (or do this before fitting the header). Then fit the encoder through the lid's pod with its nut.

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

The plug's pin face is the mirror image of the socket's, so go by the numbers moulded on the connectors and check with a meter before connecting. More detail is in the firmware repo's `docs/hardware.md`.

## Notes

1. The footprint for C1-C10 is 0805. 0603 capacitors hand-solder across the pads, but they are more fiddly, so 0805 is the better choice for a first build. Any 100 nF part will do as long as it is X7R (it holds its capacitance over temperature and voltage, unlike Y5V or Z5U) and rated 16 V or more. The common Yageo CC0805KRX7R9BB104 (RS 669-8842) is only sold as a reel of 4000, hence the KEMET pack of 25.
2. J5 uses the `DIN-8SA_FM6728_Horizontal` footprint, which takes either of two sockets: the FM6728 type (the Switch Electronics socket) or the Deltron 671-0801. Their eight signal pins are in the same places, and all eight holes are 1.5 mm, as Deltron recommends. Their front (screen) pins differ, so the footprint has a pair of holes for each: the FM6728's tabs are 5 mm apart, 7.5 mm in front of pin 1's row, and the Deltron's pins are 10 mm apart (in line with pins 4 and 5), 9.9 mm in front, in 1.6 mm holes. Solder the pair your socket uses and leave the other empty. The Deltron is 19.5 mm tall, so it fits under the case's rear bump, which is sized for the 21.3 mm FM6728. A different make of DIN socket may have different pin positions, pin spacing or mounting tabs, so check its datasheet against the footprint and edit the footprint if they differ. Changing the socket's height or outline also affects the case.
3. **The encoder (SW1).** Any EC11-type encoder with a push switch fits the board and the case: the wires go to the SW1 header, and the lid takes an M7 bushing with a locating lug, with room for a body up to 18.7 x 16.2 mm. If your encoder's bushing, lug or body differs, see [Choosing an encoder](RMFloppyEmulator/Enclosure/README.md#choosing-an-encoder) for what to change in the lid. What differs between parts is how many detents (clicks) they have per pulse:
   - **One pulse per detent** works with the firmware's default, `rotary = full`. The prototype's encoder is one of these: a generic EC11 with 20 detents and 20 pulses, a 15 mm D-flat shaft and a 12.5 mm wide body, bought on eBay. Search eBay, Amazon or AliExpress for "EC11 rotary encoder 20 pulse 15mm D shaft switch"; they are about £1 each, often in packs of 5 or 10. Buy the bare encoder with five pins, not a KY-040 module: the module's circuit board doesn't fit the lid's pod. Bourns PEC11R-4215F-S0024 (24 detents, 24 pulses, 15 mm flatted shaft, with switch; Farnell, RS, Mouser UK) is a branded choice of the same kind.
   - **Two detents per pulse** needs `rotary = half` in `RMFE.CFG`, or "Knob" in the unit's settings; otherwise the knob steps only on every other click. Alps EC11E15244G1 (30 detents, 15 pulses, 20 mm D-flat shaft, with switch; Farnell 2064986, RS) is one of these.
   - If the knob turns the wrong way, add `,reverse` (`rotary = full,reverse`), or pick the reversed choice in the settings.

   The firmware's [SD card guide](https://github.com/drdpj/RMFloppyEmulator/blob/main/docs/sd-card.md) describes the `rotary` setting.
4. **The display (DS1).** Buy a module with an **ILI9341** controller and a **50 x 86 mm** PCB (2.8" diagonal, 240x320). The case, the header positions and the SD slot opening were all measured from a module of this size. The **ST7789V** version, about 81.7 mm long, doesn't work with this PCB design (it may work with the firmware, but not on this board), and it doesn't fit the case, even though its listing also says 2.8". Check the controller and PCB length in the listing before ordering.

