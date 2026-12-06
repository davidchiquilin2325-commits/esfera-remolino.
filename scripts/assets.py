import math, os, sys
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
S = 2            # supersampling: images are 2x the scene size
W = 450*S; C = W/2

def dash_field(mode):
    img = Image.new("RGBA", (W, W), (0,0,0,0)); d = ImageDraw.Draw(img)
    step = 19*S
    rows = int(W/step)+2
    for i in range(-rows, rows):
        for j in range(-rows, rows):
            # hex-ish grid
            x = C + (j + (i%2)*0.5)*step; y = C + i*step*0.87
            dx, dy = x-C, y-C; r = math.hypot(dx, dy)
            if r > C-6*S or r < 30*S: continue
            a = math.atan2(dy, dx)
            if mode == "remolino":
                # flow lines bending around the centre, like a vortex
                ang = a + math.pi/2 - 0.75 + 0.45*math.sin(2*a + 0.8) + 0.5*math.exp(-r/(120*S))
            else:  # rayos
                ang = a
            ln = (4 + 9*min(1, r/(C*0.8)))*S
            # brighter towards upper right, dim towards centre and edge
            bright = 0.18 + 0.82*(0.5+0.5*math.cos(a + math.pi/4))**1.5
            bright *= min(1, (r-30*S)/(60*S)) * (0.55 + 0.45*min(1, r/(C*0.6)))
            alpha = int(255*max(0.12, min(1, bright)))
            ex, ey = math.cos(ang)*ln/2, math.sin(ang)*ln/2
            d.line([(x-ex, y-ey), (x+ex, y+ey)], fill=(255,255,255,alpha), width=int(3.2*S))
    return img

def pill(w, h, outline, fill_alpha):
    im = Image.new("RGBA", (w*S, h*S), (0,0,0,0)); d = ImageDraw.Draw(im)
    rad = w*S/2
    if fill_alpha:
        d.rounded_rectangle([0,0,w*S-1,h*S-1], radius=rad, fill=(255,255,255,fill_alpha))
    if outline:
        d.rounded_rectangle([0,0,w*S-1,h*S-1], radius=rad, outline=(255,255,255,255), width=int(outline*S))
    return im

def hand(w, length, gap, style):
    # vertical hand, pivot at bottom centre; 'gap' px left empty near the pivot
    im = Image.new("RGBA", (w*S, (length)*S), (0,0,0,0))
    body = {"capsula": pill(w, length-gap, 3.5, 70),
            "solida":  pill(w, length-gap, 0, 255),
            "fina":    pill(max(6, w//3), length-gap, 0, 255)}[style]
    im.paste(body, ((im.width-body.width)//2, 0), body)
    return im

def second_hand():
    L, T = 205, 45          # tip length and tail length from pivot
    im = Image.new("RGBA", (16*S, (L+T)*S), (0,0,0,0)); d = ImageDraw.Draw(im)
    cx = im.width/2; py = L*S
    d.line([(cx, 0), (cx, py-7*S)], fill="white", width=int(2.5*S))
    d.line([(cx, py+7*S), (cx, im.height)], fill="white", width=int(2.5*S))
    d.ellipse([cx-6*S, py-6*S, cx+6*S, py+6*S], outline="white", width=int(2.5*S))
    return im

def glow(size):
    n = size*S; im = Image.new("RGBA", (n, n), (0,0,0,0)); d = ImageDraw.Draw(im)
    for k in range(40):            # soft halo
        r = n/2 - k*n/160
        d.ellipse([n/2-r, n/2-r, n/2+r, n/2+r], fill=(255,255,255,int(4+k*1.1)))
    r = n*0.36
    d.ellipse([n/2-r, n/2-r, n/2+r, n/2+r], fill=(0,0,0,0))        # clear core
    d.ellipse([n/2-r, n/2-r, n/2+r, n/2+r], outline=(255,255,255,220), width=int(2*S))
    return im.filter(ImageFilter.GaussianBlur(0.6*S))

dash_field("remolino").save(f"{OUT}/patron_remolino.png")
dash_field("rayos").save(f"{OUT}/patron_rayos.png")
for st in ("capsula", "solida", "fina"):
    hand(24, 128, 12, st).save(f"{OUT}/hora_{st}.png")
    hand(20, 200, 12, st).save(f"{OUT}/minuto_{st}.png")
second_hand().save(f"{OUT}/segundero.png")
glow(96).save(f"{OUT}/fondo_widget.png")
