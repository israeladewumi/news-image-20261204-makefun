"""Compose the 4 December 2026 news front page (1024x1024)."""
import os

from PIL import Image, ImageDraw, ImageFont

ART = "../art1204"
SAROV = f"{ART}/media-generation-sarov-panel-0-73a89b34-7e6e-4d64-b1e0-f28177f1f80c.webp"
BITCOIN = f"{ART}/media-generation-bitcoin-panel-0-422a1092-d860-41e9-bcf0-85c1dc146f7e.webp"
GRAIN = f"{ART}/media-generation-grain-panel-0-8440f3ee-ac06-4601-976c-215a4d1ed395.webp"
HORMUZ = f"{ART}/media-generation-hormuz-panel-0-8dd64964-b1e2-4826-bc55-836daff261d2.webp"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (247, 242, 231)
INK = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (18, 38, 74)
GREY = (84, 84, 88)

W = H = 1024
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_crop(path, box_w, box_h, focus_x=0.5, focus_y=0.5):
    im = Image.open(path).convert("RGB")
    scale = max(box_w / im.width, box_h / im.height)
    nw, nh = round(im.width * scale), round(im.height * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = round((nw - box_w) * focus_x)
    y = round((nh - box_h) * focus_y)
    return im.crop((x, y, x + box_w, y + box_h))


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def panel(x, y, w, img_h, art, headline, caption, focus_x=0.5, focus_y=0.5,
          hsize=34, csize=20, tag=None):
    if art:
        img.paste(fit_crop(art, w, img_h, focus_x, focus_y), (x, y))
        d.rectangle([x, y, x + w - 1, y + img_h - 1], outline=INK, width=2)
    cy = y + img_h + 8
    if tag:
        tf = font(SANS, 17)
        tw = d.textlength(tag, font=tf) + 16
        d.rectangle([x, cy, x + tw, cy + 26], fill=RED)
        d.text((x + 8, cy + 3), tag, font=tf, fill=(255, 255, 255))
        cy += 32
    hf = font(SERIF, hsize)
    for line in wrap(headline, hf, w):
        d.text((x, cy), line, font=hf, fill=INK)
        cy += hsize + 4
    cf = font(SANS_R, csize)
    for line in wrap(caption, cf, w):
        d.text((x, cy), line, font=cf, fill=GREY)
        cy += csize + 5
    return cy


M = 28
# ---- Masthead ----
d.text((M, 12), "THE WORLD IN A DAY", font=font(SERIF, 48), fill=INK)
d.text((M, 68), "FRIDAY  ·  4 DECEMBER 2026", font=font(SANS, 27), fill=RED)
tag = "ONE IMAGE · FIVE STORIES"
tf = font(SANS, 19)
d.text((W - M - d.textlength(tag, font=tf), 72), tag, font=tf, fill=GREY)
d.line([M, 104, W - M, 104], fill=INK, width=4)
d.line([M, 110, W - M, 110], fill=INK, width=1)

# ---- Lead: Sarov nuclear centre fire ----
y = panel(M, 120, W - 2 * M, 170, SAROV,
          "FIRE KILLS FIVE AT RUSSIAN NUCLEAR CENTRE",
          "Five staff died at the Sarov weapons centre; officials say radiation is normal.",
          focus_x=0.5, focus_y=0.62, hsize=34, csize=20, tag="LEAD STORY")

# ---- Middle row: Bitcoin | Black Sea grain ----
col_w = (W - 2 * M - 18) // 2
y2 = panel(M, y + 8, col_w, 112, BITCOIN,
           "BITCOIN HITS TWO-YEAR LOW",
           "AI and quantum encryption fears drive crypto's sharpest sell-off in four years.",
           focus_x=0.55, focus_y=0.5, hsize=27, csize=18, tag="MARKETS")
y3 = panel(M + col_w + 18, y + 8, col_w, 112, GRAIN,
           "BLACK SEA ATTACKS TRAP GRAIN",
           "Strikes on shipping strand good harvests and threaten world food supplies.",
           focus_x=0.5, focus_y=0.55, hsize=27, csize=18, tag="FOOD SECURITY")

# ---- Bottom row: Hormuz | Kremlin transcript ----
y4 = max(y2, y3) + 10
rw = 590
y5 = panel(M, y4, rw, 102, HORMUZ,
           "TANKERS HIT MINES IN HORMUZ",
           "Iran says three tankers struck mines in the strait as Gulf shipping attacks surge.",
           focus_x=0.5, focus_y=0.5, hsize=26, csize=18, tag="ENERGY")

vx = M + rw + 18
vw = W - M - vx
fh = 102
# Transcript sheet with red stamp
d.rectangle([vx, y4, vx + vw, y4 + fh], fill=(252, 250, 244), outline=INK, width=2)
for i in range(5):
    ly = y4 + 14 + i * 16
    d.line([vx + 14, ly, vx + vw - 60 - (i % 2) * 40, ly], fill=(150, 150, 155), width=3)
stamp_f = font(SANS, 26)
sw = d.textlength("FAKE?", font=stamp_f) + 22
sx, sy = vx + vw - sw - 10, y4 + fh - 44
d.rectangle([sx, sy, sx + sw, sy + 38], outline=RED, width=4)
d.text((sx + 11, sy + 5), "FAKE?", font=stamp_f, fill=RED)
d.ellipse([vx + 16, y4 + fh - 40, vx + 52, y4 + fh - 12], fill=NAVY)
d.ellipse([vx + 58, y4 + fh - 40, vx + 94, y4 + fh - 12], fill=RED)
cy = y4 + fh + 8
tf2 = font(SANS, 17)
d.rectangle([vx, cy, vx + d.textlength("DISINFORMATION", font=tf2) + 16, cy + 26], fill=RED)
d.text((vx + 8, cy + 3), "DISINFORMATION", font=tf2, fill=(255, 255, 255))
cy += 32
hf = font(SERIF, 26)
for line in wrap("KREMLIN PUSHES 'FAKE' TRANSCRIPT", hf, vw):
    d.text((vx, cy), line, font=hf, fill=INK)
    cy += 30
cf = font(SANS_R, 18)
for line in wrap("Moscow amplifies a Macron–Burnham transcript London and Paris call fake.", cf, vw):
    d.text((vx, cy), line, font=cf, fill=GREY)
    cy += 23

# ---- Ticker ----
ty = max(y5, cy) + 10
d.line([M, ty, W - M, ty], fill=INK, width=2)
ticker = ("ALSO TODAY:  Canada unveils carbon-cutting plan  ·  "
          "Extreme summer weather cost EU €112bn  ·  "
          "Gaia unveils thousands of exoplanet candidates")
tf3 = font(SANS, 17)
ty += 8
for line in wrap(ticker, tf3, W - 2 * M):
    d.text((M, ty), line, font=tf3, fill=NAVY)
    ty += 22

img.save("entry.png", optimize=True)
print("saved entry.png", os.path.getsize("entry.png"), "bytes; ticker ends at y =", ty)
