#!/usr/bin/env python3
"""Draw one cute puppy, entirely with code (Pillow shapes).

Writes a 1024x1024 PNG to the given path. Draws at 2x resolution and
downscales with LANCZOS so every curve is smooth. No network, no clock,
no randomness: two runs produce identical bytes.

The puppy: a big front-facing cartoon pup with floppy caramel ears, huge
glossy eyes, a tiny nose, tongue out, rosy cheeks, a red collar with a
gold tag, and little paws at the bottom — on a soft warm-cream background
with faint paw prints and floating hearts.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor; final image is 1024x1024


def sc(*coords):
    """Scale 1024-space coordinates to drawing resolution."""
    return tuple(c * S for c in coords)


# ---- palette -------------------------------------------------------------
BG = (255, 241, 220)        # warm cream background
BG_GLOW = (255, 227, 179)   # soft glow behind the puppy
FUR = (247, 220, 168)       # light caramel head
FUR_LIGHT = (251, 239, 210)  # pale muzzle / chest
EAR = (185, 122, 62)        # caramel floppy ears
EAR_INNER = (217, 154, 91)  # inner ear
PATCH = (224, 164, 88)      # caramel patch over one eye
OUTLINE = (138, 90, 43)     # soft brown outline (never black)
NOSE = (62, 36, 23)         # dark brown nose
EYE = (46, 26, 14)          # near-black brown eyes
TONGUE = (242, 125, 157)    # pink tongue
TONGUE_LINE = (217, 95, 126)
BLUSH = (245, 163, 176)
COLLAR = (228, 87, 46)      # red-orange collar
TAG = (245, 185, 66)        # gold tag
HEART = (240, 98, 146)      # pink heart
PAW_FAINT = (214, 164, 110)


def ellipse(draw, box, **kw):
    draw.ellipse(sc(*box), **kw)


def polygon(draw, points, **kw):
    draw.polygon([sc(*p) for p in points], **kw)


def arc(draw, box, start, end, **kw):
    draw.arc(sc(*box), start, end, **kw)


def line(draw, points, **kw):
    draw.line([sc(*p) for p in points], **kw)


def rounded_rect(draw, box, radius, **kw):
    draw.rounded_rectangle(sc(*box), radius=radius * S, **kw)


def draw_heart(draw, cx, cy, size, color, outline=None):
    """A small heart centred at (cx, cy), `size` is half-width."""
    r = size * 0.55
    # two lobes
    ellipse(draw, (cx - size, cy - size * 0.55, cx - size + 2 * r,
                   cy - size * 0.55 + 2 * r), fill=color)
    ellipse(draw, (cx + size - 2 * r, cy - size * 0.55, cx + size,
                   cy - size * 0.55 + 2 * r), fill=color)
    # bottom point
    polygon(draw, [(cx - size, cy - size * 0.05),
                   (cx + size, cy - size * 0.05),
                   (cx, cy + size * 1.05)], fill=color)


def draw_paw_print(draw, cx, cy, size, color):
    """A tiny paw print: one pad + three toes."""
    ellipse(draw, (cx - size * 0.42, cy - size * 0.05,
                   cx + size * 0.42, cy + size * 0.55), fill=color)
    for dx, dy in ((-0.55, -0.55), (0.0, -0.75), (0.55, -0.55)):
        ellipse(draw, (cx + dx * size - size * 0.16,
                       cy + dy * size - size * 0.16,
                       cx + dx * size + size * 0.16,
                       cy + dy * size + size * 0.16), fill=color)


def floppy_ear(angle_deg):
    """One floppy ear as an RGBA layer: a rotated ellipse, inner ear cut in."""
    w, h = 300, 560
    layer = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([20 * S, 20 * S, (w - 20) * S, (h - 20) * S],
              fill=EAR + (255,), outline=OUTLINE + (255,), width=8 * S)
    d.ellipse([78 * S, 110 * S, (w - 78) * S, (h - 90) * S],
              fill=EAR_INNER + (255,))
    layer = layer.rotate(angle_deg, expand=True, resample=Image.BICUBIC)
    return layer


def draw_puppy(path):
    W = H = 1024 * S
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ---- soft background glow -------------------------------------------
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, alpha in ((430, 60), (380, 80), (320, 110)):
        gd.ellipse(sc(512 - r, 500 - r, 512 + r, 500 + r),
                   fill=BG_GLOW + (alpha,))
    glow = glow.filter(ImageFilter.GaussianBlur(30 * S))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"),
              (0, 0))
    draw = ImageDraw.Draw(img)

    # ---- faint background decorations ------------------------------------
    deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(deco)
    draw_paw_print(dd, 120, 180, 46, PAW_FAINT + (70,))
    draw_paw_print(dd, 905, 150, 40, PAW_FAINT + (70,))
    draw_paw_print(dd, 900, 880, 44, PAW_FAINT + (60,))
    draw_paw_print(dd, 110, 850, 40, PAW_FAINT + (60,))
    draw_heart(dd, 880, 330, 26, HEART + (60,))
    draw_heart(dd, 130, 420, 20, HEART + (55,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), deco).convert("RGB"),
              (0, 0))
    draw = ImageDraw.Draw(img)

    # ---- floppy ears (behind the head) ------------------------------------
    # Paste each rotated ear layer by its centre so the top tucks behind
    # the head and the tip flops out and down.
    left_ear = floppy_ear(28)
    lx, ly = sc(318, 468)
    img.paste(left_ear, (lx - left_ear.width // 2, ly - left_ear.height // 2),
              left_ear)
    right_ear = floppy_ear(-28)
    rx, ry = sc(706, 468)
    img.paste(right_ear, (rx - right_ear.width // 2,
                          ry - right_ear.height // 2), right_ear)
    draw = ImageDraw.Draw(img)

    # ---- head --------------------------------------------------------------
    ellipse(draw, (202, 190, 822, 770), fill=FUR, outline=OUTLINE,
            width=7 * S)

    # ---- forehead tuft ------------------------------------------------------
    polygon(draw, [(470, 215), (492, 168), (512, 212), (532, 166),
                   (556, 214)], fill=FUR, outline=OUTLINE)
    # cover the tuft's bottom edge so it blends into the head
    ellipse(draw, (440, 185, 584, 250), fill=FUR)

    # ---- caramel patch over the left eye ------------------------------------
    ellipse(draw, (272, 380, 448, 560), fill=PATCH)

    # ---- muzzle ---------------------------------------------------------------
    ellipse(draw, (330, 540, 694, 740), fill=FUR_LIGHT, outline=OUTLINE,
            width=5 * S)

    # ---- eyes: huge, glossy, wide apart ---------------------------------------
    for cx in (368, 656):
        ellipse(draw, (cx - 62, 418, cx + 62, 542), fill=EYE)
        # big white highlight, upper left
        ellipse(draw, (cx - 42, 436, cx - 2, 476), fill=(255, 255, 255))
        # tiny second sparkle, lower right
        ellipse(draw, (cx + 18, 500, cx + 36, 518), fill=(255, 255, 255))

    # ---- happy eyebrows ---------------------------------------------------------
    arc(draw, (318, 372, 418, 432), 200, 340, fill=OUTLINE, width=7 * S)
    arc(draw, (606, 372, 706, 432), 200, 340, fill=OUTLINE, width=7 * S)

    # ---- nose: wide, rounded, glossy -----------------------------------------
    ellipse(draw, (462, 552, 562, 600), fill=NOSE)
    polygon(draw, [(478, 588), (546, 588), (512, 616)], fill=NOSE)
    ellipse(draw, (480, 556, 504, 574), fill=(255, 255, 255))

    # ---- tongue sticking out -------------------------------------------------------
    ellipse(draw, (470, 640, 554, 736), fill=TONGUE, outline=OUTLINE,
            width=5 * S)
    line(draw, [(512, 660), (512, 726)], fill=TONGUE_LINE, width=5 * S)

    # ---- mouth: little "w" over the tongue -----------------------------------------
    arc(draw, (452, 600, 512, 664), 10, 170, fill=OUTLINE, width=6 * S)
    arc(draw, (512, 600, 572, 664), 10, 170, fill=OUTLINE, width=6 * S)

    # ---- rosy cheeks ------------------------------------------------------------------
    blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    ellipse(bd, (252, 580, 352, 640), fill=BLUSH + (150,))
    ellipse(bd, (672, 580, 772, 640), fill=BLUSH + (150,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), blush).convert("RGB"),
              (0, 0))
    draw = ImageDraw.Draw(img)

    # ---- red collar + gold tag (tucked under the chin) -------------------------
    arc(draw, (330, 686, 694, 816), 15, 165, fill=COLLAR, width=22 * S)
    ellipse(draw, (488, 788, 536, 836), fill=TAG, outline=OUTLINE,
            width=4 * S)
    ellipse(draw, (504, 804, 520, 820), fill=OUTLINE)

    # ---- front paws at the bottom --------------------------------------------------------
    for cx in (330, 694):
        ellipse(draw, (cx - 100, 828, cx + 100, 952), fill=FUR_LIGHT,
                outline=OUTLINE, width=6 * S)
        for dx in (-38, 0, 38):
            line(draw, [(cx + dx, 876), (cx + dx, 920)], fill=OUTLINE,
                 width=5 * S)

    # ---- floating hearts -------------------------------------------------------------------
    draw_heart(draw, 838, 168, 34, HEART)
    draw_heart(draw, 176, 148, 24, HEART)

    # ---- downscale to the required 1024x1024 ----------------------------------------------
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(path, format="PNG", optimize=True)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    draw_puppy(out)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")
