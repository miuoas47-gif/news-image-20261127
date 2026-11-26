#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Fresh artwork for make.fun news-image-20261127. Everything is drawn with
Pillow primitives and DejaVu fonts; no photos, no downloaded assets.
Deterministic: no randomness, no timestamps, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 44)
BLUE = (31, 78, 121)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)
DARK = (32, 38, 48)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, x, y, w, h, kicker, kcolor, art):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=(255, 255, 255), outline=(200, 194, 182), width=2)
    draw.rounded_rectangle([x, y, x + w, y + 34], radius=10, fill=kcolor)
    draw.rectangle([x, y + 20, x + w, y + 34], fill=kcolor)
    draw.text((x + 12, y + 7), kicker, font=font(SANS_B, 17), fill=(255, 255, 255))
    art(draw, x, y + 34, w, 96)
    return y + 34 + 96


def art_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 96))
    # skyline
    for bx, bw, bh in [(8, 34, 46), (48, 26, 66), (80, 40, 38), (126, 30, 58),
                       (162, 36, 44), (204, 28, 62), (238, 34, 40), (272, 26, 54)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(32, 38, 48))
    # deflated balloon sagging over the skyline
    d.ellipse([x + 95, y + 6, x + 215, y + 52], fill=(232, 184, 32))
    d.ellipse([x + 105, y + 52, x + 205, y + 66], fill=(201, 162, 39))
    d.line([x + 120, y + 62, x + 112, y + 84], fill=(232, 184, 32), width=3)
    d.line([x + 190, y + 62, x + 198, y + 84], fill=(232, 184, 32), width=3)
    # rain slashes
    for rx in range(0, w, 26):
        d.line([x + rx, y + 8, x + rx - 12, y + 34], fill=(180, 200, 220), width=3)
        d.line([x + rx + 10, y + 52, x + rx - 2, y + 78], fill=(160, 185, 210), width=3)


def art_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 240, 247))
    # ballot box
    d.rectangle([x + 96, y + 44, x + 216, y + 92], fill=(31, 78, 121))
    d.polygon([(x + 88, y + 44), (x + 224, y + 44), (x + 206, y + 28), (x + 106, y + 28)],
              fill=(24, 60, 94))
    d.rectangle([x + 138, y + 32, x + 174, y + 38], fill=(26, 26, 26))
    # ballot paper going in + tick
    d.polygon([(x + 128, y + 8), (x + 184, y + 8), (x + 178, y + 34), (x + 134, y + 34)],
              fill=(255, 255, 255), outline=(120, 120, 120))
    d.line([x + 142, y + 22, x + 152, y + 30, x + 172, y + 12], fill=(34, 139, 34), width=4)


def art_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 78, 121))
    import math
    cx, cy, r = x + w // 2, y + 38, 26
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.regular_polygon((sx, sy, 7), 5, rotation=0, fill=(255, 215, 0))
    d.text((x + w // 2 - 52, y + h - 22), "€1.6 TRILLION", font=font(SANS_B, 18),
           fill=(255, 255, 255))


def art_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 32, 28))
    # tanker truck silhouette
    d.rectangle([x + 52, y + 50, x + 210, y + 76], fill=(120, 120, 120))
    d.rectangle([x + 210, y + 38, x + 258, y + 76], fill=(150, 150, 150))
    d.ellipse([x + 70, y + 74, x + 92, y + 92], fill=(26, 26, 26))
    d.ellipse([x + 170, y + 74, x + 192, y + 92], fill=(26, 26, 26))
    d.ellipse([x + 228, y + 74, x + 250, y + 92], fill=(26, 26, 26))
    # flames
    for fx, fw, fh, col in [(96, 44, 46, (255, 120, 0)), (130, 56, 62, (255, 170, 0)),
                            (168, 40, 40, (255, 90, 0)), (112, 30, 34, (255, 220, 80))]:
        d.polygon([(x + fx, y + 54), (x + fx + fw // 2, y + 54 - fh),
                   (x + fx + fw, y + 54)], fill=col)


def art_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 214))
    sq = 22
    ox, oy = x + (w - sq * 4) // 2, y + 4
    for r in range(4):
        for c in range(4):
            col = (26, 26, 26) if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq],
                        fill=col, outline=(120, 110, 90))
    # two kings facing off
    d.ellipse([ox + 4, oy + 5, ox + 26, oy + 27], fill=(255, 255, 255),
              outline=(26, 26, 26), width=2)
    d.text((ox + 9, oy + 7), "K", font=font(SANS_B, 18), fill=(26, 26, 26))
    d.ellipse([ox + 62, oy + 61, ox + 84, oy + 83], fill=(26, 26, 26))
    d.text((ox + 67, oy + 63), "K", font=font(SANS_B, 18), fill=(255, 255, 255))


def art_trade(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 238))
    # stacked containers
    cols = [(179, 32, 44), (31, 78, 121), (201, 162, 39), (34, 139, 34)]
    for i, col in enumerate(cols):
        cx = x + 52 + (i % 2) * 96
        cy = y + 10 + (i // 2) * 28
        d.rectangle([cx, cy, cx + 88, cy + 24], fill=col, outline=(255, 255, 255), width=2)
    # ship hull + sea
    d.polygon([(x + 40, y + 74), (x + 272, y + 74), (x + 252, y + 92), (x + 60, y + 92)],
              fill=(32, 38, 48))
    d.rectangle([x, y + 92, x + w, y + h], fill=(31, 78, 121))


def art_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 110, 60))
    # stumps
    for sx in (96, 112, 128):
        d.rectangle([x + sx, y + 22, x + sx + 8, y + 70], fill=(232, 210, 150))
    d.rectangle([x + 96, y + 16, x + 136, y + 22], fill=(232, 210, 150))
    # bat
    d.polygon([(x + 180, y + 14), (x + 204, y + 14), (x + 196, y + 66), (x + 172, y + 66)],
              fill=(232, 210, 150))
    # ball + score
    d.ellipse([x + 236, y + 24, x + 262, y + 50], fill=(179, 32, 44),
              outline=(255, 255, 255), width=2)
    d.text((x + 12, y + 72), "204 off 53 balls", font=font(SANS_B, 20), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 22), "THE WORLD IN ONE PICTURE", font=font(SERIF_B, 40),
           fill=INK, anchor="ma")
    d.line([28, 74, W - 28, 74], fill=INK, width=3)
    d.text((W // 2, 84), "FRIDAY  ·  27 NOVEMBER 2026", font=font(SANS_B, 32),
           fill=RED, anchor="ma")
    d.text((W // 2, 122), "Six stories that defined the day — from New York to Wellington",
           font=font(SANS, 19), fill=GREY, anchor="ma")

    # ---- lead story: Thanksgiving storm ----
    ly, lh = 152, 216
    d.rounded_rectangle([28, ly, W - 28, ly + lh], radius=10, fill=(255, 255, 255),
                        outline=(200, 194, 182), width=2)
    d.text((52, ly + 12), "UNITED STATES  ·  THANKSGIVING", font=font(SANS_B, 19), fill=RED)
    head = wrap(d, "STORM STOPS THE PARADE", font(SANS_B, 42), 600)
    y = text_block(d, 52, ly + 40, head, font(SANS_B, 42), INK, leading=48)
    deck = wrap(d, "The 100th Macy's parade is postponed for the first time ever. "
                   "A nor'easter batters New York; 500,000+ lose power.",
                font(SANS, 20), 600)
    text_block(d, 52, y + 8, deck, font(SANS, 20), INK, leading=25)
    # storm art on the right
    ax, ay, aw, ah = 676, ly + 12, 296, lh - 24
    d.rounded_rectangle([ax, ay, ax + aw, ay + ah], radius=8, fill=(58, 74, 96))
    art_storm(d, ax, ay, aw, ah)
    d.line([28, ly + lh + 12, W - 28, ly + lh + 12], fill=INK, width=2)

    # ---- story grid ----
    stories = [
        ("NEW ZEALAND", BLUE, art_ballot,
         "NZ DECIDES TODAY",
         "Final count of ~400,000 special votes settles a razor-thin coalition majority."),
        ("EUROPE", BLUE, art_eu,
         "EU WEIGHS €1.6 TRILLION",
         "Leaders debate the 2028–34 budget and fresh funding for Ukraine."),
        ("EGYPT", RED, art_fire,
         "31 KILLED IN CAIRO FIRE",
         "A fuel tanker blaze near the Egyptian capital claims at least 31 lives."),
        ("CHESS", INK, art_chess,
         "CHESS: MARATHON DRAW",
         "Gukesh and Sindarov split a gruelling Game 3 — the title match stays level."),
        ("TRADE", RED, art_trade,
         "TARIFF SALVO RATTLES ASIA",
         "Trump's new tariffs draw a warning of retaliation from China."),
        ("SPORT", (34, 110, 60), art_cricket,
         "TEEN SMASHES 204 OFF 53",
         "Teenager Vaibhav Sooryavanshi sets a record in the Asia Cup Rising Stars."),
    ]
    pw, ph, gap = 312, 262, 16
    for i, (kick, col, art, headline, deck) in enumerate(stories):
        x = 28 + (i % 3) * (pw + gap)
        yy = 392 + (i // 3) * (ph + 12)
        top = panel(d, x, yy, pw, ph, kick, col, art)
        hl = wrap(d, headline, font(SANS_B, 26), pw - 24)
        y2 = text_block(d, x + 12, top + 8, hl, font(SANS_B, 26), INK, leading=29)
        dk = wrap(d, deck, font(SANS, 17), pw - 24)
        text_block(d, x + 12, y2 + 4, dk, font(SANS, 17), GREY, leading=20)

    # ---- ticker ----
    ty = 938
    d.rectangle([28, ty, W - 28, ty + 44], fill=DARK)
    d.text((44, ty + 12),
           "ALSO TODAY:  Ramaphosa wins court bid  •  Germany arrests two over synagogue plot",
           font=font(SANS_B, 17), fill=(255, 255, 255))
    d.text((W // 2, 992), "Drawn from reports published on 27 November 2026  ·  One image, one day",
           font=font(SANS, 14), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
