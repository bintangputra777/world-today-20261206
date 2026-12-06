#!/usr/bin/env python3
"""Render the 6 December 2026 edition of "The World Today".

Draws a 1024x1024 newspaper front page summing up the world news of
Sunday 6 December 2026 and writes it to assets/entry.png. The drawing
is fully deterministic: same code, same bytes, every run.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "entry.png"

W = H = 1024
MARGIN = 40
ROW_TOP = 204
ROW_H = 140
ROW_GAP = 8

PAPER = (247, 243, 234)
INK = (20, 24, 31)
MUTED = (92, 98, 110)
CARD = (255, 253, 248)
RED = (200, 16, 46)
NAVY = (27, 42, 74)
GOLD = (201, 162, 39)
TEAL = (14, 116, 110)
RUST = (176, 84, 32)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_width):
    """Shrink the font until the text fits on one line."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 1
    return font(path, size)


def wrap(draw, text, f, max_width, max_lines=2):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=f) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def icon_star(d, cx, cy, r, color):
    import math

    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)


def icon_mountain(d, cx, cy, r, color):
    d.polygon(
        [(cx - r, cy + r * 0.7), (cx - r * 0.25, cy - r * 0.55),
         (cx + r * 0.2, cy + r * 0.1), (cx + r * 0.55, cy - r * 0.8),
         (cx + r, cy + r * 0.7)],
        fill=color,
    )
    d.ellipse([cx + r * 0.42, cy - r * 0.95, cx + r * 0.68, cy - r * 0.69],
              fill=GOLD)


def icon_flame(d, cx, cy, r, color):
    d.polygon(
        [(cx, cy - r), (cx + r * 0.55, cy + r * 0.1), (cx + r * 0.35, cy + r * 0.75),
         (cx - r * 0.35, cy + r * 0.75), (cx - r * 0.55, cy + r * 0.1)],
        fill=color,
    )
    d.polygon(
        [(cx, cy - r * 0.25), (cx + r * 0.25, cy + r * 0.35),
         (cx - r * 0.25, cy + r * 0.35)],
        fill=GOLD,
    )
    d.line([cx - r, cy + r * 0.95, cx + r, cy + r * 0.95], fill=NAVY, width=4)


def icon_missile(d, cx, cy, r, color):
    d.polygon(
        [(cx + r * 0.75, cy - r * 0.75), (cx + r * 0.35, cy - r * 0.15),
         (cx - r * 0.35, cy + r * 0.55), (cx - r * 0.55, cy + r * 0.35)],
        fill=color,
    )
    d.polygon(
        [(cx - r * 0.35, cy + r * 0.55), (cx - r * 0.85, cy + r * 0.95),
         (cx - r * 0.1, cy + r * 0.85)],
        fill=GOLD,
    )
    d.ellipse([cx + r * 0.15, cy - r * 0.45, cx + r * 0.45, cy - r * 0.15],
              fill=CARD)


def icon_shield(d, cx, cy, r, color):
    d.polygon(
        [(cx - r * 0.7, cy - r * 0.7), (cx + r * 0.7, cy - r * 0.7),
         (cx + r * 0.7, cy + r * 0.1), (cx, cy + r * 0.9),
         (cx - r * 0.7, cy + r * 0.1)],
        fill=color,
    )
    d.line([cx - r * 0.35, cy - r * 0.05, cx - r * 0.05, cy + r * 0.3,
            cx + r * 0.4, cy - r * 0.35], fill=CARD, width=5)


STORIES = [
    {
        "region": "UNITED STATES · TEXAS",
        "source": "BBC · 6 DEC",
        "headline": "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
        "summary": "Nidal Hasan, who killed 13 people at the Texas base in 2009, was put to death at Fort Hood — the first U.S. military execution since 1961.",
        "stat": "1961",
        "stat_label": "first US military\nexecution since",
        "color": NAVY,
        "icon": icon_star,
    },
    {
        "region": "PAKISTAN · BALOCHISTAN",
        "source": "SCMP · 6 DEC",
        "headline": "PAKISTAN MINE SIEGE ENDS: 8 HOSTAGES DEAD",
        "summary": "Security forces killed all seven gunmen at Barrick's Reko Diq copper-gold camp; the dead include an Australian and two South Africans.",
        "stat": "8",
        "stat_label": "hostages killed,\nincl. 3 foreigners",
        "color": RUST,
        "icon": icon_mountain,
    },
    {
        "region": "STRAIT OF HORMUZ",
        "source": "UKMTO · 6 DEC",
        "headline": "FIVE TANKERS ABLAZE IN STRAIT OF HORMUZ",
        "summary": "Explosions set five oil tankers on fire during transfers near Fujairah; Iran says they broke its blockade, UKMTO reports three ships hit.",
        "stat": "5",
        "stat_label": "tankers on fire;\n3 ships hit",
        "color": RED,
        "icon": icon_flame,
    },
    {
        "region": "YEMEN · SAUDI ARABIA",
        "source": "COALITION · 6 DEC",
        "headline": "SAUDI COALITION HITS HOUTHI MISSILE SITES",
        "summary": "Riyadh's coalition struck two ballistic-missile launchers in Sanaa and Dhamar in a “decisive response”; the Houthis threatened Riyadh.",
        "stat": "2",
        "stat_label": "launchers struck\nin Yemen",
        "color": TEAL,
        "icon": icon_missile,
    },
    {
        "region": "UKRAINE · BRITAIN",
        "source": "MI6 · 6 DEC",
        "headline": "MI6: 600,000 RUSSIAN TROOPS KILLED IN UKRAINE",
        "summary": "Britain's foreign intelligence chief put Russia's death toll in Ukraine above 600,000, nearly five years after the full-scale invasion.",
        "stat": "600k+",
        "stat_label": "Russian troops\nkilled, MI6 says",
        "color": (90, 60, 140),
        "icon": icon_shield,
    },
]

BRIEFS = [
    "GAZA STORMS HIT 220,000+ DISPLACED · 103,630 TENTS DAMAGED",
    "BEIRUT: 80+ SECURITY INJURED IN HEZBOLLAH PROTESTS · CHINA TUNNEL FIRE KILLS 26",
    "GREECE TAX PORTAL DOWN AFTER CYBERATTACK · OPENAI & ANTHROPIC FLAG CRYPTO FLAWS",
    "MACHADO CONVOY ATTACKED IN VENEZUELA · ISRAELI RAID KILLS TEEN IN BEIT FAJJAR",
]


def masthead(d):
    title = "THE WORLD TODAY"
    f = fit(d, title, SERIF_B, 74, W - 2 * MARGIN)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 30), title, font=f, fill=INK)
    d.rectangle([MARGIN, 116, W - MARGIN, 121], fill=RED)
    date_line = "SUNDAY · 6 DECEMBER 2026"
    f2 = font(SANS_B, 25)
    dw = d.textlength(date_line, font=f2)
    d.text(((W - dw) / 2, 128), date_line, font=f2, fill=NAVY)
    tag = "The world's news in one image"
    f3 = font(SERIF, 19)
    gw = d.textlength(tag, font=f3)
    d.text(((W - gw) / 2, 158), tag, font=f3, fill=MUTED)


def footer(d):
    d.rectangle([MARGIN, 946, W - MARGIN, 949], fill=INK)
    left_txt = "THE WORLD TODAY — SUNDAY 6 DECEMBER 2026"
    f = font(SANS_B, 14)
    d.text((MARGIN, 955), left_txt, font=f, fill=INK)
    right_txt = "Sources: BBC · SCMP · UKMTO · tafs.uz · SimpleLife"
    f2 = font(SANS, 13)
    rw = d.textlength(right_txt, font=f2)
    d.text((W - MARGIN - rw, 956), right_txt, font=f2, fill=MUTED)
    brief_f = fit(d, "ALSO TODAY — " + BRIEFS[0], SANS_B, 11, W - 2 * MARGIN)
    d.text((MARGIN, 972), "ALSO TODAY — " + BRIEFS[0], font=brief_f, fill=RED)
    for i, line in enumerate(BRIEFS[1:]):
        fl = fit(d, line, SANS, 11, W - 2 * MARGIN)
        d.text((MARGIN, 986 + i * 13), line, font=fl, fill=(52, 58, 68))


def story_row(d, idx, story, top):
    left, right = MARGIN, W - MARGIN
    d.rounded_rectangle([left, top, right, top + ROW_H], radius=10,
                        fill=CARD, outline=(216, 208, 192), width=2)
    d.rounded_rectangle([left, top, left + 12, top + ROW_H], radius=6,
                        fill=story["color"])
    d.rectangle([left + 6, top, left + 12, top + ROW_H], fill=story["color"])

    # number + icon column
    num_f = font(SERIF_B, 34)
    d.text((left + 26, top + 14), str(idx + 1), font=num_f, fill=story["color"])
    story["icon"](d, left + 42, top + 96, 26, story["color"])

    text_x = left + 92
    stat_w = 150
    text_w = right - stat_w - text_x - 18

    region_f = font(SANS_B, 15)
    d.text((text_x, top + 14), story["region"], font=region_f,
           fill=story["color"])
    src_f = font(SANS, 13)
    sw = d.textlength(story["source"], font=src_f)
    d.text((text_x + text_w - sw, top + 15), story["source"], font=src_f,
           fill=MUTED)

    head_f = fit(d, story["headline"], SANS_B, 30, text_w - 8)
    d.text((text_x, top + 36), story["headline"], font=head_f, fill=INK)

    sum_f = font(SERIF, 19)
    lines = wrap(d, story["summary"], sum_f, text_w, max_lines=2)
    for i, line in enumerate(lines):
        d.text((text_x, top + 76 + i * 25), line, font=sum_f, fill=(52, 58, 68))

    # stat chip
    chip_x = right - stat_w - 12
    d.rounded_rectangle([chip_x, top + 16, right - 12, top + ROW_H - 16],
                        radius=8, fill=story["color"])
    stat_f = fit(d, story["stat"], SERIF_B, 40, stat_w - 20)
    stw = d.textlength(story["stat"], font=stat_f)
    d.text((chip_x + (stat_w - stw) / 2, top + 24), story["stat"],
           font=stat_f, fill=CARD)
    lab_f = font(SANS, 12)
    ly = top + 72
    for line in story["stat_label"].split("\n"):
        lw = d.textlength(line, font=lab_f)
        d.text((chip_x + (stat_w - lw) / 2, ly), line, font=lab_f,
               fill=(235, 230, 218))
        ly += 15


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    for i, story in enumerate(STORIES):
        story_row(d, i, story, ROW_TOP + i * (ROW_H + ROW_GAP))
    footer(d)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, format="PNG", optimize=False)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
