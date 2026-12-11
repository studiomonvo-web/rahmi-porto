"""Generate PRAHARA key art (hero background + video poster) with Pillow."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
import random
import os

random.seed(7)
OUT = os.path.join(os.path.dirname(__file__), "..", "media")
W, H = 1920, 1080


def gradient(w, h, top, bottom):
    strip = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(h - 1, 1)
        strip.putpixel((0, y), tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return strip.resize((w, h))


def glow(size, color, alpha):
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pad = size // 4
    d.ellipse((pad, pad, size - pad, size - pad), fill=color + (alpha,))
    return layer.filter(ImageFilter.GaussianBlur(size // 10))


def make_base(w, h):
    img = gradient(w, h, (32, 18, 14), (8, 6, 6)).convert("RGBA")

    g1 = glow(int(h * 0.9), (255, 92, 48), 90)
    img.alpha_composite(g1, (int(w * 0.48), int(h * 0.28)))
    g2 = glow(int(h * 0.7), (150, 32, 18), 70)
    img.alpha_composite(g2, (int(w * -0.12), int(h * -0.05)))
    g3 = glow(int(h * 0.45), (255, 150, 90), 55)
    img.alpha_composite(g3, (int(w * 0.16), int(h * 0.55)))

    # horizon haze
    haze = Image.new("RGBA", (w, int(h * 0.18)), (0, 0, 0, 0))
    hz = ImageDraw.Draw(haze)
    for y in range(haze.height):
        a = int(30 * (math.sin(math.pi * y / max(haze.height - 1, 1)) ** 1.5))
        hz.line((0, y, w, y), fill=(255, 110, 60, a))
    img.alpha_composite(haze.filter(ImageFilter.GaussianBlur(24)), (0, int(h * 0.56)))

    # embers
    embers = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(embers)
    for _ in range(130):
        x = random.randint(0, w)
        y = random.randint(int(h * 0.15), h)
        r = random.choice([1, 1, 1, 2, 2, 3])
        a = random.randint(30, 120)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 140, 90, a))
    embers = embers.filter(ImageFilter.GaussianBlur(1.2))
    img.alpha_composite(embers)

    # diagonal light streak
    streak = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(streak)
    sd.polygon([(int(w * 0.62), 0), (int(w * 0.78), 0), (int(w * 0.38), h), (int(w * 0.22), h)],
               fill=(255, 170, 120, 14))
    img.alpha_composite(streak.filter(ImageFilter.GaussianBlur(40)))

    # vignette
    small = Image.new("L", (96, 54), 0)
    sd = ImageDraw.Draw(small)
    sd.ellipse((-20, -14, 116, 68), fill=255)
    mask = small.filter(ImageFilter.GaussianBlur(12)).resize((w, h))
    black = Image.new("RGBA", (w, h), (0, 0, 0, 190))
    img = Image.composite(img, Image.alpha_composite(img, black), mask)

    # grain
    noise = Image.effect_noise((w, h), 16).convert("RGB")
    img = Image.blend(img.convert("RGB"), noise, 0.045).convert("RGBA")
    return img


def tracked(draw, xy, text, font, fill, tracking=0, anchor_center=None):
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x, y = xy
    if anchor_center:
        x -= total / 2
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += cw + tracking
    return total


base = make_base(W, H)
base.convert("RGB").save(os.path.join(OUT, "prahara.jpg"), quality=86, optimize=True)

# --- video poster / title card ---
pw, ph = 1600, 900
poster = make_base(pw, ph)
d = ImageDraw.Draw(poster)
title_font = ImageFont.truetype(r"C:\Windows\Fonts\georgiab.ttf", 190)
sub_font = ImageFont.truetype(r"C:\Windows\Fonts\bahnschrift.ttf", 30)
small_font = ImageFont.truetype(r"C:\Windows\Fonts\bahnschrift.ttf", 19)

tracked(d, (pw / 2, ph * 0.33), "PRAHARA", title_font, (243, 238, 232, 255), tracking=18, anchor_center=True)
d.line((pw * 0.31, ph * 0.64, pw * 0.69, ph * 0.64), fill=(255, 122, 69, 170), width=2)
tracked(d, (pw / 2, ph * 0.68), "3D ACTION RPG", sub_font, (255, 140, 95, 255), tracking=14, anchor_center=True)
tracked(d, (pw / 2, ph * 0.80), "COMBAT  ·  BOSSES  ·  BEHAVIOR TREES", small_font, (200, 185, 175, 235), tracking=6, anchor_center=True)
poster.convert("RGB").save(os.path.join(OUT, "prahara-poster.jpg"), quality=88, optimize=True)

print("wrote prahara.jpg and prahara-poster.jpg")
