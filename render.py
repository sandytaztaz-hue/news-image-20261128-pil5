#!/usr/bin/env python3
"""Sum 28 news-image rebuild 5 — LAYOUT v2 (Sand 22:37 WIT): big map centre,
5+5 flanking mediums, heroes with WHY IT MATTERS, horizontal numbers strip,
DATE CHECK box. Fresh authoring from the prose brief + facts-verified.md.
PIL + TrueType only. Output: entry.png 1024x1024."""
import hashlib, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (250, 244, 228)
PAPER = (255, 252, 244)
NAVY = (18, 38, 74)
MAROON = (128, 28, 38)
RED = (178, 34, 34)
INK = (20, 20, 20)
GREY = (90, 86, 78)
LINE = (200, 190, 168)
SEA = (178, 214, 232)
LAND = (222, 205, 160)
LAND2 = (210, 192, 146)
GREEN = (34, 120, 60)
BLUEPILL = (36, 84, 160)
GREYPILL = (110, 110, 110)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"

def F(path, size):
    return ImageFont.truetype(path, size)

f_mast = F(FD + "DejaVuSerif-Bold.ttf", 45)
f_sub = F(FL + "LiberationSerif-Italic.ttf", 17)
f_chip = F(FD + "DejaVuSans-Bold.ttf", 11)
f_strip = F(FD + "DejaVuSans-Bold.ttf", 10)
f_kick = F(FD + "DejaVuSans-Bold.ttf", 12)
f_hhero = F(FD + "DejaVuSerif-Bold.ttf", 15)
f_hmed = F(FD + "DejaVuSerif-Bold.ttf", 12)
f_region = F(FD + "DejaVuSans-Bold.ttf", 9)
f_body = F(FD + "DejaVuSerif.ttf", 11)
f_body_s = F(FD + "DejaVuSerif.ttf", 9)
f_src = F(FD + "DejaVuSerif.ttf", 9)
f_city = F(FD + "DejaVuSans-Bold.ttf", 11)
f_tag = F(FD + "DejaVuSans-Bold.ttf", 9)
f_num = F(FD + "DejaVuSerif-Bold.ttf", 11)
f_why = F(FD + "DejaVuSans-Bold.ttf", 11)
f_big = F(FD + "DejaVuSerif-Bold.ttf", 19)
f_biglab = F(FD + "DejaVuSerif.ttf", 9)
f_sect = F(FD + "DejaVuSans-Bold.ttf", 12)
f_also = F(FD + "DejaVuSerif.ttf", 10)
f_also_b = F(FD + "DejaVuSerif-Bold.ttf", 10)
f_bot = F(FD + "DejaVuSerif.ttf", 10)
f_bot_b = F(FD + "DejaVuSans-Bold.ttf", 10)
f_foot = F(FD + "DejaVuSerif-Bold.ttf", 12)
f_maph = F(FD + "DejaVuSans-Bold.ttf", 13)
f_leg = F(FD + "DejaVuSerif.ttf", 10)
f_pin = F(FD + "DejaVuSans-Bold.ttf", 9)
f_pinnum = F(FD + "DejaVuSans-Bold.ttf", 10)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def tw(text, font):
    return d.textlength(text, font=font)

def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def center(y, text, font, fill, x0=0, x1=W):
    d.text(((x0 + x1 - tw(text, font)) / 2, y), text, font=font, fill=fill)

def disc(cx, cy, r, fill, text=None, font=None, tfill=(255, 255, 255)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    if text:
        f = font or f_num
        d.text((cx - tw(text, f) / 2, cy - f.size / 2 - 1), text, font=f, fill=tfill)

def pill(x, y, text, fill, font=f_tag):
    w_ = tw(text, font) + 10
    d.rounded_rectangle([x, y, x + w_, y + 11], radius=3, fill=fill)
    d.text((x + 5, y + 1), text, font=font, fill=(255, 255, 255))
    return w_

MX = 12

# ---------- TOP STRIP ----------
d.rectangle([0, 0, W, 24], fill=NAVY)
center(4, "THE WORLD IN ONE DAY  ·  40 DATED STORIES  ·  11 REGIONS  ·  25 FIELDS  ·  ALL FROM SATURDAY 28 NOVEMBER 2026",
       f_strip, (255, 255, 255))

# ---------- MASTHEAD ----------
center(28, "Saturday 28 November 2026", f_mast, INK)
d.line([MX, 80, W - MX, 80], fill=INK, width=1)

# ---------- SUBHEAD ----------
center(84, "Russian drones hit Ukraine  ·  KMT keeps Taipei as DPP gains  ·  Netanyahu offers Eisenkot first turn as PM",
       f_sub, RED)

# ---------- REGION CHIPS (justified full width) ----------
chips = ["N. AMERICA 3", "LATIN AM. 4", "EUROPE 6", "RUS/UKR 4", "MID. EAST 4",
         "AFRICA 4", "S. ASIA 3", "E. ASIA 4", "SE ASIA 4", "OCEANIA 2", "GLOBAL 2"]
chip_w = [tw(c, f_chip) + 16 for c in chips]
total = sum(chip_w)
gaps = (W - 2 * MX - total) / (len(chips) - 1)
x = MX
y_chip = 104
for c, cw in zip(chips, chip_w):
    d.rounded_rectangle([x, y_chip, x + cw, y_chip + 20], radius=3, fill=MAROON)
    d.text((x + 8, y_chip + 4), c, font=f_chip, fill=CREAM)
    x += cw + gaps

# ---------- UTC STRIP ----------
d.rectangle([0, 128, W, 150], fill=NAVY)
center(133, "THE DAY IN UTC — 06:00 Ukraine drone tally  ·  07:00 Victoria polls shut  ·  08:00 Taiwan polls shut  ·  13:15 Kamchatka quake  ·  17:30 LA quake  ·  19:00 Algeria polls shut",
       f_strip, (255, 255, 255))

# ---------- SCENE STRIPS (small drawn scenes) ----------
def scene(x0, y0, w, h, kind):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(196, 222, 238))
    if kind == "drones":  # night sky, drone dots, orange burst, rooftops
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(28, 42, 70))
        for dx, dy in [(0.15, 0.3), (0.35, 0.2), (0.55, 0.35), (0.75, 0.25), (0.9, 0.4)]:
            d.ellipse([x0 + dx * w - 2, y0 + dy * h - 2, x0 + dx * w + 2, y0 + dy * h + 2], fill=(255, 220, 120))
        d.ellipse([x0 + 0.62 * w, y0 + 0.1 * h, x0 + 0.78 * w, y0 + 0.7 * h], fill=(255, 120, 30))
        d.rectangle([x0, y0 + 0.72 * h, x0 + w, y0 + h], fill=(12, 20, 40))
    elif kind == "ballot":  # ballot box + paper + skyline
        d.rectangle([x0, y0 + 0.55 * h, x0 + w, y0 + h], fill=(120, 140, 160))
        d.rectangle([x0 + 0.42 * w, y0 + 0.45 * h, x0 + 0.62 * w, y0 + 0.95 * h], fill=(150, 90, 50))
        d.rectangle([x0 + 0.38 * w, y0 + 0.38 * h, x0 + 0.66 * w, y0 + 0.5 * h], fill=(120, 70, 40))
        d.rectangle([x0 + 0.47 * w, y0 + 0.12 * h, x0 + 0.57 * w, y0 + 0.42 * h], fill=(255, 255, 255))
    elif kind == "domes":  # Jerusalem domes + sun
        d.ellipse([x0 + 0.78 * w, y0 + 0.05 * h, x0 + 0.92 * w, y0 + 0.5 * h], fill=(255, 200, 80))
        d.rectangle([x0, y0 + 0.7 * h, x0 + w, y0 + h], fill=(190, 170, 130))
        d.ellipse([x0 + 0.2 * w, y0 + 0.35 * h, x0 + 0.38 * w, y0 + 0.75 * h], fill=(150, 120, 80))
        d.ellipse([x0 + 0.55 * w, y0 + 0.45 * h, x0 + 0.68 * w, y0 + 0.75 * h], fill=(150, 120, 80))
    elif kind == "missile":  # intercept burst + trail
        d.line([x0 + 0.1 * w, y0 + 0.85 * h, x0 + 0.6 * w, y0 + 0.3 * h], fill=(255, 255, 255), width=2)
        d.ellipse([x0 + 0.58 * w, y0 + 0.1 * h, x0 + 0.78 * w, y0 + 0.6 * h], fill=(255, 140, 40))
        d.rectangle([x0, y0 + 0.8 * h, x0 + w, y0 + h], fill=(150, 120, 90))
    elif kind == "mountains":  # peaks + orange blast
        d.polygon([(x0, y0 + h), (x0 + 0.3 * w, y0 + 0.15 * h), (x0 + 0.6 * w, y0 + h)], fill=(110, 130, 150))
        d.polygon([(x0 + 0.4 * w, y0 + h), (x0 + 0.75 * w, y0 + 0.3 * h), (x0 + w, y0 + h)], fill=(90, 110, 130))
        d.ellipse([x0 + 0.62 * w, y0 + 0.3 * h, x0 + 0.78 * w, y0 + 0.8 * h], fill=(255, 120, 30))
    elif kind == "smoke":  # smoke columns over fields
        d.rectangle([x0, y0 + 0.7 * h, x0 + w, y0 + h], fill=(120, 160, 90))
        d.rectangle([x0 + 0.2 * w, y0 + 0.2 * h, x0 + 0.3 * w, y0 + 0.75 * h], fill=(120, 120, 120))
        d.rectangle([x0 + 0.6 * w, y0 + 0.1 * h, x0 + 0.7 * w, y0 + 0.75 * h], fill=(100, 100, 100))
    elif kind == "rig":  # sea + oil rig
        d.rectangle([x0, y0 + 0.6 * h, x0 + w, y0 + h], fill=(40, 110, 170))
        d.rectangle([x0 + 0.45 * w, y0 + 0.2 * h, x0 + 0.55 * w, y0 + 0.65 * h], fill=(30, 30, 30))
        d.line([x0 + 0.35 * w, y0 + 0.65 * h, x0 + 0.65 * w, y0 + 0.65 * h], fill=(30, 30, 30), width=3)
    elif kind == "stadium":  # green pitch + stands + ball
        d.rectangle([x0, y0 + 0.55 * h, x0 + w, y0 + h], fill=(40, 140, 60))
        d.rectangle([x0, y0, x0 + w, y0 + 0.55 * h], fill=(90, 90, 110))
        d.ellipse([x0 + 0.46 * w, y0 + 0.3 * h, x0 + 0.56 * w, y0 + 0.7 * h], fill=(255, 255, 255))
    elif kind == "crowd":  # crowd dots + EU-blue flag
        d.rectangle([x0 + 0.62 * w, y0 + 0.1 * h, x0 + 0.92 * w, y0 + 0.9 * h], fill=(0, 51, 153))
        for dx, dy in [(0.1, 0.6), (0.22, 0.7), (0.34, 0.6), (0.46, 0.7), (0.56, 0.6)]:
            d.ellipse([x0 + dx * w - 2, y0 + dy * h - 2, x0 + dx * w + 2, y0 + dy * h + 2], fill=(40, 40, 40))
    elif kind == "quake":  # skyline + orange crack
        d.rectangle([x0, y0 + 0.6 * h, x0 + w, y0 + h], fill=(90, 100, 120))
        for bx in (0.1, 0.3, 0.55, 0.75):
            d.rectangle([x0 + bx * w, y0 + 0.25 * h, x0 + (bx + 0.14) * w, y0 + 0.65 * h], fill=(60, 70, 90))
        d.line([x0 + 0.45 * w, y0, x0 + 0.55 * w, y0 + 0.5 * h, x0 + 0.45 * w, y0 + h], fill=(255, 120, 30), width=2)
    elif kind == "race":  # track curve + chequered flag
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(220, 220, 220))
        d.arc([x0 + 0.1 * w, y0 - 0.4 * h, x0 + 0.9 * w, y0 + 1.2 * h], 0, 180, fill=(60, 60, 60), width=3)
        for i in range(3):
            for j in range(2):
                if (i + j) % 2 == 0:
                    d.rectangle([x0 + 0.78 * w + i * 4, y0 + 0.1 * h + j * 4, x0 + 0.78 * w + (i + 1) * 4, y0 + 0.1 * h + (j + 1) * 4], fill=(0, 0, 0))

STATUS = {"CONFIRMED": GREEN, "OFFICIAL": BLUEPILL, "REPORTED": GREYPILL}

# ---------- HOT VIRAL NEWS KICKER + HEROES ----------
center(150, "—  HOT VIRAL NEWS  —", f_kick, RED)
hy, hh_h = 166, 128
hw = (W - 2 * MX - 16) // 3

def hero(x0, num, city, tag, region, kind, headline, body, why, source, status):
    d.rectangle([x0, hy, x0 + hw, hy + hh_h], fill=PAPER, outline=LINE, width=1)
    d.rectangle([x0, hy, x0 + hw, hy + 20], fill=NAVY)
    disc(x0 + 13, hy + 10, 8, RED, str(num), f_num)
    d.text((x0 + 26, hy + 4), city, font=f_city, fill=(255, 255, 255))
    twd = tw(tag, f_tag) + 10
    d.rounded_rectangle([x0 + hw - twd - 5, hy + 4, x0 + hw - 5, hy + 16], radius=3, fill=RED)
    d.text((x0 + hw - twd, hy + 5), tag, font=f_tag, fill=(255, 255, 255))
    d.text((x0 + 8, hy + 22), region, font=f_region, fill=GREY)
    scene(x0 + 1, hy + 34, hw - 2, 24, kind)
    d.text((x0 + 8, hy + 61), headline, font=f_hhero, fill=INK)
    yy = hy + 79
    for ln in wrap(body, f_body, hw - 16):
        d.text((x0 + 8, yy), ln, font=f_body, fill=(40, 40, 40))
        yy += 13
    d.text((x0 + 8, hy + 105), "WHY IT MATTERS: " + why, font=f_why, fill=RED)
    d.text((x0 + 8, hy + hh_h - 12), source, font=f_src, fill=GREY)
    pw = tw(status, f_tag) + 10
    pill(x0 + hw - pw - 5, hy + hh_h - 13, status, STATUS[status])

hero(MX, 1, "KYIV", "162 DRONES", "EUROPE · RUSSIA–UKRAINE", "drones",
     "Russian drones hit 13 sites in Ukraine",
     "162 drones launched overnight, 141 downed by 08:00; one woman dead in Kyiv.",
     "Power, water at risk", "[AP]", "CONFIRMED")
hero(MX + hw + 8, 2, "TAIPEI", "LOCAL POLLS", "EAST ASIA · TAIWAN", "ballot",
     "KMT keeps Taipei; DPP gains",
     "Chiang Wan-an wins 53.7%, Puma Shen concedes; DPP takes 10 of 22 cities and counties, up from 5.",
     "Beijing watched it", "[Taiwan CEC]", "OFFICIAL")
hero(MX + 2 * (hw + 8), 3, "JERUSALEM", "OFFER", "MIDDLE EAST · ISRAEL", "domes",
     "Netanyahu offers to share PM post",
     "Eisenkot would serve first; he gives Netanyahu 24 hours to answer.",
     "Offer, not yet a deal", "[CNN]", "CONFIRMED")

# ---------- FLAG PAINTER ----------
def draw_flag(x0, y0, w, h, country):
    d.rectangle([x0, y0, x0 + w, y0 + h], outline=(120, 110, 95), width=1)
    def rect(xa, ya, xb, yb, col):
        d.rectangle([x0 + xa, y0 + ya, x0 + xb, y0 + yb], fill=col)
    if country == "Ukraine":
        rect(0, 0, w, h / 2, (0, 91, 187)); rect(0, h / 2, w, h, (255, 213, 0))
    elif country == "Taiwan":
        rect(0, 0, w, h, (254, 0, 0)); rect(0, 0, w * 0.5, h * 0.55, (0, 0, 149))
        d.ellipse([x0 + w * 0.18, y0 + h * 0.14, x0 + w * 0.36, y0 + h * 0.44], fill=(255, 255, 255))
    elif country == "Israel":
        rect(0, 0, w, h, (255, 255, 255))
        rect(0, 0, w, h * 0.22, (0, 56, 184)); rect(0, h * 0.78, w, h, (0, 56, 184))
        d.ellipse([x0 + w * 0.42, y0 + h * 0.32, x0 + w * 0.58, y0 + h * 0.68], outline=(0, 56, 184), width=1)
    elif country == "Australia":
        rect(0, 0, w, h, (0, 0, 139)); rect(0, 0, w * 0.5, h * 0.5, (200, 30, 40))
        d.ellipse([x0 + w * 0.62, y0 + h * 0.2, x0 + w * 0.7, y0 + h * 0.36], fill=(255, 255, 255))
        d.ellipse([x0 + w * 0.8, y0 + h * 0.55, x0 + w * 0.88, y0 + h * 0.71], fill=(255, 255, 255))
    elif country == "Saudi":
        rect(0, 0, w, h, (0, 122, 61)); rect(w * 0.15, h * 0.4, w * 0.85, h * 0.52, (255, 255, 255))
    elif country == "Afghanistan":
        rect(0, 0, w / 3, h, (0, 0, 0)); rect(w / 3, 0, 2 * w / 3, h, (211, 0, 0)); rect(2 * w / 3, 0, w, h, (0, 122, 61))
    elif country == "Myanmar":
        rect(0, 0, w, h / 3, (254, 203, 0)); rect(0, h / 3, w, 2 * h / 3, (52, 158, 72)); rect(0, 2 * h / 3, w, h, (234, 40, 57))
        d.ellipse([x0 + w * 0.44, y0 + h * 0.35, x0 + w * 0.56, y0 + h * 0.65], fill=(255, 255, 255))
    elif country == "UK":
        rect(0, 0, w, h, (0, 36, 125))
        rect(0, h * 0.4, w, h * 0.6, (255, 255, 255)); rect(w * 0.42, 0, w * 0.58, h, (255, 255, 255))
        rect(0, h * 0.45, w, h * 0.55, (200, 16, 46)); rect(w * 0.46, 0, w * 0.54, h, (200, 16, 46))
    elif country == "Uruguay":
        for i in range(5):
            rect(0, i * h / 5, w, (i + 1) * h / 5, (255, 255, 255) if i % 2 == 0 else (0, 56, 147))
        rect(0, 0, w * 0.4, h * 0.55, (255, 255, 255))
        d.ellipse([x0 + w * 0.12, y0 + h * 0.15, x0 + w * 0.3, y0 + h * 0.45], fill=(252, 209, 22))
    elif country == "Georgia":
        rect(0, 0, w, h, (255, 255, 255))
        rect(0, h * 0.42, w, h * 0.58, (255, 0, 0)); rect(w * 0.46, 0, w * 0.54, h, (255, 0, 0))
    elif country == "Algeria":
        rect(0, 0, w / 2, h, (0, 122, 61)); rect(w / 2, 0, w, h, (255, 255, 255))
        d.ellipse([x0 + w * 0.4, y0 + h * 0.28, x0 + w * 0.6, y0 + h * 0.72], outline=(211, 0, 0), width=2)
    elif country == "USA":
        for i in range(7):
            rect(0, i * h / 7, w, (i + 1) * h / 7, (179, 25, 66) if i % 2 == 0 else (255, 255, 255))
        rect(0, 0, w * 0.42, h * 0.55, (10, 49, 97))
    elif country == "Qatar":
        rect(0, 0, w * 0.25, h, (255, 255, 255)); rect(w * 0.25, 0, w, h, (138, 21, 56))
    elif country == "Russia":
        rect(0, 0, w, h / 3, (255, 255, 255)); rect(0, h / 3, w, 2 * h / 3, (0, 57, 166)); rect(0, 2 * h / 3, w, h, (213, 0, 50))
    elif country == "France":
        rect(0, 0, w / 3, h, (0, 85, 164)); rect(w / 3, 0, 2 * w / 3, h, (255, 255, 255)); rect(2 * w / 3, 0, w, h, (239, 65, 53))
    elif country == "England":
        rect(0, 0, w, h, (255, 255, 255))
        rect(0, h * 0.42, w, h * 0.58, (206, 17, 38)); rect(w * 0.46, 0, w * 0.54, h, (206, 17, 38))
    elif country == "Greece":
        rect(0, 0, w, h, (13, 94, 175))
        d.rectangle([x0, y0 + h * 0.2, x0 + w * 0.42, y0 + h * 0.32], fill=(255, 255, 255))
    elif country == "Peru":
        rect(0, 0, w / 3, h, (215, 0, 0)); rect(w / 3, 0, 2 * w / 3, h, (255, 255, 255)); rect(2 * w / 3, 0, w, h, (215, 0, 0))
    elif country == "Mexico":
        rect(0, 0, w / 3, h, (0, 104, 71)); rect(w / 3, 0, 2 * w / 3, h, (255, 255, 255)); rect(2 * w / 3, 0, w, h, (206, 17, 38))
    elif country == "Yemen":
        rect(0, 0, w, h / 3, (206, 17, 38)); rect(0, h / 3, w, 2 * h / 3, (255, 255, 255)); rect(0, 2 * h / 3, w, h, (0, 0, 0))
    elif country == "Japan":
        rect(0, 0, w, h, (255, 255, 255))
        d.ellipse([x0 + w * 0.38, y0 + h * 0.22, x0 + w * 0.62, y0 + h * 0.78], fill=(188, 0, 45))
    elif country == "Guinea-Bissau":
        rect(0, 0, w / 3, h, (206, 17, 38)); rect(w / 3, 0, w, h / 2, (252, 209, 22)); rect(w / 3, h / 2, w, h, (0, 122, 61))
    elif country == "Sudan":
        rect(0, 0, w, h / 3, (211, 0, 0)); rect(0, h / 3, w, 2 * h / 3, (255, 255, 255)); rect(0, 2 * h / 3, w, h, (0, 0, 0))
    elif country == "Morocco":
        rect(0, 0, w, h, (193, 39, 45))
        d.ellipse([x0 + w * 0.4, y0 + h * 0.28, x0 + w * 0.6, y0 + h * 0.72], outline=(0, 122, 61), width=2)
    elif country == "India":
        rect(0, 0, w, h / 3, (255, 153, 51)); rect(0, h / 3, w, 2 * h / 3, (255, 255, 255)); rect(0, 2 * h / 3, w, h, (19, 136, 8))
    elif country == "Bangladesh":
        rect(0, 0, w, h, (0, 106, 78))
        d.ellipse([x0 + w * 0.36, y0 + h * 0.2, x0 + w * 0.62, y0 + h * 0.8], fill=(244, 42, 65))
    elif country == "China":
        rect(0, 0, w, h, (222, 41, 16))
        d.ellipse([x0 + w * 0.14, y0 + h * 0.16, x0 + w * 0.3, y0 + h * 0.48], fill=(255, 222, 0))
    elif country == "Malaysia":
        for i in range(7):
            rect(0, i * h / 7, w, (i + 1) * h / 7, (204, 0, 0) if i % 2 == 0 else (255, 255, 255))
        rect(0, 0, w * 0.45, h * 0.55, (0, 0, 102))
    elif country == "Vietnam":
        rect(0, 0, w, h, (218, 37, 29))
        d.ellipse([x0 + w * 0.42, y0 + h * 0.3, x0 + w * 0.58, y0 + h * 0.7], fill=(255, 255, 0))
    elif country == "Thailand":
        rect(0, 0, w, h / 6, (45, 42, 148)); rect(0, h / 6, w, h / 3, (255, 255, 255)); rect(0, h / 3, w, 2 * h / 3, (165, 25, 49)); rect(0, 2 * h / 3, w, 5 * h / 6, (255, 255, 255)); rect(0, 5 * h / 6, w, h, (45, 42, 148))
    elif country == "Albania":
        rect(0, 0, w, h, (230, 0, 0))
        d.ellipse([x0 + w * 0.4, y0 + h * 0.3, x0 + w * 0.6, y0 + h * 0.7], fill=(0, 0, 0))
    elif country == "Brazil":
        rect(0, 0, w, h, (0, 155, 58))
        d.polygon([(x0 + w * 0.5, y0 + h * 0.1), (x0 + w * 0.92, y0 + h * 0.5), (x0 + w * 0.5, y0 + h * 0.9), (x0 + w * 0.08, y0 + h * 0.5)], fill=(254, 223, 0))
    else:
        rect(0, 0, w, h, (60, 90, 140))

# ---------- MAP BAND: flanks 5+5 + big map ----------
by, bh = 298, 336
flw = 252
lx = MX
rx = W - MX - flw
cx0, cw = lx + flw + 8, W - 2 * MX - 2 * flw - 16  # map panel x, w
mh = 61

def medium(x0, y0, num, city, region, kind, headline, body, source, status):
    d.rectangle([x0, y0, x0 + flw, y0 + mh], fill=PAPER, outline=LINE, width=1)
    d.rectangle([x0, y0, x0 + flw, y0 + 17], fill=NAVY)
    disc(x0 + 11, y0 + 8, 7, RED, str(num), f_tag)
    d.text((x0 + 22, y0 + 3), city, font=F(FD + "DejaVuSans-Bold.ttf", 10), fill=(255, 255, 255))
    twd = tw(region, f_tag) + 10
    d.rounded_rectangle([x0 + flw - twd - 4, y0 + 3, x0 + flw - 4, y0 + 14], radius=3, fill=MAROON)
    d.text((x0 + flw - twd + 1, y0 + 4), region, font=f_tag, fill=CREAM)
    scene(x0 + 1, y0 + 18, flw - 2, 10, kind)
    d.text((x0 + 8, y0 + 29), headline, font=f_hmed, fill=INK)
    d.text((x0 + 8, y0 + 42), body, font=f_body_s, fill=(40, 40, 40))
    d.text((x0 + 8, y0 + 51), source, font=f_src, fill=GREY)
    pw = tw(status, f_tag) + 10
    pill(x0 + flw - pw - 5, y0 + 49, status, STATUS[status])

left5 = [
    (4, "MELBOURNE", "OCEANIA", "ballot", "Labor ousted in Victoria vote",
     "Wilson premier; Carroll loses seat.", "[ABC]", "CONFIRMED"),
    (5, "RIYADH", "MID. EAST", "missile", "Houthi missile at Riyadh shot down",
     "Sanaa hit; 13 hurt per Houthi media.", "[Arab News]", "CONFIRMED"),
    (6, "ASADABAD", "S. ASIA", "mountains", "School blast kills 10 pupils",
     "110 hurt; explosives store blamed.", "[AFP]", "CONFIRMED"),
    (7, "MOE BYE", "SE ASIA", "smoke", "Myanmar strikes kill at least 30",
     "Wedding and market hit, groups say.", "[Al Jazeera]", "REPORTED"),
    (8, "FALKLANDS", "GLOBAL", "rig", "Sea court rejects Argentina oil bid",
     "Oil plan goes on; 18 votes to 3.", "[UN News]", "OFFICIAL"),
]
right5 = [
    (9, "MONTEVIDEO", "LATIN AM.", "stadium", "Palmeiras win Copa Libertadores",
     "Sosa scores; club's fourth title.", "[Reuters]", "CONFIRMED"),
    (10, "TBILISI", "EUROPE", "crowd", "Thousands rally for EU in Tbilisi",
     "Two years after EU talks halted.", "[Arab News]", "CONFIRMED"),
    (11, "ALGIERS", "AFRICA", "ballot", "Algeria votes in local elections",
     "Councils and assemblies renewed.", "[APS]", "OFFICIAL"),
    (12, "LOS ANGELES", "N. AMERICA", "quake", "Quake rattles Los Angeles area",
     "M5.0 and 40+ aftershocks followed.", "[CNN]", "CONFIRMED"),
    (13, "LUSAIL", "MID. EAST", "race", "Russell on pole for Qatar GP",
     "0.128s clear of Antonelli.", "[Reuters]", "CONFIRMED"),
]
for i, c in enumerate(left5):
    medium(lx, by + i * 69, *c)
for i, c in enumerate(right5):
    medium(rx, by + i * 69, *c)

# --- big map panel ---
d.rectangle([cx0, by, cx0 + cw, by + bh], fill=PAPER, outline=LINE, width=1)
d.rectangle([cx0, by, cx0 + cw, by + 24], fill=NAVY)
center(by + 4, "WHERE IT HAPPENED", f_maph, (255, 255, 255), cx0, cx0 + cw)
map_x0, map_y0 = cx0 + 6, by + 30
map_w, map_h = cw - 12, 282
d.rectangle([map_x0, map_y0, map_x0 + map_w, map_y0 + map_h], fill=SEA)

def poly(pts, fill):
    d.polygon([(map_x0 + px / 1000 * map_w, map_y0 + py / 1000 * map_h) for px, py in pts], fill=fill)

poly([(40, 130), (120, 60), (210, 80), (250, 140), (230, 220), (180, 300), (150, 420), (120, 380), (90, 280), (50, 210)], LAND)
poly([(200, 430), (260, 420), (300, 480), (290, 580), (240, 700), (205, 620), (185, 500)], LAND2)
poly([(470, 120), (540, 90), (600, 130), (580, 200), (520, 230), (470, 190)], LAND)
poly([(470, 260), (560, 250), (620, 300), (600, 430), (540, 560), (500, 480), (460, 360)], LAND2)
poly([(600, 110), (700, 70), (820, 80), (920, 140), (950, 220), (880, 300), (820, 380), (760, 340), (700, 260), (620, 220)], LAND)
poly([(640, 330), (690, 320), (720, 360), (690, 420), (640, 400)], LAND2)
poly([(800, 560), (880, 540), (930, 590), (900, 660), (820, 640)], LAND)
poly([(880, 700), (910, 690), (920, 720), (890, 730)], LAND2)

TWO = {"Ukraine": ((0, 91, 187), (255, 213, 0)), "Taiwan": ((254, 0, 0), (0, 0, 149)),
       "Israel": ((255, 255, 255), (0, 56, 184)), "Australia": ((0, 0, 139), (200, 30, 40)),
       "Saudi": ((0, 122, 61), (0, 122, 61)), "Afghanistan": ((0, 0, 0), (0, 122, 61)),
       "Myanmar": ((254, 203, 0), (234, 40, 57)), "UK": ((0, 36, 125), (200, 16, 46)),
       "Uruguay": ((255, 255, 255), (0, 56, 147)), "Georgia": ((255, 255, 255), (255, 0, 0)),
       "Algeria": ((0, 122, 61), (255, 255, 255)), "USA": ((179, 25, 66), (255, 255, 255)),
       "Qatar": ((255, 255, 255), (138, 21, 56))}

def pin(nx, ny, num, country, label, side):
    px, py = map_x0 + nx / 1000 * map_w, map_y0 + ny / 1000 * map_h
    r = 11
    s = 2 * r + 2
    tmp = Image.new("RGB", (s, s), (255, 255, 255))
    td = ImageDraw.Draw(tmp)
    a, b = TWO[country]
    td.rectangle([0, 0, s, s // 2], fill=a)
    td.rectangle([0, s // 2, s, s], fill=b)
    mask = Image.new("L", (s, s), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([0, 0, s, s], fill=255)
    img.paste(tmp, (int(px - r - 1), int(py - r - 1)), mask)
    d.ellipse([px - r - 1, py - r - 1, px + r + 1, py + r + 1], outline=(255, 255, 255), width=2)
    t = str(num)
    twd = d.textlength(t, font=f_pinnum)
    d.text((px - twd / 2 + 1, py - 5 + 1), t, font=f_pinnum, fill=(0, 0, 0))
    d.text((px - twd / 2, py - 5), t, font=f_pinnum, fill=(255, 255, 255))
    # city label with white halo
    lab = f"{num} {label}"
    lw_ = tw(lab, f_pin)
    if side == "left":
        lx_ = px - r - 4 - lw_
    elif side == "right":
        lx_ = px + r + 4
    elif side == "below":
        lx_ = px - lw_ / 2
    else:  # above
        lx_ = px - lw_ / 2
    ly_ = py + r + 3 if side == "below" else (py - r - 12 if side == "above" else py - 5)
    d.text((lx_, ly_), lab, font=f_pin, fill=NAVY, stroke_width=2, stroke_fill=(255, 255, 255))

pin(480, 155, 1, "Ukraine", "Kyiv", "left")
pin(815, 300, 2, "Taiwan", "Taipei", "right")
pin(545, 250, 3, "Israel", "Jerusalem", "left")
pin(875, 610, 4, "Australia", "Melbourne", "left")
pin(590, 360, 5, "Saudi", "Riyadh", "below")
pin(710, 225, 6, "Afghanistan", "Asadabad", "right")
pin(745, 330, 7, "Myanmar", "Moe Bye", "below")
pin(285, 645, 8, "UK", "Falklands", "right")
pin(225, 520, 9, "Uruguay", "Montevideo", "right")
pin(590, 175, 10, "Georgia", "Tbilisi", "above")
pin(480, 300, 11, "Algeria", "Algiers", "left")
pin(95, 230, 12, "USA", "Los Angeles", "right")
pin(660, 290, 13, "Qatar", "Lusail", "below")

d.text((cx0 + 8, by + bh - 20), "Pins: stories 1–13, coloured by country.", font=f_leg, fill=GREY)

# ---------- DAY IN NUMBERS — horizontal strip ----------
ny, nh = 638, 68
d.rectangle([MX, ny, W - MX, ny + nh], fill=PAPER, outline=LINE, width=1)
d.rectangle([MX, ny, W - MX, ny + 20], fill=NAVY)
center(ny + 3, "THE DAY IN NUMBERS", f_sect, (255, 255, 255))
nums = [
    ("1,246", "drones downed, per Moscow"),
    ("61.99%", "Taiwan yes to nuclear power"),
    ("M6.7", "Kamchatka quake (USGS)"),
    ("44,500", "protesters across France, per Interior Ministry (12,500 in Paris)"),
    ("34.52%", "Algeria local-vote turnout"),
]
colw = (W - 2 * MX) // 5
for i, (big, lab) in enumerate(nums):
    x0 = MX + i * colw
    center(ny + 23, big, f_big, RED, x0, x0 + colw)
    ll = wrap(lab, f_biglab, colw - 12)
    ly = ny + 45
    for ln in ll:
        center(ly, ln, f_biglab, INK, x0, x0 + colw)
        ly += 11

# ---------- ALSO ----------
dy = 710
d.rectangle([MX, dy, W - MX, dy + 20], fill=NAVY)
d.text((MX + 8, dy + 3), "ALSO ON SATURDAY 28 NOVEMBER 2026 — 27 MORE DATED STORIES", font=f_sect, fill=(255, 255, 255))

also = [
    (14, "Moscow", "MoD: drones shot down", "AP", "Russia"),
    (15, "Rostov", "Kyiv says it hit a refinery", "AP", "Russia"),
    (16, "Kamchatka", "deep quake, no damage", "USGS", "Russia"),
    (17, "Manchester", "Brentford beat Utd 4-0", "Reuters", "England"),
    (18, "London", "All Blacks beat England 26-8", "SMH", "UK"),
    (19, "Paris", "femicide, prices protests", "Reuters", "France"),
    (20, "Tirana", "Rama protest clashes", "AP", "Albania"),
    (21, "Gavdos", "2 migrants die off Crete", "Reuters", "Greece"),
    (22, "NYC", "delayed 100th Macy's parade", "CBS", "USA"),
    (23, "Columbus", "Ohio State 45, Michigan 0", "Dispatch", "USA"),
    (24, "Piura", "El Niño floods, 400 saved", "Euronews", "Peru"),
    (25, "Chiapas", "Zapatista caravan sets off", "AP", "Mexico"),
    (26, "Balhaf", "pirates seize, quit UAE ship", "AFP", "Yemen"),
    (27, "Japan", "signs Gaza recovery pact", "Sawa", "Japan"),
    (28, "Bissau", "ECOWAS urges vote rethink", "Xinhua", "Guinea-Bissau"),
    (29, "Sudan", "Burhan: neighbours aid RSF", "S. Tribune", "Sudan"),
    (30, "Morocco", "film prize to Cameroon", "M. Times", "Morocco"),
    (31, "Gurugram", "Meta protest hosed", "Reuters", "India"),
    (32, "Dhaka", "bomb, arson attacks", "TBS", "Bangladesh"),
    (33, "Taiwan", "yes to nuclear power", "T. Times", "Taiwan"),
    (34, "Tiangong", "Shenzhou crew handover", "Xinhua", "China"),
    (35, "Tokyo", "Malinin wins NHK Trophy", "Reuters", "Japan"),
    (36, "Kuching", "GPS: 29 seats unopposed", "Malay Mail", "Malaysia"),
    (37, "Vietnam", "floods hit 1,700 homes", "VnExpress", "Vietnam"),
    (38, "Bangkok", "to ban mine chemicals from Mon.", "Reuters", "Thailand"),
    (39, "Canberra", "Matildas beat Colombia 3-1", "One Turn", "Australia"),
    (40, "Chess", "title match level at 2-2", "Chess.com", None),
]
col_w = (W - 2 * MX - 16) // 2
row_h = 13.5
ry = dy + 23
for i, (n, city, story, src, country) in enumerate(also):
    col = 0 if i < 14 else 1
    row = i if i < 14 else i - 14
    x0 = MX + col * (col_w + 16)
    y0 = ry + row * row_h
    if country is None:
        d.rectangle([x0, y0 + 2, x0 + 14, y0 + 11], fill=NAVY)
        d.ellipse([x0 + 4, y0 + 1, x0 + 10, y0 + 7], fill=NAVY)
        d.rectangle([x0 + 2, y0 + 9, x0 + 12, y0 + 11], fill=NAVY)
    else:
        draw_flag(x0, y0 + 2, 14, 9, country)
    d.text((x0 + 18, y0), city, font=f_also_b, fill=INK)
    cx_ = x0 + 18 + tw(city, f_also_b) + 4
    d.text((cx_, y0), "— " + story, font=f_also, fill=(40, 40, 40))
    sw = tw("[" + src + "]", f_src)
    d.text((x0 + col_w - sw, y0), "[" + src + "]", font=f_src, fill=GREY)

# ---------- BOTTOM: DATE CHECK box + HOW SURE + sources + footer ----------
byy = 923
d.rectangle([MX, byy, W - MX, byy + 34], outline=RED, width=2, fill=(255, 240, 238))
dc = wrap("DATE CHECK — Every story on this page happened or was first reported on Saturday 28 November 2026 (any time zone). Left out, other days: Kuwait drone strike Thu 26 Nov · S&P on France Fri 27 Nov · Kenya cult verdict Fri 27 Nov · Spain's election Sun 29 Nov",
          f_bot, W - 2 * MX - 16)
yy = byy + 5
for ln in dc:
    d.text((MX + 8, yy), ln, font=f_bot, fill=INK)
    yy += 12
yy = byy + 38
d.text((MX, yy), "HOW SURE:", font=f_bot_b, fill=NAVY)
d.text((MX + tw("HOW SURE: ", f_bot_b), yy),
       "OFFICIAL — authority's own record · CONFIRMED — 2+ independent outlets · REPORTED — one outlet · CLAIM — one side's account, attributed",
       font=f_bot, fill=INK)
yy += 12
sl = wrap("SOURCES — AP · Reuters · AFP · CNN · Al Jazeera · USGS · Taiwan CEC · APS · UN News · F1 · ESPN · Xinhua · CBS News · Columbus Dispatch · Euronews · Sawa · Moorish Times · The Business Standard · Malay Mail · VnExpress · Chess.com",
          f_bot, W - 2 * MX)
for ln in sl:
    d.text((MX, yy), ln, font=f_bot, fill=INK)
    yy += 12
center(yy + 1, "Drawn from verified reporting  ·  All 40 stories dated Saturday 28 November 2026", f_foot, NAVY)

img.save(OUT)
print("saved", OUT, img.size, hashlib.sha256(open(OUT, "rb").read()).hexdigest())
