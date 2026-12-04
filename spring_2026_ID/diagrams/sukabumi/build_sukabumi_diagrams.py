#!/usr/bin/env python3
"""
build_sukabumi_diagrams.py: Sukabumi station system overview and connection list.

Drawn from docs/WIRING_SUKABUMI.md (version 3.5) and BOM_Sukabumi.md. If the
wiring changes, change the wiring document first and then this script, so that
the two do not drift apart.

Usage:
    python3 spring_2026_ID/diagrams/sukabumi/build_sukabumi_diagrams.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "docs" / "figures"))
import build_explainers as E  # noqa: E402  (shared drawing helpers)

text, lines, rect, line, arrow, poly = (E.text, E.lines, E.rect, E.line,
                                        E.arrow, E.poly)
INK, SECOND, MUTED, AXIS, BAND = E.INK, E.SECOND, E.MUTED, E.AXIS, E.BAND

P12 = "#c00000"      # 12 V power
P5 = "#e07b00"       # 5 V power
NET = "#00798a"      # Ethernet / PoE
USB = "#1a4fc4"      # USB
SIG = "#2e8b3a"      # GPIO, I2C, UART, 1-Wire
BUS = "#8a8a85"
SOFT_P = "#fdeaea"
SOFT_C = "#e5eefb"
SOFT_O = "#e4f3e6"   # outside the enclosure
SOFT_S = "#fff6dd"   # site-provided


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
    W, H = 1400, 960
    b = [text(40, 40, "Sukabumi station: system overview", 26, INK, weight="bold"),
         text(40, 66, "Solar powered, PoE camera switched on and off with the Pi. "
              "Revision 4.0, December 2026. Drawn from WIRING_SUKABUMI.md "
              "version 3.5.", 14, SECOND)]

    # tier 1: site power
    b.append(rect(30, 90, 820, 96, SOFT_S, AXIS, 1.5, 10, "6 4"))
    b.append(text(44, 108, "Already installed at the site", 13, SECOND,
                  weight="bold"))
    b.append(box(60, 116, 200, 58, "200 W solar panel", (), "#ffffff"))
    b.append(box(330, 116, 200, 58, "Charge controller", (), "#ffffff"))
    b.append(box(600, 116, 220, 58, "12 V 50 Ah battery", (), "#ffffff"))
    b.append(arrow(260, 145, 328, 145, P12, 3))
    b.append(arrow(530, 145, 598, 145, P12, 3))

    # enclosure container
    b.append(rect(30, 205, 1340, 520, "none", AXIS, 1.8, 14, "10 6"))
    b.append(text(44, 226, "Inside the IP66 enclosure", 13, SECOND,
                  weight="bold"))

    # TB1
    b.append(box(300, 240, 1010, 46, "TB1: 12 V bus", (), SOFT_P, P12))
    b.append(line(710, 174, 710, 240, P12, 3))
    b.append(text(722, 214, "through the SP13 bulkhead", 12.5, SECOND))

    # branch A: compute
    b.append(line(400, 286, 400, 316, P12, 3))
    b.append(box(350, 316, 100, 38, "5 A fuse", (), "#fff6e5", P12, 13))
    b.append(line(400, 354, 400, 372, P12, 3))
    b.append(box(320, 372, 160, 56, "DDR-60G-5", ("12 V to 5 V",), SOFT_P, P12))
    b.append(arrow(400, 428, 400, 464, P5, 3.5))
    b.append(text(412, 452, "5 V", 13, P5, weight="bold"))

    # branch B: camera
    b.append(line(1250, 286, 1250, 316, P12, 3))
    b.append(box(1200, 316, 100, 38, "5 A fuse", (), "#fff6e5", P12, 13))
    b.append(line(1250, 354, 1250, 372, P12, 3))
    b.append(box(1170, 372, 160, 56, "DDR-60G-12", ("12 V regulated",), SOFT_P, P12))
    b.append(arrow(1250, 428, 1250, 464, P12, 3.5))
    b.append(box(1170, 464, 160, 62, "Relay module", ("channel 1 only",), SOFT_C))
    b.append(arrow(1250, 526, 1250, 628, P12, 3.5))
    b.append(text(1262, 585, "12 V switched", 12.5, P12, weight="bold"))

    # Pi stack
    b.append(rect(180, 464, 440, 100, SOFT_C, "#2a78d6", 2, 10))
    b.append(text(400, 486, "Pi stack", 15, INK, "middle", "bold"))
    b.append(box(196, 496, 130, 56, "Pi 5", ("8 GB, ORC-OS",), "#ffffff"))
    b.append(box(336, 496, 130, 56, "Witty Pi 5", ("clock, schedule",), "#ffffff"))
    b.append(box(476, 496, 130, 56, "G469", ("Geekworm terminals",), "#ffffff"))
    b.append(arrow(620, 505, 1168, 505, SIG, 3))
    b.append(text(650, 497, "GPIO 24 switches the relay", 12.5, SIG,
                  weight="bold"))

    # bus and devices
    bus_y = 592
    b.append(line(400, 564, 400, bus_y, BUS, 3))
    b.append(line(115, bus_y, 1190, bus_y, BUS, 3))
    b.append(text(560, bus_y - 8, "from the Pi stack", 12.5, MUTED))
    devs = [
        (40, "Status LED", ("WS2812B",), "GPIO 18", SIG, "#ffffff", False),
        (215, "Power button", ("IP67, momentary",), "Pi J2 header", SIG, "#ffffff", False),
        (390, "SHT40", ("temp, humidity",), "I2C", SIG, "#ffffff", False),
        (565, "DS18B20", ("water probe",), "1-Wire, GPIO 4", SIG, SOFT_O, True),
        (740, "RG-15", ("rain gauge", "12 V from TB1"), "UART, GPIO 14 and 15", SIG, SOFT_O, True),
        (915, "Quectel EG25-G", ("LTE modem", "mPCIe-USB adapter"), "USB", USB, "#ffffff", False),
    ]
    for x, t, sub, via, col, fill, outside in devs:
        cx = x + 75
        b.append(line(cx, bus_y, cx, 630, col, 2.5))
        b.append(text(cx + 8, 618, via, 11.5, col, weight="bold"))
        b.append(box(x, 630, 150, 80, t, sub, fill, "#2e8b3a" if outside else AXIS))
    # PoE switch on the Ethernet branch
    b.append(line(1190, bus_y, 1190, 630, NET, 2.5))
    b.append(text(1182, 618, "Ethernet", 11.5, NET, "end", "bold"))
    b.append(box(1130, 630, 200, 80, "PoE switch", ("LINOVISION, 12 V in",), SOFT_C))

    # outside row
    b.append(line(990, 710, 990, 790, USB, 2.5))
    b.append(text(980, 752, "main and diversity cables", 11.5, USB, "end"))
    b.append(box(890, 790, 200, 70, "Puck antenna", ("Proxicast ANT-122-S02",), SOFT_O, "#2e8b3a"))
    b.append(line(1230, 710, 1230, 790, NET, 2.5))
    b.append(text(1242, 752, "Cat6, bulkhead", 11.5, NET))
    b.append(box(1130, 790, 200, 70, "ANNKE C1200", ("PoE camera, built-in IR",), SOFT_O, "#2e8b3a"))
    b.append(text(430, 752, "DS18B20 and RG-15 cables use PG9 glands.", 12.5, SECOND, "middle"))

    # how a wake works
    b.append(rect(30, 790, 520, 140, BAND, AXIS, 1.5, 10))
    b.append(text(46, 814, "One wake, about every 30 minutes", 14, INK, weight="bold"))
    b.append(lines(46, 836, [
        "1  The Witty Pi 5 starts the Pi on schedule.",
        "2  The Pi sets GPIO 24 high. The relay powers the PoE switch and camera.",
        "3  The camera starts and the Pi records a short video.",
        "4  The Pi switches the relay off and shuts down.",
    ], 12.5, SECOND, gap=1.4))

    # legend
    lx = 600
    b.append(rect(lx, 796, 270, 146, "#ffffff", AXIS, 1.5, 10))
    items = [(P12, "12 V power"), (P5, "5 V power"), (NET, "Ethernet / PoE"),
             (USB, "USB and antenna"), (SIG, "GPIO, I2C, UART, 1-Wire")]
    b.append(rect(lx + 14, 920, 30, 14, SOFT_O, "#2e8b3a", 1.5, 3))
    b.append(text(lx + 54, 932, "Outside the enclosure", 12.5, SECOND))
    for i, (c, l) in enumerate(items):
        yy = 818 + i * 20
        b.append(line(lx + 14, yy - 4, lx + 44, yy - 4, c, 3.5))
        b.append(text(lx + 54, yy, l, 12.5, SECOND))
    return write("sukabumi_overview.svg", W, H,
                 "Sukabumi station system overview",
                 "Site power (solar panel, charge controller, battery) feeds a "
                 "12 V terminal block. One fused branch gives 5 V to the Pi "
                 "stack. Another fused branch gives regulated 12 V through a "
                 "relay to the PoE switch and camera. The Pi stack connects to "
                 "the status LED, power button, SHT40, DS18B20, RG-15, modem "
                 "and PoE switch.", "".join(b))


def connections():
    rows = [
        ("Solar controller 12 V", "TB1 12 V in", "18 AWG red and black",
         "Through the SP13 DC bulkhead"),
        ("TB1 12 V (compute)", "5 A fuse, DDR-60G-5", "18 AWG red",
         "DDR-60G-5 changes 12 V to 5 V"),
        ("DDR-60G-5 5 V", "Pi 5; relay power; status LED", "Yellow for 5 V",
         "Pi is hardwired to the 5 V output"),
        ("TB1 12 V (camera)", "5 A fuse, DDR-60G-12", "18 AWG red",
         "Regulated, because battery voltage varies"),
        ("DDR-60G-12 12 V", "Relay, then PoE switch 12 V in", "Red",
         "Relay contacts switch the 12 V"),
        ("G469 GPIO 24", "Relay input 1", "Blue",
         "Active high. Low or unset means camera off"),
        ("G469 GPIO 18", "WS2812B data", "Green",
         "One RGB status LED; 5 V and ground from the rail"),
        ("Pi 5 J2 header", "Power button", "Two 22 AWG wires",
         "Short press: on or clean shutdown. Hold 3 s: maintenance mode"),
        ("G469 GPIO 2 and 3", "SHT40, address 0x44", "STEMMA QT cable",
         "Inside the enclosure; 3.3 V and ground"),
        ("G469 GPIO 4", "DS18B20 probe", "1-Wire, 4.7 kΩ pull-up to 3.3 V",
         "Outside, through a PG9 gland"),
        ("G469 GPIO 14 and 15", "RG-15 rain gauge", "3.3 V serial, no level shifter",
         "Outside, through a PG9 gland; 12 V from TB1"),
        ("Pi 5 Ethernet", "PoE switch uplink", "Short Ethernet cable",
         "PoE port goes by shielded outdoor Cat6 to the camera"),
        ("Pi 5 USB", "Modem through the mPCIe-USB adapter", "USB",
         "Main and diversity pigtails to the puck antenna"),
    ]
    W = 1400
    top = 120
    rh = 50
    H = top + rh * (len(rows) + 1) + 120
    b = [text(40, 40, "Sukabumi station: connection list", 26, INK, weight="bold"),
         text(40, 66, "Revision 4.0, December 2026. Drawn from "
              "WIRING_SUKABUMI.md version 3.5.", 14, SECOND)]
    cols = [40, 340, 700, 1040]
    heads = ["From", "To", "Wire or signal", "Notes"]
    b.append(rect(30, 90, 1340, 36, BAND, "none", 0, 6))
    for x, h in zip(cols, heads):
        b.append(text(x, 114, h, 14, INK, weight="bold"))
    y = top + 6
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
            b.append(lines(x, y0 + 4, parts, 13.5, INK if x == cols[0] else SECOND,
                           gap=1.25))
    yb = top + 28 + len(rows) * rh + 14
    b.append(rect(30, yb, 1340, 70, BAND, AXIS, 1.5, 10))
    b.append(text(46, yb + 26, "Fuses: 5 A on the compute branch and 5 A on the "
                  "camera branch. GPIO numbers are Raspberry Pi GPIO numbers "
                  "on the Geekworm G469 terminals.", 13.5, SECOND))
    b.append(text(46, yb + 50, "Wire colors: red 12 V, black ground, yellow 5 V, "
                  "blue relay signal, green LED data.", 13.5, SECOND))
    return write("circuit_diagram.svg", W, yb + 90,
                 "Sukabumi station connection list",
                 "A table of the connections from the solar controller to "
                 "the terminal block, fused converters, relay, PoE switch, Pi "
                 "stack, sensors, status LED, button, modem and camera.",
                 "".join(b))


if __name__ == "__main__":
    print("wrote", overview())
    print("wrote", connections())
