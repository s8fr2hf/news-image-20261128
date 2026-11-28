#!/usr/bin/env python3
"""Draw a one-page newspaper front page: 28 November 2026 world news.

All artwork is drawn with Pillow primitives only; no external images.
Six stories, each verified in the 28 November 2026 news cycle
(BBC, Reuters, AP, AFP and others, 28 Nov 2026).
Output: entry.png, 1024 x 1024, next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RULE = (120, 110, 95)
ACCENT = (146, 32, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured in pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, w, head, body, art, art_w=132):
    """One story cell: small illustration on the left, headline + body right."""
    f_head = font(SANS_B, 23)
    f_body = font(SANS, 17)
    draw.rectangle([x, y, x + art_w, y + art_w], outline=RULE, width=2,
                   fill=(255, 255, 255))
    art(draw, x + 6, y + 6, art_w - 12)
    tx = x + art_w + 14
    tw = w - art_w - 14
    cy = y + 2
    for ln in wrap(draw, head, f_head, tw):
        draw.text((tx, cy), ln, font=f_head, fill=INK)
        cy += 27
    cy += 4
    for ln in wrap(draw, body, f_body, tw)[:4]:
        draw.text((tx, cy), ln, font=f_body, fill=(58, 54, 48))
        cy += 22
    return cy


def art_blast(d, x, y, s):
    """An explosion burst over a schoolhouse."""
    d.rectangle([x, y, x + s, y + s], fill=(40, 36, 34))
    # schoolhouse silhouette
    d.rectangle([x + s * 0.14, y + s * 0.58, x + s * 0.86, y + s * 0.92],
                fill=(120, 110, 95))
    d.polygon([(x + s * 0.08, y + s * 0.60), (x + s * 0.50, y + s * 0.40),
               (x + s * 0.92, y + s * 0.60)], fill=(80, 72, 62))
    d.rectangle([x + s * 0.44, y + s * 0.74, x + s * 0.56, y + s * 0.92],
                fill=(40, 36, 34))
    d.rectangle([x + s * 0.22, y + s * 0.66, x + s * 0.34, y + s * 0.78],
                fill=(255, 230, 150))
    d.rectangle([x + s * 0.66, y + s * 0.66, x + s * 0.78, y + s * 0.78],
                fill=(255, 230, 150))
    # explosion starburst above the roof
    cx, cy = x + s * 0.50, y + s * 0.24
    import math
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5)
        r = s * (0.22 if i % 2 == 0 else 0.09)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(255, 180, 60))
    d.ellipse([cx - s * 0.07, cy - s * 0.07, cx + s * 0.07, cy + s * 0.07],
              fill=(255, 220, 120))
    # smoke puffs
    for sx, sy, sr in [(0.18, 0.30, 0.07), (0.82, 0.28, 0.06), (0.78, 0.12, 0.05)]:
        d.ellipse([x + s * (sx - sr), y + s * (sy - sr),
                   x + s * (sx + sr), y + s * (sy + sr)], fill=(150, 140, 130))


def art_drones(d, x, y, s):
    """A swarm of drones in a night sky over a city."""
    d.rectangle([x, y, x + s, y + s], fill=(18, 28, 52))
    # stars
    for sx, sy in [(0.12, 0.12), (0.30, 0.08), (0.68, 0.10), (0.88, 0.18),
                   (0.22, 0.30), (0.80, 0.34)]:
        d.ellipse([x + s * sx - 2, y + s * sy - 2, x + s * sx + 2, y + s * sy + 2],
                  fill=(255, 255, 255))
    # city skyline
    for bx, bw, bh in [(0.04, 0.16, 0.30), (0.24, 0.14, 0.44), (0.42, 0.18, 0.34),
                       (0.64, 0.14, 0.50), (0.82, 0.14, 0.28)]:
        d.rectangle([x + s * bx, y + s * (1 - bh), x + s * (bx + bw), y + s],
                    fill=(52, 64, 92))
    # drones: small quadcopters with glowing rotors
    for dx, dy, dr in [(0.30, 0.28, 0.055), (0.55, 0.18, 0.07), (0.76, 0.30, 0.05),
                       (0.45, 0.42, 0.045)]:
        cx, cy = x + s * dx, y + s * dy
        d.ellipse([cx - s * dr, cy - s * dr * 0.6, cx + s * dr, cy + s * dr * 0.6],
                  fill=(220, 220, 220))
        d.line([cx - s * dr * 1.8, cy, cx + s * dr * 1.8, cy],
               fill=(255, 220, 90), width=3)


def art_missile(d, x, y, s):
    """A missile arcing over a desert skyline, met by an interceptor."""
    d.rectangle([x, y, x + s, y + s], fill=(214, 196, 160))
    # sun
    d.ellipse([x + s * 0.70, y + s * 0.08, x + s * 0.90, y + s * 0.28],
              fill=(255, 200, 90))
    # desert skyline
    d.rectangle([x, y + s * 0.82, x + s, y + s], fill=(170, 140, 100))
    for bx, bw, bh in [(0.06, 0.12, 0.22), (0.22, 0.10, 0.34), (0.36, 0.14, 0.18)]:
        d.rectangle([x + s * bx, y + s * (0.82 - bh), x + s * (bx + bw), y + s * 0.82],
                    fill=(140, 112, 78))
    # missile arc
    d.arc([x + s * 0.05, y + s * 0.05, x + s * 0.85, y + s * 0.85],
          start=200, end=330, fill=(146, 32, 24), width=4)
    mx, my = x + s * 0.52, y + s * 0.16
    d.polygon([(mx, my - s * 0.06), (mx - s * 0.04, my + s * 0.05),
               (mx + s * 0.04, my + s * 0.05)], fill=(60, 60, 60))
    # interceptor burst
    ix, iy = x + s * 0.62, y + s * 0.34
    d.ellipse([ix - s * 0.06, iy - s * 0.06, ix + s * 0.06, iy + s * 0.06],
              fill=(255, 220, 120))
    d.line([ix - s * 0.10, iy, ix + s * 0.10, iy], fill=(255, 220, 120), width=3)
    d.line([ix, iy - s * 0.10, ix, iy + s * 0.10], fill=(255, 220, 120), width=3)


def art_medic(d, x, y, s):
    """A white medical cross on a green field, with a clinic tent."""
    d.rectangle([x, y, x + s, y + s], fill=(210, 228, 210))
    # clinic tent
    d.polygon([(x + s * 0.10, y + s * 0.88), (x + s * 0.50, y + s * 0.52),
               (x + s * 0.90, y + s * 0.88)], fill=(240, 240, 235),
              outline=(90, 110, 90), width=2)
    d.rectangle([x + s * 0.42, y + s * 0.70, x + s * 0.58, y + s * 0.88],
                fill=(90, 110, 90))
    # medical cross in a circle
    cx, cy = x + s * 0.50, y + s * 0.30
    d.ellipse([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22],
              fill=(255, 255, 255), outline=(146, 32, 24), width=3)
    d.rectangle([cx - s * 0.045, cy - s * 0.14, cx + s * 0.045, cy + s * 0.14],
                fill=(146, 32, 24))
    d.rectangle([cx - s * 0.14, cy - s * 0.045, cx + s * 0.14, cy + s * 0.045],
                fill=(146, 32, 24))


def art_ballot(d, x, y, s):
    """A ballot box with a rising sun: an election result."""
    d.rectangle([x, y, x + s, y + s], fill=(226, 232, 240))
    # rising sun
    cx, cy = x + s * 0.50, y + s * 0.30
    d.ellipse([cx - s * 0.16, cy - s * 0.16, cx + s * 0.16, cy + s * 0.16],
              fill=(255, 190, 60))
    import math
    for i in range(8):
        a = math.radians(i * 45 - 90)
        x0 = cx + s * 0.20 * math.cos(a)
        y0 = cy + s * 0.20 * math.sin(a)
        x1 = cx + s * 0.27 * math.cos(a)
        y1 = cy + s * 0.27 * math.sin(a)
        d.line([x0, y0, x1, y1], fill=(255, 190, 60), width=4)
    # ballot box
    d.rectangle([x + s * 0.22, y + s * 0.58, x + s * 0.78, y + s * 0.92],
                fill=(40, 70, 130), outline=(20, 40, 80), width=2)
    d.rectangle([x + s * 0.18, y + s * 0.52, x + s * 0.82, y + s * 0.60],
                fill=(20, 40, 80))
    d.rectangle([x + s * 0.44, y + s * 0.54, x + s * 0.56, y + s * 0.58],
                fill=(255, 255, 255))
    # ballot slip going in, with a tick
    d.polygon([(x + s * 0.38, y + s * 0.46), (x + s * 0.58, y + s * 0.34),
               (x + s * 0.64, y + s * 0.44), (x + s * 0.46, y + s * 0.56)],
              fill=(255, 255, 255), outline=(120, 120, 120))
    d.line([x + s * 0.46, y + s * 0.46, x + s * 0.51, y + s * 0.50,
            x + s * 0.60, y + s * 0.40], fill=(40, 140, 60), width=3)


def art_atom(d, x, y, s):
    """An atom: nuclear energy at the ballot box."""
    d.rectangle([x, y, x + s, y + s], fill=(232, 238, 244))
    cx, cy = x + s * 0.50, y + s * 0.50
    import math
    for ang in (0, 60, 120):
        a = math.radians(ang)
        # each orbit is the ellipse rotated by a, drawn as a polyline
        pts = []
        for t in range(0, 360, 6):
            th = math.radians(t)
            ex = s * 0.34 * math.cos(th)
            ey = s * 0.14 * math.sin(th)
            rx = ex * math.cos(a) - ey * math.sin(a)
            ry = ex * math.sin(a) + ey * math.cos(a)
            pts.append((cx + rx, cy + ry))
        d.line(pts + [pts[0]], fill=(40, 90, 160), width=3)
    # nucleus
    d.ellipse([cx - s * 0.08, cy - s * 0.08, cx + s * 0.08, cy + s * 0.08],
              fill=(146, 32, 24))
    # orbiting electrons
    for ex, ey in [(0.34, 0.0), (-0.17, 0.29), (-0.17, -0.29)]:
        d.ellipse([cx + s * ex - 5, cy + s * ey - 5,
                   cx + s * ex + 5, cy + s * ey + 5], fill=(40, 90, 160))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    f_title = font(SERIF_B, 82)
    title = "THE WORLD"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 18), title, font=f_title, fill=INK)
    d.line([MARGIN, 116, W - MARGIN, 116], fill=RULE, width=3)
    f_date = font(SANS_B, 25)
    date = "SATURDAY, 28 NOVEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 128), date, font=f_date, fill=ACCENT)
    d.line([MARGIN, 168, W - MARGIN, 168], fill=RULE, width=2)

    # Lead story: full width, illustration on the right
    ly = 186
    f_lead_head = font(SANS_B, 33)
    f_lead_body = font(SANS, 20)
    lead_head = "Blast beside Afghan school kills students"
    lead_body = ("An explosion at a depot storing mining explosives beside a middle "
                 "school in Kunar killed students and injured nearly 100 people, "
                 "officials said on Saturday morning.")
    tx, tw2 = MARGIN, 600
    cy = ly
    for ln in wrap(d, lead_head, f_lead_head, tw2):
        d.text((tx, cy), ln, font=f_lead_head, fill=INK)
        cy += 40
    cy += 6
    for ln in wrap(d, lead_body, f_lead_body, tw2):
        d.text((tx, cy), ln, font=f_lead_body, fill=(58, 54, 48))
        cy += 27
    ix, iy, iw = 668, ly, 320
    d.rectangle([ix, iy, ix + iw, iy + 176], outline=RULE, width=2, fill=(255, 255, 255))
    # centre the 164px illustration in the 320px box
    art_blast(d, ix + (iw - 164) // 2, iy + 6, 164)
    d.line([MARGIN, 388, W - MARGIN, 388], fill=RULE, width=2)

    # Five remaining stories: 2 columns x 2 rows, then one wide row
    stories = [
        ("Russia says it downed 1,246 drones overnight",
         "Moscow claimed a record night of drone interceptions, including "
         "hundreds headed for the capital. Kyiv proposed a Black Sea ceasefire.",
         art_drones),
        ("Houthi missile over Riyadh intercepted",
         "Saudi air defences destroyed a Houthi cruise missile aimed at the "
         "capital, the third weapon fired at the kingdom in 72 hours.",
         art_missile),
        ("Two aid workers killed in strike on Gaza clinic",
         "An Israeli strike killed two Medecins Sans Frontieres staff outside "
         "a Gaza City clinic, the charity said; Israel called them militants.",
         art_medic),
        ("Conservatives sweep Victoria after 12 years",
         "Australia's Liberals won a landslide in Victoria's state election, "
         "ending 12 years of Labor rule. Jess Wilson will become premier.",
         art_ballot),
        ("Taiwan votes as China sends warplanes",
         "Taiwan held local elections and a referendum on restarting nuclear "
         "power, as China sent 33 warplanes and eight warships around the island.",
         art_atom),
    ]
    col_w = (W - 2 * MARGIN - 24) // 2
    row_y = [408, 592]
    for i, (head, body, art) in enumerate(stories[:4]):
        x = MARGIN + (i % 2) * (col_w + 24)
        y = row_y[i // 2]
        draw_story(d, x, y, col_w, head, body, art)
    # wide final row
    draw_story(d, MARGIN, 776, W - 2 * MARGIN, *stories[4], art_w=132)

    d.line([MARGIN, 952, W - MARGIN, 952], fill=RULE, width=2)
    f_foot = font(SANS, 17)
    foot = "THE WORLD  ·  One day, six stories, one image."
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 964), foot, font=f_foot, fill=(90, 84, 76))

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
