import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *
from shared import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
HOT = ((-40, 70, -20), (2.6, 2.3, 1.85), (.14, .13, .12))
s = .45
SEABED = (.27, .23, .19)

def seabed(seed=3, n=16, col=SEABED):
    rr = np.random.default_rng(seed); o = [BX((0, -.5, 0), (3000, .5, 3000), None, col, mat=8)]
    for k in range(n):
        x, z = rr.uniform(-14, 14), rr.uniform(4, 40); r = rr.uniform(.6, 2.5)
        o.append(E((x, r * .2, z), (r, r * .5, r * .8), rotm(0, rr.uniform(0, 3), 0), tuple(np.array(col) * rr.uniform(.7, 1.1)), mat=4))
    return o
def wreck(c, rot=.4):
    R = rotm(.3, rot, .25); H = (.35, .22, .14)
    return [BX(c, (2.4, .5, .8), R, H, mat=4), BX(part(c, R, (0, .7, 0)), (.08, 1.6, .08), R, H, mat=4), BX(part(c, R, (.6, .6, 0)), (.7, .3, .6), R, (.3, .2, .12), mat=4)]
def mountains(seed=5):
    rr = np.random.default_rng(seed); o = []
    for k in range(7):
        x = -40 + k * 13 + rr.uniform(-3, 3); h = rr.uniform(9, 22)
        o.append(E((x, 0, rr.uniform(70, 95)), (rr.uniform(7, 11), h, rr.uniform(6, 9)), None, (.24, .21, .19), mat=4))
    return o
def sign(c, w=.8):
    return [BX((c[0], .9, c[2]), (.05, .9, .05), None, (.55, .45, .35)), BX((c[0] + .45, 1.7, c[2]), (w, .2, .03), None, (.95, .92, .8))]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 2.0 + d[1], -7.5); tgt = (0, .6, 3)
    if i == 0:
        o += seabed(n=10)
        o.append(BX((0, 1.5, -20), (3000, 2.0, 16), None, (.38, .48, .22), mat=8))      # clifftop we stand on
        drain = ease(t, st[1] - .3, 3.0)
        o.append(BX((0, lerp(3.4, -6, drain) - .5, 40), (3000, .5, 40), None, (.02, .1, .16), mat=16))
        bc = (-.3, 3.5 + s * .93, -4.6); R = face_cam(bc, (0, 5, -12), (0, 1, 0)) @ rotm(0, 0, 0)
        o += blob(bc, s, R, astro=False, smile=t < st[1], squint=.4 * (t > st[1] + 1))
        dp = (.9, 3.55, -4.4); o += duck(dp, .38, face_cam(dp, (0, 5, -12), (0, 1, 0)) @ rotm(0, .5, 0))
        cam = (.4 + d[0], 5.6 + d[1], -12); tgt = (0, 2.2, 6)
        B.FOCUS['d'] = 8; B.FOCUS['k'] = .3
    elif i == 1:
        o += seabed(4, 22); o += mountains()
        o.append(BX((0, -4, 30), (60, 4, 3.5), None, (.18, .16, .14), mat=4))     # trench edge
        bc = (1.2, s * .93, 4.0); o += blob(bc, s, face_cam(bc, (0, 3, -9), (0, 1, 0)), astro=False)
        cam = (.4 + d[0], 3.2 + d[1], -9); tgt = (0, 1.4, 20)
        B.FOCUS['d'] = 9; B.FOCUS['k'] = .25
    elif i == 2:
        o += seabed(6, 18); o += wreck((3.0, .5, 5.0))
        u = clamp(t / META[2]["dur"])
        bc = (lerp(-1.6, .8, u), s * .93 + abs(math.sin(t * 4)) * .06, -.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .6, 0)
        o += blob(bc, s, R, astro=False)
        o.append(E(part(bc, R, (.7 * s, -.2 * s, -.3 * s)), (.18, .15, .12), R, (.85, .75, .55)))      # bag of stotties
        o += sign((-1.3, 0, 2.4), .9)
        dp = (bc[0] - .9, .3, -.2); o += duck(dp, .36, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .6, 0))
        B.FOCUS['d'] = 7.4; B.FOCUS['k'] = .35
        B.PROJ["sign"] = project(cam, tgt, fov, (-.85, 1.7, 2.4))
    elif i == 3:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.95, .95, .93), mat=8, aux=1))
        rr = np.random.default_rng(7)
        for k in range(26):
            x, z = rr.uniform(-8, 8), rr.uniform(1, 18); c_ = rr.uniform(.2, .8)
            o.append(BX((x, c_, z), (c_, c_, c_), rotm(rr.uniform(0, .6), rr.uniform(0, 3), rr.uniform(0, .6)), (.97, .97, 1), mat=3, fade=.75))
        bc = (-.2, s * .93, -.4); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.3)
        shake = math.sin(t * 14) * .15 * (t > st[1] + .2)
        bp = part(bc, R, (.75 * s, .1 * s + .08 * shake, -.4 * s))
        o.append(E(bp, (.09, .25, .09), R @ rotm(0, 0, -.6 + shake), (.45, .25, .1), fade=.85, mat=3))   # vinegar bottle
        B.FOCUS['d'] = 7.2; B.FOCUS['k'] = .4
    elif i == 4:
        light = HOT; sd = HOT[0]
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.85, .7, .45), mat=8))
        rr = np.random.default_rng(9)
        for k in range(10): o.append(E((rr.uniform(-25, 25), 0, rr.uniform(15, 60)), (rr.uniform(5, 12), rr.uniform(1.5, 4), rr.uniform(4, 8)), None, (.86, .7, .45), mat=8))
        for k in range(4): o.append(BX((-3 + k * .55, 1.0, 4.5), (.06, 1.0, .06), None, (.5, .38, .25)))   # old pier posts
        o.append(BX((-2.2, 2.05, 4.5), (1.2, .08, .4), None, (.5, .38, .25)))
        o += [BX((2.6, .9, 5), (.7, .9, .7), None, (.2, .45, .8), mat=4), E((2.6, 1.9, 5), (.85, .3, .8), None, (.9, .9, .9))]   # beach hut
        bc = (-.2, s * .93, -.6); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, smile=False, squint=.5)
        o.append(BX(part(bc, R, (.7 * s, -.4 * s, -.2 * s)), (.12, .14, .12), R, (1, .3, .25)))   # bucket
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .4
    elif i == 5:
        o += seabed(10, 8, (.62, .55, .45))
        cam = (.4 + d[0], 1.8 + d[1], -6); tgt = (0, 4.5, 12)
        fall = ease(t, 1.0, 1.5)
        o.append(BX((0, 6 * fall, 20), (12, 6 * fall + .01, 1.5), None, (.08, .3, .4), mat=16))          # the Atlantic pouring in
        o.append(BX((0, 13, 24), (14, 1.2, 4), None, (.08, .3, .4), mat=16))
        rr = np.random.default_rng(2)
        for k in range(40):
            ph = (t * .8 + k * .025) % 1; x = rr.uniform(-11, 11)
            o.append(E((x, .3 + ph * 4, 18.2 - ph * 2), .25 + .4 * ph, None, (.92, .95, 1), fade=.5 * (1 - ph) * fall + .01))
        bc = (.6, s * .93, 6.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, math.pi * ease(t, st[1] + 2, .5), 0), astro=False, squint=.6)
        B.FOCUS['d'] = 6.4; B.FOCUS['k'] = .3
    elif i == 6:
        o.append(BX((0, -.5, -30), (3000, .5, 30), None, (.85, .76, .55), mat=8))
        o.append(BX((0, -.45, 30), (3000, .5, 30), None, (.02, .1, .16), mat=16))
        bc = (-.2, s * .93, -1.2); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, smile=True, shades=True)
        ic = part(bc, R, (.7 * s, -.1 * s, -.4 * s)); o.append(E(ic, (.06, .14, .06), rotm(math.pi, 0, 0), (.9, .7, .4))); o.append(E((ic[0], ic[1] + .15, ic[2]), .1, None, (1, .95, .85)))
        dp = (1.0, .5 + .05 * math.sin(t * 2), 2.0); o += duck(dp, .4, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        cam = (.4 + d[0], 1.7 + d[1], -7.5); tgt = (0, .45, 4)
        B.FOCUS['d'] = 6.4; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF THE OCEANS", W / 2, 360, 90, WH, t, .6, st[1] - .2)
        ttext(cr, "DRIED UP?", W / 2, 470, 130, CY, t, .9, st[1] - .2)
        ttext(cr, "*glug*", W / 2 + 160, 700, 70, WH, t, st[1] + .2, st[2], rot=.1)
        ttext(cr, "GONE.", W / 2, 260, 150, Y, t, st[1] + 1.4)
    elif i == 1:
        ttext(cr, "~70% OF EARTH", W / 2, 230, 106, Y, t, .5, st[1] - .1)
        km = lerp(0, 3.7, ease(t, 2.4, 1.6))
        ttext(cr, f"~{km:.1f} KM DEEP", W / 2, 340, 90, WH, t, 2.4, st[1] - .1)
        a = eout(t, st[1] + .3, .5)
        if a > 0:
            g = ease(t, st[1] + .5, 1.2); base = 620
            for k, (lab, h, col) in enumerate([("EVEREST", 8.8, (.85, .85, .9)), ("DEEPEST TRENCH", 11.0, (.4, .75, 1))]):
                x = W / 2 - 170 + k * 340; hh = 50 * h * g
                cr.set_source_rgba(*col, .95 * a); cr.rectangle(x - 70, base, 140, hh); cr.fill() if k else None
                if k == 0: cr.rectangle(x - 70, base, 140, hh); cr.fill()
                ttext(cr, lab, x, base - 40, 40, col, t, st[1] + .3)
                ttext(cr, f"{h * g:.1f} KM", x, base + hh + 40, 46, WH, t, st[1] + .3)
    elif i == 2:
        ttext(cr, "WALK TO NORWAY", W / 2, 240, 110, Y, t, .5)
        sx, sy = B.PROJ.get("sign", (300, 900))
        ttext(cr, "NORWAY", sx, sy - 18, 34, (.15, .1, .05), t, 1.0)
        ttext(cr, "~600 KM ->", sx, sy + 20, 30, (.6, .1, .1), t, 1.2)
        ttext(cr, "(pack stotties)", W / 2, 350, 64, WH, t, 4.5)
    elif i == 3:
        ttext(cr, "THE SALT STAYS", W / 2, 240, 110, Y, t, .5, st[1] - .1)
        m = int(lerp(0, 150, ease(t, 2.5, 2.0)))
        ttext(cr, f"{m}+ M OF SALT", W / 2, 350, 96, WH, t, 2.5, st[1] - .1)
        ttext(cr, "(over all the land)", W / 2, 450, 56, WH, t, 4.0, st[1] - .1)
        ttext(cr, "+ VINEGAR?", W / 2, 260, 120, CY, t, st[1] + .3)
    elif i == 4:
        ttext(cr, "BARELY ANY RAIN", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, "= DESERT", W / 2, 360, 120, RD, t, 1.8, st[1] - .1)
        ttext(cr, "NO SEASIDE", W / 2, 240, 120, Y, t, st[1] + .2)
        ttext(cr, "GUTTED.", W / 2, 370, 130, RD, t, st[1] + 3.2)
    elif i == 5:
        ttext(cr, "~6 MILLION YEARS AGO", W / 2, 230, 80, WH, t, .5, st[1] - .1)
        ttext(cr, "THE MED DRIED UP", W / 2, 330, 96, Y, t, 2.0, st[1] - .1)
        ttext(cr, "THEN: GIANT FLOOD", W / 2, 260, 100, CY, t, st[1] + .2)
    elif i == 6:
        ttext(cr, "WE NEED THEM", W / 2, 240, 120, Y, t, 1.0, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF YOU", W / 2, 340, 100, Y, t, st[1] + .4)
        ttext(cr, "COULD TELEPORT?", W / 2, 460, 104, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
