#!/usr/bin/env python3
"""Draw the December 4, 2026 front page: THE WORLD TODAY.

Renders a 1024x1024 newspaper front page with Pillow and the bundled
DejaVu fonts only. No network access, no downloaded images, no external
assets. Run it, then check the result with ``main.py``.

Layout, top to bottom: masthead, lead story (Kyiv), two-column middle
(Gulf / Gaza-Dhaka), three-column short stories (India / markets /
climate), an IN BRIEF strip, and a footer line.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
INK = (17, 17, 17)
PAPER = (247, 243, 232)
ACCENT = (139, 26, 26)
MUTED = (90, 84, 72)
RULE = (60, 56, 48)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)         # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)     # noqa: E731


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, width: int) -> list[str]:
    """Greedy word wrap measured with the real font."""
    lines: list[str] = []
    for raw in text.split("\n"):
        words = raw.split()
        cur = ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def para(draw, x, y, width, text, fnt, leading, colour=INK):
    """Draw a wrapped paragraph; return the y below it."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=colour)
        y += leading
    return y


def headline(draw, x, y, width, text, fnt, leading, colour=INK):
    return para(draw, x, y, width, text, fnt, leading, colour)


def hrule(draw, x0, x1, y, weight=1):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=weight)


def kicker(draw, x, y, text, fnt=SANS_B(13)):
    draw.text((x, y), text, font=fnt, fill=ACCENT)
    return y + 20


def story_head(draw, x, y, width, title, fnt, leading=26):
    return headline(draw, x, y, width, title, fnt, leading)


def build() -> Image.Image:
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    d = ImageDraw.Draw(img)
    left, right = MARGIN, PAGE - MARGIN
    width = right - left

    # ---- Masthead -----------------------------------------------------
    y = 26
    d.text((left, y), "FRIDAY, DECEMBER 4, 2026", font=SANS_B(14), fill=INK)
    tag = "ONE PAGE  •  WORLD NEWS"
    d.text((right - d.textlength(tag, font=SANS_B(14)), y), tag,
           font=SANS_B(14), fill=INK)
    y = 48
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=SERIF_B(60))
    d.text(((PAGE - tw) / 2, y), title, font=SERIF_B(60), fill=INK)
    y = 118
    sub = "The day's world news, summed up in one page"
    sw = d.textlength(sub, font=SERIF(16))
    d.text(((PAGE - sw) / 2, y), sub, font=SERIF(16), fill=MUTED)
    y = 144
    hrule(d, left, right, y, 3)
    hrule(d, left, right, y + 5, 1)

    # ---- Lead story: Kyiv ---------------------------------------------
    y = 162
    y = kicker(d, left, y, "KYIV UNDER FIRE  —  LEAD STORY")
    y = headline(d, left, y, width,
                 "Third Day of Strikes Hits Kyiv Mall; Four Killed",
                 SERIF_B(34), 42)
    y += 4
    y = para(d, left, y, width,
             "A Russian strike tore through the roof of the Oasis shopping "
             "centre in Obolon on Thursday morning, minutes after an "
             "air-raid alert was lifted. Thirty-one people were wounded "
             "across the capital.",
             SANS(17), 21)
    y = para(d, left, y + 2, width,
             "A day earlier, strikes near the National Opera killed ten and "
             "damaged the German Embassy. Berlin summoned Moscow's "
             "ambassador and promised more air defences; EU ministers "
             "moved toward tougher visa curbs on Russian nationals.",
             SANS_B(15), 19)
    y += 6
    hrule(d, left, right, y, 2)

    # ---- Middle: two columns ------------------------------------------
    y += 10
    col_w = (width - 28) // 2
    mid = left + col_w + 28
    top_mid = y

    # Left column: the Gulf
    cy = kicker(d, left, top_mid, "THE GULF")
    cy = story_head(d, left, cy, col_w,
                    "Tanker Burns After Mine Blast in Hormuz", SANS_B(20))
    cy = para(d, left, cy + 2, col_w,
              "A third oil tanker caught fire after hitting a sea mine "
              "while leaving the Strait of Hormuz, Iran said. The US cut a "
              "Pakistani bank's UAE branches off from dollars over alleged "
              "Iran sanctions evasion.", SANS(15), 19)
    cy += 8
    cy = story_head(d, left, cy, col_w,
                    "Missile Over Riyadh Intercepted", SANS_B(20))
    cy = para(d, left, cy + 2, col_w,
              "A Houthi cruise missile aimed at Riyadh was shot down; "
              "falling debris struck an office tower in the Olaya district "
              "and injured four people.", SANS(15), 19)
    left_end = cy

    # Right column: Gaza and Dhaka
    cy = kicker(d, mid, top_mid, "GAZA  •  DHAKA")
    cy = story_head(d, mid, cy, col_w,
                    "Storm Floods Thousands of Gaza Shelters", SANS_B(20))
    cy = para(d, mid, cy + 2, col_w,
              "Heavy rain and wind flooded shelters across Gaza, damaging "
              "or swamping more than 20,000 tents. An international "
              "stabilisation force could start deploying within 60 days.",
              SANS(15), 19)
    cy += 8
    cy = story_head(d, mid, cy, col_w,
                    "Hasina Puts Off Return to Dec. 31", SANS_B(20))
    cy = para(d, mid, cy + 2, col_w,
              "Ousted premier Sheikh Hasina dropped plans to fly home on "
              "Dec. 16, saying no flights were available, and now says she "
              "will return any day by Dec. 31. Dhaka says her execution "
              "would be broadcast live.",
              SANS(15), 19)
    right_end = cy

    y = max(left_end, right_end) + 8
    hrule(d, left, right, y, 2)

    # ---- Three short stories ------------------------------------------
    y += 10
    gap = 20
    cw3 = (width - 2 * gap) // 3
    x0, x1, x2 = left, left + cw3 + gap, left + 2 * (cw3 + gap)
    top3 = y

    cy = kicker(d, x0, top3, "INDIA")
    cy = story_head(d, x0, cy, cw3, "Parliament Passes Delimitation Package",
                    SANS_B(18), 23)
    cy = para(d, x0, cy + 2, cw3,
              "Both Houses passed the Constitution (132nd Amendment) Bill, "
              "the Delimitation Bill and the UT laws Bill. The Rajya Sabha "
              "voted 177-65 for 33% of seats reserved for women.",
              SANS(14), 18)
    end0 = cy

    cy = kicker(d, x1, top3, "MARKETS")
    cy = story_head(d, x1, cy, cw3, "Bitcoin's Worst Day Since 2022",
                    SANS_B(18), 23)
    cy = para(d, x1, cy + 2, cw3,
              "Bitcoin plunged as much as 14% to below $50,800, its lowest "
              "since September 2024, after US tech firms backed a call for "
              "quantum-resistant encryption.", SANS(14), 18)
    end1 = cy

    cy = kicker(d, x2, top3, "CLIMATE")
    cy = story_head(d, x2, cy, cw3, "Strongest El Nino on Record",
                    SANS_B(18), 23)
    cy = para(d, x2, cy + 2, cw3,
              "The WMO says the strongest El Nino since modern records "
              "began in 1950 will peak in December-January. November ran "
              "about 2.05C above pre-industrial levels, a monthly record.",
              SANS(14), 18)
    end2 = cy

    y = max(end0, end1, end2) + 8
    hrule(d, left, right, y, 2)

    # ---- In brief ------------------------------------------------------
    y += 8
    y = kicker(d, left, y, "IN BRIEF")
    briefs = [
        "NEPAL: 3,915 people missing in the August Trishuli-Bhotekoshi "
        "floods, including 213 Indians, are formally declared dead.",
        "WASHINGTON: The Senate unanimously passed the Epstein Files "
        "Transparency Act II (Dec. 2), sending it to President Trump.",
        "WASHINGTON: Nvidia chief Jensen Huang faced public questioning "
        "from the Senate Banking Committee over China.",
        "UNESCO recognises the Jerusalem bagel as Palestinian cultural "
        "heritage; Denmark and France will sign a nuclear-deterrence pact.",
        "The UAE quit the Sudan Quad; the UN seeks $2.8bn to fight hunger "
        "in the Horn of Africa.",
        "QUAKES: M5.5 in Corum, Turkey; M4.0 off Manhattan Beach, near "
        "Los Angeles.",
        "CHESS: Gukesh drew Game 8 in Geneva; Sindarov leads the world "
        "title match 5-3.",
        "39 Ukrainian drones entered Estonian airspace; Moscow demanded "
        "the release of a Channel One reporter held in the US.",
    ]
    half = (width - 28) // 2
    by = y
    left_items = briefs[0:4]
    right_items = briefs[4:8]
    ly = by
    for item in left_items:
        ly = para(d, left, ly, half, "•  " + item, SANS(13), 17)
        ly += 2
    ry = by
    for item in right_items:
        ry = para(d, mid, ry, half, "•  " + item, SANS(13), 17)
        ry += 2
    y = max(ly, ry) + 6

    # ---- Footer --------------------------------------------------------
    if y > 992:
        raise RuntimeError(f"page overflow: content ends at y={y}")
    hrule(d, left, right, y, 1)
    foot = "Compiled Friday, December 4, 2026, from wire reports  •  THE WORLD TODAY"
    fw = d.textlength(foot, font=SANS(12))
    d.text(((PAGE - fw) / 2, y + 8), foot, font=SANS(12), fill=MUTED)
    return img


def main() -> None:
    out = Path(__file__).resolve().parent / "entry.png"
    page = build()
    page.save(out, format="PNG", optimize=True)
    size = out.stat().st_size
    print(f"wrote {out} ({size} bytes, {page.size[0]}x{page.size[1]})")
    if size > 1024 * 1024:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB limit")


if __name__ == "__main__":
    main()
