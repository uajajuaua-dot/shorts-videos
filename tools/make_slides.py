from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
W, H = 1080, 1920
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/opensans/OpenSans[wdth,wght].ttf"
def font(size):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_axes([100, 600])
    except Exception: pass
    return f
slides = [
 ("The house on Maple Lane", "had one window too many."),
 ("Every night, Lily counted", "the windows from her bed.\nEleven. Always eleven."),
 ("One night, she counted", "twelve."),
 ("The new window was in the attic,", "where no one had lived for years."),
 ("A small, pale light flickered inside.", "And something was gently waving."),
 ("She didn't wave back.", "She pulled the curtains tight and held her breath."),
 ("By morning, the curtains", "were open again."),
 ("Now Lily counts the windows", "every night. Twelve.\nAnd one is always watching."),
]
def background(seed, dark):
    random.seed(seed)
    img = Image.new("RGB", (W, H))
    px = img.load()
    for y in range(H):
        t = y / H
        r = int(18 + 14*(1-abs(t-0.4)))
        g = int(20 + 10*(1-abs(t-0.4)))
        b = int(34 + 22*(1-abs(t-0.4)))
        for x in range(0, W):
            px[x, y] = (r, g, b)
    # fog blobs
    fog = Image.new("L", (W//4, H//4), 0)
    fd = ImageDraw.Draw(fog)
    for _ in range(14):
        cx, cy = random.randint(0, W//4), random.randint(0, H//4)
        rr = random.randint(40, 120)
        fd.ellipse([cx-rr, cy-rr//2, cx+rr, cy+rr//2], fill=random.randint(40, 90))
    fog = fog.filter(ImageFilter.GaussianBlur(14)).resize((W, H))
    img = Image.composite(Image.new("RGB", (W, H), (120, 130, 150)), img, fog.point(lambda v: int(v*0.5)))
    # vignette
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-W*0.3, -H*0.2, W*1.3, H*1.2], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(180))
    img = Image.composite(img, Image.new("RGB", (W, H), (5, 5, 10)), vig)
    return img
def house(img, lit_attic=False, twelfth=False):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 240, 900, 840, 1420
    d.polygon([(x0-40, y0), ((x0+x1)//2, y0-260), (x1+40, y0)], fill=(14, 12, 20))
    d.rectangle([x0, y0, x1, y1], fill=(20, 18, 28))
    cols, rows = 3, 3
    ww, wh = 120, 150
    gapx = (x1-x0-40-cols*ww)//(cols+1)
    gapy = (y1-y0-40-rows*wh)//(rows+1)
    n = 0
    for r in range(rows):
        for c in range(cols):
            n += 1
            wx = x0 + 20 + gapx + c*(ww+gapx)
            wy = y0 + 20 + gapy + r*(wh+gapy)
            lit = (n % 4 == 0)
            col = (235, 200, 120) if lit else (40, 52, 70)
            d.rectangle([wx, wy, wx+ww, wy+wh], fill=col)
            d.line([wx+ww//2, wy, wx+ww//2, wy+wh], fill=(20,18,28), width=6)
            d.line([wx, wy+wh//2, wx+ww, wy+wh//2], fill=(20,18,28), width=6)
    if twelfth:
        # attic window glowing, faint figure shape
        ax, ay = (W//2)-70, y0-190
        d.rectangle([ax, ay, ax+140, ay+120], fill=(200, 225, 255))
        d.ellipse([ax+58, ay+30, ax+82, ay+60], fill=(245, 250, 255))
    return img
def text_block(img, title, body, ypos):
    d = ImageDraw.Draw(img)
    f1 = font(64); f2 = font(54)
    lines_t = title.split("\n")
    for i, ln in enumerate(lines_t):
        w = d.textlength(ln, font=f1)
        d.text(((W-w)/2, ypos + i*80), ln, font=f1, fill=(240, 236, 228))
    yb = ypos + len(lines_t)*80 + 60
    for i, ln in enumerate(body.split("\n")):
        w = d.textlength(ln, font=f2)
        d.text(((W-w)/2, yb + i*72), ln, font=f2, fill=(190, 186, 200))
    return img
for i, (t, b) in enumerate(slides):
    base = background(i+1, True)
    img = house(base, twelfth=(i >= 2 and i <= 3) or i==6)
    img = text_block(img, t, b, 260)
    img.save(f"/home/claude/work/scenes/s{i}.png", optimize=False)
print("ok", len(slides))
