#!/usr/bin/env python3
"""Render the Friday 4 December 2026 world-news front page (1024x1024).

Layout (unique to this entry): dark masthead on top, whole world map on the
left, three large heroes on the right, a yellow ticker across the middle,
ten large scene cards in shuffled order, sixteen ALSO briefs in shuffled
order, and a dark DATE CHECK strip along the bottom. Teal + yellow accents.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (18, 24, 26)
PAPER = (0, 104, 108)
DARK = (4, 42, 46)
TEAL = (0, 128, 128)
TEAL_D = (0, 92, 96)
YELLOW = (252, 199, 36)
CREAM = (255, 252, 240)
GREY = (92, 100, 102)
RED = (198, 52, 44)
WHITE = (255, 255, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FC = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def put(draw, xy, text, fnt, fill, width, leading=None, max_lines=9):
    x, y = xy
    step = leading or int(fnt.size * 1.16)
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


# number, tag, headline, deck, source, scene kind, scene colour
MAIN = [
    (1, "INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari",
     "Friday police toll: 64 in all, 69 hurt, 11,111 displaced. Unrest mainly 1-2 Dec.",
     "Reuters · AP · OFFICIAL", "papua", (52, 110, 72)),
    (2, "RUSSIA · SAROV", "5 die at Sarov arms research centre",
     "Thu-night blast disclosed Fri; gunpowder blew up in conventional unit. Radiation normal.",
     "Reuters · AP · OFFICIAL", "factory", (96, 84, 120)),
    (3, "UKRAINE · WAR", "Ukraine hits Sverdlov explosives plant",
     "Overnight into Fri in Dzerzhinsk; Arsenal 53 also hit. Two industrial sites damaged.",
     "Reuters · Ukraine General Staff", "drone", (70, 96, 140)),
    (4, "GAZA · AID", "Gaza camps called 'disaster zones'",
     "Winter committee Fri urged higher ground. 22,500 flooded tents was Thursday's figure.",
     "Anadolu · ANTARA", "tents", (150, 118, 70)),
    (5, "IRAN · HORMUZ · CLAIM", "IRGC: 3 tankers hit mines, burned",
     "Claimed Fri: two north of Khasab, one near Musandam. NOT independently verified.",
     "AP · Arab News · CLAIM", "tanker", (16, 96, 120)),
    (6, "RUSSIA · UK / FRANCE", "Burnham-Macron transcript row grows",
     "UK envoy Casey in Moscow Fri called it fake; France summoned a senior Russian official.",
     "Reuters · AP · CONFIRMED", "flags", (120, 70, 90)),
    (7, "UNITED STATES · JOBS", "November payrolls fall 6,000",
     "Fri release vs +90,000 expected; jobless 4.1% to 4.0%. October revised +144,000.",
     "Reuters · BLS · OFFICIAL", "jobs", (44, 84, 130)),
    (8, "INDIA · RATES", "RBI hikes repo rate to 6.00%",
     "+50bp Fri, MPC 5-1; Oct inflation 6.09%, above 6% cap. Calibrated tightening stays.",
     "RBI · Reuters · OFFICIAL", "bank", (170, 96, 32)),
    (9, "MARKETS · CRYPTO", "Bitcoin tests $50,000",
     "Near $51,100 Fri, lowest since Aug 2024; US spot ETFs lost $715.6m Thu. Snapshot only.",
     "CoinDesk · Reuters", "bitcoin", (180, 120, 24)),
    (10, "TECH · OPENAI", "OpenAI revenue flat near $50bn",
     "WSJ Fri: to November, flat ~2 months, ~20% under Q4 target. Nvidia fell ~4% early.",
     "WSJ · Investopedia · REPORTED", "chip", (40, 130, 110)),
    (11, "SOUTH KOREA · COURTS", "Yoon sentence cut 30 to 23 years",
     "Seoul appeals court Fri, drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10.",
     "Reuters · Yonhap · CONFIRMED", "gavel", (104, 78, 128)),
    (12, "NORTH KOREA · SUBMARINE", "Nuclear submarine nears finish",
     "Seoul intel disclosed Fri: 8,700-ton hull in final build; reactor timing unclear.",
     "Reuters · Yonhap · REPORTED", "sub", (36, 78, 104)),
    (13, "SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
     "Toward Riyadh Fri, second straight night. Debris injuring four was Thursday.",
     "Al Jazeera · Gulf News/SPA", "missile", (150, 84, 44)),
]
BY_N = {row[0]: row for row in MAIN}
HERO_ORDER = [1, 5, 7]
CARD_ORDER = [10, 3, 12, 8, 2, 13, 6, 11, 4, 9]

ALSO = [
    "Kioxia files for US listing; buyback up to 25% of shares, ¥2.2tn — Reuters · Morningstar",
    "OECD raises 2026 global growth forecast to 3.2%; 2027-28 at 3.3% — OECD · Reuters",
    "France backs EU authorisation for Tesla assisted driving; vote 15 Dec — Reuters",
    "Abby Choi's ex-husband and two ex-in-laws jailed for life in Hong Kong — AP · BBC",
    "Japan weighs ¥70tn ($439bn) five-year defence budget vs ¥43tn plan — Reuters",
    "Estonia warns it would close the Baltic Sea to Russia if EU/NATO attacked — RND · DW",
    "Trump: Putin not expected at Florida G20 on 14-15 Dec — AP · New York Post",
    "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, five years — Reuters · MLex",
    "Kyiv in mourning Friday; sometimes 700MW against 1,600MW needed — Reuters · SRN",
    "AirAsia carbon surcharge RM2-RM15 on international flights from 15 Jan — Reuters · AFP",
    "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA",
    "Six EU public banks plan at least €500m defence infrastructure funds — Reuters · Euronext",
    "Bolton sentencing Friday 09:30 EST; prosecutors seek 5 years + $2.25m — Reuters · AP",
    "Ethiopia: amended constitution takes effect 8 Dec, parliament says Friday — Abay Times · EBC",
    "France and UK lead Paris 'shadow fleet' talks with about 40 countries — Reuters · Le Monde",
    "Four Syrian officers' bodies reach Damascus Friday; they died Thursday — SANA · MEE",
]


def scene(d, box, kind, base):
    # Draw the motif on a square canvas, then squash it into the wide scene
    # box so every element stays visible in short card scenes.
    x0, y0, x1, y1 = box
    tmp = Image.new("RGB", (280, 280), base)
    _scene_draw(ImageDraw.Draw(tmp), (0, 0, 280, 280), kind, base)
    d._image.paste(tmp.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    d.rectangle(box, outline=INK, width=2)


def _scene_draw(d, box, kind, base):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=base)
    # sky band + ground
    d.rectangle([x0, y0, x1, y0 + h * 0.55], fill=tuple(min(255, c + 46) for c in base))
    d.rectangle([x0, y1 - h * 0.18, x1, y1], fill=tuple(max(0, c - 34) for c in base))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    u = min(w, h) / 100.0
    if kind == "papua":
        d.polygon([(x0 + 8 * u, y1 - 14 * u), (cx - 18 * u, y0 + 16 * u), (cx + 6 * u, y1 - 14 * u)], fill=(34, 84, 52))
        d.polygon([(cx - 4 * u, y1 - 14 * u), (cx + 26 * u, y0 + 26 * u), (x1 - 8 * u, y1 - 14 * u)], fill=(44, 100, 60))
        for i in range(5):
            px = x0 + (18 + i * 16) * u
            d.ellipse([px, y1 - 30 * u, px + 7 * u, y1 - 23 * u], fill=YELLOW)
            d.line([px + 3.5 * u, y1 - 23 * u, px + 3.5 * u, y1 - 12 * u], fill=YELLOW, width=max(2, int(2.4 * u)))
    elif kind in ("factory", "drone"):
        d.rectangle([x0 + 14 * u, y1 - 46 * u, x1 - 14 * u, y1 - 14 * u], fill=(66, 66, 78))
        d.rectangle([x0 + 20 * u, y0 + 18 * u, x0 + 30 * u, y1 - 40 * u], fill=(88, 88, 100))
        d.rectangle([x1 - 34 * u, y0 + 26 * u, x1 - 24 * u, y1 - 40 * u], fill=(88, 88, 100))
        for i in range(4):
            d.rectangle([x0 + (20 + i * 18) * u, y1 - 38 * u, x0 + (30 + i * 18) * u, y1 - 28 * u], fill=YELLOW)
        if kind == "factory":
            d.polygon([(cx, y0 + 6 * u), (cx + 12 * u, y0 + 30 * u), (cx + 30 * u, y0 + 24 * u),
                       (cx + 16 * u, y0 + 44 * u), (cx - 16 * u, y0 + 44 * u), (cx - 30 * u, y0 + 24 * u),
                       (cx - 12 * u, y0 + 30 * u)], fill=(240, 130, 30))
            d.ellipse([cx - 10 * u, y0 + 24 * u, cx + 10 * u, y0 + 44 * u], fill=YELLOW)
        else:
            d.ellipse([cx - 16 * u, y0 + 12 * u, cx + 16 * u, y0 + 26 * u], fill=INK)
            for sx in (-1, 1):
                d.line([cx + sx * 14 * u, y0 + 16 * u, cx + sx * 30 * u, y0 + 8 * u], fill=INK, width=max(2, int(2 * u)))
                d.ellipse([cx + sx * 30 * u - 7 * u, y0 + 4 * u, cx + sx * 30 * u + 7 * u, y0 + 10 * u], outline=INK, width=2)
            d.line([cx, y0 + 26 * u, cx, y1 - 48 * u], fill=RED, width=max(2, int(2 * u)))
    elif kind == "tents":
        d.rectangle([x0, y1 - 30 * u, x1, y1], fill=(52, 110, 150))
        for i in range(4):
            tx = x0 + (10 + i * 24) * u
            d.polygon([(tx, y1 - 22 * u), (tx + 11 * u, y1 - 52 * u), (tx + 22 * u, y1 - 22 * u)], fill=CREAM, outline=INK)
            d.polygon([(tx + 8 * u, y1 - 22 * u), (tx + 11 * u, y1 - 38 * u), (tx + 14 * u, y1 - 22 * u)], fill=TEAL_D)
        for i in range(6):
            d.arc([x0 + (6 + i * 17) * u, y1 - 24 * u, x0 + (22 + i * 17) * u, y1 - 8 * u], 180, 360, fill=WHITE, width=2)
    elif kind == "tanker":
        d.rectangle([x0, y1 - 34 * u, x1, y1], fill=(20, 80, 110))
        d.polygon([(x0 + 10 * u, y1 - 34 * u), (x1 - 16 * u, y1 - 34 * u), (x1 - 26 * u, y1 - 18 * u),
                   (x0 + 20 * u, y1 - 18 * u)], fill=(40, 44, 52))
        d.rectangle([x0 + 18 * u, y1 - 52 * u, x1 - 30 * u, y1 - 34 * u], fill=(150, 60, 44))
        d.rectangle([x1 - 30 * u, y1 - 66 * u, x1 - 18 * u, y1 - 34 * u], fill=CREAM)
        d.ellipse([cx - 6 * u, y1 - 30 * u, cx + 6 * u, y1 - 18 * u], fill=INK)
        for a in range(8):
            import math
            d.line([cx, y1 - 24 * u, cx + 11 * u * math.cos(a * 0.785), y1 - 24 * u + 11 * u * math.sin(a * 0.785)],
                   fill=INK, width=max(2, int(2 * u)))
        d.polygon([(cx - 26 * u, y1 - 52 * u), (cx - 14 * u, y0 + 14 * u), (cx - 2 * u, y1 - 52 * u)], fill=(240, 130, 30))
        d.polygon([(cx - 20 * u, y1 - 52 * u), (cx - 14 * u, y0 + 30 * u), (cx - 8 * u, y1 - 52 * u)], fill=YELLOW)
    elif kind == "flags":
        for i, cols in enumerate([((200, 40, 50), WHITE, (40, 60, 160)), ((40, 60, 160), WHITE, RED)]):
            fx = x0 + (16 + i * 44) * u
            d.line([fx, y0 + 12 * u, fx, y1 - 14 * u], fill=INK, width=max(2, int(2.4 * u)))
            for j, c in enumerate(cols):
                d.rectangle([fx, y0 + (12 + j * 11) * u, fx + 34 * u, y0 + (23 + j * 11) * u], fill=c, outline=INK)
        d.rectangle([cx - 20 * u, y1 - 42 * u, cx + 20 * u, y1 - 16 * u], fill=CREAM, outline=INK)
        for i in range(3):
            d.line([cx - 15 * u, y1 - (36 - i * 7) * u, cx + 15 * u, y1 - (36 - i * 7) * u], fill=GREY, width=2)
        d.line([cx - 14 * u, y1 - 40 * u, cx + 14 * u, y1 - 18 * u], fill=RED, width=max(2, int(2.6 * u)))
    elif kind in ("jobs", "bitcoin"):
        pts = [(x0 + 12 * u, y0 + 22 * u), (x0 + 36 * u, y0 + 34 * u), (x0 + 58 * u, y0 + 30 * u),
               (x1 - 14 * u, y1 - 30 * u)]
        d.line(pts, fill=RED, width=max(3, int(3.4 * u)))
        d.polygon([(x1 - 14 * u, y1 - 30 * u), (x1 - 30 * u, y1 - 32 * u), (x1 - 16 * u, y1 - 16 * u)], fill=RED)
        for i, bh in enumerate((34, 28, 20, 12)):
            bx = x0 + (14 + i * 22) * u
            d.rectangle([bx, y1 - 14 * u - bh * u, bx + 14 * u, y1 - 14 * u], fill=TEAL if kind == "jobs" else (210, 150, 30))
        if kind == "bitcoin":
            d.ellipse([cx - 20 * u, y0 + 8 * u, cx + 20 * u, y0 + 48 * u], fill=YELLOW, outline=(160, 110, 10), width=3)
            d.text((cx, y0 + 28 * u), "B", font=font(FB, max(12, int(26 * u))), fill=(120, 80, 0), anchor="mm")
    elif kind == "bank":
        d.polygon([(x0 + 12 * u, y0 + 30 * u), (cx, y0 + 12 * u), (x1 - 12 * u, y0 + 30 * u)], fill=CREAM, outline=INK)
        for i in range(5):
            bx = x0 + (18 + i * 17) * u
            d.rectangle([bx, y0 + 34 * u, bx + 9 * u, y1 - 24 * u], fill=CREAM, outline=INK)
        d.rectangle([x0 + 10 * u, y1 - 24 * u, x1 - 10 * u, y1 - 14 * u], fill=CREAM, outline=INK)
        d.text((cx, y0 + 24 * u), "6.00%", font=font(FB, max(11, int(17 * u))), fill=RED, anchor="mm")
    elif kind == "chip":
        d.rounded_rectangle([cx - 26 * u, cy - 26 * u, cx + 26 * u, cy + 26 * u], 6, fill=(24, 60, 58), outline=YELLOW, width=3)
        d.text((cx, cy), "AI", font=font(FB, max(13, int(26 * u))), fill=YELLOW, anchor="mm")
        for i in range(5):
            p = cx + (i - 2) * 11 * u
            d.line([p, cy - 26 * u, p, cy - 38 * u], fill=YELLOW, width=max(2, int(2.4 * u)))
            d.line([p, cy + 26 * u, p, cy + 38 * u], fill=YELLOW, width=max(2, int(2.4 * u)))
            q = cy + (i - 2) * 11 * u
            d.line([cx - 26 * u, q, cx - 38 * u, q], fill=YELLOW, width=max(2, int(2.4 * u)))
            d.line([cx + 26 * u, q, cx + 38 * u, q], fill=YELLOW, width=max(2, int(2.4 * u)))
    elif kind == "gavel":
        d.rectangle([x0 + 14 * u, y1 - 26 * u, x1 - 14 * u, y1 - 16 * u], fill=(90, 58, 34))
        d.line([cx + 30 * u, y0 + 18 * u, cx - 8 * u, y1 - 34 * u], fill=(120, 78, 44), width=max(4, int(6 * u)))
        d.rounded_rectangle([cx - 34 * u, y0 + 14 * u, cx + 6 * u, y0 + 40 * u], 5, fill=(90, 58, 34), outline=YELLOW, width=2)
        d.text((x0 + 16 * u, y0 + 16 * u), "23y", font=font(FB, max(12, int(22 * u))), fill=WHITE)
    elif kind == "sub":
        d.rectangle([x0, y1 - 52 * u, x1, y1], fill=(24, 74, 104))
        d.ellipse([x0 + 10 * u, cy - 4 * u, x1 - 10 * u, cy + 30 * u], fill=(44, 52, 62))
        d.rectangle([cx - 8 * u, cy - 24 * u, cx + 16 * u, cy + 2 * u], fill=(44, 52, 62))
        d.line([cx + 4 * u, cy - 24 * u, cx + 4 * u, cy - 36 * u], fill=INK, width=max(2, int(2.4 * u)))
        d.polygon([(x1 - 14 * u, cy + 2 * u), (x1 - 2 * u, cy - 14 * u), (x1 - 2 * u, cy + 26 * u)], fill=(44, 52, 62))
        for i in range(5):
            d.ellipse([x0 + (26 + i * 14) * u, cy + 8 * u, x0 + (33 + i * 14) * u, cy + 15 * u], fill=YELLOW)
    elif kind == "missile":
        d.line([x0 + 12 * u, y1 - 18 * u, cx + 18 * u, y0 + 26 * u], fill=WHITE, width=max(3, int(4 * u)))
        d.polygon([(cx + 18 * u, y0 + 26 * u), (cx + 34 * u, y0 + 12 * u), (cx + 30 * u, y0 + 34 * u)], fill=RED)
        d.line([x1 - 12 * u, y1 - 18 * u, cx + 24 * u, y0 + 20 * u], fill=YELLOW, width=max(3, int(3.4 * u)))
        d.ellipse([cx + 16 * u, y0 + 8 * u, cx + 44 * u, y0 + 36 * u], outline=(240, 130, 30), width=max(3, int(3.4 * u)))
        for i in range(4):
            bx = x0 + (12 + i * 24) * u
            d.rectangle([bx, y1 - 34 * u, bx + 16 * u, y1 - 14 * u], fill=(120, 104, 84))
    d.rectangle(box, outline=INK, width=2)


def badge(d, x, y, n, fill=YELLOW):
    d.ellipse([x, y, x + 26, y + 26], fill=fill, outline=INK, width=2)
    d.text((x + 13, y + 13), str(n), font=font(FB, 15), fill=INK, anchor="mm")


def card(d, box, row, hero=False):
    n, tag, head, deck, src, kind, colour = row
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(10, 60, 64) if hero else CREAM, outline=INK, width=2)
    sh = 92 if hero else 46
    scene(d, (x0 + 4, y0 + 4, x1 - 4, y0 + 4 + sh), kind, colour)
    badge(d, x0 + 8, y0 + 8, n)
    ty = y0 + sh + 10
    d.text((x0 + 8, ty), tag, font=font(FB, 12 if hero else 10.5), fill=YELLOW if hero else TEAL_D)
    ty += 17 if hero else 15
    ty = put(d, (x0 + 8, ty), head, font(FC, 24 if hero else 18), WHITE if hero else INK, x1 - x0 - 16,
             leading=26 if hero else 19, max_lines=3 if hero else 2)
    ty = put(d, (x0 + 8, ty + 2), deck, font(FR, 13 if hero else 10.5),
             (232, 240, 238) if hero else (44, 50, 52),
             x1 - x0 - 16, leading=15.5 if hero else 12.5, max_lines=3)
    d.text((x0 + 8, y1 - 18), src, font=font(FB, 10.5), fill=(190, 210, 208) if hero else GREY)


def world_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(240, 228, 180), outline=INK, width=2)
    land = (0, 110, 104)
    # rough whole-world continents in unit space
    polys = [
        [(3, 26), (9, 15), (20, 10), (31, 12), (34, 20), (29, 27), (30, 34), (24, 40),
         (18, 43), (15, 38), (9, 38), (5, 33)],                                                  # N America
        [(20, 48), (27, 45), (32, 52), (31, 64), (27, 80), (24, 88), (22, 70), (19, 56)],        # S America
        [(43, 24), (47, 15), (54, 14), (56, 21), (52, 29), (47, 31), (44, 29)],                  # Europe
        [(44, 37), (53, 34), (59, 40), (58, 52), (53, 70), (49, 74), (45, 58), (43, 46)],        # Africa
        [(54, 15), (70, 9), (86, 12), (94, 20), (90, 30), (82, 34), (76, 30), (70, 36),
         (63, 34), (57, 28), (54, 22)],                                                          # Asia
        [(63, 36), (71, 36), (69, 50), (66, 54), (63, 44)],                                      # India
        [(72, 38), (79, 40), (78, 52), (74, 56), (72, 46)],                                      # SE Asia
        [(82, 52), (95, 50), (97, 56), (88, 58), (82, 57)],                                      # Indonesia / Papua
        [(80, 64), (92, 61), (95, 70), (88, 78), (81, 74)],                                      # Australia
    ]
    for poly in polys:
        d.polygon([(x0 + px / 100 * (x1 - x0), y0 + 26 + py / 100 * (y1 - y0 - 30)) for px, py in poly],
                  fill=land, outline=(120, 104, 66))
    d.rectangle([x0, y0, x1, y0 + 24], fill=DARK)
    d.text((x0 + 8, y0 + 4), "WORLD MAP · STORIES 1-13", font=font(FB, 13), fill=YELLOW)
    pins = {1: (93, 54), 2: (63, 18), 3: (56, 25), 4: (57, 36), 5: (62, 38), 6: (49, 21),
            7: (20, 30), 8: (67, 45), 9: (38, 62), 10: (9, 30), 11: (83, 32), 12: (85, 27), 13: (59, 43)}
    for n, (px, py) in pins.items():
        cx = x0 + px / 100 * (x1 - x0)
        cy = y0 + 26 + py / 100 * (y1 - y0 - 30)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=YELLOW, outline=INK, width=2)
        d.text((cx, cy), str(n), font=font(FB, 11), fill=INK, anchor="mm")


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead: dark band on top
    d.rectangle([0, 0, W, 82], fill=DARK)
    d.rectangle([0, 82, W, 88], fill=YELLOW)
    d.text((14, 8), "THE WORLD TODAY", font=font(FC, 40), fill=WHITE)
    d.text((14, 52), "29 STORIES · 13 SCENES · TWO SOURCES EACH", font=font(FB, 14), fill=YELLOW)
    date = "FRIDAY 4 DECEMBER 2026"
    d.text((W - 14 - d.textlength(date, font=font(FC, 34)), 12), date, font=font(FC, 34), fill=YELLOW)
    sub = "Every story dated today, or labelled with its real date"
    d.text((W - 14 - d.textlength(sub, font=font(FR, 14)), 54), sub, font=font(FR, 14), fill=WHITE)
    # map left (whole world), heroes right
    world_map(d, (8, 94, 356, 330))
    hx = 364
    for i, n in enumerate(HERO_ORDER):
        card(d, (hx + i * 220, 94, hx + i * 220 + 212, 330), BY_N[n], hero=True)
    # ticker across the middle
    d.rectangle([0, 336, W, 364], fill=RED)
    d.rectangle([0, 336, W, 364], outline=INK, width=2)
    tick = ("PAPUA: 64 DEAD  •  HORMUZ CLAIM: 3 TANKERS  •  US PAYROLLS -6,000  •  "
            "RBI 6.00%  •  BITCOIN TESTS $50,000  •  SAROV: RADIATION NORMAL")
    d.text((12, 343), tick, font=font(FC, 17), fill=WHITE)
    # ten large cards, shuffled order, 5 x 2
    for i, n in enumerate(CARD_ORDER):
        col, rowi = i % 5, i // 5
        x = 8 + col * 203
        y = 370 + rowi * 180
        card(d, (x, y, x + 196, y + 172), BY_N[n])
    # ALSO briefs 14-29, shuffled, 4 x 4
    d.text((8, 728), "ALSO TODAY · 14-29", font=font(FB, 15), fill=YELLOW)
    for i, text in enumerate(ALSO):
        col, rowi = i % 4, i // 4
        x = 8 + col * 253
        y = 748 + rowi * 42
        d.rectangle([x, y, x + 246, y + 36], fill=(6, 52, 56), outline=YELLOW, width=1)
        badge(d, x + 4, y + 5, 14 + i, fill=YELLOW)
        put(d, (x + 36, y + 3), text, font(FR, 11), WHITE, 204, leading=13, max_lines=3)
    # bottom DATE CHECK strip
    d.rectangle([0, 920, W, H], fill=YELLOW)
    d.rectangle([0, 920, W, 926], fill=DARK)
    d.text((14, 932), "DATE CHECK — NOT FRIDAY NEWS:", font=font(FB, 16), fill=DARK)
    put(d, (14, 954),
        "Hormuz one-tanker claim (Thu) · Gaza 22,500-tent figure (Thu) · Houthi debris injuries (Thu) · "
        "Sarov blast (Thu night, disclosed Fri) · Kyiv mall strike (Thu). CLAIM = unverified.",
        font(FR, 14), INK, 700, leading=17, max_lines=3)
    d.text((742, 936), "SOURCES", font=font(FB, 14), fill=DARK)
    put(d, (742, 956), "Reuters · AP · BLS · RBI · WSJ · Yonhap · Anadolu · CoinDesk",
        font(FR, 12.5), INK, 268, leading=15, max_lines=3)
    img.save(path, optimize=True)
    return path


if __name__ == "__main__":
    print(render())
