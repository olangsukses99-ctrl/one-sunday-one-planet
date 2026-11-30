#!/usr/bin/env python3
"""V5 — cream broadsheet format (like the reference the user shared):
black top bar, big serif date, red italic subhead, stat strip, region tabs,
UTC timeline, 11 illustrated story cards, a dotted 'where it happened' map,
an also-on-Sunday index, and a DATE CHECK footer.
Content: Sunday 29 November 2026, our own wording, same verified stories.
"""
from PIL import Image, ImageDraw, ImageFont
import json, os

W = H = 1024
BG    = (250, 247, 238)
PAPER = (253, 251, 245)
INK   = (24, 24, 28)
MUTED = (96, 100, 110)
RED   = (178, 34, 52)
GOLD  = (176, 132, 26)
TEAL  = (16, 110, 110)
NAVY  = (30, 58, 110)
RULE  = (210, 204, 190)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF   = lambda s: F("DejaVuSerif.ttf", s)
SANS_B  = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS    = lambda s: F("DejaVuSans.ttf", s)
ITALIC  = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSerif-SemiBoldItalic.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def tw(t, f): return d.textlength(t, font=f)

def wrap(text, font, width):
    out, line = [], ""
    for w_ in text.split():
        t = (line + " " + w_).strip()
        if tw(t, font) <= width: line = t
        else: out.append(line); line = w_
    if line: out.append(line)
    return out

def center(t, f, y, fill, cx=512):
    d.text((cx - tw(t, f) / 2, y), t, font=f, fill=fill)

# ------------------------------------------------------------- top bar + masthead
d.rectangle([0, 0, W, 25], fill=INK)
d.text((14, 6), "THE WORLD IN ONE DAY", font=SANS_B(11), fill=(255, 255, 255))
r = "40 DATED STORIES · 9 REGIONS · 11 PICTURED STORIES · ALL FROM SUNDAY 29 NOVEMBER 2026"
d.text((W - 14 - tw(r, SANS_B(10)), 6), r, font=SANS_B(10), fill=(255, 255, 255))
center("Sunday 29 November 2026", SERIF_B(52), 33, INK)
center("Spain votes in a snap election  ·  Iran claims tankers mined at Hormuz  ·  Taiwan's final count is in", ITALIC(17), 97, RED)
d.line([14, 126, 1010, 126], fill=INK, width=2)

# ------------------------------------------------------------- stat strip
STATS = [("38.7M", "Spaniards voting today"), ("350", "Congress seats chosen"),
         ("162", "drones fired at Ukraine"), ("7,434,677", "Taiwan referendum yes votes"),
         ("60", "dead in Myanmar air raids"), ("53.7%", "Chiang's share in Taipei")]
sx = 14
for i, (big, cap) in enumerate(STATS):
    w_ = 163 if i < 5 else 176
    d.text((sx, 132), big, font=SERIF_B(25 if len(big) < 8 else 20), fill=INK)
    d.text((sx, 163), cap, font=SANS(9.5), fill=MUTED)
    if i < 5: d.line([sx + w_ - 4, 134, sx + w_ - 4, 176], fill=RULE, width=1)
    sx += w_
d.line([14, 182, 1010, 182], fill=RULE, width=1)

# ------------------------------------------------------------- region tabs + timeline
TABS = [("EUROPE 14", (146, 64, 60)), ("MID. EAST 6", (196, 120, 40)), ("E & SE ASIA 4", (16, 110, 110)),
        ("S. ASIA 3", (90, 130, 60)), ("N. AMERICA 2", (30, 58, 110)), ("LAT. AM. 8", (120, 60, 120)),
        ("OCEANIA 3", (70, 110, 160))]
tx = 14
for label, col in TABS:
    w_ = tw(label, SANS_B(10)) + 16
    d.rectangle([tx, 188, tx + w_, 206], fill=col)
    d.text((tx + 8, 192), label, font=SANS_B(10), fill=(255, 255, 255))
    tx += w_ + 6
TL = [("04:10", "M5.0 off Los Angeles"), ("07:00", "Spain's polls open"), ("09:30", "Taiwan's final count"),
      ("14:00", "Davis Cup final"), ("17:30", "Qatar GP lights out"), ("21:00", "Spain's polls close")]
d.text((14, 213), "THE DAY IN UTC", font=SANS_B(10), fill=INK)
ex = 128
for t, ev in TL:
    d.text((ex, 214), t, font=SANS_B(9), fill=RED)
    d.text((ex + tw(t, SANS_B(9)) + 5, 214), ev, font=SANS(9), fill=INK)
    ex += tw(t, SANS_B(9)) + 5 + tw(ev, SANS(9)) + 15
d.line([14, 232, 1010, 232], fill=INK, width=1)

# ------------------------------------------------------------- flat scenes
def badge_num(x, y, n):
    d.ellipse([x, y, x + 21, y + 21], fill=NAVY)
    t = str(n); f = SANS_B(11)
    d.text((x + 10.5 - tw(t, f) / 2, y + 4), t, font=f, fill=(255, 255, 255))

def sc_spain(x, y, w, h):
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(213, 0, 50))
    d.rectangle([x, y + h - 24, x + w, y + h - 12], fill=(255, 196, 0))
    d.ellipse([x + w - 62, y + 6, x + w - 26, y + 42], fill=(255, 196, 0))
    d.rectangle([x + 26, y + h - 52, x + 96, y + h - 26], fill=(120, 90, 60))
    d.rectangle([x + 30, y + h - 58, x + 92, y + h - 52], fill=(70, 50, 30))
    d.polygon([(x + 44, y + 8), (x + 74, y + 8), (x + 70, y + h - 54), (x + 48, y + h - 54)], fill=(255, 255, 255), outline=INK)
    d.line([x + 52, y + 20, x + 58, y + 27], fill=TEAL, width=3); d.line([x + 58, y + 27, x + 68, y + 13], fill=TEAL, width=3)

def sc_hormuz(x, y, w, h):
    for i in range(3):
        yy = y + h - 26 + i * 8
        for xx in range(x + 6, x + w - 16, 26):
            d.arc([xx, yy, xx + 16, yy + 7], 0, 180, fill=(90, 140, 190), width=2)
    d.polygon([(x + 30, y + h - 34), (x + 128, y + h - 34), (x + 118, y + h - 22), (x + 40, y + h - 22)], fill=(60, 60, 70))
    d.rectangle([x + 88, y + h - 46, x + 104, y + h - 34], fill=(200, 200, 205))
    for i, c in enumerate([(178, 34, 52), (16, 110, 110), (176, 132, 26)]):
        d.rectangle([x + 40 + i * 16, y + h - 44, x + 52 + i * 16, y + h - 34], fill=c)
    mx, my = x + w - 52, y + 22
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(40, 40, 48))
    for a in range(0, 360, 45):
        import math
        d.line([mx, my, mx + 16 * math.cos(math.radians(a)), my + 16 * math.sin(math.radians(a))], fill=(40, 40, 48), width=2)
    for i in range(5):
        d.ellipse([mx - 14 - i * 3, my + 14 + i * 5, mx - 11 - i * 3, my + 17 + i * 5], fill=(120, 120, 130))

def sc_taipei(x, y, w, h):
    cx = x + 52
    for i, wd in enumerate([44, 38, 32, 26, 20]):
        yy = y + h - 14 - (i + 1) * (h - 30) // 5
        d.rectangle([cx - wd // 2, yy, cx + wd // 2, yy + (h - 30) // 5 - 2], fill=(70, 110, 150))
    d.polygon([(cx - 3, y + 4), (cx + 3, y + 4), (cx, y + 14)], fill=(70, 110, 150))
    for i, bh in enumerate([16, 28, 42]):
        bx = x + 108 + i * 30
        d.rectangle([bx, y + h - 14 - bh, bx + 20, y + h - 14], fill=[(178, 34, 52), (176, 132, 26), (16, 110, 110)][i])
    d.line([x + 100, y + 16, x + 112, y + 26], fill=TEAL, width=4); d.line([x + 112, y + 26, x + 132, y + 8], fill=TEAL, width=4)

def sc_myanmar(x, y, w, h):
    cx = x + w // 2
    for i, wd in enumerate([86, 64, 44, 26]):
        yy = y + h - 12 - (i + 1) * (h - 34) // 4
        d.rectangle([cx - wd // 2, yy, cx + wd // 2, yy + (h - 34) // 4 - 2], fill=(176, 132, 26))
    d.polygon([(cx - 4, y + 4), (cx + 4, y + 4), (cx, y + 16)], fill=(176, 132, 26))
    px, py = x + 22, y + 14
    d.polygon([(px, py), (px + 26, py + 4), (px, py + 8)], fill=(90, 90, 100))
    d.rectangle([px + 20, py + 1, px + 30, py + 6], fill=(90, 90, 100))
    for i in range(4):
        d.ellipse([px + 34 + i * 12, py + 10 + i * 7, px + 37 + i * 12, py + 13 + i * 7], fill=MUTED)

def sc_kunar(x, y, w, h):
    d.polygon([(x + 4, y + h - 12), (x + 60, y + 10), (x + 116, y + h - 12)], fill=(150, 150, 160))
    d.polygon([(x + 70, y + h - 12), (x + 130, y + 16), (x + 190, y + h - 12)], fill=(130, 130, 145))
    d.rectangle([x + w - 112, y + h - 42, x + w - 52, y + h - 12], fill=(240, 235, 220), outline=INK)
    d.polygon([(x + w - 118, y + h - 42), (x + w - 46, y + h - 42), (x + w - 82, y + h - 56)], fill=(178, 34, 52))
    d.line([x + w - 82, y + h - 56, x + w - 82, y + h - 64], fill=INK, width=2)
    d.polygon([(x + w - 82, y + h - 64), (x + w - 69, y + h - 60), (x + w - 82, y + h - 56)], fill=RED)
    d.line([x + w - 98, y + h - 38, x + w - 90, y + h - 27, x + w - 100, y + h - 16], fill=INK, width=2)

def sc_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 74))
    for bx, bh in [(14, 30), (40, 42), (74, 26), (104, 38), (140, 30), (172, 44)]:
        if bx > w - 20: break
        d.rectangle([x + bx, y + h - 12 - bh, x + bx + 20, y + h - 12], fill=(22, 28, 44))
        for wy in range(y + h - 12 - bh + 5, y + h - 18, 9):
            d.rectangle([x + bx + 5, wy, x + bx + 9, wy + 4], fill=(255, 205, 90))
    for dx, dy in [(30, 12), (86, 8), (140, 14)]:
        d.line([x + dx - 8, y + dy, x + dx + 8, y + dy], fill=(200, 210, 230), width=2)
        d.line([x + dx, y + dy - 5, x + dx, y + dy + 5], fill=(200, 210, 230), width=2)
    d.arc([x + w - 78, y + 6, x + w - 18, y + 52], 200, 320, fill=(255, 205, 90), width=3)

def sc_gaza(x, y, w, h):
    d.rectangle([x + 20, y + 16, x + 74, y + h - 12], fill=(235, 230, 218), outline=INK)
    d.rectangle([x + 42, y + 6, x + 52, y + 16], fill=(200, 200, 200))
    d.arc([x + 38, y + 24, x + 56, y + 42], 90, 270, fill=RED, width=4)
    d.arc([x + 42, y + 24, x + 60, y + 42], 90, 270, fill=RED, width=4)
    d.polygon([(x + 96, y + h - 12), (x + 122, y + h - 40), (x + 148, y + h - 12)], fill=(196, 150, 90))
    d.line([x + 122, y + h - 40, x + 122, y + h - 52], fill=INK, width=2)
    d.polygon([(x + 122, y + h - 52), (x + 138, y + h - 48), (x + 122, y + h - 44)], fill=(255, 255, 255), outline=INK)

def sc_la(x, y, w, h):
    for bx, bh in [(10, 26), (32, 40), (58, 32), (84, 46), (112, 28), (136, 38)]:
        if bx > w - 18: break
        d.rectangle([x + bx, y + h - 26 - bh, x + bx + 18, y + h - 26], fill=(90, 100, 120))
    d.line([x + 4, y + h - 24, x + w - 4, y + h - 24], fill=INK, width=2)
    pts = [(x + 6, y + h - 10)]
    xx = x + 6
    while xx < x + w - 20:
        pts.append((xx + 10, y + h - 17)); pts.append((xx + 20, y + h - 8)); xx += 20
    d.line(pts, fill=(178, 34, 52), width=2)
    d.ellipse([x + w - 58, y + 5, x + w - 14, y + 33], fill=RED)
    d.text((x + w - 52, y + 11), "M5.0", font=SANS_B(11), fill=(255, 255, 255))

def sc_melbourne(x, y, w, h):
    cx = x + w // 2
    d.rectangle([cx - 62, y + h - 40, cx + 62, y + h - 12], fill=(225, 220, 205), outline=INK)
    d.polygon([(cx - 68, y + h - 40), (cx + 68, y + h - 40), (cx, y + h - 56)], fill=(120, 110, 95))
    for i in range(5):
        xx = cx - 48 + i * 24
        d.rectangle([xx, y + h - 38, xx + 7, y + h - 14], fill=(170, 165, 150))
    d.line([x + 16, y + 12, x + 40, y + 12], fill=TEAL, width=4)
    d.polygon([(x + 40, y + 6), (x + 52, y + 12), (x + 40, y + 18)], fill=TEAL)
    d.line([x + w - 52, y + 12, x + w - 28, y + 12], fill=(178, 34, 52), width=4)
    d.polygon([(x + w - 28, y + 6), (x + w - 16, y + 12), (x + w - 28, y + 18)], fill=(178, 34, 52))

def sc_davis(x, y, w, h):
    d.rectangle([x + 12, y + 10, x + w - 12, y + h - 10], fill=(58, 122, 74))
    d.rectangle([x + 22, y + 18, x + w - 22, y + h - 18], outline=(255, 255, 255), width=2)
    d.line([x + w // 2, y + 10, x + w // 2, y + h - 10], fill=(255, 255, 255), width=3)
    d.line([x + 22, y + h // 2 + y - y, x + w - 22, y + h // 2], fill=(255, 255, 255), width=1)
    d.ellipse([x + 34, y + 14, x + 46, y + 26], fill=(205, 230, 60), outline=(255, 255, 255))
    d.arc([x + 30, y + 8, x + 90, y + 44], 40, 160, fill=(255, 255, 255), width=1)
    gx = x + w - 44
    d.polygon([(gx, y + h - 34), (gx + 24, y + h - 34), (gx + 20, y + h - 20), (gx + 4, y + h - 20)], fill=GOLD)
    d.rectangle([gx + 10, y + h - 20, gx + 14, y + h - 14], fill=GOLD)
    d.rectangle([gx + 4, y + h - 14, gx + 20, y + h - 11], fill=GOLD)

def sc_riyadh(x, y, w, h):
    cx = x + w // 2
    d.rectangle([cx - 44, y + 12, cx - 28, y + h - 10], fill=(70, 90, 120))
    d.rectangle([cx + 28, y + 12, cx + 44, y + h - 10], fill=(70, 90, 120))
    d.arc([cx - 28, y + 10, cx + 28, y + 62], 0, 180, fill=(70, 90, 120), width=10)
    d.arc([x + 8, y + 4, x + 84, y + 58], 300, 360, fill=RED, width=2)
    d.arc([x + w - 84, y + 4, x + w - 8, y + 58], 180, 240, fill=RED, width=2)
    sx_, sy_ = cx, y + 16
    for dx, dy in [(-9, 0), (9, 0), (0, -7), (0, 7), (-6, -5), (6, -5), (-6, 5), (6, 5)]:
        d.line([sx_, sy_, sx_ + dx, sy_ + dy], fill=(255, 170, 40), width=2)
    d.ellipse([sx_ - 3, sy_ - 3, sx_ + 3, sy_ + 3], fill=(255, 170, 40))

SCENES = {1: (sc_spain, (250, 240, 214)), 2: (sc_hormuz, (222, 236, 246)), 3: (sc_taipei, (226, 238, 240)),
          4: (sc_myanmar, (248, 240, 218)), 5: (sc_kunar, (232, 236, 240)), 6: (sc_kyiv, (38, 48, 74)),
          7: (sc_gaza, (246, 238, 224)), 8: (sc_la, (240, 236, 226)), 9: (sc_melbourne, (228, 240, 230)),
          10: (sc_davis, (232, 242, 228)), 11: (sc_riyadh, (226, 234, 246))}
STATUS_COL = {"CONFIRMED": TEAL, "OFFICIAL": NAVY, "REPORTED": (150, 100, 20), "CLAIM": RED}

def card(x, y, w, h, n, kick, status, head, body, why, big=False):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=RULE)
    scene_h = 84 if big else 62
    fn, tint = SCENES[n]
    d.rectangle([x + 5, y + 5, x + w - 5, y + 5 + scene_h], fill=tint)
    fn(x + 5, y + 5, w - 10, scene_h)
    badge_num(x + 9, y + 9, n)
    ky = y + 5 + scene_h + 7
    d.text((x + 8, ky), kick, font=SANS_B(8.5), fill=RED)
    chip = status; cf = SANS_B(8)
    cw_ = tw(chip, cf) + 10
    d.rectangle([x + w - 8 - cw_, ky - 1, x + w - 8, ky + 11], outline=STATUS_COL[status])
    d.text((x + w - 8 - cw_ + 5, ky), chip, font=cf, fill=STATUS_COL[status])
    hy = ky + 15
    hf = SERIF_B(15 if big else 12)
    for ln in wrap(head, hf, w - 16)[:2]:
        d.text((x + 8, hy), ln, font=hf, fill=INK); hy += (19 if big else 15)
    bf = SANS(9 if big else 8.5)
    for ln in wrap(body, bf, w - 16)[:4]:
        d.text((x + 8, hy + 1), ln, font=bf, fill=(50, 50, 56)); hy += 11.5
    wy = y + h - 25
    d.text((x + 8, wy), "WHY IT MATTERS", font=SANS_B(7.5), fill=RED)
    for ln in wrap(why, SANS(8.5), w - 16)[:1]:
        d.text((x + 8, wy + 11), ln, font=SANS(8.5), fill=INK)

# row 1 — three big cards
card(14, 240, 328, 208, 1, "MADRID · ELECTION", "OFFICIAL",
     "Spain votes: 38.7m choose a new Congress",
     "Polls open in a snap election for all 350 Congress seats; 176 make a majority. The final polls put PP ahead of PSOE, with Vox third.",
     "No bloc is near 176 — coalition talks start tonight.", big=True)
card(349, 240, 328, 208, 2, "STRAIT OF HORMUZ · WAR", "CLAIM",
     "Iran says two tankers struck mines at Hormuz",
     "The Guard says two more tankers hit mines near Khasab and one burns. The ships are unnamed, and no other source confirms it.",
     "A fifth of the world's oil passes this strait.", big=True)
card(684, 240, 328, 208, 3, "TAIPEI · ELECTION", "OFFICIAL",
     "Taiwan's final count: KMT 11, DPP 10",
     "Chiang holds Taipei on 53.7%, and the nuclear referendum passes with 7,434,677 yes votes — above its legal bar, so it stands.",
     "A split map heads into the 2028 cycle.", big=True)
# row 2 — four cards
card(14, 456, 243, 172, 4, "MOE BYE, MYANMAR · WAR", "REPORTED",
     "Air strikes kill 21 at a wedding",
     "Witnesses and medics count 21 dead at a wedding in Moe Bye; 60 are dead in three days of raids.",
     "The junta bombs gatherings, not just fronts.")
card(264, 456, 243, 172, 5, "ASADABAD, KUNAR · DISASTER", "REPORTED",
     "School blast toll: 10 dead, 110 hurt",
     "A mining-explosives depot blew up beside a school in Asadabad; officials blame negligent storage.",
     "The children were closest to the store.")
card(514, 456, 243, 172, 6, "KYIV · WAR", "OFFICIAL",
     "162 drones in one night over Ukraine",
     "Kyiv says 141 of 162 drones were downed; strikes still kill 10, seven of them in Nizhyn.",
     "The week's largest barrage.")
card(764, 456, 243, 172, 7, "GAZA CITY · WAR", "CONFIRMED",
     "Funerals for two MSF watchmen",
     "MSF buries two more staff, its toll now 17; Israel says, without evidence, they were Hamas.",
     "Aid workers keep dying on duty.")
# row 3 — four cards
card(14, 636, 243, 172, 8, "LOS ANGELES · QUAKE", "OFFICIAL",
     "M5.0 quake rattles Los Angeles",
     "A morning quake off Manhattan Beach shakes the basin; 40+ aftershocks, no major damage. (USGS)",
     "The city's sharpest jolt this year.")
card(264, 636, 243, 172, 9, "MELBOURNE · ELECTION", "OFFICIAL",
     "Victoria: Labor out after 12 years",
     "The Coalition wins the state election; Jess Wilson, 36, is premier-elect of Australia's second state.",
     "A 12-year era ends in one night.")
card(514, 636, 243, 172, 10, "BOLOGNA · SPORT", "CONFIRMED",
     "Davis Cup final: Spain face Italy",
     "Alcaraz led Spain past Britain 2–0 in the semi; Italy, at home in Bologna, chase a fourth title.",
     "The year's last team crown.")
card(764, 636, 243, 172, 11, "RIYADH · WAR", "REPORTED",
     "Missiles stopped over Riyadh",
     "Saudi defences intercept Houthi missiles over the capital; claimed airport hits are unconfirmed.",
     "The Red Sea war reaches the capital.")

# ------------------------------------------------------------- bottom: dotted map + also index
BY = 818
d.text((14, BY), "WHERE IT HAPPENED", font=SANS_B(11), fill=INK)
d.text((196, BY + 2), "numbers match cards 1–11", font=SANS(8.5), fill=MUTED)
d.text((342, BY), "ALSO ON SUNDAY — 29 MORE DATED STORIES", font=SANS_B(11), fill=RED)
d.text((856, BY + 2), "every item names its source →", font=SANS(8.5), fill=MUTED)

here = os.path.dirname(os.path.abspath(__file__))
topo = json.load(open(os.path.join(here, "land-topo.json")))
sx_, sy_ = topo["transform"]["scale"]; tx_, ty_ = topo["transform"]["translate"]
arcs = []
for arc in topo["arcs"]:
    pts, cx, cy = [], 0, 0
    for dx, dy in arc:
        cx += dx; cy += dy
        pts.append((cx * sx_ + tx_, cy * sy_ + ty_))
    arcs.append(pts)
def _arc_pts(i): return arcs[i] if i >= 0 else list(reversed(arcs[~i]))
RINGS = []
def _collect(g):
    polys = g["arcs"] if g["type"] == "Polygon" else [r for poly in g["arcs"] for r in poly]
    for r in polys:
        pts = []
        for i in r:
            p = _arc_pts(i)
            pts.extend(p[1:] if pts else p)
        if len(pts) > 2:
            lons = [p[0] for p in pts]; lats = [p[1] for p in pts]
            RINGS.append((pts, min(lons), max(lons), min(lats), max(lats)))
for g in topo["objects"]["land"]["geometries"]:
    _collect(g)

def in_land(lon, lat):
    inside = False
    for pts, mnx, mxx, mny, mxy in RINGS:
        if not (mnx <= lon <= mxx and mny <= lat <= mxy): continue
        j = len(pts) - 1
        for i in range(len(pts)):
            xi, yi = pts[i]; xj, yj = pts[j]
            if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
                inside = not inside
            j = i
    return inside

DMX0, DMY0, DMX1, DMY1 = 18, 842, 326, 948
def dxy(lon, lat):
    return (DMX0 + (lon + 180) / 360 * (DMX1 - DMX0), DMY0 + (82 - lat) / 140 * (DMY1 - DMY0))
gy = DMY0 + 3
while gy < DMY1 - 2:
    gx = DMX0 + 3
    while gx < DMX1 - 2:
        lon = (gx - DMX0) / (DMX1 - DMX0) * 360 - 180
        lat = 82 - (gy - DMY0) / (DMY1 - DMY0) * 140
        if in_land(lon, lat):
            d.ellipse([gx - 1.4, gy - 1.4, gx + 1.4, gy + 1.4], fill=(148, 160, 178))
        gx += 5.2
    gy += 5.2
PINCOORDS = {1: (-4, 40), 2: (56, 27), 3: (121, 25), 4: (97, 19), 5: (71, 35), 6: (30, 50),
             7: (32, 31), 8: (-118, 34), 9: (145, -38), 10: (14, 46), 11: (47, 24)}
for n, (lon, lat) in PINCOORDS.items():
    px, py = dxy(lon, lat)
    d.ellipse([px - 6.5, py - 6.5, px + 6.5, py + 6.5], fill=NAVY, outline=(255, 255, 255), width=1)
    t = str(n); f = SANS_B(7.5)
    d.text((px - tw(t, f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
d.text((14, 952), "● Europe (14)   ● Mid. East (6)   ● E & SE Asia (4)", font=SANS(8), fill=MUTED)
d.text((14, 964), "● S. Asia (3)   ● N. America (2)   ● Lat. America (8)   ● Oceania (3)", font=SANS(8), fill=MUTED)

ALSO = [
    ("12", "Jerusalem: Netanyahu offers Eisenkot first turn as PM", "Wire"),
    ("13", "Bern: Swiss vote on pensions, fireworks and taxes", "Wire"),
    ("14", "Tirana: tear gas at protest demanding PM Rama quit", "Reuters"),
    ("15", "Krasnodar: Kyiv's drones hit a Russian refinery", "Reuters"),
    ("16", "Moscow: Russia claims 1,246 drones downed in a week", "Reuters"),
    ("17", "London: UK net migration lowest since 1997", "UK govt"),
    ("18", "Paris: far-right vigilantes inflamed unrest — officials", "NYT"),
    ("19", "New Delhi: delimitation bill shifts 97 seats", "NDTV"),
    ("20", "São Paulo: man duped into fighting for Russia", "NYT"),
    ("21", "Beijing: landing-tactic drills on the coast", "Wire"),
    ("22", "Ecuador: El Niño floods kill 34, worst since August", "Reuters"),
    ("23", "Lima: eight killed in a helicopter crash", "AP"),
    ("24", "El Hierro: 14 dead on a migrant boat off Canaries", "Wire"),
    ("25", "Karachi: building-collapse toll rises to 11", "Wire"),
    ("26", "Falklands: tribunal rejects Argentina's oil bid", "Reuters"),
    ("27", "Whitehall: pensions dept confirms cyberattack", "UK govt"),
    ("28", "Sanaa: Saudi strikes hit three cities, 13 hurt", "Houthi media"),
    ("29", "New York: Macy's 100th parade, a day late", "AP"),
    ("30", "Lusail: Russell on pole for the Qatar Grand Prix", "FIA"),
    ("31", "Piura: record rain — 143mm in 24 hours", "Reuters"),
    ("32", "Tbilisi: tens of thousands march for the EU", "Reuters"),
    ("33", "Wellington: NZ coalition one seat short", "Wire"),
    ("34", "San José: Costa Rica bars UN's Albanese, 2 nights", "Wire"),
    ("35", "Honduras: bus plunges into a ravine, nine killed", "AP"),
    ("36", "Queensland: four teenagers die in a crash", "ABC"),
    ("37", "Montevideo: Palmeiras win a fourth Libertadores", "CONMEBOL"),
    ("38", "Manchester: Brentford thrash United 4–0", "BBC Sport"),
    ("39", "Nizhyn: rescue ends — seven dead, one survivor", "AP"),
    ("40", "Kamchatka: M6.7 quake at 01:15, no tsunami warning", "USGS"),
]
yy = 838
for i, (num, txt, src) in enumerate(ALSO):
    col = 0 if i < 15 else 1
    row = i if i < 15 else i - 15
    x = 342 if col == 0 else 680
    y = yy + row * 8.8
    d.text((x, y), num, font=SANS_B(8.5), fill=NAVY)
    d.text((x + 20, y), txt, font=SANS(8.5), fill=INK)
    s = "— " + src
    d.text(((664 if col == 0 else 1002) - tw(s, SANS(8)), y + 0.5), s, font=SANS(8), fill=MUTED)

# ------------------------------------------------------------- date check + sources
FY = 984
d.rectangle([0, FY, W, H], fill=(250, 240, 226))
d.rectangle([14, FY + 7, 78, FY + 27], fill=RED)
d.text((21, FY + 11), "DATE CHECK", font=SANS_B(8.5), fill=(255, 255, 255))
dc = ("Left out as other days' news: Thursday's Hormuz harbour blasts (26 Nov) · the Benghazi sea-drone strike (22 Nov) · the USAF cloud breach and Kenya's cult verdict (Fri 27). "
      "Not yet known when drawn: Spain's election result, the Davis Cup final score and the Qatar Grand Prix winner.")
yyy = FY + 3
for ln in wrap(dc, SANS(8.5), 916)[:2]:
    d.text((92, yyy), ln, font=SANS(8.5), fill=(70, 45, 30)); yyy += 11
d.text((92, FY + 26), "HOW SURE: Official = authority record · Confirmed = 2+ wires · Reported = 1 outlet · Claim = unverified, one side only.   Sources: Reuters, AP, AFP, BBC, El País, USGS, ATP, Taiwan CEC, ABC, NYT, FIA. Map: Natural Earth (public domain).", font=SANS(7.5), fill=MUTED)

out = os.path.join(here, "entry_v5.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), "bytes")
