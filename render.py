#!/usr/bin/env python3
"""Render the front page for Sunday 6 December 2026 as a 1024x1024 PNG.

Draws the whole page with Pillow (no network, no AI generation): crisp,
fully readable type, a clear lead story, five smaller stories each with a
small drawn scene, and an ALSO TODAY strip. Every story names its source
and the date 6 December 2026.

Stories (all first reported 6 December 2026 in Asia, or happening that day):
  1. Reko Diq mine hostage crisis, Balochistan (AP / The Times)
  2. Firing squad due at Fort Hood (USA Today / AP)
  3. Trump names Mike Waltz press secretary (USA Today / AP)
  4. MI6: 600,000 Russians dead in Ukraine; F-16 down near Hormuz (BBC / CENTCOM)
  5. Chess: Game 10 today in Geneva, Gukesh trails 3.5-5.5 (Chess.com / FIDE)
  6. Indonesia's $194bn investment pitch at the New Asia Forum, Bali
ALSO TODAY: China tunnel fire kills 26; Nvidia delays its 10-Q;
Mississippi braces for Sunday tornadoes; Ladakh poll results due.

Usage: python3 render.py [out.png]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)      # warm newsprint cream
INK = (26, 26, 26)
RED = (163, 22, 33)          # masthead accent
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
LIGHT = (232, 226, 212)      # panel tint
RULE = (180, 172, 156)

F = "/usr/share/fonts/truetype/noto/"
SERIF = F + "NotoSerif-Regular.ttf"
SERIF_B = F + "NotoSerif-Bold.ttf"
SERIF_I = F + "NotoSerif-Italic.ttf"
SANS = F + "NotoSans-Regular.ttf"
SANS_B = F + "NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    """Desert mine camp: sun, ridges, headframe, buildings."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.ellipse([x + w - 52, y + 10, x + w - 14, y + 48], fill=(214, 138, 58))
    d.polygon([(x, y + h * 0.55), (x + w * 0.35, y + h * 0.28),
               (x + w * 0.62, y + h * 0.55)], fill=(176, 138, 96))
    d.polygon([(x + w * 0.45, y + h * 0.6), (x + w * 0.8, y + h * 0.3),
               (x + w, y + h * 0.6)], fill=(158, 122, 84))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(196, 164, 120))
    # headframe (mine tower)
    bx, by = x + w * 0.16, y + h * 0.30
    d.polygon([(bx, by + h * 0.32), (bx + 26, by + h * 0.32),
               (bx + 18, by), (bx + 8, by)], fill=(74, 60, 44))
    d.line([(bx + 13, by), (bx + 13, by - 14)], fill=(74, 60, 44), width=3)
    d.line([(bx + 13, by - 14), (bx + 34, by - 14)], fill=(74, 60, 44), width=2)
    d.line([(bx + 34, by - 14), (bx + 34, by + 6)], fill=(74, 60, 44), width=2)
    # low buildings + fence
    d.rectangle([x + w * 0.52, y + h * 0.66, x + w * 0.88, y + h * 0.86],
                fill=(120, 96, 66))
    d.rectangle([x + w * 0.56, y + h * 0.70, x + w * 0.62, y + h * 0.78],
                fill=(247, 242, 231))
    d.rectangle([x + w * 0.72, y + h * 0.70, x + w * 0.78, y + h * 0.78],
                fill=(247, 242, 231))
    for i in range(9):
        fx = x + 6 + i * (w - 12) / 8
        d.line([(fx, y + h * 0.88), (fx, y + h - 4)], fill=(74, 60, 44), width=2)
    d.line([(x + 4, y + h * 0.90), (x + w - 4, y + h * 0.90)],
           fill=(74, 60, 44), width=2)


def scene_court(d, x, y, w, h):
    """Courthouse columns under a flag on a pole."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 224, 232))
    # flag on a pole at left
    d.line([(x + 14, y + 10), (x + 14, y + 44)], fill=(80, 80, 80), width=3)
    d.polygon([(x + 14, y + 10), (x + 48, y + 16), (x + 14, y + 24)],
              fill=(163, 22, 33))
    d.rectangle([x + 14, y + 16, x + 26, y + 20], fill=(247, 242, 231))
    d.rectangle([x + w * 0.18, y + h * 0.42, x + w * 0.82, y + h * 0.52],
                fill=(96, 96, 96))
    d.polygon([(x + w * 0.14, y + h * 0.42), (x + w * 0.5, y + h * 0.18),
               (x + w * 0.86, y + h * 0.42)], fill=(120, 120, 120))
    for i in range(4):
        cx = x + w * (0.26 + i * 0.16)
        d.rectangle([cx - 7, y + h * 0.52, cx + 7, y + h * 0.88],
                    fill=(232, 228, 218))
        d.rectangle([cx - 10, y + h * 0.50, cx + 10, y + h * 0.54],
                    fill=(232, 228, 218))
    d.rectangle([x + w * 0.14, y + h * 0.88, x + w * 0.86, y + h * 0.96],
                fill=(96, 96, 96))


def scene_whitehouse(d, x, y, w, h):
    """White House: central block, dome, wings."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 238))
    d.ellipse([x + w - 46, y + 10, x + w - 16, y + 40], fill=(240, 214, 120))
    d.rectangle([x + w * 0.08, y + h * 0.62, x + w * 0.92, y + h * 0.90],
                fill=(240, 236, 226))
    d.rectangle([x + w * 0.36, y + h * 0.34, x + w * 0.64, y + h * 0.62],
                fill=(240, 236, 226))
    d.pieslice([x + w * 0.40, y + h * 0.14, x + w * 0.60, y + h * 0.42],
               180, 360, fill=(210, 205, 190))
    d.rectangle([x + w * 0.48, y + h * 0.08, x + w * 0.52, y + h * 0.16],
                fill=(120, 116, 108))
    for i in range(3):
        cx = x + w * (0.42 + i * 0.08)
        d.rectangle([cx - 4, y + h * 0.40, cx + 4, y + h * 0.60],
                    fill=(200, 196, 186))
    d.rectangle([x + w * 0.16, y + h * 0.70, x + w * 0.22, y + h * 0.82],
                fill=(90, 96, 110))
    d.rectangle([x + w * 0.78, y + h * 0.70, x + w * 0.84, y + h * 0.82],
                fill=(90, 96, 110))
    d.rectangle([x, y + h * 0.90, x + w, y + h], fill=(120, 150, 100))


def scene_jet(d, x, y, w, h):
    """Jet over the sea at dusk."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 196, 130))
    d.ellipse([x + 12, y + 12, x + 46, y + 46], fill=(232, 150, 60))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(52, 88, 122))
    for i in range(3):
        d.arc([x + 10 + i * 34, y + h * 0.72, x + 44 + i * 34, y + h * 0.86],
              200, 340, fill=(200, 220, 235), width=3)
    # jet silhouette: slim fuselage, swept wings, tail
    jx, jy = x + w * 0.22, y + h * 0.32
    d.polygon([(jx, jy + 6), (jx + 84, jy + 10), (jx + 96, jy + 13),
               (jx + 84, jy + 16), (jx, jy + 18)], fill=(40, 40, 48))
    d.polygon([(jx + 34, jy), (jx + 56, jy + 9), (jx + 40, jy + 10)],
              fill=(40, 40, 48))
    d.polygon([(jx + 56, jy + 16), (jx + 72, jy + 30), (jx + 60, jy + 30),
               (jx + 52, jy + 17)], fill=(40, 40, 48))
    d.polygon([(jx + 6, jy + 6), (jx + 16, jy - 6), (jx + 22, jy + 6)],
              fill=(40, 40, 48))
    d.line([(jx - 26, jy + 12), (jx - 2, jy + 12)], fill=(200, 200, 200), width=3)
    d.line([(jx - 40, jy + 6), (jx - 14, jy + 8)], fill=(200, 200, 200), width=2)


def scene_chess(d, x, y, w, h):
    """Chessboard with king and queen."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
    s = min(w, h) * 0.92
    ox, oy = x + (w - s) / 2, y + (h - s) / 2
    cell = s / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + (c + 1) * cell, oy + (r + 1) * cell],
                            fill=(247, 242, 231))
            else:
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + (c + 1) * cell, oy + (r + 1) * cell],
                            fill=(52, 52, 52))
    # white king on light square, black queen on dark square
    kx, ky = ox + 0.5 * cell, oy + 0.5 * cell
    d.ellipse([kx - 13, ky - 13, kx + 13, ky + 13], fill=(247, 242, 231),
              outline=(26, 26, 26), width=2)
    d.text((kx, ky), "K", font=font(SERIF_B, 20), fill=INK, anchor="mm")
    qx, qy = ox + 2.5 * cell, oy + 2.5 * cell
    d.ellipse([qx - 13, qy - 13, qx + 13, qy + 13], fill=(26, 26, 26),
              outline=(247, 242, 231), width=2)
    d.text((qx, qy), "Q", font=font(SERIF_B, 20), fill=(247, 242, 231),
           anchor="mm")


def scene_bali(d, x, y, w, h):
    """Bali temple gate (candi bentar) at sunrise."""
    d.rectangle([x, y, x + w, y + h], fill=(244, 196, 140))
    d.ellipse([x + w / 2 - 20, y + 8, x + w / 2 + 20, y + 48],
              fill=(232, 150, 60))
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(96, 140, 96))
    # split gate: two stepped towers
    for side in (0, 1):
        gx = x + (w * 0.18 if side == 0 else w * 0.62)
        gw = w * 0.20
        for i in range(3):
            d.rectangle([gx + i * 4, y + h * (0.34 + i * 0.12),
                         gx + gw - i * 4, y + h * (0.46 + i * 0.12)],
                        fill=(120, 84, 60))
        d.rectangle([gx, y + h * 0.28, gx + gw, y + h * 0.36],
                    fill=(96, 66, 46))
    d.rectangle([x + w * 0.38, y + h * 0.66, x + w * 0.62, y + h * 0.70],
                fill=(140, 110, 80))


# ---------------------------------------------------------------- page
def render(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36                      # margin
    X0, X1 = M, W - M

    # ---- masthead
    d.text((W / 2, 30), "THE WORLD TODAY", font=font(SERIF_B, 66),
           fill=INK, anchor="ma")
    d.text((W / 2, 108), "SUNDAY  6  DECEMBER  2026  •  ONE PAGE, ONE DAY",
           font=font(SANS_B, 15), fill=RED, anchor="ma")
    hline(d, X0, X1, 136, 3)
    hline(d, X0, X1, 141, 1)

    # ---- lead story
    y = 156
    d.text((X0, y), "LEAD  •  PAKISTAN", font=font(SANS_B, 15), fill=RED)
    y += 22
    y = draw_wrapped(d, X0, y, "HOSTAGES HELD AT PAKISTAN MINE",
                     font(SERIF_B, 46), X1 - X0, 50)
    y += 4
    # body left, scene right; the band ends at whichever is taller
    body_w = 600
    scene_x, scene_w, scene_h = X0 + body_w + 16, X1 - (X0 + body_w + 16), 148
    scene_mine(d, scene_x, y, scene_w, scene_h)
    lead_body = ("Gunmen stormed the Reko Diq copper-gold mine in Balochistan "
                 "on Saturday, killing five people and taking about 30 workers "
                 "hostage, among them two Australians. Security forces rescued "
                 "950 staff and were still fighting to free the rest as the "
                 "standoff ran into Sunday.")
    y_body = draw_wrapped(d, X0, y, lead_body, font(SERIF, 18), body_w, 24)
    y = max(y_body, y + scene_h) + 8
    d.text((X0, y), "Sources: AP, The Times  •  6 December 2026",
           font=font(SANS_B, 13), fill=GREY)
    y += 20
    hline(d, X0, X1, y, 1, fill=RULE)
    y += 12

    # ---- five smaller stories, two columns x three rows
    stories = [
        ("U.S.  •  JUSTICE", "FIRING SQUAD AT FORT HOOD",
         "Nidal Hasan is due to die by firing squad at 1 p.m. CT — the U.S. "
         "military's first firing-squad execution since World War II — after "
         "the Supreme Court cleared the way on Friday.",
         "USA Today, AP  •  6 Dec 2026", scene_court),
        ("U.S.  •  WHITE HOUSE", "TRUMP NAMES WALTZ PRESS SECRETARY",
         "President Trump picks Mike Waltz, his ambassador to the United "
         "Nations, as the next White House press secretary, starting "
         "1 January 2027.",
         "USA Today, AP  •  6 Dec 2026", scene_whitehouse),
        ("WAR IN UKRAINE  •  GULF", "MI6: 600,000 RUSSIANS DEAD",
         "MI6 chief Blaise Metreweli says more than 600,000 Russian soldiers "
         "have died in Ukraine. A U.S. F-16 went down near the Strait of "
         "Hormuz; its pilot was rescued.",
         "BBC, U.S. Central Command  •  6 Dec 2026", scene_jet),
        ("CHESS  •  GENEVA", "GAME 10 TODAY: GUKESH MUST WIN",
         "After a wild drawn Game 9, Gukesh trails Sindarov 3.5–5.5 with five "
         "games left. He has White in Game 10 on Sunday in Geneva.",
         "Chess.com, FIDE  •  6 Dec 2026", scene_chess),
        ("INDONESIA  •  ECONOMY", "INDONESIA'S $194BN PITCH",
         "Indonesia showcases a $194-billion investment pipeline at the first "
         "New Asia Forum in Bali, courting global investors.",
         "New Asia Forum  •  6 Dec 2026", scene_bali),
    ]
    col_w = (X1 - X0 - 24) // 2
    col_x = [X0, X0 + col_w + 24]
    col_y = [y, y]
    for idx, (kicker, head, body, src, scene) in enumerate(stories):
        col = idx % 2
        cx, cy = col_x[col], col_y[col]
        d.text((cx, cy), kicker, font=font(SANS_B, 13), fill=RED)
        cy += 17
        cy = draw_wrapped(d, cx, cy, head, font(SERIF_B, 24), col_w, 29)
        cy += 3
        sw, sh = 128, 88
        scene(d, cx, cy, sw, sh)
        ty = draw_wrapped(d, cx + sw + 10, cy, body, font(SERIF, 15),
                          col_w - sw - 10, 20)
        cy = max(cy + sh, ty) + 4
        d.text((cx, cy), "Sources: " + src, font=font(SANS_B, 12), fill=GREY)
        cy += 18
        if idx < 4:
            hline(d, cx, cx + col_w, cy, 1, fill=RULE)
            cy += 11
        col_y[col] = cy
    y = max(col_y) + 2
    hline(d, X0, X1, y, 1, fill=RULE)
    y += 11

    # ---- ALSO TODAY strip, two columns
    d.text((X0, y), "ALSO TODAY", font=font(SANS_B, 14), fill=RED)
    y += 19
    also = [
        "China tunnel fire kills 26 in Fujian  •  Xinhua",
        "Nvidia delays its quarterly filing  •  SEC filing",
        "Mississippi braces for Sunday tornadoes  •  NWS",
        "Ladakh council poll results due today  •  The Hindu",
    ]
    ay = y
    for i, item in enumerate(also):
        ax = X0 if i % 2 == 0 else X0 + col_w + 24
        ayy = y + (i // 2) * 20
        d.text((ax + 14, ayy), "•", font=font(SERIF_B, 15), fill=RED)
        draw_wrapped(d, ax + 30, ayy, item, font(SERIF, 15), col_w - 30, 19)
    y += 2 * 20 + 4
    hline(d, X0, X1, y, 3)
    y += 8
    d.text((W / 2, y), "All stories first reported 6 December 2026 (Asia) or happening today  •  THE WORLD TODAY",
           font=font(SANS, 12), fill=GREY, anchor="ma")

    img.save(out_path, "PNG", optimize=True)
    # Gate self-check: the same caps the sealed gate enforces (at most
    # 1024x1024 pixels, at most 1 MiB). Fail loudly instead of shipping a
    # page the gate would refuse.
    import os
    size = os.path.getsize(out_path)
    ok = img.size == (1024, 1024) and size <= 1048576
    print(f"wrote {out_path}: {img.size[0]}x{img.size[1]}, {size} bytes "
          f"({'PASS' if ok else 'FAIL gate caps'})")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
