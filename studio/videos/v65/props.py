import math, numpy as np
import base2 as B
from base2 import E, BX, rotm, part, lerp, blob, ease

BRICK, SLATE, STONE, ASPH = (.5, .23, .16), (.23, .24, .28), (.66, .64, .6), (.09, .09, .1)
GLASS = (.04, .06, .09)

def house_t(x, z, w=2.2, h=3.2, d=3.0, door=(.15, .3, .2), rot=0.):
    """terraced house: front face at z - d/2 (faces -z)."""
    R = rotm(0, rot, 0); c = (x, h / 2, z); o = [BX(c, (w / 2, h / 2, d / 2), R, BRICK, mat=12)]
    # pitched roof: two slabs meeting at the ridge
    for sgn in (-1, 1):
        rr = R @ rotm(sgn * .62, 0, 0)
        o.append(BX(part(c, R, (0, h / 2 + .55, sgn * d / 4)), (w / 2 + .02, .06, d / 2 * 1.02 / math.cos(.62) / 2 + .05), rr, SLATE, mat=14))
    o.append(BX(part(c, R, (w * .3, h / 2 + 1.1, .2)), (.18, .35, .25), R, BRICK, mat=12))                         # chimney
    fz = -d / 2
    o.append(BX(part(c, R, (-w * .22, -h / 2 + .95, fz - .01)), (.42, .95, .04), R, (.95, .95, .93)))           # door frame
    o.append(BX(part(c, R, (-w * .22, -h / 2 + .93, fz - .03)), (.36, .9, .04), R, door))                        # door
    o.append(BX(part(c, R, (-w * .22 + .2, -h / 2 + .95, fz - .08)), (.04, .04, .03), R, (.8, .65, .2)))          # knob
    for (wx, wy) in ((w * .2, -h / 2 + 1.0), (-w * .22, h / 2 - .75), (w * .2, h / 2 - .75)):
        o.append(BX(part(c, R, (wx, wy, fz - .01)), (.4, .48, .03), R, (.95, .95, .93)))                         # frame
        o.append(BX(part(c, R, (wx, wy, fz - .03)), (.34, .42, .03), R, GLASS, mat=3))                         # glass
        o.append(BX(part(c, R, (wx, wy - .5, fz - .08)), (.46, .05, .08), R, STONE))                             # sill
    return o

def street(z_front=3.0, n=6, x0=-6.6, seed=1):
    o = []; rr = np.random.default_rng(seed); doors = [(.12, .3, .18), (.55, .1, .1), (.1, .2, .45), (.15, .15, .17), (.6, .5, .15)]
    for k in range(n): o += house_t(x0 + k * 2.2, z_front + 1.5, door=doors[k % 5], h=3.2 + .02 * k)
    o.append(BX((0, .06, z_front - .9), (40, .06, .9), None, STONE, mat=8))       # pavement
    o.append(BX((0, .08, z_front - 1.82), (40, .08, .07), None, (.55, .55, .55)))  # kerb
    o.append(BX((0, .01, z_front - 5.5), (40, .01, 3.6), None, ASPH, mat=8))       # road
    for k in range(-12, 13): o.append(BX((k * 3.0, .025, z_front - 5.5), (.8, .01, .07), None, (.9, .9, .85)))
    return o

def car(c, rot=0., col=(.72, .74, .78)):
    R = rotm(0, rot, 0); o = [BX(part(c, R, (0, .55, 0)), (2.1, .38, .9), R, col, mat=13)]
    o.append(BX(part(c, R, (-.2, 1.1, 0)), (1.2, .3, .82), R, col, mat=13))
    o.append(BX(part(c, R, (-.2, 1.1, 0)), (1.12, .24, .84), R, GLASS, mat=3))
    for wx in (-1.35, 1.35):
        for wz in (-.88, .88): o.append(E(part(c, R, (wx, .36, wz)), (.36, .36, .14), R @ rotm(0, 0, 0), (.04, .04, .04)))
    for wz in (-.6, .6):
        o.append(BX(part(c, R, (2.1, .7, wz)), (.03, .08, .16), R, (1.2, 1.15, 1.0), emit=.6))
        o.append(BX(part(c, R, (-2.1, .7, wz)), (.03, .07, .15), R, (.8, .05, .05), emit=.3))
    return o

def wings(bc, s, R, flap=0., col=(.96, .96, .97), span=1.0):
    o = []
    for side in (-1, 1):
        base = part(bc, R, (side * .55 * s, .25 * s, .35 * s))
        Rw = R @ rotm(0, 0, side * (.35 + .55 * flap))
        for k in range(7):
            L = (.55 + .2 * k) * s * span; ang = side * (.05 + .1 * k)
            Rf = Rw @ rotm(.0, 0, 0) @ rotm(0, -side * .12 * k, 0)
            fc = part(base, Rw, (side * (.45 + .08 * k) * s * span * 1.5, (.05 - .07 * k) * s, (.08 * k) * s))
            o.append(E(fc, (L, .05 * s, .16 * s), Rf, lerp(col, (.75, .77, .8), k / 7)))
    return o

def goggles(bc, s, R):
    o = []
    for ex in (-.37, .37):
        p = part(bc, R, (ex * s, .24 * s, -.86 * s))
        o.append(E(p, (.27 * s, .25 * s, .1 * s), R, (.35, .22, .12)))
        o.append(E(part(p, R, (0, 0, -.05 * s)), (.2 * s, .18 * s, .06 * s), R, (.55, .75, .9), fade=.45, mat=3))
    o.append(E(part(bc, R, (0, .26 * s, 0)), (1.0 * s, .07 * s, 1.0 * s), R, (.3, .2, .12)))
    return o

def scarf(bc, s, R, t, trail=(1, 0, 0)):
    o = [E(part(bc, R, (0, -.5 * s, 0)), (1.0 * s, .16 * s, 1.0 * s), R, (.8, .1, .12))]
    for k in range(5):
        w = .1 * math.sin(t * 9 - k * .9) * s
        o.append(E(part(bc, R, ((.85 + k * .3) * s * trail[0], (-.5 - .05 * k) * s + w, (.3 + k * .3) * s)), (.18 * s, .07 * s, .14 * s), R, (.8, .1, .12)))
    return o

def flyer(bc, s, R, t, flap_speed=6., **kw):
    flap = math.sin(t * flap_speed)
    o = blob(bc, s, R, astro=False, **kw)
    o += wings(bc, s, R, flap); o += goggles(bc, s, R)
    return o

def tree_r(c, s=1., col=(.16, .3, .12), seed=0):
    rr = np.random.default_rng(seed); o = [BX((c[0], c[1] + 1.1 * s, c[2]), (.12 * s, 1.1 * s, .12 * s), None, (.3, .22, .15), mat=4)]
    for k in range(6):
        o.append(E((c[0] + rr.uniform(-.7, .7) * s, c[1] + (2.4 + rr.uniform(-.3, .8)) * s, c[2] + rr.uniform(-.7, .7) * s), rr.uniform(.6, .95) * s, None, tuple(np.array(col) * rr.uniform(.8, 1.2)), mat=4))
    return o

def river(z0=0., width=14., col=(.06, .16, .2)):
    return [BX((0, -.15, z0), (400, .2, width / 2), None, col, mat=16)]

def arch_bridge(z0=0., span=30., rise=14., x0=0.):
    o = []; G = (.2, .32, .26)
    for k in range(40):
        a = math.pi * k / 39; a2 = math.pi * (k + 1) / 39
        p1 = np.array([x0 + (-span / 2 + span * k / 39), rise * math.sin(a), z0]); p2 = np.array([x0 + (-span / 2 + span * (k + 1) / 39), rise * math.sin(a2), z0])
        m = (p1 + p2) / 2; d = p2 - p1; L = np.linalg.norm(d); ang = math.atan2(d[1], d[0])
        for dz in (-1.6, 1.6): o.append(BX((m[0], m[1], z0 + dz), (L / 2 + .05, .45, .25), rotm(0, 0, ang), G, mat=4))
    o.append(BX((x0, 6.5, z0), (span / 2 + 6, .35, 2.2), None, (.35, .35, .37), mat=4))           # deck
    for k in range(1, 12):
        x = x0 - span / 2 + span * k / 12; y = rise * math.sin(math.pi * k / 12)
        if y > 6.6:
            for dz in (-1.6, 1.6): o.append(BX((x, (y + 6.5) / 2, z0 + dz), (.08, (y - 6.5) / 2, .08), None, G))
    for xx in (x0 - span / 2 - 4, x0 + span / 2 + 4): o.append(BX((xx, 4, z0), (1.6, 4.2, 2.6), None, (.62, .58, .52), mat=4))   # stone towers
    return o

def town(cx, cz, n=24, seed=4, spread=30.):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        x, z = cx + rr.uniform(-spread, spread), cz + rr.uniform(-spread * .6, spread * .6); w, d, h = rr.uniform(2, 5), rr.uniform(2, 5), rr.uniform(2.5, 9)
        rot = rotm(0, rr.uniform(-.2, .2), 0); o.append(BX((x, h / 2, z), (w / 2, h / 2, d / 2), rot, BRICK if k % 3 else STONE, mat=12 if k % 3 else 4))
        o.append(BX((x, h + .3, z), (w / 2 + .1, .3, d / 2 + .1), rot, SLATE, mat=14))
    return o

def gull(c, s, R, flap=0.):
    W_, G_ = (.97, .97, .97), (.6, .63, .68)
    o = [E(c, (.45 * s, .24 * s, .22 * s), R, W_), E(part(c, R, (.42 * s, .16 * s, 0)), .16 * s, R, W_),
         E(part(c, R, (.62 * s, .13 * s, 0)), (.13 * s, .035 * s, .035 * s), R, (1, .78, .1)),
         E(part(c, R, (-.5 * s, .03 * s, 0)), (.22 * s, .04 * s, .13 * s), R, G_)]
    for ez in (-1, 1):
        o.append(E(part(c, R, (.5 * s, .22 * s, ez * .1 * s)), .028 * s, R, (.02, .02, .02)))
        for k in range(4):
            o.append(E(part(c, R, (-.05 * k * s, .08 * s + ez * 0, ez * (.3 + .28 * k) * s)), ((.3 - .03 * k) * s, .025 * s, .17 * s), R @ rotm(ez * flap * (1 + .3 * k), 0, 0), lerp(G_, (.15, .15, .17), k / 4 if k == 3 else 0)))
    return o

def airliner(c, s, R):
    o = [E(c, (2.6 * s, .32 * s, .32 * s), R, (.95, .95, .96), mat=13), BX(c, (.45 * s, .03 * s, 2.6 * s), R @ rotm(0, .35, 0), (.92, .92, .94), mat=13)]
    o.append(BX(part(c, R, (-2.3 * s, .5 * s, 0)), (.3 * s, .45 * s, .03 * s), R, (.15, .3, .7)))
    o.append(BX(part(c, R, (-2.3 * s, .1 * s, 0)), (.15 * s, .03 * s, .9 * s), R, (.92, .92, .94)))
    for ez in (-1, 1): o.append(E(part(c, R, (.2 * s, -.2 * s, ez * .9 * s)), (.35 * s, .12 * s, .12 * s), R, (.7, .7, .72)))
    return o

def pedal_plane(c, s, R, prop_a=0.):
    o = [BX(c, (.3 * s, .06 * s, 6.0 * s), R, (.95, .95, .97), mat=13)]                          # very long thin wing
    o.append(BX(part(c, R, (-.9 * s, -.55 * s, 0)), (1.0 * s, .4 * s, .25 * s), R, (.75, .88, .95), fade=.55, mat=3))  # clear pod
    o.append(BX(part(c, R, (-3.4 * s, -.35 * s, 0)), (2.4 * s, .05 * s, .05 * s), R, (.9, .9, .9)))    # tail boom
    o.append(BX(part(c, R, (-5.6 * s, -.15 * s, 0)), (.25 * s, .03 * s, 1.0 * s), R, (.95, .95, .97)))
    o.append(BX(part(c, R, (-5.7 * s, .2 * s, 0)), (.25 * s, .4 * s, .03 * s), R, (.95, .95, .97)))
    o.append(BX(part(c, R, (.3 * s, -.55 * s, 0)), (.03 * s, 1.1 * s, .1 * s), R @ rotm(prop_a, 0, 0), (.2, .2, .22)))   # propeller
    return o

def island(cx, cz, seed=7):
    rr = np.random.default_rng(seed); o = [E((cx, -3, cz), (20, 9, 7), None, (.2, .16, .14), mat=4), E((cx, -.2, cz - 7.3), (16, .5, 2.2), None, (.85, .78, .6), mat=8)]
    for k in range(30):
        x, z = cx + rr.uniform(-11, 11), cz + rr.uniform(-3, 2); y = 5.6 * (1 - ((x - cx) / 20) ** 2) - .3 - abs(z - cz) * .2
        w = rr.uniform(.8, 1.6); o.append(BX((x, y, z), (w, w * .8, w), None, (.97, .97, .95), mat=4))
        if k % 5 == 0: o.append(E((x, y + w * .8, z), (w * .7, w * .6, w * .7), None, (.15, .35, .75)))
    return o
