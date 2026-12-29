import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

DAY = ((-60, 40, -45), (1.35, 1.25, 1.12), (.14, .15, .2))
SPACEL = ((-40, 18, -30), (1.45, 1.35, 1.2), (.04, .04, .06))
GREEN, BLUE = (.45, .9, .55), (.45, .65, 1)

def park():
    o = [ground((.28, .5, .2))]; rr = np.random.default_rng(11)
    for k in range(6): o += house((-10 + k * 4 + rr.uniform(-.5, .5), .55, 16 + rr.uniform(0, 3)), 1.1, rr.uniform(0, 3), lit=.2)
    for k in range(7): o += tree((rr.uniform(-11, 11), 0, rr.uniform(7, 14)), rr.uniform(.9, 1.3))
    return o
def trampoline(c):
    o = [E((c[0], .7, c[2]), (1.1, .04, 1.1), None, (.05, .05, .07))]
    for k in range(16):
        a = k * 2 * math.pi / 16; o.append(E((c[0] + 1.15 * math.cos(a), .72, c[2] + 1.15 * math.sin(a)), .09, None, (.2, .45, .95)))
    for a in (.8, 2.4, 3.9, 5.5): o.append(E((c[0] + math.cos(a), .35, c[2] + math.sin(a)), (.05, .35, .05), None, (.3, .3, .33)))
    return o
def pint(c, R=None, tilt=0.):
    R = rotm(0, 0, tilt) if R is None else R
    return [E(c, (.1, .17, .1), R, (.85, .5, .12), fade=.85), E(part(c, R, (0, .17, 0)), (.1, .04, .1), R, (1, .97, .9))]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = light[0]
    d = drift(t, .12, .35, i * 3)
    cam = (0 + d[0], 2.2 + d[1], -8); tgt = (0, 1.05, 0)
    if i == 0:
        cam = (.4 + d[0], 2.6 + d[1], -9.5); tgt = (0, 1.1, 1)
        o += park(); o += trampoline((1.7, 0, 3.6))
        off = st[1]
        lift = .15 * ease(t, off, 2) if t > off else 0
        o += blob((1.7, .7 + .4 + lift + abs(math.sin(t * 4)) * .6 * (t < off), 3.6), .4, face_cam((1.7, 1.2, 3.6), cam, (0, 1, 0)), col=GREEN, astro=False)
        hug = ease(t, st[2] - .1, .5)
        o += tree((-1.4, 0, 1.0), 1.0)
        bc = (lerp(-.2, -1.05, hug), .45 * .93 + lift, lerp(0, .55, hug)); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, .45, R, astro=False, squint=.5 * hug, smile=t < off)
        o += blob((1.0, .42 + lift, -.6), .4, face_cam((1, .42, -.6), cam, (0, 1, 0)), col=BLUE, astro=False)
        o += pint(part((1.0, .42 + lift, -.6), np.eye(3), (.45, 0, -.2)))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        o += park()
        lift = .25 * ease(t, .5, 6)
        bc = (0, .45 * .93 + lift, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .15 * math.sin(t * 1.3))
        o += blob(bc, .45, R, astro=False, smile=False, squint=.2)
        o.append(shadow(0, .1, .45, lift * 6))
        rr = np.random.default_rng(4)
        for k in range(14):  # leaves drifting up
            p = (rr.uniform(-3, 3), rr.uniform(.1, .6) + t * rr.uniform(.05, .2), rr.uniform(-1, 3))
            o.append(E(p, (.08, .02, .05), rotm(t + k, k, t * .5), (.35, .6, .2)))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 2:
        rise = st[1] - 1.0; v = 5.0
        h = min(5.0, max(0, t - rise)) * v if t > rise else abs(math.sin(t * 3.5)) * .8
        lc = (0, .7 + .4 + h, 2.5)
        cy = max(1.1, lc[1] - .2)
        cam = (1.5 + d[0], 2.0 + d[1] + max(0, h - 1) * .9, -7.5); tgt = (0, cy, 2.5)
        o += park(); o += trampoline((0, 0, 2.5))
        R = face_cam(lc, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t * 2) * (t > rise))
        o += blob(lc, .45, R, col=GREEN, astro=False, smile=t < rise, squint=.6 * (t > rise + 1))
        B.PROJ["lad"] = project(cam, tgt, fov, lc); B.PROJ["h"] = h
    elif i == 3:
        cam = (.3 + d[0], 2.4 + d[1], -8.5); tgt = (0, 1.6, 0)
        o += park()
        back = st[1] + .6
        mc = (.6, .42, 0)
        def path(p0, v, tt):
            if t < back: return (p0[0] + v[0] * t, p0[1] + v[1] * t, p0[2] + v[2] * t)
            pb = (p0[0] + v[0] * back, p0[1] + v[1] * back, p0[2] + v[2] * back); u = t - back
            return (pb[0] + v[0] * u, max(.1, pb[1] + v[1] * u - 4.9 * u * u), pb[2])
        ball = path((-1.6, .2, .5), (.15, .55, 0), t); o.append(E(ball, .17, None, (.96, .96, .96)))
        fr = path((1.8, 1.0, .8), (-.2, .45, 0), t); o.append(E(fr, (.24, .03, .24), rotm(.2, t * 4, 0), (.95, .2, .2)))
        # the pint: rises, then lands on the mate's head
        if t < back: pp = (mc[0] + .45, .7 + .4 * t, -.2); tilt = .3 * t
        else:
            u = clamp((t - back) / .55); top = (mc[0] + .45, .7 + .4 * back, -.2); dst = (mc[0], mc[1] + .42 + .15, 0)
            pp = (lerp(top[0], dst[0], u), lerp(top[1], dst[1], u) + .4 * math.sin(math.pi * u), lerp(top[2], dst[2], u)); tilt = lerp(.3 * back, math.pi, u)
        o += pint(pp, None, tilt)
        splash = t > back + .55
        o += blob(mc, .42, face_cam(mc, cam, (0, 1, 0)), col=BLUE, astro=False, squint=.8 * splash, smile=not splash)
        if splash:
            for k in range(10):
                u = t - back - .55; a = k * .63
                o.append(E((mc[0] + math.cos(a) * (.3 + u * .8), max(.05, mc[1] + .5 - u * 1.5 + .2 * math.sin(a)), mc[2] + math.sin(a) * .3), .05, None, (.9, .6, .15), fade=.85))
        bc = (-.8, .42, -.3); o += blob(bc, .42, face_cam(bc, cam, (0, 1, 0)), astro=False, smile=True)
        B.PROJ["pint"] = project(cam, tgt, fov, pp); B.PROJ["mate"] = project(cam, tgt, fov, mc)
    elif i == 4:
        cam = (0 + d[0], 1.6 + d[1], -6.5); tgt = (0, 1.4, 0)
        o += park()
        bc = (0, .45 * .93, 0); pop_t = st[0] + 4.5
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .2 * math.sin((t - pop_t) * 20) * (pop_t < t < pop_t + .5))
        o += blob(bc, .45, R, astro=False, squint=.9 * (pop_t < t < pop_t + 1.0), smile=t > pop_t + 1.0)
        rr = np.random.default_rng(6)
        for k in range(40):  # air drifting upwards
            p0 = np.array([rr.uniform(-3, 3), rr.uniform(0, 4), rr.uniform(-1, 6)])
            p = p0 + np.array([0, (t * rr.uniform(.3, .8)) % 5, 0])
            o.append(E(tuple(p), .05, None, (1, 1, 1), fade=.25, emit=.2))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        sky = 0; light = SPACEL; sd = light[0]
        cam = orbit_cam(12, .1 + .02 * t, .03); tgt = (1.6, 0, 0)
        RE = 3.0; o.append(E((0, 0, 0), RE, rotm(0, t * .3, 0), (1, 1, 1), mat=1))
        dirn = np.array(basis(cam, tgt)[1]) * .7 - np.array(basis(cam, tgt)[0]) * .7; dirn[1] = 0; dirn /= np.linalg.norm(dirn)
        lift = .5 * ease(t, 1.0, 4)
        bc = tuple(dirn * (RE + .3 * .9 + lift)); R = face_cam(bc, cam, dirn)
        o += blob(bc, .3, R, astro=False, smile=True)
        B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["ground"] = project(cam, tgt, fov, tuple(dirn * RE))
    elif i == 6:
        cam = (.6 + d[0], 2.6 + d[1], -9); tgt = (0, 1.3, 1.5)
        o += park(); o += trampoline((0, 0, 2.5))
        land = 1.6
        if t < land: h = (land - t) * 9; lc = (0, .7 + .4 + h, 2.5); rot = t * 4
        else:
            u = t - land; b = 2.2 * math.exp(-u * 1.2) * abs(math.sin(u * 4)); lc = (lerp(0, -1.1, ease(t, land + 1.6, .5)), .7 + .4 + b - (.7 * ease(t, land + 1.6, .5)), lerp(2.5, 1.5, ease(t, land + 1.6, .5)))
            rot = -1.5 * eout(t, land + 1.9, .3)
        R = face_cam(lc, cam, (0, 1, 0)) @ rotm(0, 0, -rot)
        o += blob(lc, .45, R, col=GREEN, astro=False, squint=.6, smile=False)
        dp = (1.3, .32, .4); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        B.PROJ["lad"] = project(cam, tgt, fov, lc); B.PROJ["duck"] = project(cam, tgt, fov, dp)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    def countdown(t0):
        if t0 <= t < t0 + 5.2:
            n = max(0, 5 - int(t - t0)); ttext(cr, f"GRAVITY OFF: {n}", W / 2, 240, 90, RD, t, t0, t0 + 5.2)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF GRAVITY", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "SWITCHED OFF?", W / 2, 480, 110, CY, t, .9, st[1] - .2)
        countdown(st[1])
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "HOLD ON!", W / 2, 360, 100, Y, t, st[2] + .1)
    elif i == 1:
        ttext(cr, "NOT FLUNG INTO SPACE", W / 2, 240, 80, Y, t, .5, st[1] - .1)
        ttext(cr, "JUST... FLOATY", W / 2, 240, 110, WH, t, st[1] + .4)
    elif i == 2:
        ttext(cr, "MID JUMP?", W / 2, 240, 120, Y, t, .5, st[1] - 1.1)
        h = B.PROJ.get("h", 0)
        if t > st[1] - 1.0: ttext(cr, f"{int(h)} M" + (" AND RISING" if h < 24.9 else "!"), W / 2, 240, 100, Y, t, st[1] - 1.0)
        lx, ly = B.PROJ.get("lad", (W / 2, 800))
        if t > st[1] + 1.5: bubble(cr, "not happy, like", clamp(lx + 40, 300, W - 300), max(ly - 330, 380), t, st[1] + 1.5)
    elif i == 3:
        ttext(cr, "EVERYTHING KEEPS GOING", W / 2, 240, 76, WH, t, .5, st[1] + .4)
        ttext(cr, "GRAVITY: BACK ON", W / 2, 240, 96, Y, t, st[1] + .5)
        mx, my = B.PROJ.get("mate", (W / 2, 1000))
        ttext(cr, "MIND THE PINT.", W / 2, 360, 100, RD, t, st[1] + 1.4)
    elif i == 4:
        ttext(cr, "THE AIR", W / 2, 240, 130, CY, t, .5, st[1] - .1)
        ttext(cr, "STARTS SPREADING UP", W / 2, 360, 76, WH, t, 1.6, st[1] - .1)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "POP!", bx + 180, by - 200, 110, Y, t, st[0] + 4.5, st[0] + 6.0, rot=.15)
        ttext(cr, "ATMOSPHERE: STILL HERE", W / 2, 240, 76, Y, t, st[1] + .3)
    elif i == 5:
        ttext(cr, "EARTH'S SPIN?", W / 2, 240, 110, Y, t, .4)
        bx, by = B.PROJ.get("blob", (W / 2, 900)); gx, gy = B.PROJ.get("ground", (W / 2, 1000))
        ttext(cr, "+40 CM", W / 2, 360, 120, WH, t, 3.0)
        ttext(cr, "(blob not to scale)", W / 2, 470, 56, WH, t, 3.6)
    elif i == 6:
        ttext(cr, "SURVIVABLE?", W / 2, 240, 110, WH, t, .4, st[1] - .1)
        ttext(cr, "MOSTLY, AYE.", W / 2, 360, 110, Y, t, 2.0, st[1] - .1)
        lx, ly = B.PROJ.get("lad", (W / 2, 900))
        if t > 3.5: ttext(cr, "oof.", clamp(lx + 160, 200, W - 200), ly - 170, 80, WH, t, 3.5, st[1] - .1, rot=.12)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF YOU COULD", W / 2, 340, 92, Y, t, st[1] + .4)
        ttext(cr, "BREATHE UNDERWATER?", W / 2, 450, 86, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 570, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
