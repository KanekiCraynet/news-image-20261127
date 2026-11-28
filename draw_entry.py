#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up world news
of Friday 27 November 2026. All facts come from the sources listed in
SOURCES.md (Reuters, AP, BBC, Bloomberg, Washington Post, CNN, as reported
by 10things.news and Journal of Occurrences on 27-28 Nov 2026).
Run: python3 draw_entry.py  -> writes entry.png (1024x1024, < 1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GOLD = (176, 141, 42)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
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

PANELS = [
    ("MIDDLE EAST", (178, 34, 34),
     "Drone attack in Kuwait\nkills two Italians",
     "Two Italian defence technicians were killed in a drone strike in Kuwait. "
     "Kuwait and Italy blamed Iran; Tehran denied responsibility."),
    ("UNITED STATES", (27, 77, 146),
     "Hackers breach US Air\nForce cloud",
     "The US Air Force's flagship Cloud One computing platform was breached, "
     "Reuters reported. What was accessed is not yet known."),
    ("UNITED STATES", (27, 77, 146),
     "Thanksgiving storm\nknocks out power",
     "Outages peaked near one million on the US East Coast. Hundreds of "
     "thousands were still without power on Friday."),
    ("CANADA", (46, 125, 87),
     "Top court upholds Quebec\nsymbols ban",
     "Canada's Supreme Court largely upheld Quebec's Bill 21, barring some "
     "public workers from wearing religious symbols on the job."),
    ("EUROPE", (106, 76, 147),
     "De Cos chosen as next\nECB chief",
     "EU leaders picked Pablo Hernandez de Cos, ex-governor of Spain's central "
     "bank, to succeed Christine Lagarde on 7 February 2027."),
    ("AFRICA", (178, 34, 34),
     "Congo Ebola cases\npass 12,000",
     "The DR Congo outbreak reached 12,021 cases and 5,904 deaths, the "
     "fastest-growing Ebola outbreak on record."),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE DAY", font=font(F_SERIF_B, 58), fill=(255, 255, 255))
d.text((32, 96), "FRIDAY, 27 NOVEMBER 2026", font=font(F_SANS_B, 30), fill=(255, 214, 90))
d.text((32, 96), "FRIDAY, 27 NOVEMBER 2026", font=font(F_SANS_B, 30), fill=(255, 214, 90))
d.rectangle([0, 148, W, 154], fill=GOLD)
d.text((32, 168), "Six stories that defined the day  \u2014  from Kuwait to Canada, Washington to Kinshasa",
     font=font(F_SANS, 22), fill=INK)


# ---- panels: 2 cols x 3 rows ----
x0, y0 = 32, 200
pw, ph, gap = 464, 232, 32
for i, (tag, colour, head, body) in enumerate(PANELS):
    x = x0 + (i % 2) * (pw + gap)
    y = y0 + (i // 2) * (ph + 16)
    d.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255), outline=(180, 175, 165), width=2)
    d.rectangle([x, y, x + pw, y + 8], fill=colour)
    # number badge
    d.ellipse([x + 16, y + 24, x + 60, y + 68], fill=colour)
    num = font(F_SANS_B, 26)
    t = str(i + 1)
    d.text((x + 38 - d.textlength(t, font=num) / 2, y + 28), t, font=num, fill=(255, 255, 255))
    d.text((x + 76, y + 26), tag, font=font(F_SANS_B, 20), fill=colour)
    yy = y + 58
    for line in head.split("\n"):
        d.text((x + 76, yy), line, font=font(F_SANS_B, 26), fill=INK)
        yy += 33
    yy += 4
    for line in wrap(d, body, font(F_SANS, 20), pw - 32):
        d.text((x + 16, yy), line, font=font(F_SANS, 20), fill=(40, 40, 40))
        yy += 26

# ---- footer ticker ----
fy = y0 + 3 * ph + 2 * 16 + 14
d.rectangle([32, fy, W - 32, fy + 56], fill=NAVY)
d.text((48, fy + 8), "ALSO  \u00b7  Trump urges Putin to end aggression in Europe  \u00b7  France enters recession",
     font=font(F_SANS_B, 19), fill=(255, 255, 255))
d.text((48, fy + 32), "Spain votes Sunday  \u00b7  Taiwan votes Saturday",
     font=font(F_SANS_B, 19), fill=(255, 214, 90))
d.text((32, fy + 66), "Sources: Reuters, AP, BBC, Bloomberg, Washington Post, CNN \u2014 as reported 27\u201328 Nov 2026.",
     font=font(F_SANS, 16), fill=(90, 85, 75))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
