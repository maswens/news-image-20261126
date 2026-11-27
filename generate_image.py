#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Programmatic drawing only (Pillow): every letter is rendered from a real
font, so no garbled text is possible. The picture is fully deterministic:
same code, same bytes, every run.

Stories (all reported on Thursday 26 November 2026):
  1. Kuwait    - drone strike blamed on Iran kills two Italian technicians
  2. Congo     - Ebola outbreak passes 12,000 cases, nearly 6,000 dead
  3. Brussels  - EU budget summit ends with no deal
  4. New York  - Macy's Thanksgiving parade postponed by a nor'easter
  5. Gaza      - Israeli strike kills Hamas deputy minister Khaled Abu Nada
  6. Saudi Ar. - Houthi attack on the Red Sea port of Jazan
Sources are listed in SOURCES.md and in the image footer.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

NAVY = (14, 42, 74)
NAVY_DARK = (9, 28, 50)
PAPER = (248, 244, 232)
INK = (24, 24, 24)
RED = (178, 34, 34)
GOLD = (212, 160, 23)
TEAL = (15, 118, 110)
BLUE = (30, 90, 168)
SKY = (135, 190, 220)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def starburst(draw, cx, cy, r_out, r_in, n, fill):
    import math

    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def draw_drone(draw, cx, cy, s, fill):
    """Simple quadcopter silhouette, s = half-width."""
    body = (cx - s * 0.45, cy - s * 0.16, cx + s * 0.45, cy + s * 0.16)
    draw.rounded_rectangle(body, radius=int(s * 0.14), fill=fill)
    for dx in (-1, 1):
        for dy in (-1, 1):
            ax, ay = cx + dx * s * 0.8, cy + dy * s * 0.28
            draw.line((cx + dx * s * 0.4, cy, ax, ay), fill=fill, width=5)
            draw.ellipse((ax - s * 0.42, ay - 4, ax + s * 0.42, ay + 4), fill=fill)
    draw.ellipse((cx - s * 0.12, cy - s * 0.30, cx + s * 0.12, cy - s * 0.06),
                 fill=(255, 220, 120))


def draw_radar(draw, x, y, s, fill):
    """Radar dish on a mast."""
    draw.line((x, y, x, y + s), fill=fill, width=6)
    draw.line((x - s * 0.5, y + s, x + s * 0.5, y + s), fill=fill, width=6)
    draw.pieslice((x - s, y - s * 1.1, x + s * 0.2, y + s * 0.1),
                  start=300, end=60, fill=fill)


def icon_virus(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy, r = x + s / 2, y + s / 2, s * 0.26
    import math

    for k in range(10):
        a = 2 * math.pi * k / 10
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        x2, y2 = cx + (r + s * 0.16) * math.cos(a), cy + (r + s * 0.16) * math.sin(a)
        draw.line((x1, y1, x2, y2), fill=(255, 255, 255), width=5)
        draw.ellipse((x2 - 4, y2 - 4, x2 + 4, y2 + 4), fill=(255, 255, 255))
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(120, 10, 10))
    draw.ellipse((cx - r * 0.4, cy - r * 0.5, cx + r * 0.1, cy), fill=(255, 120, 120))


def icon_eu_stars(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    import math

    cx, cy, r = x + s / 2, y + s / 2, s * 0.30
    for k in range(12):
        a = 2 * math.pi * k / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        starburst(draw, sx, sy, 7, 3, 5, GOLD)


def icon_balloon(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    cx = x + s / 2
    draw.ellipse((cx - s * 0.22, y + s * 0.14, cx + s * 0.22, y + s * 0.52),
                 fill=(220, 60, 60))
    draw.ellipse((cx - s * 0.22, y + s * 0.14, cx + s * 0.05, y + s * 0.52),
                 fill=(255, 120, 120))
    draw.line((cx - s * 0.12, y + s * 0.52, cx - s * 0.08, y + s * 0.72),
              fill=INK, width=3)
    draw.line((cx + s * 0.12, y + s * 0.52, cx + s * 0.08, y + s * 0.72),
              fill=INK, width=3)
    draw.rectangle((cx - s * 0.10, y + s * 0.72, cx + s * 0.10, y + s * 0.82),
                   fill=(150, 100, 40))


def icon_blast(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    draw.rectangle((cx - s * 0.30, y + s * 0.55, cx - s * 0.08, y + s * 0.82),
                   fill=(90, 90, 90))
    draw.rectangle((cx + s * 0.05, y + s * 0.42, cx + s * 0.30, y + s * 0.82),
                   fill=(70, 70, 70))
    starburst(draw, cx, cy - s * 0.05, s * 0.30, s * 0.14, 8, (255, 170, 30))
    starburst(draw, cx, cy - s * 0.05, s * 0.16, s * 0.07, 8, (255, 230, 120))


def icon_flame(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    cx, cy = x + s / 2, y + s / 2
    draw.polygon([(cx, y + s * 0.16), (cx + s * 0.20, y + s * 0.48),
                  (cx + s * 0.10, y + s * 0.78), (cx - s * 0.10, y + s * 0.78),
                  (cx - s * 0.20, y + s * 0.48)], fill=(255, 140, 20))
    draw.polygon([(cx, y + s * 0.40), (cx + s * 0.11, y + s * 0.60),
                  (cx, y + s * 0.76), (cx - s * 0.11, y + s * 0.60)],
                 fill=(255, 220, 90))


def icon_news(draw, x, y, s, bg):
    draw.ellipse((x, y, x + s, y + s), fill=bg)
    draw.rectangle((x + s * 0.24, y + s * 0.20, x + s * 0.76, y + s * 0.80),
                   fill=(255, 255, 255), outline=INK, width=3)
    for i, yy in enumerate((0.32, 0.46, 0.60)):
        draw.line((x + s * 0.32, y + s * yy, x + s * 0.68, y + s * yy),
                  fill=INK, width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- outer frame -------------------------------------------------
    d.rectangle((0, 0, W - 1, H - 1), outline=INK, width=4)

    # ---- masthead ----------------------------------------------------
    d.rectangle((0, 0, W, 168), fill=NAVY)
    d.rectangle((0, 164, W, 168), fill=GOLD)
    f_kick = font(FONTB, 26)
    kick = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - d.textlength(kick, font=f_kick)) / 2, 16), kick,
           font=f_kick, fill=(200, 210, 225))
    f_date = font(SERIFB, 84)
    date = "26 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 52), date,
           font=f_date, fill=(255, 255, 255))
    f_day = font(FONTB, 26)
    day = "THURSDAY  •  WORLD NEWS"
    d.text(((W - d.textlength(day, font=f_day)) / 2, 132), day,
           font=f_day, fill=GOLD)

    # ---- hero: Kuwait drone strike -----------------------------------
    hx, hy, hw, hh = 16, 184, 470, 264
    # night sky gradient
    for yy in range(hh):
        t = yy / hh
        r = int(10 + 55 * t)
        g = int(25 + 60 * t)
        b = int(55 + 55 * t)
        d.line((hx, hy + yy, hx + hw, hy + yy), fill=(r, g, b))
    # stars
    for (sx, sy, sr) in [(40, 30, 2), (120, 60, 2), (200, 25, 3), (300, 55, 2),
                         (380, 30, 2), (460, 70, 3), (90, 110, 2), (250, 100, 2),
                         (430, 120, 2), (160, 140, 2), (330, 150, 2)]:
        d.ellipse((hx + sx - sr, hy + sy - sr, hx + sx + sr, hy + sy + sr),
                  fill=(255, 255, 255))
    # ground + buildings
    gy = hy + hh - 52
    d.rectangle((hx, gy, hx + hw, hy + hh), fill=(20, 18, 22))
    for bx, bw, bh in [(30, 60, 40), (110, 44, 62), (180, 70, 34),
                       (380, 44, 48), (430, 36, 30)]:
        d.rectangle((hx + bx, gy - bh, hx + bx + bw, gy), fill=(38, 36, 44))
    draw_radar(d, hx + 330, gy - 78, 46, (200, 205, 215))
    draw_drone(d, hx + 150, hy + 120, 62, (15, 15, 18))
    draw_drone(d, hx + 430, hy + 80, 40, (15, 15, 18))
    starburst(d, hx + 330, gy - 92, 46, 20, 10, (255, 190, 40))
    starburst(d, hx + 330, gy - 92, 24, 10, 10, (255, 240, 160))
    d.rectangle((hx, hy, hx + hw - 1, hy + hh - 1), outline=INK, width=3)
    # KUWAIT chip
    chip = "KUWAIT"
    f_chip = font(FONTB, 24)
    cw = d.textlength(chip, font=f_chip) + 28
    d.rectangle((hx + 12, hy + 12, hx + 12 + cw, hy + 48), fill=RED)
    d.text((hx + 26, hy + 17), chip, font=f_chip, fill=(255, 255, 255))

    # hero text (right of illustration)
    tx = 506
    f_kick2 = font(FONTB, 24)
    d.text((tx, 190), "MIDDLE EAST", font=f_kick2, fill=RED)
    f_head = font(FONTB, 40)
    head = wrap(d, "Drone strike kills two Italians in Kuwait", f_head, 1024 - tx - 20)
    y = 218
    y = text_block(d, tx, y, head, f_head, INK, 45)
    f_body = font(FONT, 24)
    body = wrap(d, "Drones blamed on Iran hit an air-defence site. "
                   "Two technicians died; Tehran denies a role.",
                f_body, 1024 - tx - 20)
    y += 4
    text_block(d, tx, y, body, f_body, (60, 60, 60), 29)

    # ---- story grid --------------------------------------------------
    stories = [
        ("CONGO", "Ebola passes 12,000 cases",
         "Nearly 6,000 dead; the fastest outbreak on record.",
         icon_virus, (150, 30, 30)),
        ("BRUSSELS", "EU budget summit ends with no deal",
         "Deadlocked over the \u20ac1.6 trillion 2028\u201334 budget; talks in Dec.",
         icon_eu_stars, BLUE),
        ("NEW YORK", "Macy's parade postponed by storm",
         "Thanksgiving parade moved to Saturday \u2014 a first in 100 years.",
         icon_balloon, (90, 140, 190)),
        ("GAZA", "Israeli strike kills Hamas minister",
         "Deputy minister Khaled Abu Nada killed in Deir al-Balah.",
         icon_blast, (90, 90, 90)),
        ("SAUDI ARABIA", "Houthis hit Red Sea port",
         "Attack on Jazan port; a worker killed at the refinery.",
         icon_flame, TEAL),
        ("ALSO TODAY", "Serbia sets vote; Mumbai remembers",
         "Serbia sets a vote for 27 Dec; Mumbai marks 26/11.",
         icon_news, (110, 110, 110)),
    ]
    gx, gy0, cw_cell, ch_cell, gap = 16, 464, 488, 156, 12
    f_tag = font(FONTB, 20)
    f_h2 = font(FONTB, 26)
    f_sub = font(FONT, 20)
    for i, (tag, head, sub, icon, bg) in enumerate(stories):
        cx = gx + (i % 2) * (cw_cell + gap)
        cy = gy0 + (i // 2) * (ch_cell + gap)
        d.rectangle((cx, cy, cx + cw_cell, cy + ch_cell), fill=(255, 255, 255),
                    outline=(190, 185, 170), width=2)
        d.rectangle((cx, cy, cx + 6, cy + ch_cell), fill=RED)
        icon(d, cx + 18, cy + 24, 100, bg)
        tx2 = cx + 134
        d.text((tx2, cy + 12), tag, font=f_tag, fill=RED)
        lines = wrap(d, head, f_h2, cw_cell - 152)
        y = text_block(d, tx2, cy + 38, lines[:2], f_h2, INK, 29)
        sub_lines = wrap(d, sub, f_sub, cw_cell - 152)
        text_block(d, tx2, y + 4, sub_lines[:2], f_sub, (70, 70, 70), 24)

    # ---- footer ------------------------------------------------------
    d.rectangle((0, 960, W, H), fill=NAVY_DARK)
    f_foot = font(FONT, 22)
    foot = ("Sources: Reuters  •  AP  •  BBC  •  CNN  •  UN News"
            "   —   Drawn summary, no photos")
    d.text((20, 982), foot, font=f_foot, fill=(210, 215, 225))

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
