#!/usr/bin/env python3
"""
build_jakarta_diagrams.py: Jakarta station system overview, connection list and
DIN rail layout.

Drawn from docs/WIRING_JAKARTA.md (version 3.5) and BOM_Jakarta.md. If the
wiring changes, change the wiring document first and then this script.

Usage:
    python3 spring_2026_ID/diagrams/jakarta/build_jakarta_diagrams.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "docs" / "figures"))
import build_explainers as E  # noqa: E402

text, lines, rect, line, arrow, poly = (E.text, E.lines, E.rect, E.line,
                                        E.arrow, E.poly)
INK, SECOND, MUTED, AXIS, BAND = E.INK, E.SECOND, E.MUTED, E.AXIS, E.BAND

P12, P5, NET, USB, SIG = "#c00000", "#e07b00", "#00798a", "#1a4fc4", "#2e8b3a"
AC = "#6b3fa0"
BUS = "#8a8a85"
SOFT_P, SOFT_C, SOFT_O, SOFT_AC = "#fdeaea", "#e5eefb", "#e4f3e6", "#efe8f7"


def write(name, w, h, title, desc, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
           f'width="{w}" height="{h}" role="img" aria-labelledby="t d" '
           f'font-family="{E.FONT}"><title id="t">{E.esc(title)}</title>'
           f'<desc id="d">{E.esc(desc)}</desc>'
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>\n')
    (HERE / name).write_text(doc, encoding="utf-8")
    return name


def box(x, y, w, h, title, sub=(), fill="#ffffff", stroke=AXIS, ts=15):
    out = [rect(x, y, w, h, fill, stroke, 1.8, 8)]
    ty = y + (h - (len(sub) * 16 + ts)) / 2 + ts - 1 if sub else y + h / 2 + 5
    out.append(text(x + w / 2, ty, title, ts, INK, "middle", "bold"))
    for i, s in enumerate(sub):
        out.append(text(x + w / 2, ty + 19 + i * 16, s, 12.5, SECOND, "middle"))
    return "".join(out)


def overview():
    W, H = 1400, 1010
    b = [text(40, 40, "Jakarta station: system overview", 26, INK, weight="bold"),
         text(40, 66, "Mains powered with a UPS, PoE camera switched on and off "
              "with the Pi. Built, not yet deployed. Revision 4.0, December "
              "2026. Drawn from WIRING_JAKARTA.md version 3.5.", 14, SECOND)]

    # outside: building supply, UPS and ground rod
    b.append(text(40, 96, "Outside the enclosure", 13, SECOND, weight="bold"))
    b.append(box(280, 104, 190, 58, "Building power", ("220 V AC",), "#ffffff", AC))
    b.append(box(510, 104, 190, 58, "APC 900VA UPS", ("line-interactive",), "#ffffff", AC))
    b.append(arrow(470, 133, 508, 133, AC, 3))
    b.append(box(50, 104, 190, 58, "Ground rod", ("1.5 m copper",), SOFT_O, "#2e8b3a"))
    b.append(line(605, 162, 605, 222, AC, 3))
    b.append(text(617, 196, "220 V AC through the SP13 bulkhead", 12.5, SECOND))
    b.append(line(145, 162, 145, 222, SIG, 2.5, "5 4"))
    b.append(text(157, 196, "6 AWG, through an M16 gland", 12.5, SIG))

    # enclosure
    b.append(rect(30, 186, 1340, 649, "none", AXIS, 1.8, 14, "10 6"))
    b.append(text(1356, 206, "Inside the enclosure", 13, SECOND, "end", "bold"))
    b.append(box(50, 222, 190, 58, "Ground bar", (), "#ffffff", SIG))
    b.append(box(280, 222, 190, 58, "Surge protector", ("in parallel",), "#ffffff", AC))
    b.append(box(510, 222, 190, 58, "AC terminal blocks", ("L and N",), "#ffffff", AC))
    b.append(box(740, 222, 200, 58, "Mean Well SDR-120-12", ("220 V AC to 12 V DC",), "#ffffff", AC))
    b.append(line(240, 251, 278, 251, SIG, 2.5, "5 4"))
    b.append(text(259, 243, "PE", 12, SIG, "middle", "bold"))
    b.append(line(470, 251, 508, 251, AC, 2.5, "5 4"))
    b.append(arrow(700, 251, 738, 251, AC, 3))
    b.append(box(300, 310, 990, 46, "TB1: 12 V bus", (), SOFT_P, P12))
    b.append(line(840, 280, 840, 310, P12, 3))
    b.append(text(852, 300, "12 V DC (DC ground is not connected to AC earth)",
                  12.5, SECOND))

    # branches
    for cx, lbl in [(420, "5 A fuse"), (780, "5 A fuse"), (1220, "5 A fuse")]:
        b.append(line(cx, 356, cx, 372, P12, 3))
        b.append(box(cx - 50, 372, 100, 38, lbl, (), "#fff6e5", P12, 13))
        b.append(line(cx, 410, cx, 428, P12, 3))
    # compute
    b.append(rect(180, 440, 480, 100, SOFT_C, "#2a78d6", 2, 10))
    b.append(text(420, 462, "Pi stack", 15, INK, "middle", "bold"))
    b.append(box(196, 472, 140, 56, "Pi 5", ("8 GB, ORC-OS",), "#ffffff"))
    b.append(box(350, 472, 140, 56, "Witty Pi 5", ("12 V in, makes 5 V",), "#ffffff"))
    b.append(box(504, 472, 140, 56, "G469", ("Geekworm terminals",), "#ffffff"))
    b.append(arrow(420, 428, 420, 440, P12, 3.5))
    # fans
    b.append(box(700, 440, 160, 56, "Two fans", ("12 V",), SOFT_P, P12))
    b.append(arrow(780, 428, 780, 440, P12, 3.5))
    # relay
    b.append(box(1150, 470, 140, 62, "Relay module", ("channel 1 only",), SOFT_C))
    b.append(arrow(1220, 428, 1220, 470, P12, 3.5))
    b.append(arrow(660, 501, 1148, 501, SIG, 3))
    b.append(text(880, 523, "GPIO 24 switches the relay", 12.5, SIG, "middle", "bold"))
    b.append(arrow(1220, 532, 1220, 648, P12, 3.5))
    b.append(text(1232, 595, "12 V switched", 12.5, P12, weight="bold"))

    # bus and devices
    bus_y = 582
    b.append(line(420, 540, 420, bus_y, BUS, 3))
    b.append(line(105, bus_y, 1100, bus_y, BUS, 3))
    b.append(text(560, bus_y - 8, "from the Pi stack", 12.5, MUTED))
    devs = [
        (30, "Status LED", ("WS2812B",), "GPIO 18", SIG, "#ffffff", False),
        (200, "Power button", ("IP67, momentary",), "Pi J2 header", SIG, "#ffffff", False),
        (370, "SHT40", ("temp, humidity",), "I2C", SIG, "#ffffff", False),
        (540, "DS18B20", ("water probe",), "1-Wire, GPIO 4", SIG, SOFT_O, True),
        (710, "RG-15", ("rain gauge", "via SD16 bulkhead"), "UART, GPIO 14, 15", SIG, SOFT_O, True),
        (880, "Quectel EG25-G", ("LTE modem", "mPCIe-USB adapter"), "USB", USB, "#ffffff", False),
    ]
    for x, t, sub, via, col, fill, outside in devs:
        cx = x + 75
        b.append(line(cx, bus_y, cx, 648, col, 2.5))
        b.append(text(cx + 8, 636, via, 11.5, col, weight="bold"))
        b.append(box(x, 648, 150, 80, t, sub, fill, "#2e8b3a" if outside else AXIS))
    b.append(line(1100, bus_y, 1100, 648, NET, 2.5))
    b.append(text(1092, 636, "Ethernet", 11.5, NET, "end", "bold"))
    b.append(box(1060, 648, 240, 80, "PoE switch", ("LINOVISION, 12 V in",), SOFT_C))
    b.append(text(430, 770, "DS18B20 uses a PG9 gland. The RG-15 cable enters through "
                  "the SD16 bulkhead.", 12.5, SECOND, "middle"))

    # outside
    b.append(line(955, 728, 955, 850, USB, 2.5))
    b.append(text(945, 800, "main and diversity cables", 11.5, USB, "end"))
    b.append(box(855, 850, 200, 70, "Puck antenna", ("Proxicast ANT-122-S02",), SOFT_O, "#2e8b3a"))
    b.append(line(1180, 728, 1180, 850, NET, 2.5))
    b.append(text(1192, 800, "Cat6, CNLINKO bulkhead", 11.5, NET))
    b.append(box(1080, 850, 200, 70, "ANNKE C1200", ("PoE camera, built-in IR",), SOFT_O, "#2e8b3a"))

    # notes and legend
    b.append(rect(30, 850, 380, 140, BAND, AXIS, 1.5, 10))
    b.append(text(46, 874, "If the mains fails", 14, INK, weight="bold"))
    b.append(lines(46, 896, [
        "The UPS supplies 220 V from its own battery.",
        "The station keeps running with no change on",
        "the DC side. Runtime is about 3 to 5 hours at",
        "a typical load of 12 to 15 W.",
    ], 12.5, SECOND, gap=1.4))
    lx = 440
    b.append(rect(lx, 850, 380, 150, "#ffffff", AXIS, 1.5, 10))
    items = [(AC, "220 V AC"), (P12, "12 V power"), (NET, "Ethernet / PoE"),
             (USB, "USB and antenna"), (SIG, "GPIO, I2C, UART, 1-Wire, ground")]
    for i, (c, l) in enumerate(items):
        yy = 874 + i * 20
        b.append(line(lx + 14, yy - 4, lx + 44, yy - 4, c, 3.5))
        b.append(text(lx + 54, yy, l, 12.5, SECOND))
    b.append(rect(lx + 14, 970, 30, 14, SOFT_O, "#2e8b3a", 1.5, 3))
    b.append(text(lx + 54, 982, "Outside the enclosure", 12.5, SECOND))
    return write("jakarta_overview.svg", W, H, "Jakarta station system overview",
                 "Building mains power goes through an APC UPS to AC terminal "
                 "blocks, a surge protector in parallel and a Mean Well 12 V "
                 "supply. A 12 V terminal block feeds three fused branches: the "
                 "Pi stack through the Witty Pi 5, two fans, and a relay that "
                 "switches the PoE switch and camera. The Pi stack connects to "
                 "the status LED, button, SHT40, DS18B20, RG-15, modem and PoE "
                 "switch.", "".join(b))


def connections():
    rows = [
        ("Building 220 V AC", "APC 900VA UPS", "Wall plug",
         "The UPS is a stand-alone unit with no wiring to the 12 V side"),
        ("UPS output", "SP13 AC bulkhead, AC terminal blocks",
         "Brown L, blue N, green and yellow PE", "2.5 mm² (14 AWG) or larger, stranded"),
        ("AC terminal blocks", "SDR-120-12 and surge protector",
         "L and N bus, two blocks each", "The surge protector is in parallel and does not pass power"),
        ("SDR-120-12 12 V", "TB1", "18 AWG solid, red and black",
         "DC ground is separate from AC earth"),
        ("TB1 12 V (compute)", "5 A fuse F3, Witty Pi 5 VIN", "Red",
         "The Witty Pi 5 makes 5 V for the Pi and G469"),
        ("TB1 12 V (camera)", "5 A fuse F2, relay, PoE switch 12 V in", "Red",
         "Relay contacts switch the 12 V"),
        ("TB1 12 V (fans)", "5 A fuse F4, two fans", "Red and black",
         "No heater or hygrostat is fitted"),
        ("G469 GPIO 24", "Relay input 1", "Blue",
         "Active high. Relay power is 5 V and ground from the G469"),
        ("G469 GPIO 18", "WS2812B data", "Green",
         "One RGB status LED; 5 V on G469 pin 2, ground on pin 14"),
        ("Pi 5 J2 header", "Power button", "White 22 AWG pair",
         "Short press: on or clean shutdown. Hold 3 s: maintenance mode"),
        ("G469 GPIO 2 and 3", "SHT40, address 0x44", "STEMMA QT cable",
         "Inside the enclosure"),
        ("G469 GPIO 4", "DS18B20 probe", "1-Wire, 4.7 kΩ pull-up",
         "Outside, through a PG9 gland"),
        ("G469 GPIO 14 and 15; TB1 12 V", "RG-15 rain gauge",
         "Shielded Cat5, 3.3 V serial",
         "SD16 bulkhead, then lever connectors. Check each cable for continuity"),
        ("Pi 5 Ethernet", "PoE switch uplink", "Short Ethernet cable",
         "PoE port goes by 10 ft Cat6 through the CNLINKO bulkhead to the camera"),
        ("Pi 5 USB", "Modem through the mPCIe-USB adapter", "USB",
         "Main and diversity pigtails to the puck antenna"),
        ("Ground bar", "Ground rod", "6 AWG copper, green and yellow",
         "Through an M16 gland. Target below 25 ohm"),
    ]
    W = 1400
    top = 120
    rh = 50
    b = [text(40, 40, "Jakarta station: connection list", 26, INK, weight="bold"),
         text(40, 66, "Revision 4.0, December 2026. Drawn from "
              "WIRING_JAKARTA.md version 3.5.", 14, SECOND)]
    cols = [40, 340, 700, 1040]
    b.append(rect(30, 90, 1340, 36, BAND, "none", 0, 6))
    for x, h in zip(cols, ["From", "To", "Wire or signal", "Notes"]):
        b.append(text(x, 114, h, 14, INK, weight="bold"))
    for i, r in enumerate(rows):
        y0 = top + 28 + i * rh
        if i % 2:
            b.append(rect(30, y0 - 18, 1340, rh, "#fafaf8", "none", 0, 0))
        for x, cell, w in zip(cols, r, (28, 28, 26, 44)):
            parts, cur = [], ""
            for word in cell.split():
                if len(cur) + len(word) + 1 > w:
                    parts.append(cur)
                    cur = word
                else:
                    cur = (cur + " " + word).strip()
            parts.append(cur)
            b.append(lines(x, y0 + 4, parts, 13.5,
                           INK if x == cols[0] else SECOND, gap=1.25))
    yb = top + 28 + len(rows) * rh + 14
    b.append(rect(30, yb, 1340, 70, BAND, AXIS, 1.5, 10))
    b.append(text(46, yb + 26, "Fuses: three 5 A fuses, F2 (camera), F3 (compute) "
                  "and F4 (fans). GPIO numbers are Raspberry Pi GPIO numbers on "
                  "the Geekworm G469 terminals.", 13.5, SECOND))
    b.append(text(46, yb + 50, "Route DC low-voltage wiring over the top of the "
                  "upper rail. AC wiring runs between the two rails only.",
                  13.5, SECOND))
    return write("jakarta_connections.svg", W, yb + 90,
                 "Jakarta station connection list",
                 "A table of the connections from building power through the "
                 "UPS, surge protector and 12 V supply to the terminal block, "
                 "fused branches, relay, PoE switch, Pi stack, sensors, status "
                 "LED, button, modem, camera and ground rod.", "".join(b))


def rails():
    W, H = 1300, 780
    S = 3.0          # pixels per millimetre
    X0 = 100
    b = [text(650, 40, "Jakarta ORC Station — DIN Rail Layout", 28, INK,
              "middle", "bold"),
         text(650, 66, "PLANNED LAYOUT from WIRING_JAKARTA.md version 3.5. "
              "The assembled arrangement differs: see docs/images/assembly/"
              "jakarta_enclosure_final.png", 14, SECOND, "middle")]
    b.append(rect(40, 90, 1220, 470, "#f6f6f4", AXIS, 2.5, 6))
    b.append(text(60, 118, "VEVOR enclosure backplate (about 370 mm internal "
                  "width). Widths are from the March drawing.", 15, INK,
                  weight="bold"))

    def rail(y, label, items, used_note):
        out = [text(60, y - 14, label, 16, INK, weight="bold"),
               rect(X0 - 10, y, 350 * S + 20, 10, "#b9b9b6", "none", 0, 3)]
        x = X0
        for name, sub, mm, fill, edge in items:
            w = mm * S
            out.append(rect(x, y + 16, w, 96, fill, edge, 2.5, 4))
            out.append(text(x + w / 2, y + 52, name, 14.5, INK, "middle"))
            for i, s in enumerate(sub):
                out.append(text(x + w / 2, y + 72 + i * 15, s, 11.5, SECOND,
                                "middle"))
            out.append(text(x + w / 2, y + 134, f"{mm:g} mm", 12, INK,
                            "middle", "bold"))
            x += w + 6
        out.append(text(60, y + 156, used_note, 12.5, INK, weight="bold"))
        return "".join(out)

    red, redS = "#fdeaea", "#c00000"
    amb, ambS = "#fff3e0", "#e07b00"
    blu, bluS = "#e5eefb", "#2a78d6"
    grn, grnS = "#e0f2f1", "#00695c"
    b.append(rail(170, "UPPER RAIL: POWER", [
        ("Surge", ("protector",), 36, red, redS),
        ("SDR-120-12", ("220 V AC to 12 V",), 40, red, redS),
        ("TB1", ("12 V bus",), 60, red, redS),
        ("F2", ("5 A", "camera"), 25, amb, ambS),
        ("F3", ("5 A", "compute"), 25, amb, ambS),
        ("F4", ("5 A", "fans"), 25, amb, ambS),
    ], "211 mm of 350 mm used"))
    b.append(rail(380, "LOWER RAIL: COMPUTE", [
        ("Pi stack", ("Pi 5, Witty Pi 5, G469",), 85, blu, bluS),
        ("PoE switch", ("LINOVISION",), 50, grn, grnS),
        ("Relay", ("4-SPDT, GPIO 24",), 88, blu, bluS),
    ], "223 mm of 350 mm used"))

    b.append(rect(40, 580, 1220, 150, "#fffbe6", AXIS, 1.5, 6))
    b.append(text(60, 610, "MOUNTING NOTES", 16, INK, weight="bold"))
    b.append(lines(60, 636, [
        "1. Route DC low-voltage wiring over the top of the upper rail. AC wiring "
        "(L, N, PE) runs between the two rails only.",
        "2. The surge protector is in parallel across the AC line. It and the "
        "PSU use the same AC terminal blocks.",
        "3. The relay switches the PoE switch, so the camera is powered only "
        "while the Pi is running a capture.",
        "4. The LTE modem is held with Velcro and is not on a rail. DC ground "
        "is kept separate from AC earth.",
    ], 13, SECOND, gap=1.45))
    b.append(text(650, 758, "OpenRiverCam — Jakarta Site | Rev 2.0, "
                  "planned layout | December 2026", 13, MUTED, "middle"))
    return write("din_rail_layout.svg", W, H, "Jakarta DIN rail layout",
                 "Planned arrangement of parts on two DIN rails. Upper rail: "
                 "surge protector, SDR-120-12 supply, terminal block TB1 and "
                 "three 5 A fuses. Lower rail: Pi stack, PoE switch and relay "
                 "module.", "".join(b))


if __name__ == "__main__":
    for f in (overview, connections, rails):
        print("wrote", f())
