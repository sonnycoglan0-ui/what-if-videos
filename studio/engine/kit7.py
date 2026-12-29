# kit7: props + helpers for v76-v125. exec'd after common_head.py and kit6.py
import math, numpy as np
WARM = ((-200, 300, -250), (2.2, 2.05, 1.85), (.14, .15, .2))
SEAL = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3))
DUSK = ((-300, 60, -200), (1.6, 1.1, .8), (.12, .1, .16))
DARKSP = ((-300, 150, -250), (.5, .5, .6), (.05, .05, .07))

# ------------------------------------------------ overlay helpers (auto-fit width)
def _fit(cr, s, size, maxw):
    cr.select_font_face(FONT, 0, 1); cr.set_font_size(size); w = cr.text_extents(s)[4]
    return size if w <= maxw else size * maxw / w
def tt(cr, s, x, y, size, col, t, tin, tout=None):
    ttext(cr, s, x, y, _fit(cr, s, size, W - 120), col, t, tin, tout)
def title7(cr, t, st, l1, l2):
    tt(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
    tt(cr, l1, W / 2, 360, 92, WH, t, .6, st[1] - .2); tt(cr, l2, W / 2, 475, 100, CY, t, .9, st[1] - .2)
def end7(cr, t, t0, a, b, last=False):
    if last:
        tt(cr, "THAT'S ANOTHER FIFTY", W / 2, 260, 90, Y, t, t0 + .1); tt(cr, "STAY CURIOUS, PET", W / 2, 380, 90, CY, t, t0 + 1.0); return
    tt(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, t0 + .1)
    tt(cr, a, W / 2, 340, 92, Y, t, t0 + .4); tt(cr, b, W / 2, 455, 96, CY, t, t0 + .7)
    tt(cr, "STAY CURIOUS, PET", W / 2, 575, 72, CY, t, t0 + 2.3)
def two(cr, t, a, b, ca=WH, cb=Y, ta=.4, tb=1.0, sa=116, sb=116, tout=None):
    tt(cr, a, W / 2, 230, sa, ca, t, ta, tout); tt(cr, b, W / 2, 345, sb, cb, t, tb, tout)

# ------------------------------------------------ cast
def hero(o, x, z, cam, astro=False, helm=None, y0=.12, sc=1., tilt=0., **kw):
    bc = stand(x, z, y0) if sc == 1 else (x, y0 + s * sc * .93, z)
    R = face_cam(bc, cam, (0, 1, 0)) @ rotm(tilt, 0, 0)
    o += blob(bc, s * sc, R, astro=astro, **kw)
    if helm or (helm is None and astro): o.append(helmet(bc, s * sc))
    return bc, R
def floater(o, bc, cam, astro=True, sc=1., **kw):
    R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s * sc, R, astro=astro, **kw)
    if astro: o.append(helmet(bc, s * sc))
    return R
def duck7(o, x, z, cam, helm=False, y0=.12, sc=1., shades=False):
    dp = (x, y0 + s * .93 * (.8 + .2 * sc), z); o += duck(dp, .26 * sc, face_cam(dp, cam, (0, 1, 0)), shades=shades)
    if helm: o.append(helmet(dp, .26 * sc * .9, .02))
    return dp
def fallen(o, x, z, cam, t, t0, **kw):   # blob topples over (gag)
    k = ease(t, t0, .5); bc = (x, .12 + s * .93 - .35 * s * k, z)
    R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, 1.4 * k); o += blob(bc, s, R, astro=False, squint=.5 * k, **kw); return bc

# ------------------------------------------------ sets
def grass(o, col=(.3, .48, .2)): o.append(ground(col))
def sandy(o, col=(.86, .72, .5)): o.append(BX((0, -.5, 0), (3000, .5, 3000), None, col, mat=8))
def snowy(o): o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.92, .94, .98), mat=8, aux=1))
def sea(o, col=(.06, .2, .28), y=0.): o.append(BX((0, y - .2, 0), (3000, .2, 3000), None, col, mat=16))
def kitchen(o, wall=(.85, .78, .66), top=(.55, .38, .24)):
    o.append(BX((0, -.05, 4), (8, .05, 8), None, (.42, .3, .22), mat=8)); o.append(BX((0, 2.4, 6), (8, 2.4, .1), None, wall, mat=4))
    o.append(BX((0, .9, 2.6), (2.2, .05, .9), None, top, mat=13))
    for x in (-2, 2): o.append(BX((x, .45, 2.6), (.06, .45, .06), None, (.3, .2, .12)))
def trees(o, n=5, z0=11, seed=1, col=(.16, .3, .12), spread=6):
    for k in range(n): o += tree_r((-spread + 2 * spread * k / max(n - 1, 1), 0, z0 + (k % 2) * 3), 1.2, col=col, seed=seed + k)
def hills(o, col=(.26, .42, .18), seed=3):
    rr = np.random.default_rng(seed)
    for k in range(5): o.append(E((rr.uniform(-40, 40), -6, rr.uniform(45, 70)), (rr.uniform(14, 24), rr.uniform(9, 13), 10), None, col, mat=8))

# ------------------------------------------------ space
def gas(o, c, r, col, R=None): o.append(E(c, r, R if R is not None else rotm(.15, 0, .05), col, mat=19))
def sun7(o, c, r, col=(1, .9, .6), e=3.): o.append(E(c, r, None, col, emit=e, mat=2)); o.append(E(c, r * 1.25, None, col, emit=1.2, fade=.12))
def rocky(o, c, r, col=(.55, .53, .5), R=None, mat=4): o.append(E(c, r, R if R is not None else rotm(.3, .2, 0), col, mat=mat))
def spots(o, c, r, n, col, seed=1, sz=.08, emit=0., face=(0, 0, -1)):
    rr = np.random.default_rng(seed); f = np.array(face, float)
    for k in range(n):
        v = rr.normal(size=3); v /= np.linalg.norm(v)
        if v @ f < .1: v = v - 1.2 * (v @ f) * f; v /= np.linalg.norm(v)
        p = np.array(c) + v * r * .985; o.append(E(tuple(p), (sz * r, sz * r * .25, sz * r), align_y(v), col, emit=emit))
def landmass(o, c, r, dirs, col=(.35, .55, .25), sz=.35):
    for d in dirs:
        v = np.array(d, float); v /= np.linalg.norm(v); p = np.array(c) + v * r * .97
        o.append(E(tuple(p), (sz * r, .06 * r, sz * r * .8), align_y(v), col, mat=4))
def stream(o, t, a, b, n=40, col=(1, .8, .4), r=.03, sp=.6, seed=2, spread=.6):
    rr = np.random.default_rng(seed); a, b = np.array(a, float), np.array(b, float)
    for k in range(n):
        ph = (rr.random() + t * sp) % 1; off = rr.normal(size=3) * spread
        o.append(E(tuple(a + (b - a) * ph + off), r, None, col, emit=3, fade=.9))

# ------------------------------------------------ food & stuff
def banana(c, sz, R, col=(1, .85, .2), ripe=0.):
    o = []; col = lerp(col, (.55, .4, .12), ripe)
    for k in range(15):
        a = -.9 + 1.8 * k / 14; p = part(c, R, (math.sin(a) * sz, (1 - math.cos(a)) * .55 * sz, 0)); w = .2 * sz * (1 - .5 * (abs(a) / .9) ** 2)
        o.append(E(p, (w * 1.6, w, w), R @ rotm(0, 0, math.atan2(.55 * math.sin(a), math.cos(a))), col, mat=13))
    for e_ in (-1, 1): o.append(E(part(c, R, (e_ * math.sin(.95) * sz * 1.04, (1 - math.cos(.95)) * .55 * sz, 0)), .06 * sz, R, (.3, .22, .1)))
    return o
def bunch(c, sz, R, ripe=0.):
    o = []
    for k in range(4): o += banana(part(c, R, (0, -.08 * k * sz, (k - 1.5) * .22 * sz)), sz, R @ rotm(.15 * (k - 1.5), 0, 0), ripe=ripe)
    return o
def mug(c, sz=1., col=(.85, .2, .25), drink=(.45, .25, .12), steam=0., t=0.):
    o = [E((c[0], c[1] + .14 * sz, c[2]), (.13 * sz, .15 * sz, .13 * sz), None, col, mat=13),
         E((c[0], c[1] + .285 * sz, c[2]), (.11 * sz, .01 * sz, .11 * sz), None, drink),
         E((c[0] + .15 * sz, c[1] + .15 * sz, c[2]), (.05 * sz, .08 * sz, .025 * sz), None, col, mat=13)]
    for k in range(int(6 * steam)):
        ph = (t * .35 + k / 6) % 1; o.append(E((c[0] + .05 * math.sin(t * 2 + k), c[1] + (.35 + .6 * ph) * sz, c[2]), (.05 + .06 * ph) * sz, None, (1, 1, 1), fade=.25 * (1 - ph) + .01))
    return o
def teapot(c, sz=1., col=(.2, .4, .75)):
    return [E((c[0], c[1] + .22 * sz, c[2]), (.3 * sz, .22 * sz, .3 * sz), None, col, mat=13), E((c[0], c[1] + .46 * sz, c[2]), (.15 * sz, .04 * sz, .15 * sz), None, col, mat=13),
            E((c[0], c[1] + .52 * sz, c[2]), .04 * sz, None, col, mat=13), E((c[0] + .36 * sz, c[1] + .3 * sz, c[2]), (.14 * sz, .04 * sz, .04 * sz), rotm(0, 0, .7), col, mat=13),
            E((c[0] - .33 * sz, c[1] + .25 * sz, c[2]), (.04 * sz, .12 * sz, .03 * sz), None, col, mat=13)]
def kettle(c, sz=1., t=0., boil=0.):
    o = [E((c[0], c[1] + .2 * sz, c[2]), (.2 * sz, .2 * sz, .2 * sz), None, (.8, .82, .86), mat=13), BX((c[0], c[1] + .44 * sz, c[2]), (.12 * sz, .03 * sz, .04 * sz), None, (.15, .15, .15)),
         E((c[0] + .23 * sz, c[1] + .26 * sz, c[2]), (.1 * sz, .03 * sz, .03 * sz), rotm(0, 0, .6), (.8, .82, .86), mat=13), E((c[0] - .1 * sz, c[1] + .05 * sz, c[2] - .19 * sz), .02 * sz, None, (1, .2, .1), emit=3 * boil)]
    for k in range(int(5 * boil)):
        ph = (t * .5 + k / 5) % 1; o.append(E((c[0] + .3 * sz + .25 * ph * sz, c[1] + (.35 + .5 * ph) * sz, c[2]), (.04 + .06 * ph) * sz, None, (1, 1, 1), fade=.3 * (1 - ph) + .01))
    return o
def choc_bar(c, sz, R, col=(.32, .17, .1)):
    o = [BX(c, (.5 * sz, .05 * sz, .25 * sz), R, col, mat=13)]
    for i in range(4):
        for j in range(2): o.append(BX(part(c, R, ((-.375 + .25 * i) * sz, .055 * sz, (-.125 + .25 * j) * sz)), (.11 * sz, .02 * sz, .11 * sz), R, tuple(np.array(col) * 1.15), mat=13))
    return o
def egg(c, sz, col=(.85, .2, .5), R=None): return [E(c, (.3 * sz, .4 * sz, .3 * sz), R, col, mat=13), E(c, (.31 * sz, .05 * sz, .31 * sz), R, (1, .85, .3), mat=13)]
def cheese(c, sz, R, col=(1, .8, .25)):
    o = [BX(c, (.5 * sz, .25 * sz, .3 * sz), R, col)]
    for (x, y, z) in ((-.3, .1, -.31), (.15, -.08, -.31), (.3, .12, -.31), (-.05, .26, .05), (.2, .26, -.1), (.51, 0, .1)):
        o.append(E(part(c, R, (x * sz, y * sz, z * sz)), .07 * sz, R, tuple(np.array(col) * .7)))
    return o
def cheese_wheel(c, sz, col=(1, .8, .3)): return [E(c, (.6 * sz, .22 * sz, .6 * sz), None, col), E((c[0], c[1], c[2]), (.62 * sz, .18 * sz, .62 * sz), None, tuple(np.array(col) * .8))]
def pizza(c, sz, cheesy=1.):
    o = [E(c, (.5 * sz, .03 * sz, .5 * sz), None, (.85, .6, .3)), E((c[0], c[1] + .02 * sz, c[2]), (.45 * sz, .02 * sz, .45 * sz), None, lerp((.8, .2, .1), (1, .85, .4), cheesy))]
    for k in range(6): a = k * 1.05; o.append(E((c[0] + .25 * sz * math.cos(a), c[1] + .04 * sz, c[2] + .25 * sz * math.sin(a)), (.07 * sz, .015 * sz, .07 * sz), None, (.7, .12, .1)))
    return o
def chips(o, c, gravy=False, cheese_=False):
    tray_of_chips(o, c)
    if cheese_: o.append(E((c[0], c[1] + .1, c[2]), (.22, .03, .14), None, (1, .82, .3)))
    if gravy: o.append(E((c[0], c[1] + .1, c[2]), (.2, .025, .13), None, (.35, .2, .1), mat=13))
def gold_bar(c, sz=1., R=None):
    return [BX(c, (.3 * sz, .08 * sz, .14 * sz), R, (.95, .6, .1), mat=13), BX((c[0], c[1] + .07 * sz, c[2]), (.25 * sz, .03 * sz, .1 * sz), R, (1, .68, .15), mat=13)]
def gold_pile(o, c, n=9, sz=1.):
    for k in range(n):
        row = 0 if k < 4 else 1 if k < 7 else 2; i = k if k < 4 else k - 4 if k < 7 else k - 7; nr = 4 - row
        o += gold_bar((c[0] + (i - (nr - 1) / 2) * .62 * sz, c[1] + .08 * sz + row * .2 * sz, c[2]), sz)
def bottle(c, sz=1., col=(.3, .7, 1.), fade=.55):
    return [E((c[0], c[1] + .3 * sz, c[2]), (.13 * sz, .3 * sz, .13 * sz), None, col, mat=3, fade=fade), E((c[0], c[1] + .66 * sz, c[2]), (.05 * sz, .1 * sz, .05 * sz), None, col, mat=3, fade=fade),
            E((c[0], c[1] + .76 * sz, c[2]), (.055 * sz, .03 * sz, .055 * sz), None, (.9, .2, .2), mat=13)]
def toothbrush(c, sz, R, col=(.2, .6, 1)):
    return [BX(c, (.5 * sz, .03 * sz, .04 * sz), R, col, mat=13), BX(part(c, R, (.42 * sz, .07 * sz, 0)), (.08 * sz, .05 * sz, .035 * sz), R, (1, 1, 1))]
def snooker(o, c, n=6):
    for k in range(n):
        row = 0 if k < 3 else 1 if k < 5 else 2; i = k if k < 3 else k - 3 if k < 5 else 0
        o.append(E((c[0] + (i - (2 - row) / 2) * .13, c[1] + .06, c[2] + row * .11), .06, None, (.8, .05, .05), mat=13))
    o.append(BX((c[0], c[1] - .02, c[2] + .2), (1.2, .02, .7), None, (.1, .45, .2), mat=8))
def glass_water(c, sz=1., fill=.7, ice=0, t=0.):
    o = [E((c[0], c[1] + .3 * sz, c[2]), (.2 * sz, .3 * sz, .2 * sz), None, (.85, .95, 1), mat=3, fade=.25),
         E((c[0], c[1] + .3 * sz * fill, c[2]), (.18 * sz, .3 * sz * fill, .18 * sz), None, (.5, .75, .95), mat=3, fade=.35)]
    for k in range(ice): y = c[1] + (.6 * fill - .05) * sz if ice > 0 else 0; o.append(BX((c[0] + (k - .5) * .1 * sz, y + .02 * math.sin(t + k) * sz, c[2]), (.06 * sz,) * 3, rotm(k, k, 0), (.85, .95, 1), mat=3, fade=.5))
    return o
def ice_cube(c, sz, R=None): return BX(c, (sz, sz, sz), R if R is not None else rotm(.3, .5, .1), (.8, .93, 1), mat=3, fade=.45)

# ------------------------------------------------ geology / weather
def cone(o, c, h, r, col=(.3, .26, .24), n=7, mat=4, snow=0., top_r=.12):
    n = max(n, 16)
    for k in range(n):
        f = k / n; rk = r * (1 - f) + r * top_r * f; yk = c[1] + h * (f + .5 / n)
        sn = snow and f > 1 - snow; col_k = (.95, .96, 1) if sn else col
        o.append(E((c[0], yk, c[2]), (rk, h / n * 1.7, rk), None, col_k, mat=8 if sn else mat, aux=1 if sn else 0))
def volcano(o, c, h, r, t, erupt=0., seed=1):
    for (fy, fr, fh) in ((.0, 1., .42), (.3, .58, .5), (.6, .3, .38)):
        o.append(E((c[0], c[1] + h * fy, c[2]), (r * fr, h * fh, r * fr), None, (.05, .045, .05), mat=4))
    top = (c[0], c[1] + h * .97, c[2]); o.append(E(top, (r * .17, h * .05, r * .17), None, (1, .35, .05), emit=4))
    o.append(E((top[0], top[1] + h * .05, top[2]), (r * .35, h * .12, r * .35), None, (1, .45, .1), emit=1.2, fade=.25))
    for a in (-.35,):
        for j in range(30):
            y = h * (.95 - .93 * j / 29); rad = 0
            for (fy, fr, fh) in ((.0, 1., .42), (.3, .58, .5), (.6, .3, .38)): rad = max(rad, r * fr * math.sqrt(max(0, 1 - ((y - h * fy) / (h * fh)) ** 2)))
            aa = a * (.3 + .7 * j / 29) + .15 * math.sin(j * .7); o.append(E((c[0] + (rad + .01 * r) * math.sin(aa), c[1] + y, c[2] - (rad + .01 * r) * math.cos(aa)), (r * .035, h * .04, r * .02), None, (1, .22, .03), emit=1.6))
    rr = np.random.default_rng(seed)
    for k in range(10):
        ph = (rr.random() + t * .12) % 1; o.append(E((top[0] + rr.uniform(-1, 1) * r * .3 * (1 + 2 * ph), top[1] + h * 1.2 * ph, top[2]), r * (.12 + .3 * ph), None, (.35, .33, .33), fade=.75 * (1 - ph) + .02))
    for k in range(int(16 * erupt)):
        ph = (rr.random() + t * .9) % 1; v = rr.uniform(-1, 1); o.append(E((top[0] + v * h * .5 * ph, top[1] + h * .9 * ph - h * 1.1 * ph * ph, top[2]), r * .04, None, (1, .45, .08), emit=5))
def lava_pool(o, c, r, t, seed=2):
    o.append(E(c, (r, .05, r), None, (1, .35, .05), emit=3.5))
    rr = np.random.default_rng(seed)
    for k in range(9):
        a, d = rr.uniform(0, 6.3), rr.uniform(.2, .8) * r; o.append(E((c[0] + d * math.cos(a + t * .05), c[1] + .04, c[2] + d * math.sin(a + t * .05)), (r * .18, .03, r * .14), rotm(0, a, 0), (.12, .08, .07), mat=4))
    for k in range(4):
        ph = (t * .6 + k * .25) % 1; o.append(E((c[0] + (k - 1.5) * r * .4, c[1] + .1 + .15 * math.sin(ph * 3.14), c[2]), r * .08 * math.sin(ph * 3.14) + .01, None, (1, .5, .1), emit=4))
def dune(o, c, w, h, col=(.9, .68, .42)): o.append(E((c[0], c[1] - h * .35, c[2]), (w, h, w * .55), rotm(0, .4, 0), col, mat=8))
def puff(o, c, sz, seed=1, col=None, n=7, fade=1.):
    rr = np.random.default_rng(seed)
    for k in range(n):
        r = sz * rr.uniform(.45, .75); p = (c[0] + rr.uniform(-1, 1) * sz * .9, c[1] + rr.uniform(-.1, .4) * sz, c[2] + rr.uniform(-.4, .4) * sz)
        o.append(E(p, r, None, col or (1, 1, 1), mat=15 if col is None else 4, fade=fade))
def bolt(o, a, b, seed=1, col=(.8, .9, 1.3), w=.06, flash=1.):
    rr = np.random.default_rng(seed); a, b = np.array(a, float), np.array(b, float); pts = [a]
    for k in range(1, 8): p = a + (b - a) * k / 8; pts.append(p + np.array([rr.uniform(-.5, .5), 0, rr.uniform(-.2, .2)]) * np.linalg.norm(b - a) * .12)
    pts.append(b)
    for p, q in zip(pts[:-1], pts[1:]):
        m = (p + q) / 2; d = q - p; L = np.linalg.norm(d); o.append(E(tuple(m), (w, L / 2 + w, w), align_y(d), col, emit=6 * flash))
    o.append(E(tuple(b), w * 6, None, col, emit=2 * flash, fade=.3))
def rain(o, t, n=40, seed=4, area=(-4, 4, 0, 8), top=5):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3]); y = top - ((rr.random() + t * 1.3) % 1) * top
        o.append(E((x, y, z), (.012, .12, .012), None, (.75, .85, 1), fade=.6))
def mountain_flag(o, c, sz=1.):
    o.append(BX((c[0], c[1] + .5 * sz, c[2]), (.015 * sz, .5 * sz, .015 * sz), None, (.4, .4, .4))); o.append(BX((c[0] + .22 * sz, c[1] + .85 * sz, c[2]), (.22 * sz, .13 * sz, .01 * sz), None, (.9, .15, .2)))

# ------------------------------------------------ creatures (head toward local +x unless noted)
def octopus(c, sz, R, t, col=(.85, .35, .35), squash=0.):
    o = [E(part(c, R, (0, .55 * sz, 0)), (.55 * sz, .65 * sz * (1 - .4 * squash), .55 * sz), R, col, mat=13)]
    for ex in (-.22, .22):
        o.append(E(part(c, R, (ex * sz, .35 * sz, -.48 * sz)), (.13 * sz, .15 * sz, .08 * sz), R, (1, 1, .95)))
        o.append(E(part(c, R, (ex * sz, .33 * sz, -.55 * sz)), (.05 * sz, .1 * sz, .03 * sz), R, (.02, .02, .02)))
    for k in range(8):
        a = k / 8 * 2 * math.pi + .2
        for j in range(9):
            f = j / 8; w = .12 * math.sin(t * 2.5 + k + j * .6) * sz
            p = part(c, R, (math.cos(a) * (.35 + .95 * f) * sz + w * math.sin(a), (-.05 - .2 * f + .3 * f * f) * sz, math.sin(a) * (.35 + .95 * f) * sz - w * math.cos(a)))
            o.append(E(p, (.2 - .13 * f) * sz, R, col, mat=13))
    return o
def mammoth(c, sz, R, t=0.):
    Bn, Dk = (.2, .11, .06), (.14, .08, .04); o = [E(c, (1.15 * sz, .9 * sz, .78 * sz), R, Bn), E(part(c, R, (.35 * sz, .55 * sz, 0)), (.75 * sz, .55 * sz, .62 * sz), R, Bn)]
    o.append(E(part(c, R, (0, -.35 * sz, 0)), (1.1 * sz, .6 * sz, .8 * sz), R, Dk))
    h = part(c, R, (1.1 * sz, .55 * sz, 0)); o.append(E(h, (.5 * sz, .58 * sz, .46 * sz), R, Bn)); o.append(E(part(h, R, (-.08 * sz, .48 * sz, 0)), (.32 * sz, .3 * sz, .3 * sz), R, Bn))
    for ez in (-1, 1):
        o.append(E(part(h, R, (-.15 * sz, .15 * sz, ez * .44 * sz)), (.1 * sz, .17 * sz, .08 * sz), R, Dk))
        o.append(E(part(h, R, (.3 * sz, .22 * sz, ez * .3 * sz)), .045 * sz, R, (.03, .03, .03)))
        for k in range(16):
            f = k / 15; o.append(E(part(h, R, ((.35 + .75 * f) * sz, (-.35 - .3 * math.sin(f * 2.4) + .65 * f * f) * sz, ez * (.22 + .3 * f) * sz)), (.085 - .045 * f) * sz, R, (.96, .93, .84), mat=13))
        for dx in (-.65, .65): o.append(E(part(c, R, (dx * sz, -1.05 * sz, ez * .42 * sz)), (.24 * sz, .6 * sz, .24 * sz), R, Dk))
    for k in range(12): f = k / 11; o.append(E(part(h, R, ((.48 + .12 * f) * sz, (-.15 - 1.0 * f) * sz, .05 * math.sin(t + k * .4) * sz)), (.14 - .06 * f) * sz, R, Bn))
    return o
def hippo(c, sz, R):
    G = (.5, .42, .45); o = [E(c, (1.0 * sz, .55 * sz, .55 * sz), R, G, mat=4), E(part(c, R, (.95 * sz, .1 * sz, 0)), (.45 * sz, .35 * sz, .4 * sz), R, G, mat=4)]
    for ez in (-1, 1):
        o.append(E(part(c, R, (.85 * sz, .45 * sz, ez * .2 * sz)), .07 * sz, R, (.05, .04, .04))); o.append(E(part(c, R, (.7 * sz, .5 * sz, ez * .25 * sz)), (.06 * sz, .08 * sz, .05 * sz), R, G))
        for dx in (-.55, .55): o.append(E(part(c, R, (dx * sz, -.55 * sz, ez * .3 * sz)), (.15 * sz, .3 * sz, .15 * sz), R, G))
    return o
def lizard(c, sz, R, t, col=(.35, .6, .25), run=0.):
    o = [E(c, (.5 * sz, .16 * sz, .16 * sz), R @ rotm(0, 0, .35 * run), col, mat=13), E(part(c, R, (.55 * sz, .18 * sz * (1 + run), 0)), (.2 * sz, .12 * sz, .12 * sz), R, col, mat=13)]
    for ez in (-1, 1): o.append(E(part(c, R, (.62 * sz, .25 * sz * (1 + run), ez * .08 * sz)), .035 * sz, R, (.05, .05, .05)))
    o.append(E(part(c, R, (.1 * sz, .2 * sz, 0)), (.3 * sz, .1 * sz, .02 * sz), R, tuple(np.array(col) * .8)))
    for k in range(8): f = k / 7; o.append(E(part(c, R, (-(.45 + .9 * f) * sz, (-.05 * f + .05 * math.sin(t * 6 + k)) * sz, 0)), (.1 - .08 * f) * sz, R, col))
    for i, (dx, ez) in enumerate(((.25, -1), (.25, 1), (-.3, -1), (-.3, 1))):
        ph = t * 14 * run + i * math.pi / 2 * (1 + (i % 2)); sw = .5 * math.sin(ph) * run
        o.append(E(part(c, R, ((dx + .15 * sw) * sz, (-.18 + .1 * max(0, math.sin(ph)) * run) * sz, ez * .16 * sz)), (.14 * sz, .05 * sz, .06 * sz), R @ rotm(0, 0, sw), col))
    return o
def penguin(c, sz, R, t=0., waddle=0., chick=False):
    K, Wt = (.08, .08, .1), (.97, .97, .95); rot = R @ rotm(0, 0, .12 * math.sin(t * 6) * waddle)
    o = [E(c, (.42 * sz, .72 * sz, .4 * sz), rot, (.55, .55, .58) if chick else K, mat=13), E(part(c, rot, (0, -.05 * sz, -.17 * sz)), (.33 * sz, .6 * sz, .28 * sz), rot, Wt)]
    h = part(c, rot, (0, .75 * sz, 0)); o.append(E(h, .3 * sz, rot, K, mat=13))
    o.append(E(part(h, rot, (0, -.05 * sz, -.28 * sz)), (.05 * sz, .05 * sz, .12 * sz), rot, (1, .55, .1)))
    for ex in (-1, 1):
        o.append(E(part(h, rot, (ex * .12 * sz, .06 * sz, -.24 * sz)), .045 * sz, rot, (1, 1, 1))); o.append(E(part(h, rot, (ex * .12 * sz, .06 * sz, -.28 * sz)), .025 * sz, rot, (0, 0, 0)))
        if not chick: o.append(E(part(h, rot, (ex * .2 * sz, -.12 * sz, -.12 * sz)), (.06 * sz, .1 * sz, .08 * sz), rot, (1, .75, .2)))
        o.append(E(part(c, rot, (ex * .45 * sz, .05 * sz, 0)), (.08 * sz, .45 * sz, .18 * sz), rot @ rotm(0, 0, ex * (.3 + .25 * math.sin(t * 5) * waddle)), K))
        o.append(E(part(c, rot, (ex * .17 * sz, -.72 * sz, -.12 * sz)), (.12 * sz, .04 * sz, .16 * sz), R, (1, .55, .15)))
    return o
def tardigrade(c, sz, R, t, tun=0., col=(.82, .7, .6)):
    o = []
    if tun > .5:
        o.append(E(c, (.55 * sz, .4 * sz, .5 * sz), R, tuple(np.array(col) * .8), mat=4)); return o
    for k in range(4):
        f = k / 3; o.append(E(part(c, R, ((.6 - .45 * k) * sz, (.05 * math.sin(t * 2 + k)) * sz, 0)), (.32 * sz, (.33 - .03 * abs(k - 1.5)) * sz, .33 * sz), R, col, mat=4))
        for ez in (-1, 1):
            leg = part(c, R, ((.6 - .45 * k) * sz + .08 * sz * math.sin(t * 4 + k + ez), -.32 * sz, ez * .22 * sz)); o.append(E(leg, (.1 * sz, .15 * sz, .1 * sz), R, col))
            for cl in (-1, 1): o.append(E(part(leg, R, (cl * .05 * sz, -.14 * sz, -.03 * sz)), (.015 * sz, .06 * sz, .015 * sz), R, (.25, .2, .18)))
    h = part(c, R, (.92 * sz, 0, 0)); o.append(E(h, (.18 * sz, .2 * sz, .22 * sz), R, col, mat=4)); o.append(E(part(h, R, (.15 * sz, 0, 0)), (.05 * sz, .06 * sz, .06 * sz), R, (.4, .3, .28)))
    for ez in (-1, 1): o.append(E(part(h, R, (.05 * sz, .1 * sz, ez * .14 * sz)), .03 * sz, R, (.05, .05, .05)))
    return o
def bat(c, sz, R, t, flap=1.):
    K = (.22, .18, .2); o = [E(c, (.18 * sz, .26 * sz, .16 * sz), R, K), E(part(c, R, (0, .3 * sz, 0)), .15 * sz, R, K)]
    for ex in (-1, 1):
        o.append(E(part(c, R, (ex * .09 * sz, .5 * sz, 0)), (.05 * sz, .12 * sz, .03 * sz), R @ rotm(0, 0, -ex * .3), K))
        o.append(E(part(c, R, (ex * .07 * sz, .34 * sz, -.13 * sz)), .025 * sz, R, (.9, .9, .9)))
        a = ex * (.2 + .6 * math.sin(t * 9) * flap)
        for k in range(3): o.append(E(part(c, R, (ex * (.35 + .25 * k) * sz * math.cos(a), (.1 + .25 * k * math.sin(a) * ex) * sz, 0)), ((.28 - .05 * k) * sz, (.17 - .04 * k) * sz, .015 * sz), R @ rotm(0, 0, a), (.3, .24, .26), fade=.95))
    return o
def chicken(c, sz, R, t=0., peck=0.):
    Wt = (.97, .95, .9); o = [E(c, (.42 * sz, .35 * sz, .3 * sz), R, Wt), E(part(c, R, (-.38 * sz, .2 * sz, 0)), (.15 * sz, .25 * sz, .2 * sz), R @ rotm(0, 0, .5), Wt)]
    h = part(c, R, (.35 * sz, (.38 - .3 * peck) * sz, 0)); o.append(E(h, .17 * sz, R, Wt))
    o.append(E(part(h, R, (.18 * sz, -.02 * sz, 0)), (.08 * sz, .035 * sz, .035 * sz), R, (1, .65, .1)))
    o.append(E(part(h, R, (0, .17 * sz, 0)), (.1 * sz, .07 * sz, .03 * sz), R, (.9, .1, .1))); o.append(E(part(h, R, (.12 * sz, -.12 * sz, 0)), (.03 * sz, .05 * sz, .02 * sz), R, (.9, .1, .1)))
    for ez in (-1, 1):
        o.append(E(part(h, R, (.08 * sz, .05 * sz, ez * .13 * sz)), .025 * sz, R, (.02, .02, .02)))
        o.append(E(part(c, R, (0, .02 * sz, ez * .3 * sz)), (.28 * sz, .18 * sz, .04 * sz), R, (.92, .9, .85)))
        o.append(BX(part(c, R, (.05 * sz, -.48 * sz, ez * .1 * sz)), (.02 * sz, .18 * sz, .02 * sz), R, (1, .65, .1)))
    return o
def chameleon(c, sz, R, t, tongue=0., target=None, col=(.3, .72, .3)):
    o = [E(c, (.55 * sz, .35 * sz, .22 * sz), R, col, mat=13)]
    for k in range(6): o.append(E(part(c, R, ((.4 - .16 * k) * sz, .35 * sz, 0)), (.06 * sz, .06 * sz, .03 * sz), R, tuple(np.array(col) * .75)))
    h = part(c, R, (.6 * sz, .12 * sz, 0)); o.append(E(h, (.3 * sz, .22 * sz, .18 * sz), R, col, mat=13)); o.append(E(part(h, R, (-.08 * sz, .2 * sz, 0)), (.18 * sz, .12 * sz, .05 * sz), R @ rotm(0, 0, .5), col))
    for ez in (-1, 1):
        e = part(h, R, (.02 * sz, .06 * sz, ez * .17 * sz)); o.append(E(e, .1 * sz, R, tuple(np.array(col) * .9), mat=13))
        look = (.6 * math.sin(t * 1.3 + ez * 2), .4 * math.sin(t * .9 + ez)); o.append(E(part(e, R, (.04 * sz * math.cos(look[0]), .04 * sz * look[1], ez * .08 * sz)), .03 * sz, R, (.02, .02, .02)))
        for dx in (-.3, .3): o.append(E(part(c, R, (dx * sz, -.35 * sz, ez * .15 * sz)), (.06 * sz, .2 * sz, .06 * sz), R @ rotm(0, 0, .3 * dx), col))
    for k in range(10): a = k / 9 * 4.2; o.append(E(part(c, R, (-(.55 + .22 * math.sin(a)) * sz, (-.1 - .2 * (1 - math.cos(a)) + .2 * k / 9) * sz, 0)), (.1 - .06 * k / 9) * sz, R, col))
    if tongue > 0 and target is not None:
        m = np.array(part(h, R, (.28 * sz, -.05 * sz, 0))); tg = np.array(target); e = m + (tg - m) * tongue
        for k in range(14): o.append(E(tuple(m + (e - m) * k / 13), .025 * sz, None, (1, .45, .55)))
        o.append(E(tuple(e), .07 * sz, None, (1, .4, .5), mat=13))
    return o
def axolotl(c, sz, R, t, col=(1, .65, .72)):
    o = [E(c, (.55 * sz, .2 * sz, .22 * sz), R, col, mat=13)]
    h = part(c, R, (.6 * sz, .05 * sz, 0)); o.append(E(h, (.25 * sz, .17 * sz, .3 * sz), R, col, mat=13))
    for ez in (-1, 1):
        o.append(E(part(h, R, (.13 * sz, .08 * sz, ez * .2 * sz)), .03 * sz, R, (.05, .05, .05)))
        for g in range(3):
            base = part(h, R, (-.1 * sz, (.1 - .08 * g) * sz, ez * .28 * sz))
            for k in range(4): o.append(E(part(base, R, (-.06 * k * sz, .05 * k * sz * (1 - g * .5), ez * .07 * k * sz)), .045 * sz, R, (.9, .25, .4)))
        for dx in (-.35, .3): o.append(E(part(c, R, (dx * sz, -.17 * sz, ez * .25 * sz)), (.07 * sz, .05 * sz, .12 * sz), R @ rotm(.3 * math.sin(t * 3 + dx), 0, 0), col))
    for k in range(6): f = k / 5; o.append(E(part(c, R, (-(.55 + .5 * f) * sz, .04 * math.sin(t * 3 + k) * sz, 0)), ((.17 - .1 * f) * sz, (.2 - .1 * f) * sz, .04 * sz), R, col))
    return o
def starfish(c, sz, R=None, col=(1, .5, .25), arms=5):
    R = np.eye(3) if R is None else R; o = [E(c, (.25 * sz, .1 * sz, .25 * sz), R, col)]
    for k in range(arms): a = k * 2 * math.pi / 5; o.append(E(part(c, R, (.45 * sz * math.cos(a), 0, .45 * sz * math.sin(a))), (.32 * sz, .08 * sz, .11 * sz), R @ rotm(0, -a, 0), col))
    return o
def scorpion(c, sz, R, t, glow=0.):
    col = lerp((.35, .25, .12), (.3, 1, .7), glow); em = 1.5 * glow; o = []
    for k in range(4): o.append(E(part(c, R, ((.3 - .2 * k) * sz, 0, 0)), (.14 * sz, .08 * sz, .16 * sz), R, col, emit=em))
    for k in range(7):
        a = k / 6 * 2.6; o.append(E(part(c, R, ((-.45 - .25 * math.sin(a) * .9) * sz, (.35 * (1 - math.cos(a))) * sz, 0)), (.07 - .005 * k) * sz, R, col, emit=em))
    o.append(E(part(c, R, (-.2 * sz, .68 * sz, 0)), (.07 * sz, .04 * sz, .04 * sz), R @ rotm(0, 0, .8), col, emit=em))
    for ez in (-1, 1):
        cl = part(c, R, (.6 * sz, .02 * sz, ez * .22 * sz)); o.append(E(part(c, R, (.42 * sz, 0, ez * .14 * sz)), (.14 * sz, .03 * sz, .03 * sz), R @ rotm(0, ez * .5, 0), col, emit=em))
        o.append(E(cl, (.12 * sz, .05 * sz, .07 * sz), R, col, emit=em))
        for k in range(4): o.append(E(part(c, R, ((.2 - .15 * k) * sz, -.04 * sz, ez * .22 * sz)), (.03 * sz, .03 * sz, .12 * sz), R @ rotm(ez * .4, 0, 0), col, emit=em))
    return o
def flower_uv(o, c, h, uv=0., col=(1, .9, .2)):
    o.append(E((c[0], c[1] + h / 2, c[2]), (.025, h / 2, .025), None, (.2, .5, .15)))
    for k in range(8):
        a = k * math.pi / 4; p = (c[0] + .16 * math.cos(a), c[1] + h, c[2] + .16 * math.sin(a))
        o.append(E(p, (.13, .025, .07), rotm(0, -a, 0), lerp(col, (.85, .55, 1), uv), emit=.25 * uv))
        o.append(E((c[0] + .07 * math.cos(a), c[1] + h + .015, c[2] + .07 * math.sin(a)), (.06, .02, .03), rotm(0, -a, 0), lerp(col, (.12, .02, .25), uv)))
    o.append(E((c[0], c[1] + h + .03, c[2]), .05, None, lerp((1, .7, .2), (.25, 1, .9), uv), emit=2 * uv))
def wolf(c, sz, R, t=0., howl=0.):
    o = dog(c, sz, R @ rotm(0, 0, .5 * howl), t, (.48, .47, .48))
    o.append(E(part(c, R, (-.95 * sz, -.05 * sz, 0)), (.12 * sz, .38 * sz, .12 * sz), R @ rotm(0, 0, 1.2), (.4, .4, .42)))
    return o
def fish7(c, sz, R, col=(1, .55, .15)):
    return [E(c, (.3 * sz, .14 * sz, .07 * sz), R, col, mat=13), E(part(c, R, (-.33 * sz, 0, 0)), (.08 * sz, .12 * sz, .02 * sz), R, col),
            E(part(c, R, (.2 * sz, .04 * sz, .06 * sz)), .025 * sz, R, (0, 0, 0))]

# ------------------------------------------------ misc builds
def balloon(o, c, sz=1.):
    o.append(E((c[0], c[1] + 2.2 * sz, c[2]), (1.1 * sz, 1.8 * sz, 1.1 * sz), None, (.95, .95, .97), fade=.75))
    for k in (-1, 1): o.append(BX((c[0] + k * .3 * sz, c[1] + .2 * sz, c[2]), (.01, .4 * sz, .01), rotm(0, 0, -k * .3), (.7, .7, .7)))
def capsule(o, c, sz=1., open_=0.):
    o.append(E(c, (.6 * sz, .55 * sz, .6 * sz), None, (.9, .9, .92), mat=13)); o.append(BX((c[0], c[1] - .05 * sz, c[2] - .58 * sz - .1 * open_), (.25 * sz, .35 * sz, .03 * sz), rotm(0, -1.2 * open_, 0), (.3, .32, .35), mat=13))
    o.append(BX((c[0], c[1] - .52 * sz, c[2]), (.7 * sz, .04 * sz, .7 * sz), None, (.5, .5, .52)))
def parachute(o, c, sz=1., col=(1, .4, .2)):
    for k in range(7): a = (k - 3) * .28; o.append(E((c[0] + 1.3 * sz * math.sin(a), c[1] + 1.8 * sz + 1.3 * sz * math.cos(a) - 1.3 * sz, c[2]), (.3 * sz, .1 * sz, .7 * sz), rotm(0, 0, -a), col if k % 2 else (1, 1, 1)))
    for k in (-1, 1): o.append(BX((c[0] + k * .6 * sz, c[1] + .9 * sz, c[2]), (.008, .9 * sz, .008), rotm(0, 0, -k * .55), (.8, .8, .8)))
def field_lines(o, c, r, t, n=5, col=(.4, .8, 1.3), fade=1., R=None):
    for k in range(n):
        ph = k / n * 2 * math.pi
        for L_ in (1.7, 2.6):
            for j in range(44):
                th = .25 + (math.pi - .5) * j / 43; rr = L_ * r * math.sin(th) ** 2
                if rr < r * 1.02: continue
                v = np.array((rr * math.sin(th) * math.cos(ph), rr * math.cos(th), rr * math.sin(th) * math.sin(ph))); v = R @ v if R is not None else v; p = tuple(np.array(c) + v)
                glow = .6 + .4 * math.sin(t * 3 - j * .5)
                o.append(E(p, .018 * r, None, col, emit=2.5 * glow * fade, fade=.85 * fade + .01))
def atom(o, c, sz, t, elec=3):
    rr = np.random.default_rng(5)
    for k in range(9): v = rr.normal(size=3); v /= np.linalg.norm(v); o.append(E(tuple(np.array(c) + v * .13 * sz), .1 * sz, None, (.9, .2, .2) if k % 2 else (.6, .6, .65), mat=13))
    for k in range(elec):
        Rk = rotm(.9 * (k - 1), k * 1.0, .4); o.append(ring(c, 1.0 * sz, .985, Rk, (.4, .8, 1), fade=.7, emit=1.5))
        a = t * (1.2 + .3 * k) + k * 2; o.append(E(part(c, Rk, (sz * math.cos(a), 0, sz * math.sin(a))), .06 * sz, None, (.4, .85, 1.2), emit=4))
def redwood(o, c, h, sz=1., seed=1):
    o.append(E((c[0], c[1], c[2]), (.45 * sz, h, .45 * sz), None, (.5, .25, .15), mat=4))
    rr = np.random.default_rng(seed)
    for k in range(9):
        f = .3 + .7 * k / 8; o.append(E((c[0] + rr.uniform(-.2, .2), c[1] + h * f, c[2] + rr.uniform(-.2, .2)), ((1.8 - 1.2 * f) * sz, .7 * sz, (1.8 - 1.2 * f) * sz), None, (.12, .28, .13), mat=4))
def core_cut(o, c, r, t, cold=0.):
    o.append(E(c, r, rotm(.4, t * .05, 0), (1, 1, 1), mat=1, fade=.28))
    o.append(E(c, r * .86, None, lerp((1, .45, .1), (.45, .3, .25), cold), emit=.9 * (1 - cold), fade=.55))
    o.append(E(c, r * .55, None, lerp((1, .6, .15), (.35, .3, .3), cold), emit=2.2 * (1 - cold)))
    o.append(E(c, r * .19, None, lerp((1, .95, .7), (.5, .5, .5), cold), emit=4 * (1 - cold)))
def megaphone(c, sz, R):
    return [E(part(c, R, (.3 * sz, 0, 0)), (.3 * sz, .22 * sz, .22 * sz), R, (.95, .3, .15), mat=13), E(part(c, R, (-.05 * sz, 0, 0)), (.18 * sz, .08 * sz, .08 * sz), R, (.95, .3, .15), mat=13)]
def sound_rings(o, c, t, n=3, col=(1, .85, .4), maxr=1.5, R=None):
    for k in range(n):
        ph = (t * .8 + k / n) % 1; o.append(ring(c, .1 + maxr * ph, .93, R if R is not None else rotm(1.57, 0, 0), col, fade=.8 * (1 - ph) + .01, emit=2))
def nstar(o, c, r, t, beams=True):
    o.append(E(c, r, None, (.7, .85, 1.2), emit=6)); o.append(E(c, r * 2.2, None, (.5, .7, 1), emit=1.5, fade=.15))
    if beams:
        R = rotm(.35, t * 3, 0) @ rotm(0, 0, .3)
        for k in (-1, 1): o.append(E(part(c, R, (0, k * r * 9, 0)), (r * .35, r * 8, r * .35), R, (.6, .8, 1.3), emit=3, fade=.35))
def spoon(c, sz, R, col=(.82, .84, .9)):
    return [BX(part(c, R, (-.35 * sz, 0, 0)), (.35 * sz, .015 * sz, .04 * sz), R, col, mat=13), E(part(c, R, (.12 * sz, 0, 0)), (.14 * sz, .03 * sz, .1 * sz), R, col, mat=13)]
def jar(c, sz, col=(1, .65, .1)):
    return [E((c[0], c[1] + .3 * sz, c[2]), (.25 * sz, .3 * sz, .25 * sz), None, col, mat=3, fade=.8), E((c[0], c[1] + .62 * sz, c[2]), (.2 * sz, .05 * sz, .2 * sz), None, (.9, .85, .6))]
def sandcastle(o, c, sz=1., col=(.88, .72, .46)):
    o.append(BX((c[0], c[1] + .25 * sz, c[2]), (.45 * sz, .25 * sz, .35 * sz), None, col, mat=8))
    for dx in (-1, 1):
        o.append(E((c[0] + dx * .45 * sz, c[1] + .4 * sz, c[2]), (.16 * sz, .4 * sz, .16 * sz), None, col, mat=8)); o.append(E((c[0] + dx * .45 * sz, c[1] + .85 * sz, c[2]), (.12 * sz, .12 * sz, .12 * sz), None, col, mat=8))
    o.append(BX((c[0], c[1] + .75 * sz, c[2]), (.01, .25 * sz, .01), None, (.5, .4, .3))); o.append(BX((c[0] + .1 * sz, c[1] + .9 * sz, c[2]), (.1 * sz, .07 * sz, .005), None, (.9, .2, .2)))
def window(o, c, sz=1., glass=1.):
    o.append(BX(c, (.6 * sz, .7 * sz, .05), None, (.95, .95, .93)))
    if glass > 0: o.append(BX((c[0], c[1], c[2] - .03), (.52 * sz, .62 * sz, .03), None, (.7, .85, 1), mat=3, fade=.35 * glass))
    o.append(BX((c[0], c[1], c[2] - .06), (.03, .62 * sz, .02), None, (.95, .95, .93))); o.append(BX((c[0], c[1], c[2] - .06), (.52 * sz, .03, .02), None, (.95, .95, .93)))
def cacao_tree(o, c, t, pods=True):
    o.append(E((c[0], c[1] + 1.2, c[2]), (.18, 1.2, .18), None, (.38, .26, .16), mat=4))
    rr = np.random.default_rng(2)
    for k in range(7): o.append(E((c[0] + rr.uniform(-1, 1), c[1] + 2.6 + rr.uniform(-.3, .5), c[2] + rr.uniform(-.6, .6)), rr.uniform(.6, .9), None, (.15, .38, .14), mat=4))
    if pods:
        for k, (dy, a, col) in enumerate(((.7, -.6, (.95, .55, .1)), (1.1, .7, (.85, .3, .1)), (1.5, -.2, (.95, .75, .15)), (.9, 2.6, (.75, .35, .12)))):
            o.append(E((c[0] + .22 * math.sin(a), c[1] + dy, c[2] - .22 * abs(math.cos(a)) - .02), (.1, .2, .1), rotm(0, 0, .2 * math.sin(a)), col, mat=13))
CUP = rotm(-.6155, 0, .7854)
def mountain(o, c, h, r=None, snow=.3, col=(.36, .34, .36), seed=1, n=3):
    rr = np.random.default_rng(seed)
    for k in range(n):
        hk = h * (1 if k == 0 else rr.uniform(.5, .75)); a = hk / 1.732; x = c[0] + (0 if k == 0 else rr.choice([-1, 1]) * rr.uniform(.5, .9) * h); z = c[2] + (0 if k == 0 else rr.uniform(.1, .5) * h)
        Rk = rotm(0, rr.uniform(-.4, .4), 0) @ CUP; o.append(BX((x, c[1] + hk - a * 1.732, z), (a, a, a), Rk, col, mat=4))
        if snow > 0: s_ = a * snow; o.append(BX((x, c[1] + hk - s_ * 1.732 + .02 * h, z), (s_ * 1.02, s_ * 1.02, s_ * 1.02), Rk, (.95, .96, 1), mat=8, aux=1))
def stars_sp(o, n=0): pass

# ------------------------------------------------ per-video standard overlay (title / end cards from batch7)
import sys as _s7, os as _o7
_E7 = _o7.path.abspath("../../engine"); _s7.path.insert(0, _E7); _V7 = {}
import glob as _g7, importlib as _i7
for _f in sorted(_g7.glob(_o7.path.join(_E7, "batch*.py"))): _V7.update(_i7.import_module(_o7.path.basename(_f)[:-3]).V)
VN = int(_o7.path.basename(_o7.getcwd())[1:]) if _o7.path.basename(_o7.getcwd())[1:].isdigit() else min(_V7)
M7 = _V7[VN]
def head7(cr, t, i, sub0=None, wrap=None):
    st = LS(i)
    if i == 0:
        title7(cr, t, st, M7["l1"], M7["l2"])
        if sub0: tt(cr, sub0[0], W / 2, 260, sub0[1] if len(sub0) > 1 else 86, sub0[2] if len(sub0) > 2 else CY, t, st[1] + .2)
    if i == 6:
        if wrap: tt(cr, wrap[0], W / 2, 240, 100, CY, t, .4, st[1] - .1); tt(cr, wrap[1], W / 2, 355, 96, Y, t, 1.2, st[1] - .1)
        if VN + 1 in _V7: end7(cr, t, st[1], _V7[VN + 1]["l1"], _V7[VN + 1]["l2"])
        else: end7(cr, t, st[1], "", "", last=True)
def umbrella(c, sz, R, col=(.9, .15, .2)):
    o = [E(c, (.6 * sz, .25 * sz, .6 * sz), R, col, mat=13), E(part(c, R, (0, -.02 * sz, 0)), (.58 * sz, .2 * sz, .58 * sz), R, (.2, .05, .05))]
    o.append(E(part(c, R, (0, -.5 * sz, 0)), (.02 * sz, .5 * sz, .02 * sz), R, (.2, .2, .2))); return o
def party_hat(o, bc, R, sc=1.):
    for k in range(5): o.append(E(part(bc, R, (0, (1.0 + .1 * k) * s * sc, 0)), (.25 - .045 * k) * s * sc, R, (.3, .8, 1) if k % 2 else (1, .4, .6)))
def cake(o, c, candles=1, sz=1.):
    o.append(BX((c[0], c[1] + .15 * sz, c[2]), (.3 * sz, .15 * sz, .25 * sz), None, (.6, .45, .3), mat=4)); o.append(E((c[0], c[1] + .3 * sz, c[2]), (.27 * sz, .06 * sz, .23 * sz), None, (1, .75, .85), mat=13))
    for k in range(candles):
        x = c[0] + (k - (candles - 1) / 2) * .12 * sz; o.append(BX((x, c[1] + .42 * sz, c[2]), (.015 * sz, .08 * sz, .015 * sz), None, (.9, .9, .3))); o.append(E((x, c[1] + .53 * sz, c[2]), (.02 * sz, .035 * sz, .02 * sz), None, (1, .7, .3), emit=6))
def diamond(c, sz, R): return BX(c, (sz, sz, sz), R @ CUP, (.85, .95, 1), mat=3, fade=.5, emit=.3)

def arms4(o, bc, R, t, n=4, col=(1, .42, .6), wave=1., sc=1.):
    for k in range(n):
        side = -1 if k % 2 == 0 else 1; row = k // 2; y0 = (.1 - .35 * row) * s * sc
        a = side * (.5 + .25 * math.sin(t * 3 + k) * wave) + (0 if row == 0 else side * -.3)
        for j in range(5):
            f = (j + 1) / 5; p = part(bc, R, (side * (.8 + 1.0 * f) * s * sc * math.cos(a * f), y0 + 1.0 * f * s * sc * math.sin(abs(a) * f) * (1 if row == 0 else -.4), -.15 * s * sc))
            o.append(E(p, (.17 if j < 4 else .23) * s * sc, R, col))
def sheep(c, sz, R, t=0.):
    o = []
    for k in range(7): o.append(E(part(c, R, ((k % 3 - 1) * .35 * sz, (.1 + .12 * (k // 3)) * sz, ((k * 7) % 3 - 1) * .2 * sz)), .35 * sz, R, (.95, .94, .9)))
    h = part(c, R, (.6 * sz, .2 * sz, 0)); o.append(E(h, (.22 * sz, .18 * sz, .16 * sz), R, (.12, .11, .11)))
    for ez in (-1, 1):
        o.append(E(part(h, R, (.1 * sz, .05 * sz, ez * .1 * sz)), .03 * sz, R, (1, 1, 1)))
        for dx in (-.3, .3): o.append(E(part(c, R, (dx * sz, -.4 * sz, ez * .15 * sz)), (.05 * sz, .25 * sz, .05 * sz), R, (.12, .11, .11)))
    return o
def aurora(o, t, k=1.):
    for b in range(3):
        for j in range(30):
            x = -12 + j * .8; y = 4.2 + b * 1.0 + .8 * math.sin(j * .4 + t * .8 + b); o.append(E((x, y, 30 + b * 4), (.5, 1.4, .3), rotm(0, 0, .2 * math.sin(j + t)), (.3, 1.2, .6) if b < 2 else (.7, .4, 1.2), emit=1.6 * k, fade=.35 * k + .01))
