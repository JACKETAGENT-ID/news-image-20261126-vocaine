#!/usr/bin/env python3
"""Draw entry.png for news-image-20261126 (vocaine).

Concept: "WORLD ATLAS - ONE DAY, FIVE REGIONS".
A self-drawn world map with story dots, five region panels holding
38 verified stories from Thursday 26 November 2026, and a
"By The Numbers" strip with six key figures. Pure PIL, no network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

BG = (14, 27, 46)
PANEL = (22, 40, 63)
PANEL_EDGE = (46, 74, 107)
INK = (240, 244, 248)
MUTED = (159, 180, 200)
GOLD = (242, 183, 5)
LAND = (62, 107, 140)
LAND_EDGE = (120, 170, 205)
GRID = (27, 51, 80)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)


# ---------------------------------------------------------------- data
# Every headline was first reported on Thursday 26 November 2026
# (Reuters, Financial Times, national wires, OneTurn daily digest).
REGIONS = [
    ("NORTH AMERICA", (242, 183, 5), [
        "US proposes tariffs on 14 partners",
        "AI sell-off: Nasdaq drops about 4%",
        "Judge blocks Trump's birthright order",
        "Jensen Huang returns as Nvidia CEO",
        "FCC approves SpaceX 1m-satellite plan",
        "Weather halts 100th Macy's parade",
        "Puerto Rico court cancels Luma contract",
    ]),
    ("EUROPE", (76, 201, 240), [
        "EU leaders clash over \u20ac45bn Ukraine loan",
        "Ukraine strikes airbase, 5 jets damaged",
        "London Tube strike disrupts travel",
        "Spain votes Sunday; right favoured",
        "Diesel tanker sinks off Ibiza; 1 dead",
        "Murmansk governor held in graft probe",
        "Leak: Russia has lost ~500,000 troops",
        "EU signs 2027 budget into law",
    ]),
    ("MIDDLE EAST & AFRICA", (247, 37, 133), [
        "Houthis strike Saudi ports, Ras Tanura",
        "Israeli strikes kill 9 in Gaza",
        "US tells citizens to leave Iran",
        "Cairo tanker fire kills at least 31",
        "Congo Ebola cases pass 12,021",
        "Kenya court: Ebola site unconstitutional",
        "Zambia bans term-limit protest",
        "Lebanon to open second airport",
    ]),
    ("ASIA & PACIFIC", (128, 237, 153), [
        "Kim orders wider tactical nuke rollout",
        "First Pakistani astronaut reaches Tiangong",
        "Nvidia halts chip shipments to SE Asia",
        "Indonesia mine flood: 13 trapped, 13 dead",
        "Bangladesh garment workers tear-gassed",
        "Australia\u2013Solomons sign security treaty",
        "China, Japan, Korea, ASEAN in payments talks",
        "India orders front-of-pack food warnings",
    ]),
    ("LATIN AMERICA & BEYOND", (255, 158, 0), [
        "Colombia police free 76 supermarket hostages",
        "Miss Universe 2026: Jennifer Barreto",
        "Liverpool beat Club Brugge 3\u20130",
        "Huawei guilty of stealing US trade secrets",
        "Turkey probes ex-banking watchdog chief",
        "ISIL attack kills 2 in Hasakah, Syria",
        "Nearly 2,000 migrants reach Canaries in a day",
    ]),
]

NUMBERS = [
    ("14", "trading partners face\nnew US tariff proposals"),
    ("31", "killed in Cairo\nring-road tanker fire"),
    ("12,021", "confirmed Ebola cases\nin DR Congo"),
    ("5", "Russian jets damaged\nin Ukraine airbase strike"),
    ("~2,000", "migrants reach Canary\nIslands in one day"),
    ("1,000,000", "satellites in SpaceX plan\napproved by the FCC"),
]

# Stylised continent outlines on the 1024-wide map band.
CONTINENTS = [
    [(70, 158), (135, 142), (205, 148), (250, 158), (270, 178),
     (250, 200), (220, 218), (200, 240), (175, 235), (155, 210),
     (110, 205), (75, 185)],
    [(265, 138), (300, 135), (310, 148), (280, 152)],
    [(270, 225), (315, 218), (345, 235), (350, 265), (330, 295),
     (300, 290), (277, 255)],
    [(485, 158), (535, 142), (575, 150), (590, 168), (565, 182),
     (530, 178), (495, 175), (480, 165)],
    [(485, 192), (555, 185), (600, 200), (610, 230), (585, 265),
     (550, 280), (520, 260), (495, 230), (483, 208)],
    [(595, 148), (715, 138), (835, 142), (935, 155), (965, 175),
     (925, 200), (875, 215), (815, 225), (755, 210), (695, 200),
     (635, 185), (600, 170)],
    [(835, 235), (875, 230), (885, 248), (850, 255), (830, 245)],
    [(815, 255), (885, 248), (920, 260), (905, 282), (845, 285),
     (810, 272)],
]

# (x, y, region colour index) story dots on the map.
DOTS = [
    (200, 195, 0), (222, 188, 0), (250, 212, 0),
    (492, 163, 1), (508, 166, 1), (482, 180, 1), (558, 164, 1),
    (568, 198, 2), (612, 208, 2), (640, 192, 2), (556, 208, 2),
    (528, 248, 2),
    (868, 178, 3), (840, 178, 3), (858, 248, 3),
    (282, 238, 4),
]
LABELS = [
    (200, 195, "WASHINGTON", -8, -22),
    (492, 163, "LONDON", 10, -8),
    (556, 208, "CAIRO", 10, 2),
    (840, 178, "BEIJING", -14, -22),
    (858, 248, "JAKARTA", 10, -6),
]


def fit_font(draw, text, max_w, start, minimum=12, bold=False):
    """Largest font size in [minimum, start] that fits max_w, else start."""
    size = start
    while size > minimum:
        f = font(size, bold)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(minimum, bold)


def spaced(draw, cx, y, text, f, fill, tracking=3):
    """Draw text centred on cx with extra letter tracking."""
    widths = [draw.textlength(ch, font=f) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=f, fill=fill)
        x += w + tracking


def draw_header(d):
    spaced(d, W // 2, 16, "THE WORLD IN ONE DAY", font(19, True), GOLD, 5)
    d.text((W // 2, 40), "THURSDAY 26 NOVEMBER 2026",
           font=font(54, True), fill=INK, anchor="ma")
    d.text((W // 2, 102), "WORLD ATLAS  \u00b7  ONE DAY, FIVE REGIONS",
           font=font(18), fill=MUTED, anchor="ma")
    d.line([(16, 126), (1008, 126)], fill=PANEL_EDGE, width=2)


def draw_map(d):
    d.text((16, 134), "WHERE IT HAPPENED", font=font(13, True), fill=MUTED)
    for x in range(16, 1009, 82):
        d.line([(x, 152), (x, 300)], fill=GRID, width=1)
    for y in range(152, 301, 37):
        d.line([(16, y), (1008, y)], fill=GRID, width=1)
    for poly in CONTINENTS:
        d.polygon(poly, fill=LAND, outline=LAND_EDGE)
    for x, y, ci in DOTS:
        col = REGIONS[ci][1]
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=col, outline=INK, width=1)
    for x, y, name, dx, dy in LABELS:
        d.text((x + dx, y + dy), name, font=font(11, True), fill=INK)


def draw_panel(d, x, y, w, h, name, colour, stories, two_col=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=PANEL, outline=PANEL_EDGE, width=1)
    d.ellipse([x + 12, y + 13, x + 26, y + 27], fill=colour)
    d.text((x + 34, y + 11), name, font=font(19, True), fill=INK)
    d.text((x + w - 14, y + 14), "%d STORIES" % len(stories),
           font=font(12, True), fill=MUTED, anchor="ra")
    d.line([(x + 12, y + 38), (x + w - 12, y + 38)], fill=PANEL_EDGE, width=1)
    if not two_col:
        yy = y + 44
        for s in stories:
            f = fit_font(d, s, w - 44, 15, 12)
            d.text((x + 16, yy), "\u2022", font=font(15, True), fill=colour)
            d.text((x + 30, yy), s, font=f, fill=INK)
            yy += 17
    else:
        half = (len(stories) + 1) // 2
        cols = [stories[:half], stories[half:]]
        for ci, col in enumerate(cols):
            cx = x + 16 + ci * (w // 2)
            yy = y + 50
            for s in col:
                f = fit_font(d, s, w // 2 - 44, 15, 12)
                d.text((cx, yy), "\u2022", font=font(15, True), fill=colour)
                d.text((cx + 14, yy), s, font=f, fill=INK)
                yy += 22


def draw_numbers(d):
    d.text((16, 872), "BY THE NUMBERS", font=font(13, True), fill=MUTED)
    bw, gap = 160, 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 16 + i * (bw + gap)
        d.rounded_rectangle([x, 892, x + bw, 962], radius=8,
                            fill=PANEL, outline=PANEL_EDGE, width=1)
        d.text((x + bw // 2, 900), num, font=font(27, True),
               fill=GOLD, anchor="ma")
        d.text((x + bw // 2, 932), label, font=font(11),
               fill=MUTED, anchor="ma", align="center")


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_map(d)
    draw_panel(d, 16, 308, 484, 180, *REGIONS[0])
    draw_panel(d, 524, 308, 484, 180, *REGIONS[1])
    draw_panel(d, 16, 496, 484, 180, *REGIONS[2])
    draw_panel(d, 524, 496, 484, 180, *REGIONS[3])
    draw_panel(d, 16, 684, 992, 180, *REGIONS[4], two_col=True)
    draw_numbers(d)
    d.text((W // 2, 978),
           "Stories first reported on Thursday 26 November 2026  \u00b7  "
           "Sources: Reuters \u00b7 Financial Times \u00b7 national wires",
           font=font(12), fill=MUTED, anchor="ma")
    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
