import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *
from shared import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
SPACEL = ((-300, 120, -200), (2.4, 2.3, 2.15), (.02, .02, .03))
s = .45
LAB = ((-200, 400, -300), (1.5, 1.5, 1.6), (.16, .17, .22))

def lab():
    return [BX((0, -.05, 3), (8, .05, 8), None, (.5, .52, .56), mat=8), BX((0, 2.5, 7), (8, 2.5, .1), None, (.7, .73, .78), mat=8)]
def gone_blob(bc, s, R, vis, **kw):
    if vis <= .02: return []
    o = blob((bc[0], bc[1], bc[2]), s * (.3 + .7 * vis), R, astro=False, fade=vis, **kw); return o
def towers(seed=3, neon=True):
    rr = np.random.default_rng(seed); o = []
    for k in range(16):
        x = rr.uniform(-16, 16); z = rr.uniform(8, 30); h = rr.uniform(6, 22); w = rr.uniform(1.2, 2.5)
        if abs(x) < 3 and z < 12: continue
        o.append(BX((x, h / 2, z), (w, h / 2, w), None, (.25, .27, .32), mat=13))
        if neon:
            col = [(1.4, .3, .8), (.3, .9, 1.4), (1.4, 1.0, .3)][k % 3]
            o.append(BX((x, h * rr.uniform(.4, .8), z - w - .02), (w * .7, .25, .02), None, col, emit=1.4))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 2.0 + d[1], -7.5); tgt = (0, .5, 1)
    if i == 0:
        o.append(ground((.28, .42, .18))); o += street()
        rr = np.random.default_rng(5); cols = [(.75, .76, .78), (.1, .1, .12), (.55, .05, .06), (.12, .2, .45)]
        for k in range(6):
            cx = -11 + k * 4.6 + .4 * t
            if abs(cx - .6) > 3.2: o += car((cx, 0, -2.4), 0, cols[k % 4])
        cam = (.5 + d[0], 3.0 + d[1], -10.5); tgt = (0, .7, 1.5)
        bc = (.6, .12 + s * .93, 2.2); R = face_cam(bc, cam, (0, 1, 0))
        o += tele_booth((.6, .12, 2.2), 1.0, t)
        zap = st[2] + .4; vis = 1 - ease(t, zap, .5)
        o += gone_blob(bc, s, R, vis, smile=True)
        if zap - .3 < t < zap + 1.2: o += sparkles((.6, .2, 2.2), t, 30, .6)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .4
    elif i == 1:
        light = LAB; o += lab(); o += tele_booth((0, 0, 1), .6, t)
        bc = (0, s * .93 + .1, 1); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.4)
        sy = .1 + 2.4 * ((t * .45) % 1)
        o.append(E((0, sy, 1), (1.0, .01, 1.0), None, (1.4, .2, .2), emit=2.0, fade=.6))
        cam = (.3 + d[0], 1.6 + d[1], -4.8); tgt = (0, 1.0, 1)
        B.FOCUS['d'] = 5.8; B.FOCUS['k'] = .5
    elif i == 2:
        light = LAB; o += lab(); o += tele_booth((0, 0, 1), .3, t)
        age = ease(t, 1.5, 6.0)
        bc = (0, s * .93 + .1, 1); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, col=lerp((1, .42, .6), (.8, .6, .66), age), squint=.6 * age, smile=False)
        if age > .05:   # the beard grows while he waits
            for k in range(9):
                a = -.9 + k * .22; o.append(E(part(bc, R, (math.sin(a) * .5 * s, (-.55 - .5 * age * (1 - abs(a) * .5)) * s, -.62 * s)), (.16 * s, .5 * s * age + .02, .14 * s), R, (.95, .95, .95)))
        if t > st[1]:   # cobweb strands on the booth
            for k in range(6): o.append(BX((-.65 + k * .05, 2.3 - k * .05, .3), (.25, .005, .005), rotm(0, 0, .6 + k * .1), (.9, .9, .9), fade=.6))
        cam = (.3 + d[0], 1.6 + d[1], -4.8); tgt = (0, 1.0, 1)
        B.FOCUS['d'] = 5.8; B.FOCUS['k'] = .5
    elif i == 3:
        light = LAB; o += lab(); o += tele_booth((-1.4, 0, 1.4), .5, t); o += tele_booth((1.4, 0, 1.4), .5, t)
        look = math.sin(t * 1.6) * .35
        for k, x in enumerate((-1.4, 1.4)):
            bc = (x, s * .93 + .1, 1.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, (.6 if k == 0 else -.6) + look * (1 if k else -1), 0)
            o += blob(bc, s, R, astro=False, squint=.3, smile=False)
        B.PROJ["a"] = project(cam, tgt, fov, (-1.4, 1.3, 1.4)); B.PROJ["b"] = project(cam, tgt, fov, (1.4, 1.3, 1.4))
        cam = (0 + d[0], 2.3 + d[1], -8.5); tgt = (0, .7, 1.4)
        B.FOCUS['d'] = 7.4; B.FOCUS['k'] = .4
    elif i == 4:
        sky = 0; light = SPACEL; sd = light[0]
        cam = orbit_cam(lerp(20, 17, ease(t, 0, 11)), .35 + .02 * t, .15); tgt = (0, 3.0, 0)
        o.append(E((0, 0, 0), 5.0, rotm(.41, t * .08, 0), (1, 1, 1), mat=1))
        gs = np.array([0, 5.0, 0]); sp = np.array([2.5, 9.8, -1.0])
        o += satellite(tuple(sp), .9, rotm(0, .5, 0))
        if t > 1.0:
            for k in range(14):
                u = ((t * 1.2) + k / 14) % 1; p = gs + (sp - gs) * u
                o.append(E(tuple(p), .09, None, (.4, 1.0, 1.5), emit=2.0))
            o.append(BX(tuple((gs + sp) / 2), (.025, np.linalg.norm(sp - gs) / 2, .025), align_y((sp - gs) / np.linalg.norm(sp - gs)), (.4, 1.0, 1.5), emit=1.2, fade=.5))
        B.PROJ["sat"] = project(cam, tgt, fov, tuple(sp))
    elif i == 5:
        hop = 0 if t < 2.3 else (1 if t < st[1] - .2 else 2)
        if hop == 0:
            o.append(ground((.26, .42, .18))); o += arch_bridge(25, 30, 15, 0); o += river(18, 10, (.05, .14, .18))
            tgt = (0, 1.4, 10); cam = (.5 + d[0], 2.4 + d[1], -7.5)
        elif hop == 1:
            light = ((-30, 40, -60), (1.2, 1.1, 1.3), (.12, .1, .2)); sky = 3.3; sd = (60, 20, 400)
            o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.2, .2, .22), mat=8)); o += towers()
            tgt = (0, 1.8, 10); cam = (.5 + d[0], 2.0 + d[1], -8.5)
        else:
            light = ((-1, 3, 0), (1.5, 1.4, 1.25), (.12, .12, .14))
            o += room()[:2]; o += sofa((0, 0, 4.5)); tgt = (0, .9, 3.5); cam = (1.8 + d[0], 2.0 + d[1], -1.5)
        t0 = [0, 2.3, st[1] - .2][hop]; vis = ease(t, t0 + .1, .4)
        bc = (0, s * .93 + (.62 if hop == 2 else .12), 4.3 if hop == 2 else 1.5); R = face_cam(bc, cam, (0, 1, 0))
        o += gone_blob(bc, s, R, vis, smile=True)
        if hop == 2:
            o.append(E(part(bc, R, (.7 * s, -.2 * s, -.3 * s)), (.2, .22, .12), R, (.95, .9, .8)))   # paper bag of pasties
        if t - t0 < 1.0: o += sparkles((bc[0], bc[1] - s, bc[2]), t, 26, .55)
        B.FOCUS['d'] = 6.4 if hop < 2 else 5.4; B.FOCUS['k'] = .45
    elif i == 6:
        light = ((-1, 3, 0), (1.5, 1.4, 1.25), (.12, .12, .14))
        o += room()[:2]; o += sofa((0, 0, 4.5))
        bc = (-.4, .62 + s * .93, 4.3); R = face_cam(bc, (1.8, 2, -1.5), (0, 1, 0))
        o += blob(bc, s, R, astro=False, shades=t > st[1])
        dz = 1.5; dvis = ease(t, 2.4, .4); dp = (.7, .62 + .3, 4.2)
        if dvis > .02: o += duck(dp, .38 * dvis, face_cam(dp, (1.8, 2, -1.5), (0, 1, 0)) @ rotm(0, .4, 0))
        if 2.2 < t < 3.4: o += sparkles((dp[0], dp[1] - .3, dp[2]), t, 20, .4)
        cam = (1.8 + d[0], 2.0 + d[1], -1.5); tgt = (0, .9, 3.5)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .45
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU", W / 2, 360, 100, WH, t, .6, st[1] - .2)
        ttext(cr, "COULD TELEPORT?", W / 2, 480, 104, CY, t, .9, st[1] - .2)
        ttext(cr, "TRAFFIC: SKIPPED", W / 2, 260, 96, Y, t, st[1] + .6, st[2] - .1)
        ttext(cr, "*bzzzt*", W / 2 + 150, 650, 70, CY, t, st[2] + .4, st[2] + 1.6, rot=.1)
    elif i == 1:
        ttext(cr, "SCAN EVERY ATOM", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, "~7,000,000,000,", W / 2, 240, 70, WH, t, st[1] + .2)
        ttext(cr, "000,000,000,000,", W / 2, 320, 70, WH, t, st[1] + .4)
        ttext(cr, "000,000,000 ATOMS", W / 2, 400, 70, WH, t, st[1] + .6)
    elif i == 2:
        u = ease(t, .8, 7)
        ttext(cr, "SENDING YOU...", W / 2, 240, 100, Y, t, .5)
        a = eout(t, .8, .4)
        if a > 0:
            cr.set_source_rgba(1, 1, 1, .25 * a); cr.rectangle(140, 330, W - 280, 44); cr.fill()
            cr.set_source_rgba(.4, .9, 1, a); cr.rectangle(140, 330, max(6, (W - 280) * .004 * u), 44); cr.fill()
            ttext(cr, f"{.0000001 * u:.7f}%", W / 2, 430, 56, WH, t, .8)
        ttext(cr, "LONGER THAN THE UNIVERSE", W / 2, 1230, 60, RD, t, st[1] + .3)
    elif i == 3:
        ax, ay = B.PROJ.get("a", (300, 800)); bx, by = B.PROJ.get("b", (W - 300, 800))
        ttext(cr, "WHICH ONE'S YOU?", W / 2, 260, 100, Y, t, 1.5)
        ttext(cr, "?", ax, ay - 220, 120, WH, t, 2.0); ttext(cr, "?", bx, by - 220, 120, WH, t, 2.3)
    elif i == 4:
        ttext(cr, "QUANTUM TELEPORTATION", W / 2, 230, 72, Y, t, .5, st[1] - .1)
        ttext(cr, "(info only, not people)", W / 2, 320, 56, WH, t, 2.5, st[1] - .1)
        km = int(lerp(0, 1000, ease(t, st[1] + .4, 1.8)))
        ttext(cr, f"{km:,}+ KM", W / 2, 260, 140, CY, t, st[1] + .3)
        ttext(cr, "GROUND -> SATELLITE", W / 2, 390, 70, WH, t, st[1] + .8)
    elif i == 5:
        ttext(cr, "BREAKFAST: NEWCASTLE", W / 2, 240, 76, Y, t, .5, 2.2)
        ttext(cr, "LUNCH: TOKYO", W / 2, 240, 100, CY, t, 2.4, st[1] - .3)
        ttext(cr, "TEA: HOME", W / 2, 240, 110, Y, t, st[1] - .1)
        ttext(cr, "GAME CHANGER", W / 2, 360, 96, WH, t, st[1] + 2.0)
    elif i == 6:
        ttext(cr, "NOT YET.", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "BUT BY, IT'D BE MINT", W / 2, 360, 80, CY, t, 3.0, st[1] - .1)
        ttext(cr, "THAT'S ALL FOR NOW", W / 2, 260, 86, WH, t, st[1] + .1)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 380, 90, CY, t, st[1] + 1.0)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
