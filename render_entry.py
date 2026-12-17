# SPDX-License-Identifier: MIT
"""Render entry.png: tiny flour-dusted kitchen robot proudly holding a lopsided sourdough."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2
W = 1024 * S
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def sc(v): return int(v * S)
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

img = Image.new("RGB", (W, W), (255, 238, 205))
d = ImageDraw.Draw(img, "RGBA")
# warm vertical gradient wall
for y in range(W):
    t = y / W
    d.line([(0, y), (W, y)], fill=(int(255-18*t), int(240-38*t), int(208-52*t)))
# faint kitchen tiles
for x in range(0, 1025, 128):
    d.line([sc(x), 0, sc(x), sc(760)], fill=(232, 196, 150, 70), width=sc(3))
for y in range(0, 761, 128):
    d.line([0, sc(y), W, sc(y)], fill=(232, 196, 150, 70), width=sc(3))
# sunny arch window behind
d.rounded_rectangle(box(620, 70, 950, 470), radius=sc(165), fill=(255, 214, 140), outline=(196, 120, 70), width=sc(10))
d.rounded_rectangle(box(650, 100, 920, 440), radius=sc(135), fill=(255, 236, 180))
d.ellipse(box(790, 130, 890, 230), fill=(255, 190, 80))
for x in (720, 785, 850):
    d.line([sc(x), sc(110), sc(x), sc(440)], fill=(220, 160, 100, 120), width=sc(5))
# bunting
cols = [(231, 111, 81), (42, 157, 143), (244, 162, 97), (38, 70, 83)]
for i in range(7):
    x = 60 + i * 82
    y = 58 + int(26 * math.sin(i / 6 * math.pi))
    d.polygon(pts([(x, y), (x+64, y+8), (x+30, y+66)]), fill=cols[i % 4])
d.arc(box(30, 10, 620, 190), 15, 165, fill=(150, 90, 60), width=sc(4))
# counter / floor
d.rectangle(box(0, 760, 1024, 1024), fill=(176, 106, 66))
d.rectangle(box(0, 760, 1024, 800), fill=(214, 144, 92))
for x in range(-100, 1100, 170):
    d.line([sc(x), sc(1024), sc(x+120), sc(800)], fill=(150, 84, 50), width=sc(5))
d.ellipse(box(190, 880, 860, 965), fill=(120, 62, 36, 90))  # ground shadow

# flour sack left
d.rounded_rectangle(box(78, 690, 252, 905), radius=sc(38), fill=(250, 243, 226), outline=(170, 130, 90), width=sc(6))
d.rounded_rectangle(box(96, 660, 234, 725), radius=sc(28), fill=(255, 252, 244), outline=(170, 130, 90), width=sc(5))
f = ImageFont.truetype(BOLD, sc(34))
d.text((sc(165), sc(795)), "FLOUR", font=f, fill=(176, 106, 66), anchor="mm")
# rolling pin right on counter
d.rounded_rectangle(box(760, 880, 960, 922), radius=sc(21), fill=(222, 170, 112), outline=(150, 96, 56), width=sc(5))
d.line([sc(730), sc(901), sc(762), sc(901)], fill=(150, 96, 56), width=sc(14))
d.line([sc(958), sc(901), sc(990), sc(901)], fill=(150, 96, 56), width=sc(14))

# ---- robot ----
INK = (38, 62, 72)
TEAL = (42, 157, 143)
TEAL_D = (31, 120, 110)
CREAM = (255, 248, 232)
# legs + shoes
d.rounded_rectangle(box(392, 790, 438, 880), radius=sc(20), fill=TEAL_D)
d.rounded_rectangle(box(522, 790, 568, 880), radius=sc(20), fill=TEAL_D)
d.rounded_rectangle(box(360, 862, 462, 908), radius=sc(23), fill=(231, 111, 81), outline=INK, width=sc(5))
d.rounded_rectangle(box(498, 862, 600, 908), radius=sc(23), fill=(231, 111, 81), outline=INK, width=sc(5))
# body (apron)
d.rounded_rectangle(box(330, 540, 630, 830), radius=sc(95), fill=TEAL, outline=INK, width=sc(7))
d.rounded_rectangle(box(382, 585, 578, 815), radius=sc(70), fill=CREAM)
d.rectangle(box(382, 585, 578, 640), fill=(244, 162, 97))
d.rounded_rectangle(box(438, 700, 522, 775), radius=sc(18), outline=(210, 170, 130), width=sc(5))
# heart on apron
hx, hy = 480, 665
d.ellipse(box(hx-30, hy-24, hx+2, hy+8), fill=(231, 111, 81))
d.ellipse(box(hx-2, hy-24, hx+30, hy+8), fill=(231, 111, 81))
d.polygon(pts([(hx-28, hy-4), (hx+28, hy-4), (hx, hy+36)]), fill=(231, 111, 81))
# arms raised overhead to tray (draw before loaf, hands after)
d.line([sc(345), sc(610), sc(268), sc(392)], fill=TEAL_D, width=sc(52))
d.line([sc(615), sc(610), sc(722), sc(392)], fill=TEAL_D, width=sc(52))
d.ellipse(box(230, 354, 306, 430), fill=CREAM, outline=INK, width=sc(6))
d.ellipse(box(684, 354, 760, 430), fill=CREAM, outline=INK, width=sc(6))
# head (below the overhead tray so the face stays fully readable)
d.ellipse(box(300, 450, 348, 530), fill=(244, 162, 97), outline=INK, width=sc(6))  # ear bolts
d.ellipse(box(612, 450, 660, 530), fill=(244, 162, 97), outline=INK, width=sc(6))
d.rounded_rectangle(box(325, 385, 635, 620), radius=sc(105), fill=(168, 218, 220), outline=INK, width=sc(8))
d.rounded_rectangle(box(355, 415, 605, 595), radius=sc(85), fill=CREAM)
# squished chef-hat band peeking under the tray
d.rounded_rectangle(box(370, 382, 595, 432), radius=sc(24), fill=(255, 253, 248), outline=(205, 190, 175), width=sc(5))
# face: big earnest eyes looking up-right at loaf, open proud smile
for cx in (430, 535):
    d.ellipse(box(cx-38, 448, cx+38, 528), fill=(255, 255, 255), outline=INK, width=sc(5))
    d.ellipse(box(cx-2, 455, cx+34, 510), fill=INK)
    d.ellipse(box(cx+14, 462, cx+28, 480), fill=(255, 255, 255))
d.arc(box(440, 505, 530, 580), 15, 165, fill=INK, width=sc(9))
d.pieslice(box(458, 528, 514, 582), 0, 180, fill=(160, 70, 60))
d.ellipse(box(468, 552, 504, 576), fill=(244, 130, 130))
d.ellipse(box(372, 520, 428, 555), fill=(250, 160, 150, 190))
d.ellipse(box(540, 520, 596, 555), fill=(250, 160, 150, 190))
# raised proud brows
d.arc(box(398, 425, 462, 462), 200, 335, fill=INK, width=sc(8))
d.arc(box(505, 425, 569, 462), 205, 340, fill=INK, width=sc(8))

# ---- lopsided sourdough on its own layer, tilted ----
loaf = Image.new("RGBA", (sc(760), sc(560)), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
# blob: small neat left end, huge drooping right bulge
blob = []
for i in range(90):
    a = i / 90 * 2 * math.pi
    rx = 300 + 95 * max(0.0, math.cos(a))          # fatter to the right
    ry = 150 + 78 * max(0.0, math.cos(a)) * max(0.0, math.sin(a) + 0.4)
    x = 370 + rx * math.cos(a)
    y = 265 + ry * math.sin(a) + 46 * max(0.0, math.cos(a)) ** 2  # right side droops
    blob.append((sc(x), sc(y)))
ld.polygon(blob, fill=(201, 122, 52, 255))
ld.line(blob + [blob[0]], fill=(122, 66, 28, 255), width=sc(9), joint="curve")
# golden top highlight + pale floury belly
ld.ellipse(box(150, 120, 640, 330), fill=(232, 160, 82, 255))
ld.ellipse(box(120, 300, 680, 470), fill=(238, 192, 132, 255))
# scoring slashes (cream, opening up)
for (x, y, ln, ang) in [(215, 215, 105, -28), (360, 185, 130, -24), (520, 215, 120, -18)]:
    dx, dy = ln/2*math.cos(math.radians(ang)), ln/2*math.sin(math.radians(ang))
    ld.line([sc(x-dx), sc(y-dy), sc(x+dx), sc(y+dy)], fill=(255, 240, 205, 255), width=sc(26))
    ld.line([sc(x-dx), sc(y-dy), sc(x+dx), sc(y+dy)], fill=(176, 102, 44, 255), width=sc(6))
# flour dusting on crust
random.seed(7)
for _ in range(46):
    x, y, r = random.uniform(120, 660), random.uniform(140, 400), random.uniform(4, 15)
    ld.ellipse(box(x-r, y-r*0.6, x+r, y+r*0.6), fill=(255, 248, 232, 255))
loaf = loaf.rotate(13, resample=Image.BICUBIC, expand=True)  # hilariously tilted
loaf = loaf.resize((sc(620), int(loaf.height * sc(620) / loaf.width)), Image.LANCZOS)
img.paste(loaf, (sc(215), sc(52)), loaf)
d = ImageDraw.Draw(img, "RGBA")
# tray under loaf overhead, gripped by both hands, face clear below
d.ellipse(box(205, 352, 805, 414), fill=(120, 140, 150), outline=INK, width=sc(6))
d.ellipse(box(235, 358, 775, 398), fill=(185, 205, 212))
d.ellipse(box(230, 354, 306, 430), fill=CREAM, outline=INK, width=sc(6))
d.ellipse(box(684, 354, 760, 430), fill=CREAM, outline=INK, width=sc(6))
for cx in (268, 722):  # mitten thumbs
    d.ellipse(box(cx-16, 344, cx+22, 384), fill=CREAM, outline=INK, width=sc(5))

# flour dust on robot + airborne puffs (the mess that proves effort)
random.seed(11)
for _ in range(90):
    x = random.gauss(480, 190); y = random.gauss(520, 240); r = random.uniform(3, 13)
    if 60 < x < 960 and 120 < y < 900:
        d.ellipse(box(x-r, y-r*0.65, x+r, y+r*0.65), fill=(255, 255, 255, random.randint(110, 220)))
for (x, y, r) in [(300, 300, 26), (660, 330, 20), (250, 620, 30), (720, 640, 24), (480, 150, 18)]:
    d.ellipse(box(x-r, y-r*0.7, x+r, y+r*0.7), fill=(255, 255, 255, 165))
# steam hearts above loaf
for (x, y, s) in [(420, 95, 20), (560, 70, 15), (680, 105, 17)]:
    d.polygon(pts([(x, y+s), (x-s, y-s*0.2), (x-s*0.45, y-s), (x, y-s*0.35),
                   (x+s*0.45, y-s), (x+s, y-s*0.2)]), fill=(231, 111, 81, 220))
# speech bubble
d.rounded_rectangle(box(36, 178, 258, 272), radius=sc(40), fill=(255, 255, 255), outline=INK, width=sc(6))
d.polygon(pts([(205, 262), (318, 392), (160, 272)]), fill=(255, 255, 255))
d.line([sc(205), sc(264), sc(318), sc(392)], fill=INK, width=sc(6))
d.line([sc(160), sc(272), sc(318), sc(392)], fill=INK, width=sc(6))
f2 = ImageFont.truetype(BOLD, sc(50))
d.text((sc(147), sc(227)), "TA-DA!", font=f2, fill=(231, 111, 81), anchor="mm")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written", img.size)
