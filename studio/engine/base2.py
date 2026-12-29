"""What If You Fell Into a Black Hole? — scene direction, overlays and compositing."""
import sys, math, os, subprocess, json
import numpy as np, cv2, cairocffi as cairo
W, H, FPS = 1080, 1920, 30
RW, RH = 720, 1280
SS, SHN, AON = 1, 1, 3
FOCUS = {'d': None, 'k': 0.0}          # ray-traced resolution (upscaled + bloom)
XF = .5                     # crossfade seconds
META = json.load(open("meta.json"))
STARTS = list(np.cumsum([0] + [m["dur"] for m in META]))
FONT = "Poppins"

# ------------------------------------------------------------------ easing
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ease(t, t0, d): x = clamp((t - t0) / d); return x * x * (3 - 2 * x)
def eout(t, t0, d): x = clamp((t - t0) / d); return 1 - (1 - x) ** 3
def lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b)) if hasattr(a, "__len__") else a + (b - a) * k
def drift(t, amp=.15, sp=.4, seed=0):  # smooth handheld float
    return (amp * (math.sin(t * sp * 1.3 + seed) + .5 * math.sin(t * sp * 2.7 + seed * 2)),
            amp * (math.sin(t * sp * 1.1 + seed + 2) + .5 * math.sin(t * sp * 2.3 + seed)), 0)

# ------------------------------------------------------------------ geometry helpers
def rotm(rx=0, ry=0, rz=0):
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]); Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Ry @ Rx @ Rz
def align_y(d):  # rotation whose local +y points along d
    y = np.array(d, float); y /= np.linalg.norm(y)
    a = np.array([0, 0, -1.]) if abs(y[2]) < .9 else np.array([1., 0, 0])
    x = np.cross(y, a); x /= np.linalg.norm(x); z = np.cross(x, y)
    return np.stack([x, y, z], 1)

def E(c, r, R=None, col=(1, 1, 1), emit=0, fade=1, mat=0, aux=0):
    R = np.eye(3) if R is None else R
    if not hasattr(r, "__len__"): r = (r, r, r)
    m = [R[0, 0], R[0, 1], R[0, 2], R[1, 0], R[1, 1], R[1, 2], R[2, 0], R[2, 1], R[2, 2]]
    return [*c, *r, *m, *col, emit, fade, mat, aux]

def part(base, R, off): return tuple(np.array(base) + R @ np.array(off))

def blob(c, s, R=None, col=(1, .42, .6), stretch=1., astro=True, fade=1., squint=0., red=0., shades=False, eyeglow=0., smile=True, blink=0.):
    """astronaut blob, faces local -z. stretch>1 elongates along local y (noodle)."""
    R = np.eye(3) if R is None else R
    a, b = 1 / math.sqrt(stretch), stretch
    col = lerp(col, (1, .08, .03), red)
    o = [E(c, (s * a, s * .93 * b, s * a), R, col, fade=fade)]
    sq = max(squint, blink)
    for ex in (-.37, .37):
        if shades:
            o.append(E(part(c, R, (ex * s * a, .22 * s * b, -.9 * s * a)), (.3 * s, .22 * s, .1 * s), R, (.02, .02, .03), fade=fade))
            continue
        e = part(c, R, (ex * s * a, .22 * s * b, -.8 * s * a))
        o.append(E(e, (.24 * s * a, .24 * s * b * (1 - .85 * sq), .15 * s * a), R, (1, 1, 1), emit=eyeglow, fade=fade))
        o.append(E(part(c, R, (ex * s * a, .2 * s * b, -.95 * s * a)), (.12 * s * a, .12 * s * b * (1 - .85 * sq), .06 * s * a), R, (.01, .01, .02), fade=fade))
    if shades: o.append(E(part(c, R, (0, .26 * s * b, -.95 * s * a)), (.12 * s, .03 * s, .04 * s), R, (.02, .02, .03), fade=fade))
    if smile:
        for j in range(13):
            ang = math.pi * (.22 + .56 * j / 12)
            o.append(E(part(c, R, (math.cos(ang) * .3 * s * a, (-.08 - math.sin(ang) * .2) * s * b, -.93 * s * a)), .05 * s, R, (.25, .02, .08), fade=fade))
    else:
        o.append(E(part(c, R, (0, -.25 * s * b, -.93 * s * a)), (.14 * s * a, .1 * s * b, .05 * s * a), R, (.25, .02, .08), fade=fade))
    for ex in (-.55, .55):
        o.append(E(part(c, R, (ex * s * a, -.1 * s * b, -.8 * s * a)), (.15 * s, .08 * s, .05 * s), R, (1, .3, .45), fade=fade))
    if astro:
        o.append(E(part(c, R, (0, .05 * s * b, .82 * s * a)), (.55 * s * a, .6 * s * b, .3 * s * a), R, (.92, .93, .97), fade=fade))
        o.append(E(part(c, R, (.3 * s * a, 1.15 * s * b, 0)), (.04 * s, .28 * s * b, .04 * s), R, (.8, .8, .85), fade=fade))
        o.append(E(part(c, R, (.3 * s * a, 1.45 * s * b, 0)), .09 * s, R, (1, .2, .2), emit=2.5, fade=fade))
    return o

def duck(c, s, R=None, fade=1., shades=False):
    R = np.eye(3) if R is None else R; Y = (1, .82, .12)
    o = [E(c, (.5 * s, .36 * s, .62 * s), R, Y, fade=fade), E(part(c, R, (0, .42 * s, -.4 * s)), .3 * s, R, Y, fade=fade),
         E(part(c, R, (0, .36 * s, -.74 * s)), (.15 * s, .06 * s, .17 * s), R, (1, .4, .05), fade=fade),
         E(part(c, R, (0, .3 * s, .58 * s)), (.18 * s, .2 * s, .12 * s), R, Y, fade=fade)]
    for ex in (-.14, .14):
        if shades: o.append(E(part(c, R, (ex * s, .5 * s, -.66 * s)), (.12 * s, .08 * s, .04 * s), R, (.02, .02, .03), fade=fade))
        else: o.append(E(part(c, R, (ex * s, .5 * s, -.64 * s)), .05 * s, R, (0, 0, 0), fade=fade))
    return o

def fork(c, s, R):
    S = (.82, .84, .9); o = [E(part(c, R, (0, -1.3 * s, 0)), (.09 * s, 1.1 * s, .05 * s), R, S), E(c, (.32 * s, .18 * s, .05 * s), R, S)]
    for k in range(4): o.append(E(part(c, R, ((-.24 + k * .16) * s, .5 * s, 0)), (.035 * s, .45 * s, .035 * s), R, S))
    return o

def ship(c, s, R=None):
    R = np.eye(3) if R is None else R
    o = [E(c, (1.6 * s, .55 * s, .62 * s), R, (.75, .78, .85)), E(part(c, R, (-.6 * s, .25 * s, -.2 * s)), (.45 * s, .3 * s, .4 * s), R, (.15, .5, .9)),
         E(part(c, R, (1.5 * s, 0, 0)), (.2 * s, .35 * s, .35 * s), R, (.4, .8, 1), emit=3)]
    for k in (-1, 1): o.append(E(part(c, R, (.9 * s, 0, k * .7 * s)), (.5 * s, .12 * s, .3 * s), R, (.85, .2, .25)))
    return o

# ------------------------------------------------------------------ scene direction
def orbit_cam(r, az, el, tgt=(0, 0, 0)):
    return (tgt[0] + r * math.cos(el) * math.sin(az), tgt[1] + r * math.sin(el), tgt[2] - r * math.cos(el) * math.cos(az))

def LS(i): return [l[0] for l in META[i]["lines"]]

def basis(cam, tgt):
    fw = np.array(tgt, float) - np.array(cam, float); fw /= np.linalg.norm(fw)
    rt = np.cross([0, 1, 0], fw); rt /= np.linalg.norm(rt); up = np.cross(fw, rt); return fw, rt, up
def camrel(cam, tgt, off):
    fw, rt, up = basis(cam, tgt); return tuple(np.array(cam) + rt * off[0] + up * off[1] + fw * off[2])
def project(cam, tgt, fov, p):
    fw, rt, up = basis(cam, tgt); d = np.array(p) - np.array(cam); z = d @ fw
    th = math.tan(math.radians(fov) / 2)
    return ((d @ rt / z / (th * RW / RH) + 1) / 2 * W, (1 - d @ up / z / th) / 2 * H)
def face_cam(p, cam, head):  # local +y = head direction, local -z faces the camera
    y = np.array(head, float); y /= np.linalg.norm(y)
    v = np.array(p, float) - np.array(cam, float); z = v - (v @ y) * y; z /= np.linalg.norm(z); x = np.cross(y, z)
    return np.stack([x, y, z], 1)
PROJ = {}
BLOOM_T = 215
_x = np.arange(256) / 255.
GRADE = np.clip(255 * (_x + .22 * (_x - .5) * (1 - abs(2 * _x - 1)) * 2 - .03 * (1 - _x)), 0, 255).astype(np.uint8)
GRADE = np.clip(255 * np.clip((_x - .06) / .94, 0, 1) ** 1.12, 0, 255)
GRADE = np.clip(255 * np.clip((_x - .03) / .97, 0, 1) ** 1.08, 0, 255); GRADE = np.clip(GRADE + 22 * np.sin(np.pi * GRADE / 255) * (GRADE / 255 - .45), 0, 255).astype(np.uint8)
SATL = np.clip(np.arange(256) * 1.2, 0, 255).astype(np.uint8)
TRAIL = []

SUNDIR = {}
def ground(col=(.3, .5, .2), snow=0.): return E((0, -400, 0), 400, None, col, mat=8, aux=snow)
def shadow(x, z, s, h=0.):
    k = clamp(1 - h / 6); return E((x, .02, z), (s * (.95 - .3 * (1 - k)) + 1e-3, .01, s * (.95 - .3 * (1 - k)) + 1e-3), None, (0, 0, 0), fade=.45 * k + .01, mat=7)
def helmet(c, s, up=0.): return E((c[0], c[1] + up, c[2]), s * 1.35, None, (.75, .88, 1), fade=.22, mat=3)
def astro(c, s, R, **kw):
    o = blob(c, s, R, **kw); o.append(helmet(c, s)); return o
def nightcap(bc, s, R, col=(.85, .15, .2)):
    return [E(part(bc, R, (.1 * s, 1.0 * s, 0)), (.55 * s, .45 * s, .55 * s), R @ rotm(0, 0, -.35), col),
            E(part(bc, R, (.55 * s, 1.25 * s, 0)), .14 * s, R, (1, 1, 1))]
def bear(c, s, R=None, sleep=1.):
    R = np.eye(3) if R is None else R; B = (.42, .26, .14); o = [E(c, (1.3 * s, .8 * s, .9 * s), R, B)]
    h = part(c, R, (-1.2 * s, .1 * s, -.2 * s)); o.append(E(h, .55 * s, R, B))
    for ez in (-.3, .3): o.append(E(part(h, R, (.1 * s, .45 * s, ez * s)), .18 * s, R, B))
    o.append(E(part(h, R, (-.45 * s, -.1 * s, 0)), (.25 * s, .18 * s, .2 * s), R, (.75, .6, .45)))
    o.append(E(part(h, R, (-.68 * s, -.02 * s, 0)), .07 * s, R, (.05, .03, .03)))
    for ez in (-.2, .2): o.append(E(part(h, R, (-.35 * s, .15 * s, ez * s)), (.05 * s, .02 * s * (1 - .8 * sleep) + .01 * s, .07 * s), R, (.05, .03, .03)))
    return o
def house(c, s, rz=0, roof=(.7, .2, .15), wall=(.85, .72, .55), lit=.6):
    R = rotm(0, rz, 0); o = [E(c, (.9 * s, .7 * s, .8 * s), R, wall)]
    o.append(E(part(c, R, (0, .72 * s, 0)), (1.05 * s, .38 * s, .92 * s), R, roof))
    o.append(E(part(c, R, (0, -.15 * s, -.78 * s)), (.2 * s, .38 * s, .06 * s), R, (.4, .22, .12)))
    for wx in (-.5, .5): o.append(E(part(c, R, (wx * s, .15 * s, -.76 * s)), (.17 * s, .15 * s, .05 * s), R, (1.0, .8, .4), emit=lit))
    return o
def ring(c, rout, rin_frac, R, col=(.92, .86, .76), fade=.75, emit=0.):
    return E(c, (rout, rout * .004 + .002, rout), R, col, fade=fade, mat=9, aux=rin_frac, emit=emit)
def tree(c, s, snow=0.):
    o = [E((c[0], c[1] + .8 * s, c[2]), (.15 * s, .8 * s, .15 * s), None, (.35, .22, .12))]
    for k in range(3):
        col = lerp((.1, .38, .15), (.92, .95, 1), snow * (.6 if k else .9))
        o.append(E((c[0], c[1] + (1.5 + k * .7) * s, c[2]), ((1.0 - k * .28) * s, .5 * s, (1.0 - k * .28) * s), None, col))
    return o

def to_line(t, cam, tgt, fov, roll, disk, bh, expo, light, o, sky=0, sundir=None):
    hdr = [len(o), *cam, *tgt, fov, roll, *disk, t, bh, expo, *light[0], *light[1], *light[2], sky, *(sundir or light[0])]
    return " ".join(f"{float(v):.6g}" for v in hdr) + "\n" + "\n".join(" ".join(f"{float(v):.6g}" for v in ob) for ob in o) + "\n"

# ------------------------------------------------------------------ overlays (smooth in/out, glow, word captions)
Y, WH, RD, CY = (1, .86, .35), (1, 1, 1), (1, .45, .42), (.55, .85, 1)
def ttext(cr, s, x, y, size, col, t, tin, tout=None, dy=30, rot=0, anchor=.5):
    a = eout(t, tin, .45) * (1 - (ease(t, tout, .35) if tout else 0))
    if a <= .01: return
    cr.save(); cr.translate(x, y + (1 - eout(t, tin, .45)) * dy); cr.rotate(rot); sc = .9 + .1 * eout(t, tin, .45); cr.scale(sc, sc)
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    xb, yb, w, h, xa, ya = cr.text_extents(s)
    cr.move_to(-xa * anchor, -yb - h / 2); cr.text_path(s)
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.set_line_width(size * .09); cr.set_source_rgba(.02, .01, .05, .85 * a); cr.stroke_preserve()
    cr.set_source_rgba(*col, a); cr.fill(); cr.restore()

def label(cr, s, x, y, tx, ty, t, tin, tout=None):
    a = eout(t, tin, .5) * (1 - (ease(t, tout, .35) if tout else 0))
    if a <= .01: return
    k = eout(t, tin + .15, .5)
    cr.set_source_rgba(1, 1, 1, .9 * a); cr.set_line_width(5); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    ex, ey = x + (tx - x) * k, y + (ty - y) * k
    cr.move_to(x, y); cr.line_to(ex, ey); cr.stroke()
    cr.arc(ex, ey, 9 * k, 0, 7); cr.fill()
    ttext(cr, s, x, y - 40, 58, WH, t, tin, tout)

def words_caption(cr, t, i):
    cur = None
    for a, b, s in META[i]["lines"]:
        if a - .1 <= t <= b + .35: cur = (a, b, s)
    if not cur: return
    a, b, s = cur; alpha = eout(t, a - .1, .25) * (1 - ease(t, b + .1, .25))
    words = s.split(); n = sum(len(w) + 1 for w in words); acc = 0; spans = []
    for w in words: spans.append((a + (b - a) * acc / n, a + (b - a) * (acc + len(w) + 1) / n)); acc += len(w) + 1
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); size = 54; cr.set_font_size(size)
    sp = cr.text_extents(" ")[4]; maxw = W - 200; lines, cur_l, wl = [], [], 0
    for j, w in enumerate(words):
        ww = cr.text_extents(w)[4]
        if wl + ww > maxw and cur_l: lines.append((cur_l, wl - sp)); cur_l, wl = [], 0
        cur_l.append((j, w, ww)); wl += ww + sp
    lines.append((cur_l, wl - sp))
    lh = 74; y0 = H - 360 - (len(lines) - 1) * lh / 2 + (1 - alpha) * 20
    bw = max(l[1] for l in lines) + 80; bh = len(lines) * lh + 40
    x0 = W / 2 - bw / 2; yb = y0 - lh / 2 - 20
    r = 30; cr.new_sub_path()
    cr.arc(x0 + bw - r, yb + r, r, -math.pi / 2, 0); cr.arc(x0 + bw - r, yb + bh - r, r, 0, math.pi / 2)
    cr.arc(x0 + r, yb + bh - r, r, math.pi / 2, math.pi); cr.arc(x0 + r, yb + r, r, math.pi, 1.5 * math.pi); cr.close_path()
    cr.set_source_rgba(.03, .02, .07, .62 * alpha); cr.fill()
    for li, (ws, lw) in enumerate(lines):
        x = W / 2 - lw / 2; y = y0 + li * lh
        for j, w, ww in ws:
            s0, s1 = spans[j]; on = t >= s0
            col = Y if s0 <= t < s1 else WH
            k = eout(t, s0, .15)
            cr.save(); cr.translate(x + ww / 2, y); sc = 1
            cr.scale(sc, sc)
            xb, yb2, w2, h2, xa, ya = cr.text_extents(w); cr.move_to(-xa / 2, -yb2 - h2 / 2)
            cr.set_source_rgba(*col, alpha * (.6 + .4 * k)); cr.show_text(w); cr.restore()
            x += ww + sp

def dust(cr, t, a):
    if a <= 0: return
    cr.set_source_rgba(.45, .27, .15, .45 * a); cr.paint()
    rr = np.random.default_rng(1)
    for k in range(140):
        y = rr.uniform(0, H); sp = rr.uniform(600, 1400); x = (rr.uniform(0, W + 400) + t * sp) % (W + 400) - 200
        ln = rr.uniform(40, 160); cr.set_source_rgba(.85, .6, .4, rr.uniform(.15, .45) * a); cr.set_line_width(rr.uniform(1.5, 4))
        cr.move_to(x, y); cr.line_to(x + ln, y + ln * .12); cr.stroke()

def bubble(cr, s, x, y, t, tin, tout=None):
    a = eout(t, tin, .4) * (1 - (ease(t, tout, .3) if tout else 0))
    if a <= .01: return
    cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(50)
    w = cr.text_extents(s)[4] + 60; h = 90; x0 = x - w / 2
    cr.set_source_rgba(1, 1, 1, .95 * a); r = 40; cr.new_sub_path()
    cr.arc(x0 + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x0 + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x0 + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x0 + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path(); cr.fill()
    for k, (dx, dy, rr) in enumerate([(-30, 115, 14), (-55, 145, 9)]): cr.arc(x + dx, y + dy, rr, 0, 7); cr.fill()
    cr.set_source_rgba(.1, .06, .12, a); cr.move_to(x0 + 30, y + 62); cr.show_text(s)

# ------------------------------------------------------------------ compositing
VIG = None
def dof(img, dep):
    k = FOCUS['k']
    if k <= 0: return img
    f = FOCUS['d'] if FOCUS['d'] else float(np.median(dep[RH * 2 // 5:RH * 3 // 5, RW * 2 // 5:RW * 3 // 5]))
    coc = np.clip(np.abs(1 / np.maximum(dep, .05) - 1 / f) * f * k, 0, 1).astype(np.float32)
    coc = cv2.GaussianBlur(coc, (0, 0), 3)
    b1 = cv2.GaussianBlur(img, (0, 0), 2.5); b2 = cv2.GaussianBlur(img, (0, 0), 7)
    c3 = coc[..., None]
    out = img.astype(np.float32) * np.clip(1 - 2 * c3, 0, 1) + b1.astype(np.float32) * np.clip(1 - np.abs(2 * c3 - 1), 0, 1) + b2.astype(np.float32) * np.clip(2 * c3 - 1, 0, 1)
    return out.clip(0, 255).astype(np.uint8)

GRAIN = None
def finish(i, t, rgb, dep=None):
    global VIG, GRAIN
    img = np.frombuffer(rgb, np.uint8).reshape(RH, RW, 3)
    if dep is not None: img = dof(img, dep)
    img = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    # bloom from bright areas (quarter res)
    small = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    hi = cv2.subtract(small, (BLOOM_T, BLOOM_T, BLOOM_T, 0))
    g1 = cv2.GaussianBlur(hi, (0, 0), 6); g2 = cv2.GaussianBlur(hi, (0, 0), 22)
    glow = cv2.addWeighted(g1, .5, g2, .5, 0)
    img = cv2.add(img, cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR))
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2)
        VIG = (255 * np.clip(1.15 - .55 * r ** 2, .45, 1)).astype(np.uint8)
        VIG = cv2.merge([VIG] * 3)
    img = cv2.multiply(img, VIG, scale=1 / 255)
    img = cv2.LUT(img, GRADE)
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); hsv[..., 1] = cv2.LUT(hsv[..., 1], SATL); img = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    if GRAIN is None: GRAIN = [np.random.default_rng(k).normal(0, 3.2, (H // 2, W // 2, 1)).astype(np.int16) for k in range(6)]
    g = cv2.resize(GRAIN[int(t * 30) % 6], (W, H), interpolation=cv2.INTER_NEAREST)[..., None]
    img = (img.astype(np.int16) + g).clip(0, 255).astype(np.uint8)
    # overlay layer (text) with soft glow
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf); overlay(i, t, cr); surf.flush()
    ov = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()  # BGRA premultiplied
    rgb_ov = ov[..., 2::-1]  # to RGB (premultiplied)
    gl = cv2.GaussianBlur(cv2.resize(rgb_ov, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 5)
    img = cv2.addWeighted(img, 1, cv2.resize(gl, (W, H)), .35, 0)
    al = ov[..., 3:4].astype(np.uint16)
    img = ((img.astype(np.uint16) * (255 - al)) // 255 + rgb_ov).clip(0, 255).astype(np.uint8)
    return img

class Tracer:
    def __init__(s): s.p = subprocess.Popen([os.path.join(os.path.dirname(os.path.abspath(__file__)), "wirt2"), str(RW), str(RH), str(SS), str(SHN), str(AON), "1"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def frame(s, i, t):
        FOCUS['d'] = None; FOCUS['k'] = 0.0
        s.p.stdin.write(to_line(t, *scene(i, t)).encode()); s.p.stdin.flush()
        rgb = s.p.stdout.read(RW * RH * 3); dep = np.frombuffer(s.p.stdout.read(RW * RH * 2), np.uint16).reshape(RH, RW).astype(np.float32) / 50.
        return finish(i, t, rgb, dep)
    def close(s): s.p.stdin.close(); s.p.wait()

def full_frame(tr, i, t):
    img = tr.frame(i, t)
    if i > 0 and t < XF:  # crossfade from the previous scene's tail
        k = ease(t, 0, XF); prev = tr.frame(i - 1, META[i - 1]["dur"] + t)
        img = cv2.addWeighted(prev, 1 - k, img, k, 0)
    if i == len(META) - 1:
        f = ease(t, META[i]["dur"] - .2, .8); img = cv2.multiply(img, np.array([1 - f] * 3 + [0]))
    if i == 0 and t < .6: img = cv2.multiply(img, np.array([ease(t, 0, .6)] * 3 + [0]))
    return img

def render(i):
    tr = Tracer(); dur = META[i]["dur"] + (.8 if i == len(META) - 1 else 0)
    n = round(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", f"tmp{i}_{os.getpid()}.mp4"], stdin=subprocess.PIPE)
    for k in range(n): ff.stdin.write(full_frame(tr, i, k / FPS).tobytes())
    ff.stdin.close(); tr.close()
    if ff.wait() == 0: os.replace(f"tmp{i}_{os.getpid()}.mp4", f"v{i}.mp4")

def main(argv):
    if argv[1] == "still":
        pts = [tuple(map(float, a.split(":"))) for a in argv[2:]]
        tr = Tracer(); ims = []
        for i, t in pts:
            im = full_frame(tr, int(i), t); ims.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA))
        tr.close()
        rows = [np.hstack(ims[r:r + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[r:r + 6]))) for r in range(0, len(ims), 6)]
        cv2.imwrite("sheet.jpg", cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR))
    else:
        for i in map(int, argv[2:]): render(i)

def BX(c, half, R=None, col=(1, 1, 1), mat=0, emit=0, fade=1, aux=0):
    return E(c, half, R, col, emit=emit, fade=fade, mat=100 + mat, aux=aux)
