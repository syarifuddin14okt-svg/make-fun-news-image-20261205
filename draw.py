#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (original artwork)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
HEAD = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def center(d, cx, y, text, f, fill):
    d.text((cx, y), text, font=f, fill=fill, anchor="ma")

def wrap_center(d, cx, y, lines, f, fill, leading):
    for line in lines:
        center(d, cx, y, line, f, fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), (246, 241, 230))
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 158], fill=(13, 27, 56))
d.rectangle([0, 158, W, 166], fill=(212, 160, 32))
center(d, 512, 14, "T H E   W O R L D   T O D A Y", font(SANS, 30), (212, 160, 32))
center(d, 512, 52, "SATURDAY 5 DECEMBER 2026", font(SERIF, 58), (255, 255, 255))
center(d, 512, 122, "One day of world news, in one front page", font(SANS_R, 24), (190, 205, 230))

# ---- Panels ----
panels_x = [24, 357, 690]
pw = 310
top, bottom = 190, 884

# Panel backgrounds
for x in panels_x:
    d.rounded_rectangle([x, top, x + pw, bottom], radius=18, fill=(255, 255, 255),
                        outline=(40, 40, 40), width=3)

# Panel 1 art: star badge + 65 years (US military execution)
x = panels_x[0]
d.rounded_rectangle([x, top, x + pw, top + 290], radius=18, fill=(122, 22, 34))
d.rectangle([x, top + 250, x + pw, top + 290], fill=(122, 22, 34))
cx = x + pw // 2
d.ellipse([cx - 88, top + 22, cx + 88, top + 198], outline=(255, 255, 255), width=6)
# five-point star
pts = []
for i in range(10):
    r = 68 if i % 2 == 0 else 28
    a = -math.pi / 2 + i * math.pi / 5
    pts.append((cx + r * math.cos(a), top + 110 + r * math.sin(a)))
d.polygon(pts, fill=(255, 255, 255))
center(d, cx, top + 208, "1961  →  2026", font(SANS, 40), (255, 220, 130))
y = wrap_center(d, cx, top + 304,
                ["FIRST U.S.", "MILITARY", "EXECUTION", "IN 65 YEARS"],
                font(HEAD, 42), (20, 20, 20), 46)
wrap_center(d, cx, y + 14,
            ["Fort Hood shooter", "Nidal Hasan faces a", "firing squad Saturday", "after the Supreme Court", "refused to halt it.", "(13 killed in 2009.)"],
            font(SANS_R, 22), (60, 60, 60), 29)

# Panel 2 art: cracked bitcoin coin + falling chart
x = panels_x[1]
d.rounded_rectangle([x, top, x + pw, top + 290], radius=18, fill=(18, 18, 24))
d.rectangle([x, top + 250, x + pw, top + 290], fill=(18, 18, 24))
cx = x + pw // 2
d.ellipse([cx - 92, top + 18, cx + 92, top + 202], fill=(247, 147, 26), outline=(255, 200, 90), width=5)
center(d, cx, top + 52, "B", font(SANS, 118), (255, 255, 255))
# crack across the coin
crack = [(cx - 20, top + 22), (cx + 8, top + 70), (cx - 14, top + 108),
         (cx + 18, top + 148), (cx - 4, top + 198)]
d.line(crack, fill=(18, 18, 24), width=7, joint="curve")
# falling red arrow
d.line([(x + 36, top + 222), (x + 120, top + 240), (x + 190, top + 232),
        (x + 262, top + 268)], fill=(230, 50, 50), width=10, joint="curve")
d.polygon([(x + 262, top + 268), (x + 226, top + 262), (x + 250, top + 238)], fill=(230, 50, 50))
y = wrap_center(d, cx, top + 304,
                ["BITCOIN", "CRASHES", "BELOW", "$50,000"],
                font(HEAD, 42), (20, 20, 20), 46)
wrap_center(d, cx, y + 14,
            ["First time since 2024.", "Fears that AI and quantum", "computing could crack", "crypto encryption sent", "investors fleeing after", "an NSA warning."],
            font(SANS_R, 22), (60, 60, 60), 29)

# Panel 3 art: desert mine + warning sign (Pakistan hostages)
x = panels_x[2]
d.rounded_rectangle([x, top, x + pw, top + 290], radius=18, fill=(237, 201, 140))
d.rectangle([x, top + 250, x + pw, top + 290], fill=(237, 201, 140))
cx = x + pw // 2
# mountains
d.polygon([(x + 8, top + 250), (x + 110, top + 90), (x + 200, top + 250)], fill=(146, 96, 58))
d.polygon([(x + 130, top + 250), (x + 230, top + 70), (x + pw - 8, top + 250)], fill=(112, 70, 42))
# mine entrance
d.rounded_rectangle([cx - 52, top + 168, cx + 52, top + 252], radius=40, fill=(30, 20, 14))
# gold nuggets
for gx, gy, gr in [(x + 52, top + 262, 16), (x + 88, top + 272, 12), (x + pw - 60, top + 264, 15)]:
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(212, 160, 32), outline=(150, 110, 10), width=3)
# warning triangle
tx, ty = cx, top + 62
d.polygon([(tx, ty - 44), (tx - 48, ty + 38), (tx + 48, ty + 38)], fill=(220, 40, 40), outline=(255, 255, 255))
center(d, tx, ty - 22, "!", font(SANS, 52), (255, 255, 255))
y = wrap_center(d, cx, top + 304,
                ["HOSTAGES", "SEIZED AT", "PAKISTAN", "GOLD MINE"],
                font(HEAD, 42), (20, 20, 20), 46)
wrap_center(d, cx, y + 14,
            ["Militants attacked", "Barrick's Reko Diq", "copper-gold camp in", "Balochistan, seizing", "hostages incl. foreigners.", "Rescue op under way."],
            font(SANS_R, 22), (60, 60, 60), 29)

# ---- Also-today ticker ----
d.rectangle([0, 904, W, H], fill=(13, 27, 56))
center(d, 512, 914, "ALSO TODAY", font(SANS, 24), (212, 160, 32))
center(d, 512, 948, "23 migrants die as a boat sinks off Tunisia  •  Winter rains flood Gaza camps",
       font(SANS_R, 23), (255, 255, 255))
center(d, 512, 980, "UN seeks $2.8 billion to avert famine in the Horn of Africa",
       font(SANS_R, 23), (255, 255, 255))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), img.size)
