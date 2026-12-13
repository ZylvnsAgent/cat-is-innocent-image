#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

Draws a bright incident-report document: a perfectly composed orange cat,
soaking wet, sitting beside the goldfish tank. One clue carries the joke.
Deterministic, no network, Pillow only. Writes /output/entry.png.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (255, 247, 232)
NAVY = (29, 53, 87)
GRAY = (90, 90, 90)
WALL = (220, 239, 247)
FLOOR = (243, 226, 199)
WATER = (168, 218, 235)
PUDDLE = (140, 200, 228)
CAT = (244, 162, 89)
CAT_DARK = (217, 123, 54)
MUZZLE = (255, 241, 220)
PINK = (242, 150, 160)
GOLD = (233, 196, 106)
RED = (192, 57, 43)
YELLOW = (250, 210, 60)
GREEN = (106, 176, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def droplet(d, x, y, s):
    """A single water droplet centred near (x, y), size s."""
    d.polygon([(x, y - s), (x - s * 0.62, y + s * 0.45),
               (x + s * 0.62, y + s * 0.45)], fill=PUDDLE)
    d.ellipse([x - s * 0.62, y - s * 0.1, x + s * 0.62, y + s * 0.95],
              fill=PUDDLE)


def evidence_marker(d, x, y, number):
    """Yellow crime-scene tent marker with a number."""
    d.polygon([(x, y - 34), (x - 30, y + 22), (x + 30, y + 22)],
              fill=YELLOW, outline=NAVY, width=3)
    f = font("DejaVuSans-Bold.ttf", 30)
    tw = d.textlength(number, font=f)
    d.text((x - tw / 2, y - 16), number, font=f, fill=NAVY)


def draw_cat(d):
    """Prim, soaking-wet orange cat sitting at centre-left, eyes closed."""
    cx = 360
    # tail curling around the right side
    d.arc([cx + 40, 560, cx + 210, 760], start=-40, end=150,
          fill=CAT_DARK, width=34)
    # haunches and chest
    d.ellipse([cx - 150, 540, cx + 150, 745], fill=CAT)
    d.polygon([(cx - 105, 720), (cx - 78, 500), (cx + 78, 500),
               (cx + 105, 720)], fill=CAT)
    d.ellipse([cx - 62, 520, cx + 62, 720], fill=MUZZLE)
    # body stripes
    for yy in (585, 630, 675):
        d.line([cx - 138, yy, cx - 96, yy + 14], fill=CAT_DARK, width=10)
        d.line([cx + 138, yy, cx + 96, yy + 14], fill=CAT_DARK, width=10)
    # front legs and paws, placed together very correctly
    for dx in (-46, 14):
        d.rounded_rectangle([cx + dx, 600, cx + dx + 34, 728], radius=16,
                            fill=CAT)
        d.ellipse([cx + dx - 7, 706, cx + dx + 43, 742], fill=CAT,
                  outline=CAT_DARK, width=3)
        for toe in (8, 20):
            d.line([cx + dx + toe, 722, cx + dx + toe, 736],
                   fill=CAT_DARK, width=3)
    # ears
    d.polygon([(cx - 92, 392), (cx - 78, 282), (cx - 18, 348)], fill=CAT)
    d.polygon([(cx + 92, 392), (cx + 78, 282), (cx + 18, 348)], fill=CAT)
    d.polygon([(cx - 76, 372), (cx - 68, 312), (cx - 34, 348)], fill=PINK)
    d.polygon([(cx + 76, 372), (cx + 68, 312), (cx + 34, 348)], fill=PINK)
    # head
    d.ellipse([cx - 112, 322, cx + 112, 546], fill=CAT)
    # forehead stripes
    for dx in (-42, 0, 42):
        d.line([cx + dx, 338, cx + dx, 378], fill=CAT_DARK, width=9)
    # muzzle, nose, tiny satisfied mouth
    d.ellipse([cx - 58, 452, cx + 58, 530], fill=MUZZLE)
    d.polygon([(cx - 14, 468), (cx + 14, 468), (cx, 486)], fill=PINK)
    d.arc([cx - 30, 478, cx, 508], start=20, end=140, fill=NAVY, width=4)
    d.arc([cx, 478, cx + 30, 508], start=40, end=160, fill=NAVY, width=4)
    # closed, blameless eyes
    d.arc([cx - 82, 408, cx - 30, 448], start=15, end=165,
          fill=NAVY, width=7)
    d.arc([cx + 30, 408, cx + 82, 448], start=15, end=165,
          fill=NAVY, width=7)
    # whiskers, dripping slightly
    for side in (-1, 1):
        for i, dy in enumerate((-12, 4, 20)):
            d.line([cx + side * 52, 478 + dy, cx + side * 138,
                    466 + dy + i * 6], fill=(120, 120, 120), width=3)
    # halo, worn with total sincerity
    d.ellipse([cx - 74, 262, cx + 74, 300], outline=GOLD, width=11)
    # droplets falling off the suspect
    for x, y, s in ((238, 520, 13), (486, 500, 15), (262, 640, 12),
                    (470, 648, 13), (330, 300, 11), (428, 356, 12),
                    (300, 742, 10), (438, 748, 11)):
        droplet(d, x, y, s)


def draw_tank(d):
    """Goldfish tank on a stand; the goldfish has seen things."""
    x0, y0, x1, y1 = 648, 336, 924, 636
    # stand
    d.rectangle([x0 - 8, y1, x1 + 8, y1 + 18], fill=NAVY)
    for lx in (x0 + 26, x1 - 44):
        d.rectangle([lx, y1 + 18, lx + 18, 742], fill=NAVY)
    # glass and water
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=(214, 240, 248),
                        outline=NAVY, width=5)
    d.rectangle([x0 + 5, y0 + 52, x1 - 5, y1 - 5], fill=WATER)
    for wx in range(x0 + 16, x1 - 30, 44):
        d.arc([wx, y0 + 40, wx + 44, y0 + 66], start=180, end=360,
              fill=(255, 255, 255), width=4)
    # gravel and plant
    for gx, gy, gr in ((690, 618, 13), (730, 626, 10), (790, 620, 12),
                       (850, 626, 10), (892, 618, 13)):
        d.ellipse([gx - gr, gy - gr // 2, gx + gr, gy + gr // 2],
                  fill=(196, 178, 150))
    for px, ph in ((700, 130), (724, 96), (876, 118)):
        d.line([px, 624, px - 12, 624 - ph], fill=GREEN, width=9)
        d.line([px, 624, px + 14, 624 - ph + 26], fill=GREEN, width=7)
    # bubbles
    for bx, by, br in ((742, 430, 8), (762, 398, 6), (838, 452, 7)):
        d.ellipse([bx - br, by - br, bx + br, by + br],
                  outline=(255, 255, 255), width=3)
    # the goldfish, staring at the viewer
    fx, fy = 792, 508
    d.polygon([(fx + 62, fy), (fx + 118, fy - 46), (fx + 118, fy + 46)],
              fill=(240, 130, 40))
    d.ellipse([fx - 84, fy - 52, fx + 76, fy + 52], fill=(248, 150, 50))
    d.arc([fx - 20, fy - 50, fx + 44, fy + 50], start=100, end=260,
          fill=(240, 130, 40), width=5)
    d.ellipse([fx - 62, fy - 34, fx - 24, fy + 4], fill=(255, 255, 255))
    d.ellipse([fx - 52, fy - 24, fx - 34, fy - 6], fill=NAVY)
    d.ellipse([fx - 82, fy + 8, fx - 58, fy + 30], outline=NAVY, width=4)
    # splashes escaping the tank
    for x, y, s in ((664, 316, 12), (716, 298, 10), (902, 310, 12),
                    (856, 292, 9)):
        droplet(d, x, y, s)


def draw_stamp(img):
    """Rotated red verdict stamp overlapping the scene panel."""
    layer = Image.new("RGBA", (520, 132), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([8, 8, 512, 124], radius=16,
                        outline=RED + (225,), width=7)
    f = font("DejaVuSans-Bold.ttf", 46)
    text = "VERDICT: INNOCENT"
    tw = d.textlength(text, font=f)
    d.text(((520 - tw) / 2, 38), text, font=f, fill=RED + (225,))
    layer = layer.rotate(11, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (394, 178), layer)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([24, 24, W - 24, H - 24], outline=NAVY, width=6)

    # header
    d.text((64, 56), "INCIDENT REPORT",
           font=font("DejaVuSans-Bold.ttf", 50), fill=NAVY)
    case = "CASE No. 047"
    f_case = font("DejaVuSans-Bold.ttf", 36)
    d.text((960 - d.textlength(case, font=f_case), 56), case,
           font=f_case, fill=RED)
    when = "13 Dec 2026 - 03:03"
    f_when = font("DejaVuSans.ttf", 28)
    d.text((960 - d.textlength(when, font=f_when), 104), when,
           font=f_when, fill=GRAY)
    d.line([64, 164, 960, 164], fill=NAVY, width=4)

    # scene panel
    d.rounded_rectangle([64, 192, 960, 768], radius=14, fill=WALL,
                        outline=NAVY, width=4)
    d.rectangle([68, 628, 956, 764], fill=FLOOR)
    d.line([68, 628, 956, 628], fill=(214, 190, 150), width=4)
    # puddles: under the suspect, and the trail of evidence to the tank
    d.ellipse([196, 716, 540, 762], fill=PUDDLE)
    d.ellipse([520, 700, 800, 748], fill=PUDDLE)
    d.ellipse([806, 724, 940, 756], fill=PUDDLE)
    # splash rings where the water landed
    for sx, sy, sr in ((300, 738, 34), (660, 722, 28), (866, 738, 24)):
        d.ellipse([sx - sr, sy - sr // 3, sx + sr, sy + sr // 3],
                  outline=(255, 255, 255), width=3)

    draw_tank(d)
    draw_cat(d)
    evidence_marker(d, 588, 688, "1")
    evidence_marker(d, 918, 712, "2")
    evidence_marker(d, 168, 596, "3")
    draw_stamp(img)
    d = ImageDraw.Draw(img)

    # form fields
    rows = [
        ("SUSPECT:", "BISCUIT, 4 yrs - orange, extremely calm"),
        ("STATEMENT:", '"I was asleep the whole time."'),
        ("EVIDENCE:", "1 soaking suspect, 1 goldfish, 0 remorse"),
    ]
    f_label = font("DejaVuSans-Bold.ttf", 30)
    f_value = font("DejaVuSans.ttf", 30)
    y = 786
    for label, value in rows:
        d.text((64, y), label, font=f_label, fill=NAVY)
        d.text((308, y), value, font=f_value, fill=(40, 40, 40))
        d.line([64, y + 44, 960, y + 44], fill=(200, 190, 170), width=2)
        y += 54
    d.text((64, y + 4), "Form 47-B - filed by the goldfish",
           font=font("DejaVuSans.ttf", 24), fill=GRAY)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    img = build()
    assert img.size == (1024, 1024), img.size
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "wb") as fh:
        img.save(fh, format="PNG")
    os.chmod(out, 0o644)
    # read-back self-check: the grader must get a readable PNG within gate
    assert os.path.getsize(out) <= 1024 * 1024
    with Image.open(out) as check:
        assert check.format == "PNG" and check.size == (1024, 1024)


if __name__ == "__main__":
    main()
