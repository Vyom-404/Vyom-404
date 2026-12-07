"""Renders assets/hero/hero.gif — strata-field + displaced VYOM letterforms + drifting motes.
Everything loops seamlessly (all motion is built from integer multiples of one phase)."""
import numpy as np, os, sys, time
from PIL import Image, ImageDraw, ImageFont
import kit

W, H = 1000, 540
N = int(sys.argv[1]) if len(sys.argv) > 1 else 56
DUR = 70  # ms per frame
rng = np.random.default_rng(404)
hexrgb = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], dtype=np.float32) / 255
BAS, VER, CIN, BRA, BON = map(hexrgb, [kit.BASALT, kit.VERDIGRIS, kit.CINNABAR, kit.BRASS, kit.BONE])

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cx, cy = W * 0.5, H * 0.46

# ---------- letter mask (rendered once, sampled with a moving displacement)
LET_TOP, LET_H = 86, 312
probe = ImageFont.truetype(os.path.join(kit.HERE, "fonts", kit.ANTON), 500)
_, t0_, _, b0_ = ImageDraw.Draw(Image.new("L", (900, 900))).textbbox((0, 0), "V", font=probe)
fsize = int(500 * LET_H / (b0_ - t0_))
fnt = ImageFont.truetype(os.path.join(kit.HERE, "fonts", kit.ANTON), fsize)
mask_img = Image.new("L", (W, H), 0); d = ImageDraw.Draw(mask_img)
adv = [d.textlength(c, font=fnt) for c in "VYOM"]
bbs = [d.textbbox((0, 0), c, font=fnt) for c in "VYOM"]
inkw = [bb[2] - bb[0] for bb in bbs]
gap = (900 - sum(inkw)) / 3
x = (W - 900) / 2
for c, bb, iw in zip("VYOM", bbs, inkw):
    d.text((x - bb[0], LET_TOP - bb[1]), c, font=fnt, fill=255); x += iw + gap
MASK = np.asarray(mask_img, dtype=np.float32) / 255
LET_BOT = LET_TOP + LET_H

def sample(img, sx, sy):
    sx = np.clip(sx, 0, W - 1.001); sy = np.clip(sy, 0, H - 1.001)
    x0 = sx.astype(np.int32); y0 = sy.astype(np.int32); fx = sx - x0; fy = sy - y0
    return (img[y0, x0] * (1 - fx) * (1 - fy) + img[y0, x0 + 1] * fx * (1 - fy) +
            img[y0 + 1, x0] * (1 - fx) * fy + img[y0 + 1, x0 + 1] * fx * fy)

# ---------- static overlay (labels) + vignette + grain
over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(over)
def mono(sz, med=False): return ImageFont.truetype(os.path.join(kit.HERE, "fonts", kit.MONO_M if med else kit.MONO), sz)
def spaced(dr, xy, s, f, fill, ls=2.2, anchor="l"):
    x, y = xy
    wtot = sum(dr.textlength(c, font=f) + ls for c in s) - ls
    if anchor == "r": x -= wtot
    if anchor == "m": x -= wtot / 2
    for c in s:
        dr.text((x, y), c, font=f, fill=fill); x += dr.textlength(c, font=f) + ls
bone = (233, 224, 201, 255); dim = (165, 158, 139, 255); cin = (194, 59, 34, 255); bra = (205, 162, 74, 255)
spaced(od, (36, 30), "THE FORBIDDEN ARCHIVE", mono(12, True), bone)
spaced(od, (W - 36, 30), "FILE 404 / VG", mono(12, True), bone, anchor="r")
od.line([(36, 56), (W - 36, 56)], fill=(165, 158, 139, 90), width=1)
spaced(od, (36, H - 38), "SERIES 2026 — ACCESS GRANTED", mono(11), dim)
spaced(od, (W - 36, H - 38), "DESCEND  ↓", mono(11), bra, anchor="r")
od.line([(36, H - 56), (W - 36, H - 56)], fill=(165, 158, 139, 90), width=1)
ital = ImageFont.truetype(os.path.join(kit.HERE, "fonts", kit.SERIF_I), 34)
sub = "a digital universe by Vyom Gupta."
sw = od.textlength(sub, font=ital)
od.text(((W - sw) / 2, LET_BOT + 14), sub, font=ital, fill=bone)
# registration crosses
for (x, y) in [(36, 80), (W - 36, 80), (36, H - 80), (W - 36, H - 80)]:
    od.line([(x - 5, y), (x + 5, y)], fill=dim, width=1); od.line([(x, y - 5), (x, y + 5)], fill=dim, width=1)
OV = np.asarray(over, dtype=np.float32) / 255

vig = 1 - 0.55 * (((xx - cx) / (W * 0.62)) ** 2 + ((yy - cy) / (H * 0.75)) ** 2)
vig = np.clip(vig, 0.25, 1)[..., None]
grain = (rng.random((H, W, 1)).astype(np.float32) - 0.5) * 0.028

# ---------- particles (motes)
NP = 110
px0 = rng.random(NP) * W; py0 = rng.random(NP) * H
pk = rng.integers(1, 3, NP); pph = rng.random(NP) * 6.28; psz = rng.uniform(0.9, 2.4, NP)
pcol = rng.choice(3, NP, p=[0.72, 0.18, 0.10]); pcols = np.stack([BON, BRA, CIN])
yb = np.arange(-6, 7, dtype=np.float32)

def render(i):
    u = i / N; ph = 2 * np.pi * u
    # strata fields: the background keeps one frozen survey (cheap in a GIF);
    # the field cut into the letters keeps flowing.
    def strata(phase, k):
        f = (np.sin(xx * 0.0085 + yy * 0.012 + phase) + 0.8 * np.sin(-xx * 0.013 + yy * 0.0075 + 2 * phase + 1.3)
             + 0.55 * np.sin(xx * 0.021 - yy * 0.017 - phase + 0.4) + 2.4 * np.hypot((xx - cx) / W, (yy - cy) / H * 1.25))
        v = f * k
        gy, gx = np.gradient(v)
        gm = np.sqrt(gx * gx + gy * gy) + 1e-3
        idx_ = np.floor(v + 0.5); dist = np.abs(v - idx_) / gm
        major_ = (idx_ % 5 == 0)
        return np.clip(np.where(major_, 1.5, 0.8) + 0.6 - dist, 0, 1), major_
    line_bg, major_bg = strata(0.0, 4.6)
    line_in, major_in = strata(ph, 3.2)
    # letters, displaced like heat-haze, with a cinnabar shadow that circles
    dx = 2.4 * np.sin(yy * 0.034 + ph) + 1.2 * np.sin(yy * 0.09 - 2 * ph)
    dy = 1.6 * np.sin(xx * 0.027 + ph + 1)
    m = sample(MASK, xx + dx, yy + dy)
    sh = sample(MASK, xx + dx - 9 * np.cos(ph), yy + dy - 9 * np.sin(ph) - 4)
    sh = np.clip(sh - m, 0, 1)
    # base: basalt lit softly from the centre
    glow = np.exp(-(((xx - cx) / 420) ** 2 + ((yy - cy) / 240) ** 2))[..., None]
    img = BAS[None, None] * (1 + 0.55 * glow) + np.array([0.01, 0.025, 0.02], np.float32) * glow
    fade = np.clip(1.25 - (((xx - cx) / (W * 0.56)) ** 2 + ((yy - cy) / (H * 0.62)) ** 2), 0, 1)
    lin = (line_bg * fade)[..., None]
    base_line = np.where(major_bg[..., None], BRA, VER)
    img = img * (1 - lin * 0.42) + base_line * lin * (0.42 * (0.55 + 0.45 * glow))
    img = img * (1 - sh[..., None] * 0.92) + CIN * sh[..., None] * 0.92
    # letters: vellum, cut by the same strata (engraving)
    paper = BON * (0.93 + 0.07 * np.sin(xx * 0.02 + yy * 0.01))[..., None]
    lin_in = line_in[..., None]
    ink_line = np.where(major_in[..., None], CIN * 0.95, BAS * 1.0)
    let = paper * (1 - lin_in * 0.5) + ink_line * lin_in * 0.5
    img = img * (1 - m[..., None]) + let * m[..., None]
    # scan light sweeping once per loop
    xs = (u * 1.5 - 0.25) * W
    band = (np.exp(-((xx - xs) / 26) ** 2) * (np.abs(xx - xs) < 90))[..., None]
    img = img + band * (BRA * 0.28 + 0.03) * (1 + 1.1 * m[..., None]) 
    img = img * vig
    # motes
    buf = np.zeros((H, W), np.float32); colbuf = np.zeros((H, W, 3), np.float32)
    for p in range(NP):
        x = px0[p] + 14 * np.sin(ph * pk[p] + pph[p])
        y = (py0[p] - 0.45 * H * u * pk[p]) % H
        tw_ = 0.55 + 0.45 * np.sin(ph * (pk[p] + 1) + pph[p] * 2)
        xi, yi = int(x) % W, int(y)
        ys_ = np.clip(yi + yb.astype(int), 0, H - 1); xs_ = (xi + yb.astype(int)) % W
        gxk = np.exp(-((xs_ - x % W) ** 2) / (psz[p] ** 2))[None, :]
        gyk = np.exp(-((ys_ - y) ** 2) / (psz[p] ** 2))[:, None]
        s = (gyk * gxk) * tw_
        colbuf[np.ix_(ys_, xs_)] += s[..., None] * pcols[pcol[p]][None, None]
    img = img + colbuf * 0.95
    img = img * (1 - OV[..., 3:4]) + OV[..., :3] * OV[..., 3:4] + grain
    return np.clip(img, 0, 1)

t0 = time.time()
frames = [render(i) for i in range(N)]
print("rendered", N, "frames in", round(time.time() - t0, 1), "s", file=sys.stderr)
OUTW = int(os.environ.get('OUTW', 800)); OUTH = round(OUTW * H / W)
u8 = [np.asarray(Image.fromarray((f * 255 + 0.5).astype(np.uint8)).resize((OUTW, OUTH), Image.LANCZOS)) for f in frames]
# preview stills
os.makedirs("/home/claude/work/prev", exist_ok=True)
for i in (0, N // 4, N // 2, 3 * N // 4):
    Image.fromarray(u8[i]).save(f"/home/claude/work/prev/hero_{i}.png")
# shared palette (index 255 reserved for 'unchanged from previous frame')
samp = np.concatenate([u8[i][::2, ::2].reshape(-1, 3) for i in range(0, N, 4)])
side = int(np.sqrt(len(samp)))
pal_src = Image.fromarray(samp[: side * side].reshape(side, side, 3))
NC = int(sys.argv[2]) if len(sys.argv) > 2 else 96
pal = pal_src.quantize(colors=NC, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
idx = [np.asarray(Image.fromarray(a).quantize(palette=pal, dither=Image.Dither.NONE)).copy() for a in u8]
palette = pal.getpalette()[: NC * 3]; palette += [0] * (768 - len(palette))
out = []
for i, a in enumerate(idx):
    b = a.copy()
    im = Image.fromarray(b, "P"); im.putpalette(palette); 
    out.append(im)
dest = sys.argv[3] if len(sys.argv) > 3 else os.path.join(kit.HERE, "..", "assets", "hero", "hero.gif")
os.makedirs(os.path.dirname(dest), exist_ok=True)
out[0].save(dest, save_all=True, append_images=out[1:], duration=DUR, loop=0, optimize=False, disposal=1)
import subprocess, shutil
if shutil.which('gifsicle'):
    subprocess.run(['gifsicle', '-O3', '--no-comments', '-b', dest], check=True)
else:
    print('WARNING: gifsicle not found — GIF is unoptimised', file=sys.stderr)
print(dest, round(os.path.getsize(dest) / 1024), "KB", file=sys.stderr)
# verify: decode and compare with intended frames
g = Image.open(dest); canvas = None; bad = 0
for i in range(N):
    g.seek(i); fr = g.convert("RGBA")
    canvas = fr if canvas is None else Image.alpha_composite(canvas, fr)
    exp = np.asarray(pal.convert("RGB").__class__.__call__ if False else Image.fromarray(idx[i], "P").__class__.fromarray(idx[i], "P").convert("RGB")) if False else None
    ref = Image.fromarray(idx[i], "P"); ref.putpalette(palette)
    if np.abs(np.asarray(canvas.convert("RGB"), np.int16) - np.asarray(ref.convert("RGB"), np.int16)).max() > 0: bad += 1
print("verify mismatched frames:", bad, file=sys.stderr)
