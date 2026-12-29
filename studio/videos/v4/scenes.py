import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

SPACEL = ((-40, 18, -30), (1.45, 1.35, 1.2), (.04, .04, .06))
DAY = ((-60, 40, -45), (1.35, 1.25, 1.12), (.14, .15, .2))
OCEAN = (.06, .28, .48)
ICE = (.85, .92, 1.0)
def water(level, col=OCEAN): return E((0, -400 + level, 0), 400, None, col, mat=8, aux=1)
def floatie(bc, s):
    return [E((bc[0] + .5 * s * math.cos(a), bc[1] - .35 * s, bc[2] + .5 * s * math.sin(a)), .18 * s, None, (1, .45, .1) if k % 2 else (1, 1, 1)) for k, a in enumerate(np.linspace(0, 2 * math.pi, 12, endpoint=False))]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = light[0]
    d = drift(t, .12, .35, i * 3)
    cam = (0 + d[0], 2.2 + d[1], -8); tgt = (0, 1.05, 0)
    if i in (0, 4, 5):
        sky = 0; light = SPACEL; sd = light[0]
        flood = 0 if i == 0 else (ease(t, .5, 7) if i == 4 else 1)
        RE = 3.0
        cam = orbit_cam(lerp(13, 11.5, ease(t, 0, 10)), .4 + .04 * t, .15); tgt = (0, 2.0, 0)
        o.append(E((0, 0, 0), RE, rotm(.41, t * .15 + i, 0), (1, 1, 1), mat=10, aux=flood))
        s = .45; bc = (0, RE + s * .9, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, smile=i != 4, squint=.3 if i == 4 else 0)
        if i == 0:  # melting ice lolly
            m = 1 - .7 * ease(t, st[1], 4)
            lp_ = part(bc, R, (.75 * s, .1 * s, -.3 * s))
            o.append(E(lp_, (.13, .03 + .28 * m, .09), R, (.4, .8, 1)))
            o.append(E(part(lp_, R, (0, -.3, 0)), (.025, .16, .025), R, (.9, .8, .6)))
            for k in range(3):
                ph = (t * .8 + k / 3) % 1
                if t > st[1]: o.append(E(part(lp_, R, (.05 * (k - 1), -.15 - ph * .8, 0)), .035, None, (.4, .8, 1), fade=.8 * (1 - ph)))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        cam = (lerp(-1, 1, ease(t, 0, 10)) + d[0], 3.2 + d[1], -9); tgt = (0, .9, 3)
        o.append(ground(ICE, 1.0))
        rr = np.random.default_rng(7)
        for k in range(9):  # towering ice sheet behind
            x = -12 + k * 3 + rr.uniform(-1, 1); o.append(E((x, 0, 12 + rr.uniform(0, 3)), (2.2, rr.uniform(3.5, 5.5), 1.8), None, (.75, .87, 1), mat=8, aux=1))
        s = .45; bc = (0, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += astro(bc, s, R, col=(1, .42, .6)); o.append(shadow(0, .1, s))
        B.PROJ["sheet"] = project(cam, tgt, fov, (2, 5, 12)); B.PROJ["base"] = project(cam, tgt, fov, (2, 0, 12))
    elif i == 2:
        cam = (3 + d[0], 10.5 + d[1], -15); tgt = (0, 5.2, 0); fov = 40
        level = lerp(.0, 6.75, ease(t, .8, st[1] - .3))
        o.append(ground((.3, .48, .22)))
        for k in range(20):
            col = (.75, .78, .82) if k % 2 else (.55, .7, .85)
            o.append(E((0, .18 + k * .35, 0), (1.2, .2, 1.0), None, col))
        o.append(water(level))
        s = .45; bc = (0, 7.05 + s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.3)
        o.append(E(part(bc, R, (.45 * s, .9 * s, -.6 * s)), (.06, .4, .06), R, (1, .5, .1)))   # snorkel
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 3:
        cam = (.5 + d[0], 2.6 + d[1], -9); tgt = (0, 1.3, 2)
        level = lerp(-.3, 1.9, ease(t, 1.0, st[1] + 1.5))
        o.append(ground((.3, .48, .22)))
        o.append(water(level))
        for k in range(-3, 4):  # quayside houses
            o += house((k * 2.2, .55, 4.5), 1.0, 0, roof=(.55, .3, .2), wall=(.8, .65, .5), lit=.2)
        # a big steel arch bridge across the river
        for k in range(25):
            a = math.pi * k / 24; o.append(E((-5 + 10 * k / 24, .6 + 4.2 * math.sin(a), 8), .22, None, (.2, .45, .32)))
        o.append(E((0, 2.4, 8), (5.4, .12, .5), None, (.3, .3, .32)))
        s = .45; bc = (math.sin(t * .4) * .6, level + s * .55, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 2))
        o += blob(bc, s, R, astro=False, smile=t > st[1]); o += floatie(bc, s)
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 6:
        cam = (.4 + d[0], 2.4 + d[1], -8.5); tgt = (0, 1.3, 0)
        o.append(water(0))
        bob = .06 * math.sin(t * 1.8)
        o.append(E((0, .1 + bob, .5), (2.0, .15, 1.3), None, (.55, .38, .22)))           # raft
        o += house((0, .85 + bob, 1.1), .9, 0, roof=(.2, .2, .22), wall=(.9, .88, .82), lit=.8)
        s = .4; bc = (-1.2, .55 + bob + s * .93, -.3); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False)
        o.append(E(part(bc, R, (.6 * s, -.1 * s, -.3 * s)), (.04, .7, .04), R @ rotm(0, 0, .7 + .3 * math.sin(t * 2)), (.6, .45, .3)))  # oar
        dp = (1.3, .5 + bob, -.4); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        B.PROJ["pub"] = project(cam, tgt, fov, (0, 2.0 + bob, 1.1))
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF ALL THE", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "ICE MELTED?", W / 2, 480, 120, CY, t, .9, st[1] - .2)
        ttext(cr, "(even the freezer)", W / 2, 260, 76, WH, t, st[1] + 2.5, st[2] - .1)
        ttext(cr, "WHO'S GETTING WET?", W / 2, 260, 90, Y, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "ANTARCTICA", W / 2, 240, 130, CY, t, .5, st[1] - .1)
        sx, sy = B.PROJ.get("sheet", (W / 2, 600))
        label(cr, "UP TO 4 KM THICK", W / 2, 420, sx, sy + 30, t, 2.5, st[1] - .1)
        m = int(lerp(0, 70, ease(t, st[1] + .3, 3)))
        ttext(cr, f"SEA LEVEL +{m} M", W / 2, 260, 100, Y, t, st[1])
    elif i == 2:
        ttext(cr, "20 STOREYS", W / 2, 230, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "OF EXTRA SEA", W / 2, 350, 90, WH, t, .9, st[1] - .1)
        for k, (w, col, tin) in enumerate([("LONDON: UNDER", WH, st[1] + .2), ("AMSTERDAM: GONE", WH, st[1] + 1.4), ("VENICE: USED TO IT", Y, st[1] + 2.8)]):
            ttext(cr, w, W / 2, 240 + k * 100, 80, col, t, tin)
    elif i == 3:
        ttext(cr, "THE QUAYSIDE", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "UNDERWATER", W / 2, 360, 100, CY, t, 2.0, st[1] - .1)
        ttext(cr, "SUNDERLAND TOO", W / 2, 240, 110, Y, t, st[1] + .2)
        ttext(cr, "(every cloud)", W / 2, 360, 76, WH, t, st[1] + 1.6)
    elif i == 4:
        ttext(cr, "FLORIDA: MOSTLY GONE", W / 2, 240, 80, WH, t, .6)
        ttext(cr, "SHANGHAI: SWALLOWED", W / 2, 340, 80, RD, t, 3.4)
    elif i == 5:
        ttext(cr, "NOT ONE BAD SUMMER", W / 2, 240, 86, WH, t, .6, st[1] - .1)
        ttext(cr, "THOUSANDS OF YEARS", W / 2, 350, 90, Y, t, 2.2, st[1] - .1)
        ttext(cr, "BUT: MELTING FASTER", W / 2, 240, 90, RD, t, st[1] + .3)
        ttext(cr, "(scientists watching)", W / 2, 350, 70, WH, t, st[1] + 2.0)
    elif i == 6:
        px, py = B.PROJ.get("pub", (W / 2, 900))
        label(cr, "THE PUB (relocated)", W / 2, 520, px, py, t, st[0] + 3.0, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF GRAVITY", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "SWITCHED OFF?", W / 2, 460, 110, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
