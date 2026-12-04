#!/usr/bin/env python3
"""
build_explainers.py: plain-language explainer diagrams for the front pages.

Writes SVG files next to this script. The diagrams are schematics. The few
numbers they carry are taken from the repository records named in each function,
so a number should be changed here and in the page that cites it.

Usage:
    python3 spring_2026_ID/docs/figures/build_explainers.py
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent

INK, SECOND, MUTED = "#0b0b0b", "#52514e", "#898781"
GRID, AXIS, BAND = "#e1e0d9", "#c3c2b7", "#f4f3f0"
S1, S2 = "#2a78d6", "#eb6834"
S1_SOFT, S2_SOFT = "#e5eefb", "#fdeae1"
EARTH = "#d9d6cb"
FONT = ("system-ui,-apple-system,'Segoe UI','DejaVu Sans',"
        "'Liberation Sans',Helvetica,Arial,sans-serif")


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=16, fill=INK, anchor="start", weight="normal"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{esc(s)}</text>')


def lines(x, y, rows, size=16, fill=INK, anchor="start", weight="normal",
          gap=1.35):
    return "".join(text(x, y + i * size * gap, r, size, fill, anchor, weight)
                   for i, r in enumerate(rows))


def rect(x, y, w, h, fill="none", stroke="none", sw=1.5, r=10, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def line(x1, y1, x2, y2, stroke=INK, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d}/>')


def arrow(x1, y1, x2, y2, stroke=INK, sw=2.5, head=9):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx = [x2 - head * math.cos(a - 0.45), x2 - head * math.cos(a + 0.45)]
    hy = [y2 - head * math.sin(a - 0.45), y2 - head * math.sin(a + 0.45)]
    return (line(x1, y1, x2 - head * 0.6 * math.cos(a),
                 y2 - head * 0.6 * math.sin(a), stroke, sw)
            + f'<polygon points="{x2},{y2} {hx[0]:.1f},{hy[0]:.1f} '
              f'{hx[1]:.1f},{hy[1]:.1f}" fill="{stroke}"/>')


def poly(points, fill, stroke="none", sw=1.5):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def svg(name, w, h, title, desc, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
           f'width="{w}" height="{h}" role="img" aria-labelledby="t d" '
           f'font-family="{FONT}">'
           f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>\n')
    (HERE / name).write_text(doc, encoding="utf-8")
    return name


# ---------------------------------------------------------------- 1
def how_it_works():
    W, H = 960, 450
    b = []
    px = [20, 330, 640]
    heads = [
        ("1  Record", ["A camera on a pole records a short",
                       "video of the river surface."]),
        ("2  Measure movement", ["Software follows patterns on the",
                                 "surface to find how fast it moves."]),
        ("3  Estimate flow", ["Surface speed and the shape of the",
                              "channel give the water flow."]),
    ]
    for x, (h, sub) in zip(px, heads):
        b.append(rect(x, 20, 300, 320, BAND, r=14))
        b.append(text(x + 18, 54, h, 20, INK, weight="bold"))
        b.append(lines(x + 18, 80, sub, 14.5, SECOND))
    for x in (325, 635):
        b.append(arrow(x - 2, 180, x + 14, 180, MUTED, 3, 8))

    # panel 1: side view, camera on pole looking across the water
    x0 = px[0]
    b.append(poly([(x0 + 14, 240), (x0 + 120, 240), (x0 + 120, 322),
                   (x0 + 14, 322)], EARTH))
    b.append(poly([(x0 + 120, 262), (x0 + 286, 262), (x0 + 286, 322),
                   (x0 + 120, 322)], S1_SOFT))
    b.append(f'<path d="M{x0+120},262 q18,-7 36,0 t36,0 t36,0 t36,0" '
             f'fill="none" stroke="{S1}" stroke-width="2.5"/>')
    b.append(line(x0 + 60, 240, x0 + 60, 148, INK, 5))
    b.append(rect(x0 + 52, 134, 30, 20, INK, r=4))
    b.append(f'<circle cx="{x0+82}" cy="144" r="6" fill="{S1}"/>')
    b.append(poly([(x0 + 84, 144), (x0 + 284, 214), (x0 + 284, 262),
                   (x0 + 150, 262)], "#2a78d6", "none").replace(
        'fill="#2a78d6"', 'fill="#2a78d6" fill-opacity="0.14"'))
    b.append(text(x0 + 66, 300, "bank", 13, SECOND, "middle"))
    b.append(text(x0 + 205, 306, "river", 13, S1, "middle"))

    # panel 2: plan view, arrows longer in the middle
    x0 = px[1]
    b.append(poly([(x0 + 14, 150), (x0 + 286, 150), (x0 + 286, 190),
                   (x0 + 14, 190)], EARTH))
    b.append(poly([(x0 + 14, 190), (x0 + 286, 190), (x0 + 286, 300),
                   (x0 + 14, 300)], S1_SOFT))
    b.append(poly([(x0 + 14, 300), (x0 + 286, 300), (x0 + 286, 322),
                   (x0 + 14, 322)], EARTH))
    for y, ln in [(208, 54), (228, 100), (248, 130), (268, 100), (286, 54)]:
        b.append(arrow(x0 + 150 - ln / 2, y, x0 + 150 + ln / 2, y, S2, 3.5, 11))
    b.append(text(x0 + 150, 172, "bank", 13, SECOND, "middle"))
    b.append(text(x0 + 150, 316, "bank", 13, SECOND, "middle"))
    b.append(text(x0 + 222, 213, "slower", 13, SECOND))
    b.append(text(x0 + 222, 252, "faster", 13, S2, weight="bold"))
    b.append(text(x0 + 222, 290, "slower", 13, SECOND))
    b.append(text(x0 + 150, 144, "view from above", 13, MUTED, "middle"))

    # panel 3: channel cross-section with surface velocity arrows
    x0 = px[2]
    bed = [(x0 + 24, 226), (x0 + 60, 268), (x0 + 110, 300), (x0 + 150, 308),
           (x0 + 190, 300), (x0 + 240, 268), (x0 + 276, 226)]
    b.append(poly([(x0 + 24, 226)] + bed[1:-1] + [(x0 + 276, 226)], S1_SOFT))
    b.append(poly(bed + [(x0 + 276, 324), (x0 + 24, 324)], EARTH))
    b.append(line(x0 + 24, 226, x0 + 276, 226, S1, 2.5))
    # flow comes toward the viewer: circle with a dot, larger where faster
    for xx, r in [(x0 + 70, 7), (x0 + 110, 10), (x0 + 150, 13),
                  (x0 + 190, 10), (x0 + 230, 7)]:
        b.append(f'<circle cx="{xx}" cy="206" r="{r}" fill="none" '
                 f'stroke="{S2}" stroke-width="3"/>'
                 f'<circle cx="{xx}" cy="206" r="{r * 0.4:.1f}" fill="{S2}"/>')
    b.append(text(x0 + 150, 176, "surface speed: flowing toward you",
                  13, S2, "middle", "bold"))
    b.append(text(x0 + 150, 252, "water", 13, S1, "middle"))
    b.append(text(x0 + 150, 146, "cross-section: looking up the river",
                  13, MUTED, "middle"))

    # result bar
    b.append(rect(20, 360, 920, 70, S1_SOFT, S1, 1.5, 12))
    b.append(text(480, 392, "Discharge: the volume of water passing per second, "
                  "in cubic meters per second.", 17, INK, "middle", "bold"))
    b.append(text(480, 416, "The results are sent over the mobile network to a "
                  "server and shown on a website.", 15, SECOND, "middle"))
    return svg("explainer_how_it_works.svg", W, H,
               "How a station measures river flow",
               "Three steps. A camera on a pole records a short video of the "
               "river surface. Software follows patterns on the surface to find "
               "how fast it moves. Surface speed and the shape of the channel "
               "give the discharge, which is sent to a server and website.",
               "".join(b))


# ---------------------------------------------------------------- 2
def survey_products():
    W, H = 960, 572
    b = []
    # plan view of a reach
    b.append(rect(20, 20, 920, 330, BAND, r=14))
    b.append(poly([(40, 60), (920, 60), (920, 130), (40, 130)], EARTH))
    b.append(poly([(40, 130), (920, 130), (920, 250), (40, 250)], S1_SOFT))
    b.append(poly([(40, 250), (920, 250), (920, 330), (40, 330)], EARTH))
    b.append(text(60, 100, "bank", 14, SECOND))
    b.append(text(60, 300, "bank", 14, SECOND))
    b.append(text(60, 196, "river flows left to right", 14, S1))
    b.append(arrow(280, 190, 360, 190, S1, 3, 10))
    # camera on pole, view cone
    b.append(rect(452, 262, 28, 22, INK, r=4))
    b.append(text(466, 306, "camera", 14, INK, "middle", "bold"))
    b.append(poly([(466, 262), (370, 134), (590, 134)], S1, "none").replace(
        'fill="#2a78d6"', 'fill="#2a78d6" fill-opacity="0.12"'))
    # ground control markers (squares) on both banks
    marks = [(400, 108), (470, 100), (540, 108), (610, 100),
             (410, 276), (560, 280), (640, 272)]
    for i, (x, y) in enumerate(marks):
        b.append(rect(x - 9, y - 9, 18, 18, S2, INK, 1.5, 2))
    # check points (diamonds)
    for x, y in [(360, 118), (680, 112), (700, 276)]:
        b.append(poly([(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)],
                      "#ffffff", INK, 2))
    # cross-section line
    b.append(line(520, 130, 520, 250, INK, 3, "9 6"))
    b.append(text(530, 244, "cross-section", 14, INK, weight="bold"))
    # water level reference
    b.append(rect(842, 112, 14, 56, "#ffffff", INK, 2, 2))
    b.append(line(842, 126, 856, 126, INK, 2))
    b.append(line(842, 140, 856, 140, INK, 2))
    b.append(line(842, 154, 856, 154, INK, 2))
    b.append(text(849, 190, "water level", 14, INK, "middle", "bold"))
    b.append(text(849, 208, "reference", 14, INK, "middle", "bold"))
    b.append(text(40, 44, "A river reach seen from above", 14, MUTED))

    # legend
    items = [
        ("sq", "Ground control points",
         ["Markers on the banks in view of the camera,", "each with a measured position."]),
        ("di", "Check points",
         ["Measured the same way, not used in the", "calibration. They test accuracy."]),
        ("dash", "Cross-section",
         ["The shape of the river bed along a line", "from one bank to the other."]),
        ("gauge", "Water level reference",
         ["Water surface height on the survey day,", "in the same heights as the markers."]),
    ]
    pos = [(30, 384), (490, 384), (30, 452), (490, 452)]
    for (x, yy), (k, head, sub) in zip(pos, items):
        if k == "sq":
            b.append(rect(x, yy - 14, 18, 18, S2, INK, 1.5, 2))
        elif k == "di":
            b.append(poly([(x + 9, yy - 16), (x + 20, yy - 5), (x + 9, yy + 6),
                           (x - 2, yy - 5)], "#ffffff", INK, 2))
        elif k == "dash":
            b.append(line(x + 2, yy - 5, x + 24, yy - 5, INK, 3, "6 4"))
        else:
            b.append(rect(x + 5, yy - 18, 12, 26, "#ffffff", INK, 2, 2))
        b.append(text(x + 36, yy, head, 16, INK, weight="bold"))
        b.append(lines(x + 36, yy + 20, sub, 13.5, SECOND, gap=1.3))
    b.append(rect(20, 508, 920, 44, "#ffffff", AXIS, 1.5, 10))
    b.append(text(480, 536, "All four are measured in one coordinate system, "
                  "to within a few centimeters.", 15, SECOND, "middle"))
    return svg("explainer_survey_products.svg", W, H,
               "What a site survey produces",
               "A river reach seen from above, with a camera on one bank. "
               "Ground control markers on both banks, check points, a "
               "cross-section line across the river and a water level "
               "reference, all measured in one coordinate system.",
               "".join(b))


# ---------------------------------------------------------------- 3
def survey_story():
    W, H = 960, 410
    b = []
    cards = [
        (20, "April", "GNSS survey (RTK)", S2_SOFT, S2,
         ["Check points disagreed", "by about 99 cm across", "and 139 cm in height."],
         "Target: 3 and 4 cm"),
        (254, "Next day", "Same method again", S2_SOFT, S2,
         ["Same equipment, same", "result. The cause was", "not identified."],
         "Same result"),
        (488, "April to May", "Interim calibration", BAND, MUTED,
         ["Built from the six", "markers that agreed.", "The station could", "start to run."],
         "Fit error 4.6 cm"),
        (722, "June", "Total station survey", S1_SOFT, S1,
         ["Done by IPB. Calibration", "applied 11 June. The", "station runs on it."],
         "Fit error 3.7 cm"),
    ]
    for x, when, head, fill, edge, sub, foot in cards:
        b.append(rect(x, 20, 218, 270, fill, edge, 2, 14))
        b.append(text(x + 16, 50, when, 15, SECOND, weight="bold"))
        b.append(text(x + 16, 80, head, 16, INK, weight="bold"))
        b.append(lines(x + 16, 112, sub, 14, INK))
        b.append(line(x + 16, 222, x + 202, 222, edge, 1.5))
        b.append(text(x + 16, 256, foot, 16, INK, weight="bold"))
    for x in (240, 474, 708):
        b.append(arrow(x, 150, x + 12, 150, MUTED, 3, 8))
    b.append(rect(20, 310, 920, 80, "#ffffff", AXIS, 1.5, 12))
    b.append(lines(480, 340, [
        "The fit error shows how well the camera model matches the surveyed markers.",
        "It is not the accuracy of the discharge, which has not been checked against an independent measurement.",
    ], 14.5, SECOND, "middle"))
    return svg("explainer_survey_story.svg", W, H,
               "How the Sukabumi survey developed",
               "Two GNSS surveys in April gave check points that disagreed by "
               "about 99 cm horizontally and 139 cm vertically, against a target "
               "of 3 cm and 4 cm. A calibration from the best six markers had a "
               "fit error of 4.6 cm. A total station survey by IPB, applied on "
               "11 June, gave a fit error of 3.7 cm.",
               "".join(b))


# ---------------------------------------------------------------- 4
def what_you_need():
    W, H = 960, 440
    b = []
    cols = [
        (20, "People", [
            ("Site team", "installs and looks after the station"),
            ("Technical partner", "surveys the site and sets up the measurement"),
            ("Data checker", "looks at the results and checks them"),
        ]),
        (335, "Money", [
            ("About USD 1,300 to 1,350", "materials for one station"),
            ("About USD 300 to 950", "contracted site survey (our estimate)"),
            ("Not yet itemized", "data plan, server, spare parts, staff time"),
        ]),
        (650, "Time", [
            ("A few months", "from installation to calibrated measurements"),
            ("Staff hours", "for installation and upkeep: not yet measured"),
        ]),
    ]
    for x, head, rows in cols:
        b.append(rect(x, 20, 290, 330, BAND, r=14))
        b.append(text(x + 18, 56, head, 21, INK, weight="bold"))
        y = 88
        for h, sub in rows:
            b.append(rect(x + 14, y, 262, 80, "#ffffff", AXIS, 1.5, 10))
            b.append(text(x + 28, y + 30, h, 16.5, INK, weight="bold"))
            # wrap sub to two lines by words
            words, cur, out = sub.split(), "", []
            for w in words:
                if len(cur) + len(w) + 1 > 33:
                    out.append(cur)
                    cur = w
                else:
                    cur = (cur + " " + w).strip()
            out.append(cur)
            b.append(lines(x + 28, y + 52, out, 13.5, SECOND, gap=1.25))
            y += 88
    b.append(rect(20, 370, 920, 50, S1_SOFT, S1, 1.5, 12))
    b.append(text(480, 401, "Costs are planned figures from our parts lists, "
                  "not audited spending. A site survey is needed for each station.",
                  15, SECOND, "middle"))
    return svg("explainer_what_you_need.svg", W, H,
               "What you need to run a station",
               "People: a site team, a technical partner and a data checker. "
               "Money: about USD 1,300 to 1,350 for materials, USD 300 to 950 "
               "for a contracted survey, and running costs not yet itemized. "
               "Time: a few months from installation to calibrated measurements.",
               "".join(b))


if __name__ == "__main__":
    for f in (how_it_works, survey_products, survey_story, what_you_need):
        print("wrote", f())
