#!/usr/bin/env python3
"""Render the 28 November 2026 world-news poster (1024x1024).

Own design: newspaper front page. Masthead, one lead story, then a
two-column grid for the remaining five stories, the last spanning the
full width. Run: python3 render.py  ->  writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (24, 24, 24)
RED = (168, 35, 26)
GREY = (104, 97, 88)
RULE = (24, 24, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def tracked(draw, cx, y, text, fnt, fill, spacing=4):
    """Draw text centred on cx with extra letter spacing."""
    total = sum(draw.textlength(ch, font=fnt) + spacing for ch in text) - spacing
    x = cx - total / 2
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return total


def block(draw, x, y, width, kicker, headline, deck,
          head_font, deck_font, head_size_lines=2):
    """One story cell: red kicker, bold headline, grey deck. Returns bottom y."""
    kicker_f = font(SANS_B, 19)
    draw.text((x, y), kicker, font=kicker_f, fill=RED)
    y += 30
    lines = wrap(draw, headline, head_font, width)[:head_size_lines]
    for line in lines:
        draw.text((x, y), line, font=head_font, fill=INK)
        y += 34
    if deck:
        for line in wrap(draw, deck, deck_font, width)[:2]:
            draw.text((x, y), line, font=deck_font, fill=GREY)
            y += 23
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Double frame.
    d.rectangle([18, 18, W - 19, H - 19], outline=RULE, width=3)
    d.rectangle([28, 28, W - 29, H - 29], outline=RULE, width=1)

    # Masthead.
    mast = font(SERIF_B, 108)
    d.text((W / 2, 46), "THE WORLD", font=mast, fill=INK, anchor="ma")
    d.line([48, 178, W - 48, 178], fill=RULE, width=2)
    tracked(d, W / 2, 192, "SATURDAY, 28 NOVEMBER 2026", font(SANS_B, 27), INK)
    d.line([48, 234, W - 48, 234], fill=RULE, width=2)

    # Lead story, full width.
    y = 254
    d.text((48, y), "KUNAR, AFGHANISTAN", font=font(SANS_B, 22), fill=RED)
    y += 34
    lead_head = font(SERIF_B, 45)
    for line in wrap(d, "Blast beside a middle school kills students, "
                        "injures nearly 100", lead_head, W - 96):
        d.text((48, y), line, font=lead_head, fill=INK)
        y += 54
    lead_deck = font(SANS, 21)
    for line in wrap(d, "The explosion outside the school in Kunar province "
                        "leaves students dead and almost a hundred people "
                        "hurt, as rescue teams search the wreckage.",
                     lead_deck, W - 96):
        d.text((48, y), line, font=lead_deck, fill=GREY)
        y += 28
    d.line([48, 492, W - 48, 492], fill=RULE, width=2)

    # Five remaining stories in a grid.
    col_w = 440
    left, right = 48, 536
    head_f = font(SERIF_B, 26)
    deck_f = font(SANS, 17)

    block(d, left, 512, col_w, "UKRAINE",
          "Russia claims record 1,246 drones downed overnight",
          "Kyiv proposes a ceasefire in the Black Sea.", head_f, deck_f)
    block(d, right, 512, col_w, "RIYADH",
          "Saudi defences stop Houthi missile aimed at Riyadh",
          "The third weapon fired at the kingdom in 72 hours.",
          head_f, deck_f)
    d.line([48, 660, W - 48, 660], fill=(180, 172, 158), width=1)

    block(d, left, 680, col_w, "GAZA CITY",
          "Israeli strike kills two aid workers outside a clinic",
          "The dead were Médecins Sans Frontières staff.",
          head_f, deck_f)
    block(d, right, 680, col_w, "VICTORIA, AUSTRALIA",
          "Conservatives sweep Victoria, ending 12 years of Labor",
          "Jess Wilson set to become premier.",
          head_f, deck_f)
    d.line([48, 816, W - 48, 816], fill=(180, 172, 158), width=1)

    # Last story spans the full width.
    block(d, 48, 836, W - 96, "TAIWAN",
          "Taiwan votes as China sends 33 warplanes",
          "Local elections and a nuclear-power referendum held the same day.",
          head_f, deck_f)

    # Footer.
    d.line([48, 952, W - 48, 952], fill=RULE, width=1)
    tracked(d, W / 2, 966, "SIX STORIES  •  ONE DAY  •  28 NOVEMBER 2026",
            font(SANS, 17), GREY, spacing=3)

    img.save(OUT)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
