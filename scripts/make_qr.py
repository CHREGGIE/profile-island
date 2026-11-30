"""Build print-ready QR exports (SVG + PNG) with the short link set underneath."""
# Usage: pip install segno fonttools pillow && python scripts/make_qr.py qr
import sys
import segno
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFont

URL = "https://profileisland.com/c/card"
CAPTION = "profileisland.com/c/card"
FONT = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
OUT = sys.argv[1]

qr = segno.make(URL, error="q", micro=False)
matrix = [list(row) for row in qr.matrix]
n = len(matrix)
QZ = 4                     # quiet zone in modules (QR spec minimum)
CAP_GAP = 0.6              # gap between code and caption, in modules
CAP_SIZE = 2.4             # caption cap-height-ish size, in modules
W = n + 2 * QZ
H = n + QZ + CAP_GAP + CAP_SIZE + QZ * 0.75

# ---------- SVG (vector, caption outlined so no font is needed to print) ----------
d = []
for y, row in enumerate(matrix):
    x = 0
    while x < n:
        if row[x]:
            start = x
            while x < n and row[x]:
                x += 1
            d.append(f"M{start + QZ} {y + QZ}h{x - start}v1h-{x - start}z")
        else:
            x += 1

font = TTFont(FONT)
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upm = font["head"].unitsPerEm
cap_h = font["OS/2"].sCapHeight or 0.7 * upm
advance = sum(gs[cmap[ord(c)]].width for c in CAPTION)
# scale so the caption spans ~ the code width, but no taller than CAP_SIZE
scale = min((n * 0.98) / advance, CAP_SIZE / cap_h)
text_w = advance * scale
baseline = QZ + n + CAP_GAP + cap_h * scale
pen = SVGPathPen(gs)
x_off = (W - text_w) / 2
cursor = 0
for c in CAPTION:
    g = gs[cmap[ord(c)]]
    tp = TransformPen(pen, (scale, 0, 0, -scale, x_off + cursor * scale, baseline))
    g.draw(tp)
    cursor += g.width
H = baseline + QZ * 0.75

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.3f}" '
    f'width="{W * 10}mm" height="{H * 10:.1f}mm" shape-rendering="crispEdges">\n'
    f'<title>QR code: {CAPTION}</title>\n'
    f'<rect width="{W}" height="{H:.3f}" fill="#fff"/>\n'
    f'<path fill="#000" d="{"".join(d)}"/>\n'
    f'<path fill="#000" shape-rendering="geometricPrecision" d="{pen.getCommands()}"/>\n'
    f'</svg>\n'
)
# Physical size: 1 module = 1 mm default; scaled freely since it is vector.
svg = svg.replace(f'width="{W * 10}mm" height="{H * 10:.1f}mm"', f'width="{W}mm" height="{H:.1f}mm"')
open(f"{OUT}/qr-card.svg", "w").write(svg)

# ---------- PNG (high resolution raster) ----------
U = 64                      # pixels per module
img = Image.new("RGB", (W * U, round(H * U)), "white")
dr = ImageDraw.Draw(img)
for y, row in enumerate(matrix):
    for x, v in enumerate(row):
        if v:
            dr.rectangle([(x + QZ) * U, (y + QZ) * U, (x + QZ + 1) * U - 1, (y + QZ + 1) * U - 1], fill="black")
px = round(scale * upm * U)  # font size in px matching the SVG scale
f = ImageFont.truetype(FONT, px)
tw = dr.textlength(CAPTION, font=f)
dr.text(((W * U - tw) / 2, baseline * U), CAPTION, font=f, fill="black", anchor="ls")
img.save(f"{OUT}/qr-card.png", dpi=(600, 600), optimize=True)
print(f"version={qr.version} error={qr.error} modules={n} png={img.size}")
