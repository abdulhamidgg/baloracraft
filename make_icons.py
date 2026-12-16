"""Draws the Balora Craft app icons (isometric grass block with a crystal sword).

Run:  python make_icons.py
Writes icon-512.png, icon-192.png, apple-touch-icon.png (180) and favicon-32.png.
"""
import random
from PIL import Image, ImageDraw, ImageFilter

S = 1024  # draw large, then scale down


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def texture(kind, n=16, seed=1):
    rnd = random.Random(seed)
    img = Image.new("RGBA", (n, n))
    px = img.load()
    for y in range(n):
        for x in range(n):
            if kind == "top":
                base = (95, 174, 78)
                k = 0.82 + rnd.random() * 0.32
            elif kind == "side":
                edge = 3 + int(rnd.random() * 2.4) if True else 3
                if y < edge:
                    base, k = (95, 174, 78), 0.78 + rnd.random() * 0.25
                else:
                    base, k = (138, 93, 59), 0.82 + rnd.random() * 0.3
                    if rnd.random() > 0.9:
                        k *= 0.78
            px[x, y] = tuple(min(255, int(c * k)) for c in base) + (255,)
    return img


def face(dst, tex, quad, dark):
    """Map a 16x16 texture onto a parallelogram (affine) given 3 corners."""
    (x0, y0), (x1, y1), (x3, y3) = quad  # top-left, top-right, bottom-left
    t = tex.convert("RGBA")
    n = t.size[0]
    # solve affine for PIL (inverse mapping: dst -> src)
    ax, ay = (x1 - x0) / n, (y1 - y0) / n
    bx, by = (x3 - x0) / n, (y3 - y0) / n
    det = ax * by - ay * bx
    ia, ib = by / det, -bx / det
    ic, id_ = -ay / det, ax / det
    coeffs = (ia, ib, -(ia * x0 + ib * y0), ic, id_, -(ic * x0 + id_ * y0))
    warped = t.transform(dst.size, Image.AFFINE, coeffs, resample=Image.NEAREST)
    if dark:
        shade = Image.new("RGBA", dst.size, (0, 0, 0, int(255 * dark)))
        mask = warped.split()[3]
        warped = Image.composite(Image.alpha_composite(warped, shade), warped, mask)
    dst.alpha_composite(warped)


def draw_icon():
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    # rounded-square background with a dusk sky gradient
    bg = Image.new("RGBA", (S, S))
    d = ImageDraw.Draw(bg)
    top, bot = (32, 38, 92), (255, 150, 82)
    for y in range(S):
        t = y / S
        c = lerp(top, bot, t ** 1.6)
        d.line([(0, y), (S, y)], fill=c + (255,))
    # soft sun glow
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([S * 0.18, S * 0.48, S * 0.82, S * 1.12], fill=(255, 214, 120, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(S * 0.08))
    bg.alpha_composite(glow)
    # stars
    rnd = random.Random(7)
    for _ in range(40):
        x, y = rnd.random() * S, rnd.random() * S * 0.42
        r = rnd.choice([2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 200))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.22), fill=255)
    img.paste(bg, (0, 0), mask)

    # isometric grass block
    cx, cy, w = S * 0.5, S * 0.47, S * 0.26
    top_c = (cx, cy - w * 0.58)
    left = (cx - w, cy - w * 0.0)
    right = (cx + w, cy - w * 0.0)
    mid = (cx, cy + w * 0.58)
    h = w * 1.18
    tt, ts = texture("top", seed=3), texture("side", seed=5)
    # shadow
    sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([cx - w * 1.1, cy + h * 0.7, cx + w * 1.1, cy + h * 1.05], fill=(0, 0, 0, 120))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(S * 0.02)))
    face(img, tt, (left, top_c, mid), 0)
    face(img, ts, (left, mid, (left[0], left[1] + h)), 0.30)
    face(img, ts, (mid, right, (mid[0], mid[1] + h)), 0.14)
    # outline
    od = ImageDraw.Draw(img)
    lw = int(S * 0.012)
    pts = [top_c, right, (right[0], right[1] + h), (mid[0], mid[1] + h), (left[0], left[1] + h), left, top_c]
    od.line(pts, fill=(20, 16, 36, 255), width=lw, joint="curve")
    od.line([left, mid, right], fill=(20, 16, 36, 160), width=lw // 2)
    od.line([mid, (mid[0], mid[1] + h)], fill=(20, 16, 36, 160), width=lw // 2)

    # crystal sword stuck in the block
    sw = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sw)
    # blade points down into the top face; hilt and grip stick up
    tipx, tipy = cx, top_c[1] + w * 0.55
    hy = tipy - S * 0.27
    blade = [(tipx - S * 0.034, hy), (tipx + S * 0.034, hy), (tipx + S * 0.034, tipy - S * 0.04), (tipx, tipy), (tipx - S * 0.034, tipy - S * 0.04)]
    sd.polygon(blade, fill=(95, 232, 224, 255), outline=(16, 60, 70, 255))
    sd.polygon([(tipx, hy), (tipx + S * 0.034, hy), (tipx + S * 0.034, tipy - S * 0.04), (tipx, tipy)], fill=(60, 186, 180, 255))
    sd.rectangle([tipx - S * 0.10, hy - S * 0.035, tipx + S * 0.10, hy], fill=(242, 193, 58, 255), outline=(90, 60, 10, 255))
    sd.rectangle([tipx - S * 0.022, hy - S * 0.13, tipx + S * 0.022, hy - S * 0.035], fill=(122, 82, 50, 255), outline=(50, 30, 15, 255))
    sd.ellipse([tipx - S * 0.034, hy - S * 0.175, tipx + S * 0.034, hy - S * 0.115], fill=(242, 193, 58, 255), outline=(90, 60, 10, 255))
    sw = sw.rotate(12, center=(tipx, tipy), resample=Image.BICUBIC)
    shine = sw.filter(ImageFilter.GaussianBlur(S * 0.018))
    img.alpha_composite(Image.eval(shine, lambda v: v // 2))
    img.alpha_composite(sw)
    return img


if __name__ == "__main__":
    big = draw_icon()
    for name, size in [("icon-512.png", 512), ("icon-192.png", 192), ("apple-touch-icon.png", 180), ("favicon-32.png", 32)]:
        big.resize((size, size), Image.LANCZOS).save(name, optimize=True)
        print("wrote", name)
