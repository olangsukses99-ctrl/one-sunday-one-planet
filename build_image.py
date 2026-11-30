#!/usr/bin/env python3
"""V3 — 'Places in News' format as in the user's reference: callout boxes
sit AROUND a central world map, each with a circular numbered badge, and
red elbow leader lines run from each box to its pin on the map.
White page, red/black masthead, pale-blue Natural Earth map (public domain).
All stories are Sunday 29 November 2026, worded in our own words.
"""
from PIL import Image, ImageDraw, ImageFont
import json, os

W = H = 1024
BG     = (252, 252, 250)
INK    = (18, 18, 20)
MUTED  = (90, 96, 108)
RED    = (206, 32, 40)
DARKRED= (160, 22, 30)
LAND   = (178, 208, 238)
LAND_O = (140, 180, 220)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF   = lambda s: F("DejaVuSerif.ttf", s)
SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SANS_B  = lambda s: F("DejaVuSans-Bold.ttf", s)
SANS    = lambda s: F("DejaVuSans.ttf", s)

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

# ------------------------------------------------------------- central world map
MX0, MY0, MX1, MY1 = 262, 150, 762, 470
def xy(lon, lat):
    x = MX0 + (lon + 180) / 360 * (MX1 - MX0)
    y = MY0 + (84 - lat) / 140 * (MY1 - MY0)
    return (x, y)

here = os.path.dirname(os.path.abspath(__file__))
topo = json.load(open(os.path.join(here, "land-topo.json")))
sx, sy = topo["transform"]["scale"]; tx, ty = topo["transform"]["translate"]
arcs = []
for arc in topo["arcs"]:
    pts, cx, cy = [], 0, 0
    for dx, dy in arc:
        cx += dx; cy += dy
        pts.append((cx * sx + tx, cy * sy + ty))
    arcs.append(pts)

def arc_pts(idx):
    return arcs[idx] if idx >= 0 else list(reversed(arcs[~idx]))

def ring(idxs):
    pts = []
    for i in idxs:
        p = arc_pts(i)
        pts.extend(p[1:] if pts else p)
    return [xy(lon, lat) for lon, lat in pts]

def draw_geom(g):
    polys = g["arcs"] if g["type"] == "Polygon" else [r for poly in g["arcs"] for r in poly]
    for r in polys: d.polygon(ring(r), fill=LAND, outline=LAND_O)

for g in topo["objects"]["land"]["geometries"]:
    draw_geom(g)

# ------------------------------------------------------------- masthead
d.text((22, 8), "Places in News", font=SANS_B(52), fill=RED)
d.text((24, 68), "World", font=SERIF(44), fill=INK)
r1 = "SUNDAY 29 NOVEMBER 2026"
d.text((W - 24 - tw(r1, SANS_B(17)), 22), r1, font=SANS_B(17), fill=INK)
r2 = "40 dated stories · 9 regions · every box a pin on the map"
d.text((W - 24 - tw(r2, SANS(12)), 48), r2, font=SANS(12), fill=MUTED)
r3 = "Spain votes · Iran claims Hormuz mines · Taiwan's final count"
d.text((W - 24 - tw(r3, SERIF_B(13)), 72), r3, font=SERIF_B(13), fill=DARKRED)
d.line([22, 112, 1002, 112], fill=RED, width=3)


# ------------------------------------------------------------- place photos (Wikimedia Commons, credited)
def _circle_photo(path, size=68):
    im = Image.open(path).convert("RGB")
    w_, h_ = im.size; s = min(w_, h_)
    im = im.crop(((w_ - s) // 2, (h_ - s) // 2, (w_ + s) // 2, (h_ + s) // 2)).resize((size, size))
    m = Image.new("L", (size, size), 0)
    ImageDraw.Draw(m).ellipse([0, 0, size, size], fill=255)
    return im, m
PHOTOS = {n: _circle_photo(os.path.join(here, "photos", f"{n}.jpg")) for n in range(1, 13)}

# ------------------------------------------------------------- pins + callouts
PCOORDS = {1: (-4, 40), 2: (56, 27), 3: (121, 25), 4: (97, 19), 5: (71, 35), 6: (145, -38),
           7: (35, 31), 8: (26, 24), 9: (30, 50), 10: (-118, 34), 11: (45, 20), 12: (14, 46)}
PINSXY = {n: xy(lon, lat) for n, (lon, lat) in PCOORDS.items()}

def pin(n):
    cx, cy = PINSXY[n]; r = 9
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    label = str(n); f = SANS_B(9 if n < 10 else 8)
    d.text((cx - tw(label, f) / 2, cy - 6), label, font=f, fill=(255, 255, 255))

def elbow(x0, y0, x1, y1, horizontal_first=True):
    if horizontal_first:
        d.line([x0, y0, x1, y0], fill=RED, width=1)
        d.line([x1, y0, x1, y1], fill=RED, width=1)
    else:
        d.line([x0, y0, x0, y1], fill=RED, width=1)
        d.line([x0, y1, x1, y1], fill=RED, width=1)
    d.ellipse([x0 - 2, y0 - 2, x0 + 2, y0 + 2], fill=RED)

def callout(x, y, w_, h, n, place, text, side):
    d.rounded_rectangle([x, y, x + w_, y + h], 5, fill=(255, 255, 255), outline=(228, 200, 200), width=1)
    cx, cy = x + 19, y + 19
    pim, pmask = PHOTOS[n]
    pim34 = pim.resize((34, 34)); pmask34 = pmask.resize((34, 34))
    img.paste(pim34, (cx - 17, cy - 17), pmask34)
    d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], outline=RED, width=2)
    bx, by = cx + 11, cy + 11
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=RED, outline=(255, 255, 255), width=1)
    label = str(n); f = SANS_B(9 if n < 10 else 8)
    d.text((bx - tw(label, f) / 2, by - 6), label, font=f, fill=(255, 255, 255))
    # place name may need two lines beside the badge
    yy = y + 6
    for ln in wrap(place, SANS_B(12), w_ - 48)[:2]:
        d.text((x + 42, yy), ln, font=SANS_B(12), fill=RED); yy += 15
    yy = y + 40
    for ln in wrap(text, SANS(9), w_ - 14)[:5]:
        d.text((x + 7, yy), ln, font=SANS(9), fill=INK); yy += 11.5
    # leader line from the box edge nearest the map to the pin
    px, py = PINSXY[n]
    if side == "left":
        elbow(x + w_, y + 19, px, py, horizontal_first=True)
    elif side == "right":
        elbow(x, y + 19, px, py, horizontal_first=True)
    else:  # bottom row: rise from the top edge, then across to the pin
        elbow(x + w_ // 2, y, px, py, horizontal_first=False)

LEFT = [
    (10, "Los Angeles", "M5.0 earthquake off Manhattan Beach rattles the city in the morning; more than 40 aftershocks follow, with no major damage reported. USGS"),
    (1, "Madrid · Spain votes", "Snap election: 38.7 million voters choose all 350 Congress seats; 176 make a majority. Final polls: PP 31.5%, PSOE 29%, Vox 18%."),
    (12, "Bologna · Davis Cup", "Spain face Italy in today's final in Bologna. Alcaraz led Spain past Britain 2–0 in the semi-final; Italy chase a fourth title."),
    (9, "Kyiv · Ukraine", "Ukraine counts 162 Russian drones in the night barrage and says 141 were downed; strikes kill 10 across the country, seven in Nizhyn."),
]
RIGHT = [
    (2, "Strait of Hormuz", "Iran's Revolutionary Guard says two more tankers struck mines near Khasab and one burns — the ships are unnamed and the claim unverified."),
    (5, "Asadabad · Kunar", "The school blast toll stands at 10 dead and 110 hurt. A mining-explosives depot blew up beside the school; officials blame negligence."),
    (4, "Moe Bye · Myanmar", "Air strikes kill 21 people at a wedding in Moe Bye; 60 are dead in three days of raids that also hit a market and a school."),
    (3, "Taipei · final count", "KMT 11 of 22 posts, DPP 10, one independent. Chiang holds Taipei on 53.7%; the nuclear referendum passes with 7,434,677 yes votes."),
]
BOTTOM = [
    (7, "Jerusalem", "Netanyahu offers his rival Eisenkot the first turn as prime minister in a rotation deal; they meet on Sunday and Eisenkot has not accepted."),
    (8, "Gaza City", "Funerals are held for two MSF watchmen killed in Gaza; the agency's staff toll reaches 17. Israel says, without evidence, the men were Hamas."),
    (11, "Riyadh", "Saudi air defences stop Houthi missiles over the capital; the Houthis claim hits on the airport and power sites, which is unconfirmed."),
    (6, "Melbourne · Victoria", "The Coalition wins the state election and Labor is out after 12 years; Jess Wilson, 36, becomes premier-elect of Victoria."),
]
for i, (n, place, text) in enumerate(LEFT):
    callout(14, 130 + i * 122, 234, 112, n, place, text, "left")
for i, (n, place, text) in enumerate(RIGHT):
    callout(776, 130 + i * 122, 234, 112, n, place, text, "right")
for i, (n, place, text) in enumerate(BOTTOM):
    callout(14 + i * 250, 622, 240, 92, n, place, text, "bottom")
for n in range(1, 13):
    pin(n)
d.text((MX0 + 2, MY1 + 4), "The map: pins 1–12, one for every boxed story around it", font=SANS_B(9.5), fill=MUTED)

# ------------------------------------------------------------- also on Sunday (index)
ALSO = [
    ("13", "Bern: Swiss vote on pensions, fireworks, taxes and arms exports", "Wire"),
    ("14", "Tirana: tear gas at protest demanding PM Rama quit; ~30 hurt", "Reuters"),
    ("15", "Krasnodar: Kyiv's drones hit a Russian refinery overnight", "Reuters"),
    ("16", "Moscow: Russia claims 1,246 Ukrainian drones downed", "Reuters"),
    ("17", "London: UK net migration falls to its lowest since 1997", "UK govt"),
    ("18", "Paris: officials say far-right vigilantes inflamed unrest", "NYT"),
    ("19", "New Delhi: delimitation bill shifts 97 Lok Sabha seats", "NDTV"),
    ("20", "São Paulo: man lured by pay duped into fighting for Russia", "NYT"),
    ("21", "Beijing: China tests Taiwan landing tactics in coastal drills", "Wire"),
    ("22", "Ecuador: El Niño floods kill 34, the worst since August", "Reuters"),
    ("23", "Lima: eight killed in a Peru helicopter crash", "AP"),
    ("24", "El Hierro: 14 dead on a migrant boat off the Canaries", "Wire"),
    ("25", "Karachi: building-collapse death toll rises to 11", "Wire"),
    ("26", "Falklands: tribunal rejects Argentina's Sea Lion oil bid", "Reuters"),
    ("27", "Whitehall: pensions dept confirms a deliberate cyberattack", "UK govt"),
    ("28", "Sanaa: Saudi strikes hit three cities, 13 hurt — Houthi media", "Houthi media"),
    ("29", "New York: Macy's 100th parade steps off after a postponement", "AP"),
    ("30", "Lusail: Russell on pole for tonight's Qatar Grand Prix", "FIA"),
    ("31", "Piura: record rain swamps Peru — 143mm in 24 hours", "Reuters"),
    ("32", "Tbilisi: tens of thousands march for the European Union", "Reuters"),
    ("33", "Wellington: NZ coalition one seat short, courts the centrists", "Wire"),
    ("34", "San José: Costa Rica bars UN rapporteur Albanese, 2 nights", "Wire"),
    ("35", "Honduras: a bus plunges into a ravine, nine killed", "AP"),
    ("36", "Queensland: four teenagers die in a Lockyer Valley crash", "ABC"),
    ("37", "Montevideo: Palmeiras win a fourth Libertadores title", "CONMEBOL"),
    ("38", "Manchester: Brentford thrash United 4–0 at Old Trafford", "BBC Sport"),
    ("39", "Nizhyn: rescue ends — seven dead, one survivor pulled alive", "AP"),
    ("40", "Kamchatka: M6.7 quake at 01:15 local, no tsunami warning", "USGS"),
]
AY = 726
d.line([22, AY - 8, 1002, AY - 8], fill=RED, width=2)
d.text((22, AY), "ALSO ON SUNDAY — 28 MORE DATED STORIES", font=SANS_B(14), fill=RED)
d.text((716, AY + 3), "every item names its source →", font=SANS(10), fill=MUTED)
yy = AY + 26
for i, (num, txt, src) in enumerate(ALSO):
    col = 0 if i < 14 else 1
    row = i if i < 14 else i - 14
    x = 22 if col == 0 else 524
    y = yy + row * 9.4
    d.text((x, y), num, font=SANS_B(9.5), fill=RED)
    d.text((x + 22, y), txt, font=SANS(9.5), fill=INK)
    s = "— " + src
    d.text(((508 if col == 0 else 1002) - tw(s, SANS(8.5)), y + 0.5), s, font=SANS(8.5), fill=MUTED)

# ------------------------------------------------------------- date check footer
FY = 892
d.rectangle([0, FY, W, H], fill=(253, 238, 238))
d.rectangle([16, FY + 14, 86, FY + 56], fill=RED)
d.text((26, FY + 21), "DATE", font=SANS_B(13), fill=(255, 255, 255))
d.text((24, FY + 37), "CHECK", font=SANS_B(13), fill=(255, 255, 255))
dc = ("Every story on this page happened, or was first reported, on Sunday 29 November 2026 (UTC), or was confirmed overnight into Sunday. "
      "Status words in the callouts: a final count and official tallies are stated as fact; single-source items say so (the Hormuz mine story is Iran's claim, ships unnamed and unverified). "
      "Left out as other days' news: Thursday's Hormuz harbour blasts (26 Nov) · the Benghazi sea-drone strike (22 Nov) · the USAF cloud breach (Fri 27) · Kenya's Mackenzie cult verdict (Fri 27). "
      "Not yet known when drawn: Spain's election result, the Davis Cup final and the Qatar Grand Prix.")
yy = FY + 8
for ln in wrap(dc, SANS(9.5), 884)[:5]:
    d.text((112, yy), ln, font=SANS(9.5), fill=(60, 30, 30)); yy += 12
d.text((112, FY + 68), "Sources: Reuters, AP, AFP, BBC, El País, USGS, ATP, Taiwan CEC, ABC, NYT, FIA. Map: Natural Earth (public domain). Place photos: Wikimedia Commons (CC BY / CC BY-SA / public domain) — full credits in the repo.", font=SANS(8.5), fill=MUTED)
d.text((112, FY + 82), "One image, one day: Sunday 29 November 2026 — drawn as a map, in the 'places in news' format.", font=SANS_B(8.5), fill=DARKRED)

out = os.path.join(here, "entry_v4.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), "bytes")
