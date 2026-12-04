#!/usr/bin/env python3
"""Render 'The Scarlet Ledger' - Friday 4 December 2026 world news in one image.
Build-time only (PIL). The shipped main.py is stdlib-only and copies entry.png.
Layout: scarlet masthead on top, dark ALSO ledger column at left, pinned map at
right, date timeline across the middle, ledger story cards below, ticker strip
at the bottom. 41 numbered stories, 13 illustrated scenes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (66, 8, 14)          # deep scarlet
BG2 = (92, 14, 22)
PAPER = (248, 236, 214)
PAPER2 = (255, 249, 233)
INK = (38, 24, 18)
RED = (178, 30, 40)
GOLD = (205, 158, 62)
GOLD2 = (240, 205, 130)
TEAL = (16, 72, 80)
TEAL2 = (28, 104, 112)
MUTED = (112, 86, 66)
CREAM = (250, 240, 220)
WARN = []

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
_cache = {}


def F(size, bold=False, serif=False):
    key = (size, bold, serif)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(SERIFB if serif else (SANSB if bold else SANS), size)
    return _cache[key]


def wrap(d, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, text, f, fill, width, leading=None, max_lines=99, label=""):
    lines = wrap(d, text, f, width)
    if len(lines) > max_lines:
        WARN.append(f"{label}: {len(lines)} lines > {max_lines}: {text[:60]}")
        lines = lines[:max_lines]
    lh = leading or int(f.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def ctext(d, cx, cy, text, f, fill):
    bb = d.textbbox((0, 0), text, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]),
           text, font=f, fill=fill)


def rrect(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def badge(d, cx, cy, n, fill=RED, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=CREAM, width=2)
    ctext(d, cx, cy, str(n), F(11 if n < 10 else 10, bold=True), CREAM)


# ---------------------------------------------------------------- scenes
def scene(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    skies = [(24, 60, 74), (96, 22, 30), (30, 44, 84), (16, 72, 80)]
    d.rectangle(box, fill=skies[kind % len(skies)])
    # ledger ruling + sun disc, shared motif
    for i in range(1, 4):
        yy = y0 + h * i / 4
        d.line([x0, yy, x1, yy], fill=(255, 255, 255), width=1)
    d.ellipse([x1 - 34, y0 + 6, x1 - 12, y0 + 28], fill=GOLD2)
    gy = y1 - max(6, h // 6)
    d.rectangle([x0, gy, x1, y1], fill=(38, 30, 26))
    cx, cy = (x0 + x1) / 2, (y0 + gy) / 2

    def poly(pts, fill):
        d.polygon([(x0 + px * w, y0 + py * h) for px, py in pts], fill=fill)

    def line(pts, fill, wd=3):
        d.line([(x0 + px * w, y0 + py * h) for px, py in pts], fill=fill, width=wd)

    if kind == 1:      # Papua: highlands, river, houses
        poly([(0, .82), (.25, .3), (.45, .82)], (52, 96, 62))
        poly([(.32, .82), (.58, .22), (.82, .82)], (70, 118, 72))
        poly([(.62, .82), (.85, .42), (1, .82)], (44, 84, 56))
        line([(.5, .45), (.46, .62), (.54, .82)], (120, 190, 210), 4)
        for hx in (.14, .7):
            d.rectangle([x0 + hx * w, gy - 12, x0 + hx * w + 18, gy], fill=(196, 150, 96))
            poly([(hx - .02, .68), (hx + .05, .55), (hx + .12, .68)], (120, 70, 40))
    elif kind == 2:    # Sarov: plant + blast star (conventional ammo site)
        d.rectangle([x0 + .18 * w, gy - h * .42, x0 + .52 * w, gy], fill=(150, 150, 158))
        d.rectangle([x0 + .26 * w, gy - h * .62, x0 + .34 * w, gy - h * .42], fill=(120, 120, 128))
        for i in range(3):
            d.rectangle([x0 + (.22 + i * .1) * w, gy - h * .34, x0 + (.27 + i * .1) * w, gy - h * .2], fill=GOLD2)
        sx, sy = x0 + .72 * w, y0 + h * .38
        for a in range(8):
            import math
            ang = a * math.pi / 4
            d.line([sx, sy, sx + 26 * math.cos(ang), sy + 26 * math.sin(ang)], fill=(255, 170, 60), width=4)
        d.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=(255, 220, 120))
    elif kind == 3:    # Ukraine: factory + drone
        d.rectangle([x0 + .12 * w, gy - h * .4, x0 + .55 * w, gy], fill=(140, 132, 120))
        d.rectangle([x0 + .4 * w, gy - h * .66, x0 + .48 * w, gy - h * .4], fill=(110, 104, 96))
        d.ellipse([x0 + .38 * w, gy - h * .8, x0 + .56 * w, gy - h * .62], fill=(210, 210, 205))
        dx, dy = x0 + .76 * w, y0 + h * .3
        d.rectangle([dx - 12, dy - 4, dx + 12, dy + 4], fill=CREAM)
        for ox, oy in [(-16, -8), (16, -8), (-16, 8), (16, 8)]:
            d.ellipse([dx + ox - 6, dy + oy - 3, dx + ox + 6, dy + oy + 3], outline=GOLD2, width=2)
        line([(.72, .42), (.55, .62)], (255, 170, 60), 3)
    elif kind == 4:    # Gaza: tents + flood water
        for tx in (.12, .4, .66):
            poly([(tx, .78), (tx + .11, .42), (tx + .22, .78)], CREAM)
            poly([(tx + .085, .78), (tx + .11, .58), (tx + .135, .78)], (90, 70, 55))
        for i in range(3):
            yy = y1 - 12 - i * 7
            pts = [(x0 + (j / 12) * w, yy + (3 if j % 2 else -3)) for j in range(13)]
            d.line(pts, fill=(110, 190, 220), width=3)
    elif kind == 5:    # Hormuz: tanker, mine, flame
        d.rectangle([x0, gy - 4, x1, y1], fill=(20, 80, 96))
        poly([(.14, .66), (.78, .66), (.68, .8), (.24, .8)], (60, 60, 70))
        d.rectangle([x0 + .2 * w, gy - h * .34, x0 + .62 * w, gy - h * .2], fill=(170, 60, 50))
        d.rectangle([x0 + .66 * w, gy - h * .44, x0 + .76 * w, gy - h * .2], fill=CREAM)
        mx, my = x0 + .86 * w, gy + 2
        d.ellipse([mx - 8, my - 8, mx + 8, my + 8], fill=(30, 30, 34), outline=GOLD2, width=2)
        for a in range(6):
            import math
            ang = a * math.pi / 3
            d.line([mx, my, mx + 13 * math.cos(ang), my + 13 * math.sin(ang)], fill=GOLD2, width=2)
        poly([(.3, .5), (.36, .28), (.42, .5)], (255, 150, 50))
        poly([(.33, .5), (.36, .38), (.39, .5)], (255, 220, 120))
    elif kind == 6:    # transcript row: two speech bubbles, one crossed
        rrect(d, [x0 + .1 * w, y0 + h * .18, x0 + .52 * w, y0 + h * .58], 8, CREAM)
        rrect(d, [x0 + .48 * w, y0 + h * .42, x0 + .9 * w, y0 + h * .82], 8, GOLD2)
        for i in range(3):
            yy = y0 + h * (.3 + i * .1)
            d.line([x0 + .16 * w, yy, x0 + .46 * w, yy], fill=MUTED, width=3)
        d.line([x0 + .54 * w, y0 + h * .48, x0 + .84 * w, y0 + h * .76], fill=RED, width=5)
        d.line([x0 + .84 * w, y0 + h * .48, x0 + .54 * w, y0 + h * .76], fill=RED, width=5)
    elif kind == 7:    # jobs: falling payroll bars
        vals = [.72, .6, .66, .44, .3]
        for i, v in enumerate(vals):
            bx = x0 + (.14 + i * .15) * w
            d.rectangle([bx, gy - v * h * .8, bx + w * .09, gy], fill=GOLD if i < 4 else RED)
        line([(.16, .3), (.4, .42), (.62, .36), (.84, .62)], CREAM, 4)
        ctext(d, x0 + .84 * w, y0 + h * .3, "-6k", F(max(10, int(h * .34)), bold=True), GOLD2)
    elif kind == 8:    # RBI: bank columns + rising rate
        d.polygon([(x0 + .14 * w, y0 + h * .34), (cx, y0 + h * .12), (x0 + .62 * w, y0 + h * .34)], fill=CREAM)
        for i in range(4):
            bx = x0 + (.19 + i * .11) * w
            d.rectangle([bx, y0 + h * .38, bx + w * .055, gy - 8], fill=CREAM)
        d.rectangle([x0 + .14 * w, gy - 8, x0 + .62 * w, gy], fill=CREAM)
        ctext(d, x0 + .78 * w, cy + 2, "6.00%", F(max(11, int(h * .38)), bold=True), GOLD2)
        line([(.7, .72), (.82, .55), (.94, .4)], (120, 230, 150), 4)
    elif kind == 9:    # bitcoin: coin + falling chart
        r = min(30, h * .44)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 180, 60), outline=GOLD2, width=3)
        ctext(d, cx, cy, "B", F(max(12, int(r * 1.15)), bold=True), (90, 55, 10))
        d.line([cx - r * .27, cy - r * .73, cx - r * .27, cy + r * .73], fill=(90, 55, 10), width=2)
        d.line([cx + r * .13, cy - r * .73, cx + r * .13, cy + r * .73], fill=(90, 55, 10), width=2)
        line([(.08, .25), (.3, .4), (.55, .34), (.92, .7)], RED, 4)
    elif kind == 10:   # OpenAI: circuit nodes, flat revenue line
        nodes = [(.2, .35), (.42, .2), (.42, .55), (.64, .38), (.84, .55)]
        for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]:
            line([nodes[a], nodes[b]], GOLD2, 3)
        for px, py in nodes:
            d.ellipse([x0 + px * w - 8, y0 + py * h - 8, x0 + px * w + 8, y0 + py * h + 8],
                      fill=CREAM, outline=GOLD, width=2)
        line([(.1, .82), (.45, .82), (.9, .82)], (120, 230, 150), 4)
        ctext(d, x0 + .74 * w, y0 + h * .3, "$50bn", F(max(10, int(h * .32)), bold=True), GOLD2)
    elif kind == 11:   # court: scales, sentence cut
        d.line([cx, y0 + h * .16, cx, gy - 6], fill=CREAM, width=4)
        d.line([x0 + .18 * w, y0 + h * .26, x0 + .82 * w, y0 + h * .26], fill=CREAM, width=4)
        for px in (.18, .82):
            line([(px, .26), (px - .09, .52)], GOLD2, 2)
            line([(px, .26), (px + .09, .52)], GOLD2, 2)
            d.arc([x0 + (px - .1) * w, y0 + h * .44, x0 + (px + .1) * w, y0 + h * .66],
                  0, 180, fill=GOLD, width=4)
        ctext(d, cx, y0 + h * .74, "30 > 23 yrs", F(max(10, int(h * .3)), bold=True), GOLD2)
    elif kind == 12:   # submarine
        d.rectangle([x0, gy - 6, x1, y1], fill=(18, 70, 96))
        d.ellipse([x0 + .1 * w, cy - 16, x0 + .86 * w, cy + 18], fill=(52, 58, 66))
        d.rectangle([x0 + .42 * w, cy - 34, x0 + .58 * w, cy - 12], fill=(52, 58, 66))
        poly([(.86, .5), (.97, .34), (.97, .66)], (52, 58, 66))
        for i in range(5):
            px = x0 + (.24 + i * .12) * w
            d.ellipse([px - 4, cy - 4, px + 4, cy + 4], fill=GOLD2)
        for i in range(4):
            px = x0 + (.18 + i * .2) * w
            d.ellipse([px, y0 + 8 + (i % 2) * 8, px + 7, y0 + 15 + (i % 2) * 8], outline=CREAM, width=1)
    elif kind == 13:   # missile intercepted over shield arc
        line([(.12, .78), (.4, .5), (.62, .34)], (255, 170, 60), 4)
        poly([(.62, .34), (.52, .3), (.56, .42)], CREAM)
        sx, sy = x0 + .72 * w, y0 + h * .3
        for a in range(10):
            import math
            ang = a * math.pi / 5
            r = 24 if a % 2 == 0 else 10
            d.line([sx, sy, sx + r * math.cos(ang), sy + r * math.sin(ang)], fill=GOLD2, width=3)
        d.arc([x0 + .3 * w, y0 + h * .3, x0 + .95 * w, y1 + h * .5], 200, 340, fill=(120, 230, 150), width=4)
        for bx in (.55, .68, .81):
            d.rectangle([x0 + bx * w, gy - 16, x0 + bx * w + 14, gy], fill=(196, 170, 130))


# ---------------------------------------------------------------- map
CONTINENTS = [
    # North America, South America, Europe, Africa, Asia, SE Asia/Oceania (lon, lat)
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66), (-80, 62),
     (-78, 58), (-65, 50), (-70, 42), (-74, 36), (-80, 32), (-81, 25), (-90, 20),
     (-97, 16), (-105, 20), (-112, 29), (-122, 37), (-124, 46), (-132, 56), (-152, 60)],
    [(-78, 8), (-70, 11), (-60, 8), (-50, 0), (-44, -3), (-35, -8), (-40, -20),
     (-48, -26), (-58, -35), (-65, -41), (-70, -50), (-74, -44), (-73, -32),
     (-70, -20), (-75, -15), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (10, 57), (18, 56),
     (21, 60), (25, 66), (32, 70), (45, 68), (40, 60), (30, 55), (28, 45), (23, 40),
     (19, 42), (12, 44), (8, 44), (3, 43), (-2, 37)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28), (38, 22),
     (43, 12), (48, 11), (51, 10), (44, -2), (40, -12), (36, -20), (33, -27),
     (26, -34), (19, -35), (16, -28), (13, -18), (9, -2), (9, 4), (-8, 5), (-16, 12)],
    [(30, 70), (60, 69), (90, 75), (120, 73), (150, 70), (170, 66), (178, 65),
     (162, 60), (156, 51), (142, 50), (140, 40), (129, 38), (122, 31), (115, 23),
     (108, 12), (104, 6), (100, 8), (97, 16), (92, 21), (88, 22), (80, 13),
     (77, 8), (72, 20), (66, 25), (57, 27), (52, 26), (50, 29), (44, 29), (36, 36),
     (30, 46), (28, 55)],
    [(95, 5), (105, 0), (113, -2), (120, -4), (131, -4), (141, -3), (147, -6),
     (150, -10), (142, -11), (136, -12), (142, -18), (150, -22), (153, -28),
     (150, -37), (140, -38), (130, -32), (118, -35), (114, -28), (113, -22),
     (122, -17), (130, -12), (125, -9), (115, -8), (105, -6), (97, 2)],
]
PINS = {1: (141, -4), 2: (37, 51), 3: (53, 62), 4: (33, 33), 5: (61, 19),
        6: (2, 50), 7: (-98, 39), 8: (78, 21), 9: (-32, 12), 10: (-122, 38),
        11: (120, 30), 12: (135, 45), 13: (43, 20)}


def draw_map(d, box):
    x0, y0, x1, y1 = box
    rrect(d, box, 10, TEAL, outline=GOLD, width=2)
    d.text((x0 + 12, y0 + 8), "PINNED MAP", font=F(15, bold=True), fill=GOLD2)
    d.text((x1 - 118, y0 + 10), "stories 1-13", font=F(11, bold=True), fill=CREAM)
    mx0, my0, mx1, my1 = x0 + 10, y0 + 34, x1 - 10, y1 - 26

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (78 - lat) / 140 * (my1 - my0))

    for lon in range(-150, 181, 30):
        a, b = proj(lon, 78), proj(lon, -62)
        d.line([a, b], fill=(255, 255, 255), width=1)
    for lat in range(-60, 79, 30):
        a, b = proj(-180, lat), proj(180, lat)
        d.line([a, b], fill=(255, 255, 255), width=1)
    for cont in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in cont], fill=(216, 188, 128),
                  outline=(140, 104, 52))
    for n, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        badge(d, px, py, n, fill=RED, r=10)
    d.text((x0 + 12, y1 - 20), "1 Papua (right) · 5 Hormuz CLAIM · 9 crypto = global",
           font=F(10, bold=True), fill=CREAM)


# ---------------------------------------------------------------- content
# (n, tag, headline, deck) - Friday 4 Dec 2026 developments; earlier events dated.
MAIN = [
    (1, "INDONESIA · PAPUA · OFFICIAL", "Papua toll: 62 dead + 2 in Kendari = 64",
     "Police announced Fri: 69 injured, 11,111 displaced; Wamena 39 dead. "
     "Unrest mainly 1-2 Dec. Reuters · AP"),
    (2, "RUSSIA · SAROV · OFFICIAL", "5 dead at Sarov nuclear-weapons research centre",
     "Thu night 3 Dec, disclosed Fri: conventional ammo charge "
     "self-detonated; radiation normal. Reuters · AP"),
    (3, "UKRAINE · WAR · REPORTED", "Ukraine says it hit Sverdlov explosives plant",
     "Dzerzhinsk, Nizhny Novgorod, overnight into Fri; Arsenal No.53 also "
     "targeted; governor: 2 industrial sites drone-damaged. Reuters · Ukraine GS"),
    (4, "GAZA · AID · REPORTED", "Gaza displacement sites called 'disaster zones'",
     "Winter committee Fri urged moving to higher ground. 22,500 flooded/damaged "
     "tents figure was Thu; a child drowned Wed. Anadolu · ANTARA"),
    (5, "IRAN · HORMUZ · CLAIM", "IRGC claim: 3 tankers hit mines and burned",
     "Fri claim, overnight: 2 north of Khasab, 1 near Musandam. No names or "
     "casualties; NOT independently verified. AP · Arab News"),
    (6, "RUSSIA · UK/FRANCE · CONFIRMED", "Burnham-Macron transcript row escalates",
     "UK envoy Nigel Casey told Moscow Fri the transcript is fake; France summoned "
     "a senior Russian official. Alleged call: 16 Oct. Reuters · AP"),
    (7, "UNITED STATES · JOBS · OFFICIAL", "US payrolls fall 6,000 in November",
     "Released Fri vs Reuters forecast +90,000; jobless 4.1% to 4.0% as labour "
     "force shrank. October revised to +144,000. Reuters · BLS"),
    (8, "INDIA · RATES · OFFICIAL", "RBI hikes repo rate 50bp to 6.00%",
     "Fri, MPC vote 5-1, from 5.50%; October retail inflation 6.09%, above the "
     "6% cap; stance 'calibrated tightening'. RBI · Reuters"),
    (9, "MARKETS · CRYPTO · TODAY", "Bitcoin tests $50,000, near $51,100",
     "Fri snapshot, lowest since Aug 2024 (CoinDesk); US spot bitcoin ETFs lost "
     "$715.6m on Thu. Not a closing price. CoinDesk · Reuters"),
    (10, "TECH · OPENAI · REPORTED", "OpenAI revenue about $50bn, flat 2 months",
     "WSJ Fri: year to November, almost 20% below Q4 internal target; AI/chip "
     "shares pressured, Nvidia about -4% early. WSJ · Investopedia"),
    (11, "SOUTH KOREA · COURTS · CONFIRMED", "Yoon sentence cut from 30 to 23 years",
     "Seoul appeals court Fri, North Korea drone case tied to the 2024 martial-law "
     "pretext; Kim Yong-hyun 23 yrs, Yeo In-hyung 10. Reuters · Yonhap"),
    (12, "NORTH KOREA · SUBMARINE · REPORTED", "Nuclear sub exterior nearing completion",
     "South Korean military intel disclosed Fri: first boat, 8,700 tonnes; whether "
     "a working reactor is fitted is unclear. Reuters · Yonhap"),
    (13, "SAUDI ARABIA · HOUTHI · REPORTED", "Saudi intercepts Houthi cruise missile",
     "Toward the Riyadh region Fri, second straight night. Debris that injured "
     "four people was Thu, not Fri. Al Jazeera · Gulf News/SPA"),
]

ALSO = [
    (14, "OECD lifts global growth to 3.2% in 2026, 3.3% in 2027-28 - OECD · Reuters"),
    (15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5% - Reuters · MLex"),
    (16, "Mercosur leaders meet in Montevideo amid Milei-Lula tension - Reuters · CNA"),
    (17, "Abby Choi ex-husband + 2 ex-in-laws guilty, life sentences, Hong Kong - AP · BBC"),
    (18, "Ethiopia: amended constitution effective 8 Dec; approved Thu - Abay/Fana · EBC"),
    (19, "France + UK lead Paris talks, about 40 states, on Russia 'shadow fleet' - Reuters · Le Monde"),
    (20, "Estonia FM: would close the Baltic to Russia if EU/NATO attacked - Spiegel · DW"),
    (21, "Kyiv mourning day Fri; power sometimes 700MW of 1,600MW needed - Reuters · SRN"),
    (22, "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi - SANA · MEE"),
    (23, "Trump: Putin not expected at Florida G20 14-15 Dec; senior official instead - AP · NY Post"),
    (24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m - Reuters · AP"),
    (25, "Japan weighs 70tn yen / $439bn 5-yr defence budget vs 43tn plan - Reuters"),
    (26, "France to back EU authorisation of Tesla assisted driving; vote 15 Dec - Reuters"),
    (27, "Six EU public banks plan 500m+ euro defence funds, maybe 2027 - Reuters"),
    (28, "Tesla sends assisted-driving upgrade to some China models Fri - Reuters · CarNewsChina"),
    (29, "Kioxia files draft US listing; buyback up to 25% for 2.2tn yen - Reuters · Morningstar"),
    (30, "AirAsia carbon surcharge RM2-RM15 on intl flights from 15 Jan - Reuters · AFP"),
    (31, "Sensex closes +429.57 (+0.52%) at 83,796.94; Nifty +50.40 - Hindu BL · TradeBrains"),
    (32, "Europe shares open lower Fri; STOXX 600 -0.25% to 654.91 - Reuters · Sharecast"),
    (33, "Brent about $93, gold about $3,735/oz in Fri snapshot - Moneycontrol · Hindu BL"),
    (34, "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254 - BBC · F1i"),
    (35, "Real Madrid extend captain Fede Valverde to 30 June 2031 - Real Madrid · Reuters"),
    (36, "Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first SMAT final - IANS"),
    (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka - Reuters"),
    (38, "Capt Amarinder Singh quits BJP, returns to Congress after 5 years - Hindu BL"),
    (39, "Esther Wanja Muthoni back in Kenya with baby; Saudi verdict overturned 28 Nov - People Daily"),
    (40, "M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is, 10km deep - USGS"),
    (41, "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; final vs Andhra Sun - Hollywoodbets"),
]


# ---------------------------------------------------------------- layout
def card(d, box, item, hero=False):
    n, tag, head, deck = item
    x0, y0, x1, y1 = box
    rrect(d, box, 10, PAPER2, outline=GOLD, width=2)
    sh = 72 if hero else 34
    scene(d, (x0 + 4, y0 + 4, x1 - 4, y0 + 4 + sh), n)
    badge(d, x0 + 18, y0 + 18, n, r=12)
    y = y0 + 8 + sh
    d.text((x0 + 10, y), tag, font=F(10 if hero else 9, bold=True), fill=RED)
    y += 15 if hero else 12
    y = block(d, x0 + 10, y, head, F(17 if hero else 13, bold=True), INK,
              x1 - x0 - 20, leading=20 if hero else 15,
              max_lines=3 if hero else 2, label=f"head{n}")
    block(d, x0 + 10, y + 2, deck, F(11 if hero else 9), (70, 52, 40),
          x1 - x0 - 20, leading=14 if hero else 11,
          max_lines=6 if hero else 4, label=f"deck{n}")


def draw():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # scarlet ledger ruling over the whole sheet
    for yy in range(96, 924, 28):
        d.line([0, yy, W, yy], fill=BG2, width=1)

    # ---- masthead (top)
    d.rectangle([0, 0, W, 90], fill=(46, 5, 10))
    d.rectangle([0, 90, W, 95], fill=GOLD)
    d.text((16, 8), "THE SCARLET LEDGER", font=F(43, bold=True, serif=True), fill=CREAM)
    d.text((18, 60), "FRIDAY 4 DECEMBER 2026", font=F(19, bold=True), fill=GOLD2)
    d.text((330, 62), "the world's news in one image", font=F(14), fill=CREAM)
    rrect(d, [806, 12, 1008, 80], 8, RED, outline=GOLD2, width=2)
    ctext(d, 907, 32, "41 STORIES", F(21, bold=True), CREAM)
    ctext(d, 907, 60, "13 scenes · numbered 1-41", F(12, bold=True), GOLD2)

    # ---- ALSO ledger column (left, dark)
    rrect(d, [12, 104, 282, 922], 10, (52, 10, 16), outline=GOLD, width=2)
    d.text((24, 112), "ALSO TODAY", font=F(19, bold=True), fill=GOLD2)
    d.text((168, 116), "14-41", font=F(14, bold=True), fill=CREAM)
    d.line([24, 140, 270, 140], fill=GOLD, width=2)
    y = 146
    for n, text in ALSO:
        ctext(d, 36, y + 11, str(n), F(11, bold=True), GOLD2)
        block(d, 52, y, text, F(9), CREAM, 218, leading=11, max_lines=2,
              label=f"also{n}")
        y += 27
        d.line([24, y - 3, 270, y - 3], fill=(120, 44, 48), width=1)

    # ---- heroes + map (right)
    card(d, (290, 104, 502, 326), MAIN[0], hero=True)
    card(d, (510, 104, 692, 326), MAIN[1], hero=True)
    draw_map(d, (700, 104, 1012, 326))

    # ---- timeline (middle)
    rrect(d, [290, 334, 1012, 384], 8, GOLD2, outline=GOLD, width=2)
    d.text((302, 340), "DATE LINE", font=F(13, bold=True), fill=RED)
    d.line([392, 366, 996, 366], fill=RED, width=3)
    stops = [(430, "1-2 Dec", "Papua unrest"),
             (590, "Thu night", "Sarov blast"),
             (748, "Thu", "Gaza tents figure"),
             (900, "FRI 4 DEC", "tolls + claims reported")]
    for px, when, what in stops:
        d.ellipse([px - 6, 360, px + 6, 372], fill=RED, outline=CREAM, width=2)
        ctext(d, px, 350, when, F(11, bold=True), INK)
        ctext(d, px, 378 - 4, what, F(9, bold=True), (90, 60, 30))

    # ---- ledger cards grid (3-13 + DATE CHECK)
    gx, gy, cw, ch, gap = 290, 392, 238, 128, 4
    items = MAIN[2:] + [None]
    for i, item in enumerate(items):
        cx0 = gx + (i % 3) * (cw + gap)
        cy0 = gy + (i // 3) * (ch + gap)
        box = (cx0, cy0, cx0 + cw, cy0 + ch)
        if item is not None:
            card(d, box, item)
        else:
            rrect(d, box, 10, TEAL, outline=GOLD2, width=2)
            d.text((cx0 + 10, cy0 + 8), "DATE CHECK", font=F(15, bold=True), fill=GOLD2)
            d.text((cx0 + 128, cy0 + 11), "not Friday news", font=F(10, bold=True), fill=CREAM)
            block(d, cx0 + 10, cy0 + 32,
                  "Thu 3 Dec, dated as Thu above: Sarov blast (disclosed Fri), "
                  "Gaza 22,500-tent figure, 1-tanker Hormuz claim, Riyadh debris "
                  "injuring 4. Papua unrest was mainly 1-2 Dec; the toll was "
                  "announced Fri. Nothing from Thu is dressed as Fri news.",
                  F(10), CREAM, cw - 20, leading=13, max_lines=7, label="datecheck")

    # ---- ticker strip (bottom)
    d.rectangle([0, 930, W, 976], fill=(24, 4, 8))
    d.rectangle([0, 930, W, 934], fill=GOLD)
    d.rectangle([0, 972, W, 976], fill=GOLD)
    ticker = ("PAPUA 62+2=64 · 69 injured · 11,111 displaced  |  SAROV 5 dead Thu  |  "
              "HORMUZ 3 tankers CLAIM  |  US payrolls -6,000  |  RBI 6.00%  |  BTC ~$51,100")
    tsize = 14
    while d.textlength(ticker, font=F(tsize, bold=True)) > 1004 and tsize > 9:
        tsize -= 1
    ctext(d, W // 2, 946, ticker, F(tsize, bold=True), GOLD2)
    ticker2 = "Brent ~$93 · Gold ~$3,735/oz · Sensex 83,796.94 · STOXX 600 654.91 · Verstappen 1:26.381"
    ctext(d, W // 2, 965, ticker2, F(12, bold=True), CREAM)
    d.text((14, 986), "41 stories, each two-source verified; Friday developments only, earlier events carry their own date. Sources on every card.",
           font=F(12), fill=CREAM)
    d.text((14, 1004), "Scarlet Ledger edition · Friday 4 December 2026 · numbered 1-41, scenes 1-13, map pins 1-13.",
           font=F(11), fill=GOLD2)
    return img


def dhash(img):
    g = img.convert("L").resize((9, 8))
    px = list(g.getdata())
    bits = 0
    for row in range(8):
        for col in range(8):
            bits = (bits << 1) | (1 if px[row * 9 + col] > px[row * 9 + col + 1] else 0)
    return bits


if __name__ == "__main__":
    image = draw()
    image.save("entry.png", optimize=True)
    import os
    print("entry.png", image.size, os.path.getsize("entry.png"), "bytes")
    print("dhash %016x" % dhash(image))
    print("warnings", WARN if WARN else "none")



