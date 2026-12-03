#!/usr/bin/env python3
"""The Morning Record - The World in One Image, Thursday 3 December 2026.
Deterministic generator: fixed geometry only, no randomness, no network.
Writes entry.png (1024x1024) next to this file (or to argv[1]).
Style: a solemn morning newspaper - Kyiv smoke above, two farewells below.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (243, 238, 226)
INK = (26, 22, 17)
MUTED = (84, 77, 64)
FAINT = (150, 141, 122)
RED = (110, 30, 26)
SLATE = (43, 43, 50)

NOTO = "/usr/share/fonts/truetype/noto/"
LIBS = "/usr/share/fonts/truetype/liberation/"
F_DISP_BLACK = NOTO + "NotoSerifDisplay-Black.ttf"
F_DISP_BOLD = NOTO + "NotoSerifDisplay-Bold.ttf"
F_SERIF = NOTO + "NotoSerif-Regular.ttf"
F_SERIF_BOLD = NOTO + "NotoSerif-Bold.ttf"
F_SERIF_BLACK = NOTO + "NotoSerif-Black.ttf"
F_SANS = LIBS + "LiberationSans-Regular.ttf"
F_SANS_BOLD = LIBS + "LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(d, s, f):
    return d.textlength(s, font=f)


def centered(d, cx, y, s, f, fill=INK, spacing=0):
    if spacing:
        total = sum(tw(d, ch, f) for ch in s) + spacing * (len(s) - 1)
        x = cx - total / 2
        for ch in s:
            d.text((x, y), ch, font=f, fill=fill)
            x += tw(d, ch, f) + spacing
        return total
    w = tw(d, s, f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return w


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, s, f, maxw, lh, fill=INK, align="left"):
    for ln in wrap(d, s, f, maxw):
        if align == "center":
            centered(d, x + maxw / 2, y, ln, f, fill)
        else:
            d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def hrule(d, x0, x1, y, fill=INK, wdt=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)


def skyline(x0, y0, x1, y1):
    """Kyiv rooftops under a grey sky: domes, smoke, fire glow, drones."""
    bw, bh = x1 - x0, y1 - y0
    sky = Image.new("RGB", (bw, bh), (207, 205, 197))
    sd = ImageDraw.Draw(sky, "RGBA")
    base = bh
    for r in range(90, 0, -8):
        sd.ellipse([60 - r, base - 108 - r, 60 + r, base - 108 + r],
                   fill=(226, 190, 130, 10))
    blocks = [(0, 34), (52, 48), (104, 28), (150, 56), (214, 38), (268, 62),
              (330, 42), (388, 50), (452, 32), (508, 58), (572, 40), (628, 52),
              (692, 34), (748, 60), (812, 44), (868, 50), (924, 36)]
    for bx, bhgt in blocks:
        tone = SLATE if (bx // 52) % 2 == 0 else (56, 55, 62)
        sd.rectangle([bx, base - bhgt, bx + 50, base], fill=tone + (255,))
    for cx, dh in [(300, 74), (655, 66)]:
        sd.rectangle([cx - 24, base - dh + 26, cx + 24, base],
                     fill=(38, 38, 45, 255))
        sd.ellipse([cx - 22, base - dh + 4, cx + 22, base - dh + 32],
                   fill=(30, 30, 37, 255))
        sd.polygon([(cx - 4, base - dh + 6), (cx + 4, base - dh + 6),
                    (cx, base - dh - 10)], fill=(30, 30, 37, 255))
        sd.line([(cx, base - dh - 10), (cx, base - dh - 18)],
                fill=(30, 30, 37, 255), width=2)
    for cx, cy, s in [(205, 40, 38), (238, 26, 28), (700, 34, 44),
                      (742, 20, 30), (470, 50, 24)]:
        for k in range(5, 0, -1):
            r = s * k / 5
            sd.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62],
                       fill=(88, 86, 84, 26))
    for cx in (180, 486, 716):
        for r in range(22, 0, -5):
            sd.ellipse([cx - r, base - 14 - r // 2, cx + r, base - 14 + r // 2],
                       fill=(224, 122, 40, 22))
        sd.ellipse([cx - 4, base - 17, cx + 4, base - 10],
                   fill=(238, 160, 60, 220))
    for cx, cy in [(140, 24), (392, 14), (560, 32), (838, 16)]:
        sd.ellipse([cx - 6, cy - 3, cx + 6, cy + 3], fill=(24, 24, 28, 255))
        for dx, dy in [(-10, -5), (10, -5), (-10, 5), (10, 5)]:
            sd.line([(cx, cy), (cx + dx, cy + dy)], fill=(24, 24, 28, 255),
                    width=2)
            sd.ellipse([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
                       fill=(24, 24, 28, 255))
    return sky


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    M = 48
    R = W - M

    # ---------- masthead ----------
    hrule(d, M, R, 30, INK, 3)
    centered(d, W / 2, 40, "The Morning Record", font(F_DISP_BLACK, 60))
    f_line = font(F_SANS_BOLD, 14)
    d.text((M, 118), "THURSDAY, 3 DECEMBER 2026", font=f_line, fill=MUTED)
    centered(d, W / 2, 118, "THE WORLD IN ONE IMAGE", f_line, MUTED, spacing=2)
    s = "MORNING EDITION"
    d.text((R - tw(d, s, f_line), 118), s, font=f_line, fill=MUTED)
    hrule(d, M, R, 146, INK, 5)
    hrule(d, M, R, 154, INK, 1)

    # ---------- lead: Kyiv ----------
    centered(d, W / 2, 166, "WAR IN EUROPE  ·  A DAYLIGHT STRIKE ON THE CAPITAL",
             font(F_SANS_BOLD, 15), RED, spacing=1)
    f_head = font(F_DISP_BLACK, 54)
    centered(d, W / 2, 188, "Drones Strike Kyiv", f_head)
    centered(d, W / 2, 244, "in Broad Daylight", f_head)
    img.paste(skyline(M, 316, R, 420), (M, 316))
    d = ImageDraw.Draw(img, "RGBA")
    hrule(d, M, R, 316, INK, 2)
    hrule(d, M, R, 420, INK, 2)
    para(d, M + 110, 430,
         "Russian drones hit the historic centre: the German embassy "
         "damaged, cars burning before the National Opera, a Kharkiv "
         "bus stop struck.",
         font(F_SERIF, 18), R - M - 220, 23, MUTED, align="center")

    # stat strip: figures as the wires reported them
    sy = 486
    hrule(d, M, R, sy, FAINT, 1)
    stats = [("AT LEAST 10", "dead in Kyiv"),
             ("21-24", "dead across Ukraine"),
             ("6 DEAD", "at a Kharkiv bus stop, 13+ hurt")]
    colw = (R - M) / 3
    for i, (big, small) in enumerate(stats):
        cx = M + colw * i + colw / 2
        centered(d, cx, sy + 10, big, font(F_SERIF_BLACK, 28))
        centered(d, cx, sy + 46, small, font(F_SANS, 13), MUTED)
        if i:
            d.line([(M + colw * i, sy + 12), (M + colw * i, sy + 56)],
                   fill=FAINT, width=1)
    hrule(d, M, R, sy + 70, INK, 2)

    # ---------- two farewells ----------
    oy = 572
    midx = W / 2
    hrule(d, M, midx - 18, oy, INK, 2)
    hrule(d, midx + 18, R, oy, INK, 2)
    c1 = M + (midx - 18 - M) / 2
    c2 = midx + 18 + (R - midx - 18) / 2
    centered(d, c1, oy + 10, "IN MEMORIAM", font(F_SANS_BOLD, 12), MUTED,
             spacing=2)
    centered(d, c2, oy + 10, "IN MEMORIAM", font(F_SANS_BOLD, 12), MUTED,
             spacing=2)
    f_name = font(F_DISP_BOLD, 30)
    centered(d, c1, oy + 30, "WARREN BUFFETT", f_name)
    centered(d, c2, oy + 30, "MICHAEL CAINE", f_name)
    centered(d, c1, oy + 68, "1930-2026  ·  AGED 96", font(F_SANS_BOLD, 13),
             RED)
    centered(d, c2, oy + 68, "1933-2026  ·  AGED 93", font(F_SANS_BOLD, 13),
             RED)
    f_body = font(F_SERIF, 15)
    para(d, M + 4, oy + 92,
         "The Berkshire Hathaway sage is dead. Greg Abel is already in "
         "place as chief executive; BRK.B closed at $575.17, up 0.2%. "
         "Tributes came from Barack Obama and Bill Clinton.",
         f_body, midx - 26 - M, 20, INK, align="center")
    para(d, midx + 22, oy + 92,
         "The actor is dead at 93, twice an Academy Award winner across "
         "a six-decade screen career. The farewells led bulletins on "
         "both sides of the Atlantic.",
         f_body, R - midx - 26, 20, INK, align="center")
    d.line([(midx, oy + 8), (midx, oy + 168)], fill=FAINT, width=1)
    hrule(d, M, R, oy + 178, INK, 2)

    # ---------- digest: three columns ----------
    gy = oy + 194
    cols = [
        ("ASIA", [
            ("Kim in Beijing.", "Kim Jong Un pays a first state visit to "
             "China in 15 years; he and Xi Jinping pledge closer ties."),
            ("Space weapon test.", "The Pentagon confirms China has "
             "recently tested a space-based weapons system."),
        ]),
        ("SEA & EUROPE", [
            ("220 lost at sea.", "A migrant boat out of Bargny, Senegal, "
             "sinks off Mauritania: more than 220 dead, of 300 or more "
             "aboard, bound for Europe."),
            ("Madrid talks.", "Spain's PP and Vox open coalition talks; "
             "Feijoo is likely to lead the government."),
        ]),
        ("MARKETS", [
            ("Nvidia summoned.", "The Justice Department calls Nvidia "
             "over AI chip exports; Jensen Huang testifies to the Senate "
             "today. Chips rebound, Nvidia +3.1%."),
            ("Yields above 5%.", "The 10-year Treasury tops 5%; Brent "
             "above $96; Bitcoin near $61,180."),
        ]),
    ]
    gap = 26
    cw = (R - M - 2 * gap) / 3
    f_ch = font(F_SANS_BOLD, 14)
    f_cb = font(F_SERIF, 14)
    f_cbb = font(F_SERIF_BOLD, 14)
    for i, (head, items) in enumerate(cols):
        x = M + i * (cw + gap)
        hrule(d, x, x + cw, gy, INK, 2)
        d.text((x, gy + 8), head, font=f_ch, fill=INK)
        yy = gy + 32
        for lead, body in items:
            lines = wrap(d, lead + " " + body, f_cb, cw)
            for j, ln in enumerate(lines):
                if j == 0:
                    d.text((x, yy), lead, font=f_cbb, fill=INK)
                    rest = ln[len(lead):].strip()
                    d.text((x + tw(d, lead, f_cbb) + tw(d, " ", f_cb), yy),
                           rest, font=f_cb, fill=INK)
                else:
                    d.text((x, yy), ln, font=f_cb, fill=INK)
                yy += 19
            yy += 8
        if i:
            d.line([(x - gap / 2, gy + 4), (x - gap / 2, gy + 150)],
                   fill=FAINT, width=1)

    # ---------- footer ----------
    fy = 962
    hrule(d, M, R, fy, INK, 1)
    para(d, M, fy + 8,
         "ALSO: Rubio warns at NATO that the Ukraine war could widen · "
         "Estonia closes road crossings with Russia · Trump drops the "
         "search for an Iran deal · India's Lok Sabha passes the "
         "delimitation and women's quota bill, 363 votes · Israel: "
         "Eisenkot nears a coalition",
         font(F_SANS, 12), R - M, 16, MUTED, align="center")

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img.save(out, "PNG", optimize=False)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
