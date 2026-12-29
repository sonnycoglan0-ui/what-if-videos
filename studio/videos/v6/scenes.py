import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

TOP = ((5, 60, -10), (1.25, 1.3, 1.25), (.16, .22, .26))
SAND = (.75, .66, .48)

def fish(c, s, R, col=(1, .55, .15), stripe=(1, 1, 1), t=0., scarf=False):
    o = [E(c, (.55 * s, .32 * s, .2 * s), R, col)]
    wag = .35 * math.sin(t * 9)
    o.append(E(part(c, R, (.62 * s, 0, 0)), (.22 * s, .26 * s, .04 * s), R @ rotm(0, wag, 0), col))
    o.append(E(part(c, R, (.05 * s, 0, 0)), (.08 * s, .3 * s, .205 * s), R, stripe))
    for ez in (-1, 1):
        o.append(E(part(c, R, (-.32 * s, .08 * s, ez * .15 * s)), .07 * s, R, (1, 1, 1)))
        o.append(E(part(c, R, (-.35 * s, .08 * s, ez * .2 * s)), .035 * s, R, (.02, .02, .03)))
    if scarf:
        o.append(E(part(c, R, (-.12 * s, 0, 0)), (.07 * s, .35 * s, .24 * s), R, (.85, .15, .2)))
        o.append(E(part(c, R, (-.1 * s, -.3 * s, -.2 * s)), (.05 * s, .2 * s, .04 * s), R @ rotm(0, 0, .3), (.85, .15, .2)))
    return o

def school(t, n=14, seed=1, center=(0, 2.2, 5), spread=(5, 1.5, 3), speed=.5, col=(1, .55, .15)):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        off = np.array([rr.uniform(-1, 1) * spread[0], rr.uniform(-1, 1) * spread[1], rr.uniform(-1, 1) * spread[2]])
        x = ((off[0] + t * speed * (1 + k % 3 * .15) + spread[0]) % (2 * spread[0])) - spread[0]
        p = (center[0] + x, center[1] + off[1] + .1 * math.sin(t * 2 + k), center[2] + off[2])
        o += fish(p, rr.uniform(.3, .5), rotm(0, math.pi, 0), col=col if k % 4 else (.3, .6, 1), t=t + k)
    return o

def seabed(col=SAND, weed=True, coral=True, seed=2):
    o = [ground(col)]; rr = np.random.default_rng(seed)
    for k in range(12):
        x, z = rr.uniform(-8, 8), rr.uniform(2, 16); s = rr.uniform(.2, .7)
        o.append(E((x, s * .15, z), (s, s * .5, s * .8), rotm(0, rr.uniform(0, 3), 0), (.4, .38, .36), mat=4))
    if coral:
        for k in range(10):
            x, z = rr.uniform(-6, 6), rr.uniform(2.5, 12); col2 = [(1, .4, .5), (1, .6, .25), (.7, .45, 1), (.95, .9, .4)][k % 4]
            for j in range(4): o.append(E((x + rr.uniform(-.3, .3), .15 + j * .18, z + rr.uniform(-.3, .3)), rr.uniform(.12, .25), None, col2))
    return o

def weed(t, seed=3, n=9, col=(.15, .55, .25)):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        x, z = rr.uniform(-5, 5), rr.uniform(1.5, 9); hgt = rr.randint(5, 10) if hasattr(rr, "randint") else rr.integers(5, 10)
        for j in range(hgt):
            sway = .12 * j * math.sin(t * 1.2 + k + j * .3)
            o.append(E((x + sway, .15 + j * .28, z), (.06, .16, .06), rotm(0, 0, sway * .5), col))
    return o

def bubbles(c, t, n=8, seed=4, rate=.6, spread=.25):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        ph = (t * rate + k / n) % 1; ox, oz = rr.uniform(-spread, spread), rr.uniform(-spread, spread)
        o.append(E((c[0] + ox + .05 * math.sin(t * 5 + k), c[1] + ph * 2.5, c[2] + oz), .03 + .04 * rr.random(), None, (.85, .95, 1), fade=.45 * (1 - ph) + .02, mat=3))
    return o

def gills(bc, s, R, size=1., flap=0.):
    o = []
    for side in (-1, 1):
        for j in range(3):
            o.append(E(part(bc, R, (side * .8 * s, (-.05 - j * .16) * s, -.45 * s)), (.05 * s, .045 * s * size * (1 + .3 * flap), .22 * s * size), R @ rotm(0, side * .6, side * .15), (.55, .05, .15)))
    return o

def water_light(kind):
    if kind == 5: return TOP
    if kind == 6: return ((5, 60, -10), (.6, .72, .62), (.08, .11, .1))
    return ((0, 3, -6), (.0, .0, .0), (.02, .03, .05))

def scene(i, t):
    st = LS(i); o = []; fov = 40; sky = 5; d = drift(t, .15, .35, i * 3)
    cam = (0 + d[0], 2.2 + d[1], -7.5); tgt = (0, 1.4, 0)
    if i == 0:
        o += seabed(); o += weed(t); o += school(t)
        s = .5; bc = (0 + .15 * math.sin(t * .8), 1.5 + .15 * math.sin(t * 1.3), 0)
        wave = .3 * math.sin(t * 6) * (st[1] + 1 < t < st[2])
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t) + wave)
        o += blob(bc, s, R, astro=False); o += gills(bc, s, R, 1, math.sin(t * 4)); o += bubbles(part(bc, R, (0, .2, -.5)), t, 6)
        # EASTER EGG: the duck, paddling on the surface far above
        dp = (.9, 4.4, 3.0); o += duck(dp, .5, rotm(0, -.6 + .2 * math.sin(t), 0))
        cam = (d[0], lerp(1.6, 2.4, ease(t, 0, 8)) + d[1], -7.5); tgt = (0, lerp(2.4, 1.8, ease(t, 0, 8)), 0)
        B.PROJ["duck"] = project(cam, tgt, fov, dp); B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        cam = (.4 + d[0], 1.8 + d[1], -5.2); tgt = (0, 1.4, 0)
        o += seabed(); o += weed(t)
        s = .55; bc = (-.35, 1.4 + .1 * math.sin(t * 1.3), 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0)
        big = 1 + 3.2 * eout(t, st[1] + 3.2, .6)
        o += blob(bc, s, R, astro=False, smile=t < st[1] + 3.2, squint=.4 * (t > st[1] + 3.2)); o += gills(bc, s, R, big, math.sin(t * 5))
        fp = (1.1, 1.5 + .1 * math.sin(t * 2), -.3); o += fish(fp, .55, face_cam(fp, cam, (0, 1, 0)) @ rotm(0, -math.pi / 2, 0), t=t)
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 2:
        cam = (d[0], 2.6 + d[1], -8.5); tgt = (0, 1.4, 1)
        o += seabed(); o += weed(t)
        stop = st[1] + .5; resume = stop + 1.6
        sw = t if t < stop else (stop if t < resume else stop + (t - resume))
        a = sw * 1.6; bc = (1.6 * math.sin(a), 1.5 + .2 * math.sin(a * 2), 1.2 - 1.2 * math.cos(a))
        heading = np.array([math.cos(a), 0, math.sin(a)])
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .25 * math.sin(a * 3))
        blue = ease(t, stop + .4, .8) * (1 - ease(t, resume, .3))
        o += blob(bc, .45, R, astro=False, col=lerp((1, .42, .6), (.45, .55, 1), blue), squint=.6 * blue, smile=blue < .3)
        o += gills(bc, .45, R, 1.3, math.sin(t * 9) if not (stop < t < resume) else 0)
        if not (stop < t < resume): o += bubbles(bc, t, 6, rate=1.2)
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 3:
        sky = 6; cam = (.3 + d[0], 1.9 + d[1], -6.5); tgt = (0, 1.2, 0)
        o += seabed((.35, .36, .3), coral=False); o += weed(t, col=(.2, .35, .15))
        s = .5; shiv = .03 * math.sin(t * 45) * ease(t, st[1], 1)
        bc = (-.5 + shiv, 1.2, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, col=lerp((1, .42, .6), (.7, .7, 1), ease(t, st[1], 4)), squint=.4 * ease(t, st[1], 2), smile=False)
        o.append(E(part(bc, R, (0, -.6 * s, 0)), (1.03 * s, .42 * s, 1.03 * s), R, (.95, .95, .95)))   # the T-shirt, obviously
        o += gills(bc, s, R, 1, math.sin(t * 4))
        # EASTER EGG: a local fish who brought a scarf
        fp = (.85, 1.55 + .1 * math.sin(t * 1.6), -.6); o += fish(fp, .6, face_cam(fp, cam, (0, 1, 0)) @ rotm(0, -math.pi / 2, 0), col=(.55, .6, .65), stripe=(.75, .8, .85), t=t, scarf=True)
        B.PROJ["fish"] = project(cam, tgt, fov, fp)
    elif i == 4:
        sky = 7; cam = (d[0] * .5, 1.5 + d[1] * .5, -5.5); tgt = (0, .9, 0)
        o.append(ground((.12, .12, .14)))
        car_t = st[2] - .2
        sq = eout(t, car_t + .5, .25) if t > car_t else 0
        s = .5; bc = (0, s * .93 * (1 - .4 * sq), 0)
        R = face_cam(bc, cam, (0, 1, 0))
        body = blob(bc, s, R, astro=False, smile=False, squint=.7 * sq)
        o += body
        # anglerfish lure lights the scene
        lure = (.85, 1.9 + .1 * math.sin(t * 2), 1.4)
        o.append(E(lure, .12, None, (1.4, 1.3, .7), emit=2.5)); o.append(E((1.1, 1.3, 1.6), (.6, .45, .4), rotm(0, .5, 0), (.3, .26, .34)))
        o.append(E((.75, 1.22, 1.3), (.22, .1, .1), rotm(0, .5, 0), (.9, .9, .85)))   # teeth-ish grin
        o.append(E((.95, 1.6, 1.2), .07, None, (1, 1, .8), emit=1.2))
        # the small car, parked on his head
        if t > car_t:
            cy = lerp(4.5, bc[1] + s * .93 * (1 - .4 * sq) + .35, eout(t, car_t, .5))
            o.append(E((0, cy, 0), (.75, .25, .4), None, (.9, .12, .12)))
            o.append(E((0, cy + .25, 0), (.4, .18, .35), None, (.6, .8, 1)))
            for wx in (-.45, .45):
                for wz in (-.35, .35): o.append(E((wx, cy - .2, wz), (.14, .14, .06), None, (.05, .05, .05)))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
        light = (lure, (1.2, 1.05, .7), (.03, .04, .07))
        return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, (0, 1, 0)
    elif i == 5:
        sky = 7 if t > st[1] - .2 else 5
        cam = (d[0], 1.6 + d[1], -6); tgt = (0, 1.3, 2)
        if sky == 5: o += seabed(); o += school(t, 10)
        else: o.append(ground((.15, .15, .17)))
        s = .45; bc = (-.6, 1.3, 0); R = face_cam(bc, cam, (0, 1, 0))
        eye_t = st[1] + 2.5; flee = ease(t, eye_t + 1.0, 1.5)
        bc = (bc[0] - 3 * flee, bc[1], bc[2]); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=0, smile=t < eye_t); o += gills(bc, s, R, 1, math.sin(t * 6))
        if sky == 7:
            o.append(E(part(bc, R, (.55 * s, -.1 * s, -.5 * s)), (.08, .08, .2), R, (1.4, 1.3, .9), emit=2))   # torch
            # EASTER EGG: something big opens an eye in the dark
            op = eout(t, eye_t, .4) * (1 - (1 if eye_t + 1.6 < t < eye_t + 1.75 else 0))
            if t > eye_t:
                o.append(E((.7, 2.0, 3.5), (.75, .75 * op + .01, .3), None, (1, .95, .6), emit=.9))
                o.append(E((.7, 2.0, 3.25), (.22, .5 * op + .01, .12), None, (.02, .02, .02)))
        light = water_light(5) if sky == 5 else ((-.8, 1.4, -.8), (.9, .85, .7), (.04, .05, .08))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 6:
        cam = (.4 + d[0], 2.0 + d[1], -7); tgt = (0, 1.1, 0)
        o += seabed(); o += weed(t); o += school(t, 10, seed=5)
        o.append(E((.0, .35, .2), (1.0, .08, .45), rotm(0, 0, -.25), (.95, .35, .3)))     # deckchair
        o.append(E((.0, .2, .2), (1.0, .03, .5), None, (.6, .45, .3)))
        s = .45; bc = (.1, .75, .2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, 0, -.2)
        o += blob(bc, s, R, astro=False, shades=True); o += gills(bc, s, R, 1, math.sin(t * 3))
        o.append(E(part(bc, R, (.7 * s, -.3 * s, -.3 * s)), (.08, .15, .08), R, (.95, .6, .3)))   # drink
        dp = (-1.4, 5.8, 1.5); o += duck(dp, .5, rotm(0, .5 + .2 * math.sin(t), 0))
        o += bubbles(part(bc, R, (0, .2, -.5)), t, 5, rate=.5)
    light = water_light(sky)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, (0, 1, 0)

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU COULD", W / 2, 360, 92, WH, t, .6, st[1] - .2)
        ttext(cr, "BREATHE UNDERWATER?", W / 2, 470, 86, CY, t, .9, st[1] - .2)
        ttext(cr, "GAN FOR A PLODGE", W / 2, 260, 100, Y, t, st[1] + .3, st[2] - .1)
        dx, dy = B.PROJ.get("duck", (W - 200, 300))
        if 60 < dx < W - 60: bubble(cr, "ta-ra, pet", clamp(dx, 280, W - 280), dy + 70, t, st[1] + 2.0, st[2] + 2.0)
        ttext(cr, "LET'S HAVE A LOOK", W / 2, 260, 96, CY, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "GILLS", W / 2, 240, 150, Y, t, .5, st[1] - .1)
        a = eout(t, st[1] + .3, .5) * (1 - ease(t, st[1] + 3.1, .3))
        if a > 0:  # oxygen bars, growing from zero
            g = ease(t, st[1] + .4, 1.2)
            for k, (lab, frac, col) in enumerate([("AIR", 1.0, (.55, .85, 1)), ("WATER", 1 / 30, (1, .45, .42))]):
                y0 = 330 + k * 120
                cr.set_source_rgba(1, 1, 1, .9 * a); cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(52)
                cr.move_to(120, y0 + 18); cr.show_text(lab)
                cr.set_source_rgba(*col, a); cr.rectangle(360, y0 - 22, max(8, 580 * frac * g), 44); cr.fill()
            ttext(cr, "~30x LESS OXYGEN", W / 2, 600, 76, WH, t, st[1] + 1.4, st[1] + 3.1)
        ttext(cr, "GEET MASSIVE", W / 2, 260, 130, Y, t, st[1] + 3.3)
    elif i == 2:
        ttext(cr, "KEEP SWIMMING", W / 2, 240, 120, Y, t, .5, st[1] + .4)
        ttext(cr, "NONSTOP", W / 2, 360, 100, WH, t, 1.2, st[1] + .4)
        ttext(cr, "DIVVENT STOP.", W / 2, 260, 120, RD, t, st[1] + .6)
    elif i == 3:
        ttext(cr, "THE NORTH SEA", W / 2, 240, 110, CY, t, .5)
        ttext(cr, "(off Tynemouth, winter)", W / 2, 350, 60, WH, t, 1.2)
        tv = round(lerp(0, 8, ease(t, 2.0, 1.5)))
        ttext(cr, f"{tv}°C", W / 2, 470, 120, Y, t, 2.0)
        fx, fy = B.PROJ.get("fish", (W - 250, 800))
        bubble(cr, "proper Baltic, like", clamp(fx, 300, W - 300), fy - 320, t, st[1] + 2.5)
    elif i == 4:
        ttext(cr, "THE TRENCH", W / 2, 240, 130, CY, t, .5, st[2] - .3)
        p = int(lerp(0, 1000, ease(t, st[1] + .3, 2.5)))
        ttext(cr, f"{p:,}x PRESSURE", W / 2, 370, 96, Y, t, st[1] + .3, st[2] - .3)
        ttext(cr, "HADDAWAY.", W / 2, 260, 140, RD, t, st[2] + 1.8)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "squish.", bx + 200, by - 40, 70, WH, t, st[2] + .5, rot=.1)
    elif i == 5:
        ttext(cr, "1960s:", W / 2, 240, 110, Y, t, .7, st[1] - .3)
        ttext(cr, "MICE BREATHING LIQUID", W / 2, 360, 76, WH, t, 1.3, st[1] - .3)
        u = int(lerp(0, 80, ease(t, st[1] + .2, 1.6)))
        ttext(cr, f"{u}%+ UNEXPLORED", W / 2, 260, 106, CY, t, st[1])
        ttext(cr, "NOPE.", W / 2, 400, 120, RD, t, st[1] + 3.6)
    elif i == 6:
        ttext(cr, "NOT WITHOUT KIT, PET", W / 2, 240, 86, WH, t, .5, st[1] - .1)
        ttext(cr, "CANNY HOLIDAY THOUGH", W / 2, 240, 86, Y, t, st[1], st[2] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[2] + .1)
        ttext(cr, "WHAT IF DINOSAURS", W / 2, 340, 96, Y, t, st[2] + .4)
        ttext(cr, "NEVER DIED OUT?", W / 2, 460, 100, CY, t, st[2] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[2] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
