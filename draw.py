#!/usr/bin/env python3
"""Render the Cutest Cat entry image (v1).

A ginger kitten peeks over a soft folded blanket in warm morning light,
one paw lifted, eyes fixed on a small butterfly drifting in a sunbeam.
Pure Pillow vector drawing, fully deterministic (no randomness, no time,
no network). Output: 1024x1024 PNG, entry.png next to this file.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
CREAM_TOP = (255, 243, 223)
CREAM_BOT = (247, 214, 172)
GLOW = (255, 226, 160)
FUR = (242, 178, 120)          # ginger
FUR_DARK = (224, 148, 88)
FUR_LIGHT = (250, 205, 155)
MUZZLE = (255, 232, 203)
PINK = (244, 150, 158)
PINK_DARK = (232, 120, 130)
BLANKET = (232, 158, 165)      # dusty rose
BLANKET_DARK = (214, 130, 140)
BLANKET_LIGHT = (244, 183, 188)
EYE_AMBER = (176, 110, 32)
EYE_GREEN = (96, 140, 90)
INK = (74, 52, 40)
WHISKER = (120, 90, 70)
BUTTERFLY = (255, 166, 66)
BUTTERFLY_DARK = (230, 120, 40)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(top, bottom):
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        c = lerp(top, bottom, y / (H - 1))
        for x in range(W):
            px[x, y] = c
    return img


def soft_ellipse(base, box, fill, blur=18):
    """Draw a blurred filled ellipse on an overlay and composite it."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.ellipse(box, fill=fill + (255,))
    ov = ov.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(ov)


def main():
    img = vertical_gradient(CREAM_TOP, CREAM_BOT).convert("RGBA")
    d = ImageDraw.Draw(img)

    # --- warm sun glow, upper right -------------------------------------
    soft_ellipse(img, (560, -260, 1180, 360), GLOW, blur=90)
    soft_ellipse(img, (700, -120, 1020, 200), (255, 244, 200), blur=60)

    # --- sunbeam diagonal (soft white band) ------------------------------
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(700, -40), (900, -40), (420, 1064), (220, 1064)],
               fill=(255, 250, 225, 95))
    beam = beam.filter(ImageFilter.GaussianBlur(26))
    img.alpha_composite(beam)
    d = ImageDraw.Draw(img)

    # --- dust motes in the beam ------------------------------------------
    for (x, y, r, a) in [(640, 260, 7, 150), (560, 380, 5, 120),
                         (720, 430, 6, 130), (480, 520, 4, 100),
                         (820, 300, 5, 120), (380, 640, 4, 90)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 252, 240, a))

    # --- butterfly (the kitten's whole world) ----------------------------
    # v2: moved up-right, clear of the ear, bigger — in v1 it hid behind
    # the right ear and the "watching a butterfly" moment did not read.
    bx, by = 852, 208
    s = 1.25  # wing scale
    def wx(dx):
        return bx + int(dx * s)
    def wy(dy):
        return by + int(dy * s)
    # wings: two rounded lobes each side
    d.ellipse([wx(-58), wy(-42), wx(-8), wy(6)], fill=BUTTERFLY)
    d.ellipse([wx(8), wy(-42), wx(58), wy(6)], fill=BUTTERFLY)
    d.ellipse([wx(-48), wy(2), wx(-8), wy(38)], fill=BUTTERFLY_DARK)
    d.ellipse([wx(8), wy(2), wx(48), wy(38)], fill=BUTTERFLY_DARK)
    d.ellipse([wx(-40), wy(-30), wx(-16), wy(-6)], fill=(255, 210, 130))
    d.ellipse([wx(16), wy(-30), wx(40), wy(-6)], fill=(255, 210, 130))
    d.rounded_rectangle([wx(-7), wy(-26), wx(7), wy(34)], radius=7, fill=INK)
    d.arc([wx(-26), wy(-66), wx(2), wy(-26)], start=200, end=330, fill=INK, width=4)
    d.arc([wx(-2), wy(-66), wx(26), wy(-26)], start=210, end=340, fill=INK, width=4)

    # --- kitten ears (behind head) ---------------------------------------
    # left ear
    d.polygon([(268, 300), (330, 118), (452, 268)], fill=FUR)
    d.polygon([(308, 262), (342, 168), (414, 252)], fill=PINK)
    # right ear
    d.polygon([(756, 300), (694, 118), (572, 268)], fill=FUR)
    d.polygon([(716, 262), (682, 168), (610, 252)], fill=PINK)

    # --- head ------------------------------------------------------------
    d.ellipse([232, 210, 792, 700], fill=FUR)
    # forehead stripes
    for (x0, y0, x1, y1) in [(430, 250, 470, 300), (500, 238, 512, 296),
                             (570, 250, 548, 300)]:
        d.line([x0, y0, x1, y1], fill=FUR_DARK, width=14)
    # cheek fur tufts
    d.polygon([(232, 470), (272, 500), (238, 540)], fill=FUR)
    d.polygon([(792, 470), (752, 500), (786, 540)], fill=FUR)

    # muzzle: lighter patch
    d.ellipse([382, 520, 642, 690], fill=MUZZLE)
    # blush
    soft_ellipse(img, (300, 540, 390, 600), (244, 150, 158), blur=12)
    soft_ellipse(img, (634, 540, 724, 600), (244, 150, 158), blur=12)
    d = ImageDraw.Draw(img)

    # --- eyes: huge, glossy, looking up at the butterfly ----------------
    for cx in (392, 632):
        # eye white / rim
        d.ellipse([cx - 66, 400, cx + 66, 532], fill=(255, 250, 240))
        # iris (amber ring)
        d.ellipse([cx - 52, 414, cx + 52, 518], fill=EYE_AMBER)
        # pupil, shifted up-right toward the butterfly
        d.ellipse([cx - 16, 424, cx + 40, 500], fill=(38, 26, 20))
        # big glossy highlight
        d.ellipse([cx - 34, 420, cx - 2, 452], fill=(255, 255, 255))
        d.ellipse([cx + 18, 478, cx + 36, 496], fill=(255, 255, 255))
        # upper lash line
        d.arc([cx - 66, 400, cx + 66, 532], start=180, end=360, fill=INK, width=7)

    # --- nose + mouth -----------------------------------------------------
    d.polygon([(492, 566), (532, 566), (512, 592)], fill=PINK_DARK)
    d.arc([462, 588, 512, 632], start=0, end=180, fill=INK, width=5)
    d.arc([512, 588, 562, 632], start=0, end=180, fill=INK, width=5)

    # --- whiskers ---------------------------------------------------------
    for (x0, y0, x1, y1) in [(300, 560, 170, 530), (302, 590, 176, 590),
                             (304, 618, 182, 650)]:
        d.line([x0, y0, x1, y1], fill=WHISKER, width=5)
    for (x0, y0, x1, y1) in [(724, 560, 854, 530), (722, 590, 848, 590),
                             (720, 618, 842, 650)]:
        d.line([x0, y0, x1, y1], fill=WHISKER, width=5)

    # --- blanket (kitten peeks over it) -----------------------------------
    # soft shadow under the blanket fold
    soft_ellipse(img, (60, 690, 964, 780), (190, 120, 100), blur=16)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([40, 700, 984, 1064], radius=46, fill=BLANKET)
    d.rounded_rectangle([40, 700, 984, 800], radius=46, fill=BLANKET_LIGHT)
    d.rectangle([40, 748, 984, 800], fill=BLANKET_LIGHT)
    # stitched dashed line
    for x in range(70, 960, 34):
        d.line([x, 836, x + 18, 836], fill=BLANKET_DARK, width=5)
    # blanket stripes
    d.rectangle([40, 900, 984, 936], fill=BLANKET_DARK)
    d.rectangle([40, 968, 984, 1000], fill=(226, 148, 156))

    # paws draped over the blanket edge (v2: the "lifted paw" from v1 was
    # hidden behind the blanket and read as a stray blob, so it is gone —
    # the two draped paws carry the moment on their own)
    for cx in (392, 632):
        d.ellipse([cx - 62, 668, cx + 62, 770], fill=FUR_LIGHT)
        d.ellipse([cx - 62, 668, cx + 62, 716], fill=FUR)
        for dx in (-28, 0, 28):
            d.line([cx + dx, 736, cx + dx, 766], fill=FUR_DARK, width=4)

    # --- soft vignette ----------------------------------------------------
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, H], outline=(120, 70, 40, 46), width=60)
    vig = vig.filter(ImageFilter.GaussianBlur(40))
    img.alpha_composite(vig)

    img.convert("RGB").save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
