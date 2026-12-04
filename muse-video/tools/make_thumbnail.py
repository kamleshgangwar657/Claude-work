# Thumbnail: python3 tools/make_thumbnail.py <dir with fonts/ (Mukta ExtraBold + Yatra One Devanagari, Anton) and fr/ frames> <out.jpg>
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
S = sys.argv[1]; F = S + "/fonts/"
W, H = 1280, 720
shiva = Image.open(S + "/fr/S03_C2_5.png").convert("RGB")
jal = Image.open(S + "/fr/S11_C1_5.png").convert("RGB")

def prep(im, box, zoom):
    im = im.crop(box).resize((int((box[2]-box[0])*zoom), int((box[3]-box[1])*zoom)), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.18); im = ImageEnhance.Color(im).enhance(1.25)
    return ImageEnhance.Sharpness(im).enhance(1.4)

# Shiva: face + fire on the left; Jalandhara: face on the right
L = prep(shiva, (120, 0, 1040, 720), 1.0)          # 920x720
R = prep(jal, (330, 0, 1250, 720), 1.0)            # 920x720
canvas = Image.new("RGB", (W, H))
canvas.paste(L, (-40, 0))
# diagonal mask for the right side
mask = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mask)
md.polygon([(700, 0), (W, 0), (W, H), (560, H)], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(2))
right = Image.new("RGB", (W, H)); right.paste(R, (W - 920 + 40, 0))
# push Jalandhara toward red, Shiva side toward fiery blue
r, g, b = right.split(); right = Image.merge("RGB", (r.point(lambda v: min(255, int(v*1.15))), g.point(lambda v: int(v*0.9)), b.point(lambda v: int(v*0.9))))
canvas = Image.composite(right, canvas, mask)

# glowing fiery crack along the split
glow = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(glow)
gd.line([(700, 0), (560, H)], fill=(255, 140, 20), width=26)
glow = glow.filter(ImageFilter.GaussianBlur(18))
canvas = ImageChops.add(canvas, glow)
d = ImageDraw.Draw(canvas)
d.line([(700, 0), (560, H)], fill=(255, 235, 170), width=5)

# vignette
vig = Image.new("L", (W, H), 0); vd = ImageDraw.Draw(vig)
vd.ellipse((-250, -200, W + 250, H + 200), fill=255); vig = vig.filter(ImageFilter.GaussianBlur(120))
canvas = Image.composite(canvas, Image.new("RGB", (W, H), (0, 0, 0)), vig)

d = ImageDraw.Draw(canvas)
def text(xy, s, font, fill, stroke=10, anchor="la"):
    d.text(xy, s, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0), anchor=anchor, features=["-kern"])

# VS badge in the middle of the crack
anton = ImageFont.truetype(F + "anton.ttf", 150)
cx, cy = 632, 380
badge = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(badge)
bd.ellipse((cx-95, cy-95, cx+95, cy+95), fill=(200, 20, 10, 255), outline=(255, 215, 0, 255), width=8)
canvas.paste(badge, (0, 0), badge); d = ImageDraw.Draw(canvas)
d.text((cx, cy+4), "VS", font=anton, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0), anchor="mm")

# hook text (top-left and top-right), names at the bottom
big = ImageFont.truetype(F + "mukta_deva.ttf", 112)
name = ImageFont.truetype(F + "yatra_deva.ttf", 92)
text((40, 6), "शिव से जन्मा", big, (255, 255, 255), 11)
ex = ImageFont.truetype(F + "anton.ttf", 104)
text((W - 34, 22), "!", ex, (255, 214, 0), 9, anchor="ra")
bx = d.textbbox((W - 34, 22), "!", font=ex, anchor="ra")
text((bx[0] - 6, 6), "शिव से लड़ा", big, (255, 214, 0), 11, anchor="ra")

# name plates
def plate(x, y, s, col, anchor):
    bb = d.textbbox((x, y), s, font=name, anchor=anchor, stroke_width=8)
    pad = 16
    d.rounded_rectangle((bb[0]-pad, bb[1]-pad//2, bb[2]+pad, bb[3]+pad//2), radius=18, fill=col)
    d.text((x, y), s, font=name, fill=(255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0), anchor=anchor)
plate(60, H - 40, "महादेव", (20, 70, 170), "ls")
plate(W - 60, H - 40, "जलंधर", (170, 15, 15), "rs")
canvas.save(sys.argv[2], quality=95)
