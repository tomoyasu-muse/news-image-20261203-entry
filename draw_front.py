#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Draw the front page that sums up Thursday 3 December 2026.

A newspaper front page painted with Pillow: a masthead with the date in
very large type, a lead story on the Kyiv strikes with a drawn night
scene, three shorter stories (Kim's Beijing visit, the Epstein files
bill, the California storm), and a ticker of the day's smaller news.
Only shapes and text are drawn here; no photograph is used, so the
picture is identical on every machine that runs this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (22, 18, 14)
RED = (163, 22, 33)
BLUE = (30, 77, 140)
NIGHT = (24, 34, 48)
GOLD = (184, 138, 29)
GREY = (110, 103, 92)
LIGHT = (233, 227, 213)
FIRE = (224, 110, 30)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, word by word."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, leading, color=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, weight=2, color=INK):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=color)


def kyiv_scene(draw, x0, y0, x1, y1):
    """Night over central Kyiv: dark sky, opera house, fire, smoke."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    # moon
    draw.ellipse([x1 - 62, y0 + 18, x1 - 22, y0 + 58], fill=(235, 228, 200))
    # drones: small dark crosses with a red light
    for dx, dy in ((x0 + 44, y0 + 34), (x0 + 130, y0 + 58), (x0 + 210, y0 + 26)):
        draw.line([dx - 12, dy, dx + 12, dy], fill=(200, 200, 200), width=3)
        draw.line([dx, dy - 6, dx, dy + 6], fill=(200, 200, 200), width=3)
        draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)
    # smoke
    for cx, cy, r in ((x0 + 90, y0 + 120, 46), (x0 + 150, y0 + 96, 58),
                      (x0 + 230, y0 + 128, 40)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(96, 100, 112))
    # opera house: base, columns, dome
    base_y = y1 - 66
    draw.rectangle([x0 + 30, base_y, x1 - 30, y1 - 26], fill=(52, 58, 72))
    for i in range(5):
        cx = x0 + 62 + i * 52
        draw.rectangle([cx - 7, base_y - 62, cx + 7, base_y], fill=(150, 152, 160))
    draw.rectangle([x0 + 30, base_y - 74, x1 - 30, base_y - 62],
                   fill=(150, 152, 160))
    draw.pieslice([x0 + 118, base_y - 128, x1 - 118, base_y - 70],
                  180, 360, fill=(150, 152, 160))
    # fire glow at the street
    for fx in (x0 + 44, x0 + 150, x0 + 252):
        draw.polygon([(fx, y1 - 26), (fx + 14, y1 - 62), (fx + 28, y1 - 26)],
                     fill=FIRE)
        draw.polygon([(fx + 6, y1 - 26), (fx + 14, y1 - 48), (fx + 22, y1 - 26)],
                     fill=(240, 190, 60))
    draw.rectangle([x0, y1 - 26, x1, y1 - 18], fill=(12, 14, 20))


def train_motif(draw, x0, y0, x1, y1):
    """A red carpet and an armoured train for the Beijing visit."""
    draw.rectangle([x0, y0, x1, y1], fill=(122, 16, 24))
    draw.rectangle([x0, y0, x1, y0 + 10], fill=GOLD)
    draw.rectangle([x0, y0 + 10, x1, y1], fill=(146, 20, 30))
    # train
    draw.rectangle([x0 + 18, y0 + 26, x1 - 18, y1 - 14], fill=(28, 30, 36))
    for i in range(5):
        wx = x0 + 34 + i * 52
        draw.rectangle([wx, y0 + 36, wx + 30, y0 + 56], fill=(240, 210, 110))
    draw.ellipse([x0 + 52, y1 - 14, x0 + 72, y1 - 2], fill=INK)
    draw.ellipse([x1 - 72, y1 - 14, x1 - 52, y1 - 2], fill=INK)
    # flags
    draw.rectangle([x0 + 236, y0 + 14, x0 + 238, y0 + 26], fill=(240, 240, 240))
    draw.rectangle([x0 + 238, y0 + 14, x0 + 262, y0 + 24], fill=(210, 40, 40))


def capitol_motif(draw, x0, y0, x1, y1):
    """The US Capitol dome in white on blue."""
    draw.rectangle([x0, y0, x1, y1], fill=BLUE)
    cx = (x0 + x1) // 2
    draw.ellipse([cx - 4, y0 + 4, cx + 4, y0 + 12], fill=GOLD)
    draw.rectangle([cx - 2, y0 + 12, cx + 2, y0 + 18], fill=(235, 232, 225))
    draw.pieslice([cx - 34, y0 + 14, cx + 34, y0 + 44], 180, 360,
                  fill=(235, 232, 225))
    draw.rectangle([cx - 46, y0 + 40, cx + 46, y1 - 12],
                   fill=(235, 232, 225))
    # columns
    for i in range(-2, 3):
        px = cx + i * 19
        draw.rectangle([px - 4, y0 + 42, px + 4, y1 - 12], fill=BLUE)
    draw.rectangle([x0 + 40, y1 - 12, x1 - 40, y1 - 6], fill=(235, 232, 225))


def storm_motif(draw, x0, y0, x1, y1):
    """Driving rain over a flooded street."""
    draw.rectangle([x0, y0, x1, y1], fill=(58, 84, 110))
    for i in range(14):
        rx = x0 + 12 + i * 22
        draw.line([rx, y0 + 8, rx - 12, y0 + 44], fill=(190, 205, 220), width=3)
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(38, 62, 84))
    for wx in (x0 + 30, x0 + 120, x0 + 210):
        draw.ellipse([wx, y1 - 22, wx + 44, y1 - 12], fill=(150, 175, 200))
    # a house roofline poking out of the water
    draw.polygon([(x0 + 130, y1 - 26), (x0 + 165, y1 - 52), (x0 + 200, y1 - 26)],
                 fill=(70, 60, 52))


def panel(draw, x0, y, width, kicker, headline, body, motif):
    motif(draw, x0, y, x0 + width, y + 64)
    y += 76
    draw.text((x0, y), kicker, font=font(SANS_BOLD, 18), fill=RED)
    y += 24
    y = para(draw, x0, y, headline, font(SERIF, 29), width, 34)
    y += 4
    para(draw, x0, y, body, font(SANS, 18), width, 23)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 16), "THE WORLD IN ONE PAGE", font=font(SERIF, 30),
           fill=INK, anchor="ma")
    rule(d, 36, 988, 56, 2)
    d.text((W // 2, 62), "3 DECEMBER 2026", font=font(SERIF, 102),
           fill=INK, anchor="ma")
    d.text((W // 2, 172), "THURSDAY  •  ONE DAY'S WORLD NEWS, IN A SINGLE PICTURE",
           font=font(SANS_BOLD, 20), fill=GREY, anchor="ma")
    rule(d, 36, 988, 202, 4)
    rule(d, 36, 988, 210, 2)

    # ---- lead story ----
    lx, lw = 36, 584
    d.text((lx, 228), "KYIV — UKRAINE", font=font(SANS_BOLD, 22), fill=RED)
    d.text((lx, 254), "KYIV UNDER FIRE", font=font(SERIF, 66), fill=INK)
    lead = ("Russian drones pound the capital and Kharkiv, killing at least "
            "19 people across Ukraine — ten in Kyiv and six at a crowded bus "
            "station. A drone comes down beside the German embassy, "
            "shattering its windows, a day after shrapnel hit the British "
            "ambassador's residence.")
    para(d, lx, 330, lead, font(SANS, 21), lw, 28)
    para(d, lx, 492, "President Zelenskyy calls it a day of terror from "
           "the air; Berlin says Russia is attacking Ukraine's friends too.",
         font(SERIF_IT, 20), lw, 26, color=GREY)
    # wrap the quote line manually over the text width
    kyiv_scene(d, 640, 228, 988, 500)
    d.text((640, 508), "Cars burn outside the National Opera,",
           font=font(SERIF_IT, 18), fill=GREY)
    d.text((640, 530), "beside the German embassy.",
           font=font(SERIF_IT, 18), fill=GREY)

    rule(d, 36, 988, 566, 2)

    # ---- three panels ----
    panel(d, 36, 584, 300, "BEIJING — PYONGYANG", "KIM HEADS HOME",
          "After two days of pomp, the North Korean leader leaves Beijing. "
          "Xi Jinping pledges China's steadfast support and deeper trade "
          "ties — the first state visit by a North Korean leader in 44 years.",
          train_motif)
    panel(d, 362, 584, 300, "WASHINGTON", "EPSTEIN FILES GO TO TRUMP",
          "The Senate unanimously passes a bill letting survivors and states "
          "sue for the files still withheld. The House voted 419–4; Trump "
          "has not said if he will sign it.",
          capitol_motif)
    panel(d, 688, 584, 300, "CALIFORNIA", "CALIFORNIA DELUGE",
          "A powerful storm slams Los Angeles with flash floods and "
          "mudslides. Homes are submerged, evacuations are ordered, and "
          "emergency warnings call the flooding life-threatening.",
          storm_motif)

    rule(d, 36, 988, 890, 2)

    # ---- ticker ----
    d.rectangle([36, 902, 988, 982], fill=INK)
    ticker = ("INDIA VOTES 850-SEAT PARLIAMENT  •  TRUMP AUTHORISES US "
              "MILITARY AID TO SYRIA  •  BRENT CRUDE TOPS $96 ON HORMUZ "
              "FEARS  •  EISENKOT CLOSE TO FORMING ISRAELI GOVERNMENT  •  "
              "OXFORD WORD OF THE YEAR: “SLOPAGANDA”  •  HAITI OPENS NEW "
              "HOSPITAL")
    ty = 909
    for line in wrap(d, ticker, font(SANS_BOLD, 18), 920):
        d.text((52, ty), line, font=font(SANS_BOLD, 18), fill=(247, 242, 231))
        ty += 23

    d.text((W // 2, 990), "Sources: Reuters • AP • AFP • CNN • BBC • Al Jazeera • Yonhap",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
