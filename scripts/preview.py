import sys
from PIL import Image, ImageDraw, ImageChops
D = "app/src/main/res/drawable-nodpi/"; S = 2; W = 450*S
pat, hc, mc, sc = [tuple(int(h[i:i+2],16) for i in (3,5,7)) for h in sys.argv[1].split()]
out = sys.argv[2]; size = int(sys.argv[3])
def tint(im, c):
    im = im.convert("RGBA"); r,g,b,a = im.split()
    col = Image.new("RGBA", im.size, c+(255,))
    col.putalpha(a); return col
def hand(base, name, c, x, y, w, h, py, ang):
    im = tint(Image.open(D+name), c).resize((w*S, h*S))
    canvas = Image.new("RGBA", (W, W), (0,0,0,0)); canvas.paste(im, (x*S, y*S), im)
    base.alpha_composite(canvas.rotate(-ang, center=(225*S, 225*S), resample=Image.BICUBIC))
bg = Image.new("RGBA", (W, W), (0,0,0,255))
bg.alpha_composite(tint(Image.open(D+"patron_remolino.png"), pat))
for cy, label in ((112, "DOM 6"), (338, "6.240")):
    g = tint(Image.open(D+"fondo_widget.png"), sc).resize((96*S, 96*S))
    ImageDraw.Draw(bg).ellipse([(225-35)*S,(cy-35)*S,(225+35)*S,(cy+35)*S], fill=(14,11,22,255))
    bg.alpha_composite(g, ((225-48)*S, (cy-48)*S))
    d = ImageDraw.Draw(bg); d.text((225*S, cy*S), label, fill="white", anchor="mm", font_size=20*S)
hand(bg, "hora_capsula.png", hc, 213, 97, 24, 128, 1.0, (10+8/60)*30)
hand(bg, "minuto_capsula.png", mc, 215, 25, 20, 200, 1.0, 8.5*6)
hand(bg, "segundero.png", sc, 217, 20, 16, 250, 0.82, 32*6)
mask = Image.new("L", (W, W), 0); ImageDraw.Draw(mask).ellipse([0,0,W-1,W-1], fill=255)
res = Image.new("RGBA", (W, W), (0,0,0,0)); res.paste(bg, (0,0), mask)
res.resize((size, size), Image.LANCZOS).save(out)
