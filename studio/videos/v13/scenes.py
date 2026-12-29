import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *
from shared import *

SUNO = (-40, 80, -30)
GREY = (SUNO, (1.15, 1.15, 1.2), (.3, .32, .37))
s = .45
YELLOW = (1, .8, .1)

def rain(t, n=90, x=(-5, 5), z=(-3, 8), h=7, seed=1):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        px, pz = rr.uniform(*x), rr.uniform(*z); ph = (t * 1.6 + rr.random()) % 1
        o.append(E((px, h * (1 - ph), pz), (.02, .2, .02), None, (.85, .92, 1), fade=.6, emit=.25, mat=3))
    return o
def hood(bc, s, R):
    return [E(part(bc, R, (0, .2 * s, .12 * s)), (1.06 * s, .95 * s, 1.0 * s), R, YELLOW, mat=13, fade=1)]
def raincoat_blob(bc, s, R, **kw):
    o = blob(bc, s, R, astro=False, **kw)
    o.append(E(part(bc, R, (0, -.62 * s, .05 * s)), (1.02 * s, .42 * s, 1.02 * s), R, YELLOW, mat=13))
    o.append(E(part(bc, R, (0, .28 * s, .42 * s)), (1.03 * s, .9 * s, .75 * s), R, YELLOW, mat=13))
    o.append(E(part(bc, R, (0, .78 * s, -.25 * s)), (.75 * s, .08 * s, .45 * s), R @ rotm(-.3, 0, 0), YELLOW, mat=13))
    return o
def bus(c):
    R_ = (.8, .08, .08); o = [BX((c[0], c[1] + 2.2, c[2]), (2.8, 2.2, 1.25), None, R_, mat=13)]
    for y in (1.4, 3.3):
        o.append(BX((c[0], c[1] + y, c[2] - 1.26), (2.5, .42, .02), None, (.06, .08, .1), mat=3))
    for wx in (-1.9, 1.9): o.append(E((c[0] + wx, c[1] + .45, c[2] - 1.1), (.45, .45, .15), None, (.04, .04, .04)))
    return o
def puddles(seed=2):
    rr = np.random.default_rng(seed)
    return [E((rr.uniform(-4, 4), .13, rr.uniform(-3, -.5)), (rr.uniform(.4, 1.0), .005, rr.uniform(.3, .6)), None, (.1, .12, .14), mat=16) for k in range(5)]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = GREY; sky = 3.1; sd = SUNO
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 2.0 + d[1], -7.5); tgt = (0, .45, 1)
    if i == 0:
        o.append(ground((.22, .34, .16))); o += street(); o += car((4.6, 0, .1), 0, (.2, .3, .55)); o += puddles()
        bc = (-.4, .12 + s * .93, -1.6); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 2))
        o += raincoat_blob(bc, s, R, smile=True)
        dp = (.9, .2, -1.8); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        o += rain(t)
        B.FOCUS['d'] = 6.2; B.FOCUS['k'] = .45
    elif i == 1:
        o.append(ground((.2, .42, .14)))
        o += bus((1.4, 0, 3)); o += bus((1.4, 4.4, 3))
        o.append(BX((1.4, 9.5, 3), (2.6, .7, 1.2), None, (.8, .08, .08), mat=13, fade=.35))   # the bit over twice
        o.append(BX((-2.2, 6.0, 3), (.08, 6.0, .08), None, (.95, .95, .95)))
        for k in range(13): o.append(BX((-2.2, k * 1.0, 2.95), (.25, .02, .03), None, (1, .3, .2) if k % 5 == 0 else (.2, .2, .2)))
        bc = (1.0, 8.8 + s * .93, 2.6); o += raincoat_blob(bc, s, face_cam(bc, (0, 6, -16), (0, 1, 0)))
        cam = (.3 + d[0], 5.5 + d[1], -16); tgt = (0, 5.6, 3); o += rain(t, 110, (-6, 6), (-2, 8), 13)
        B.FOCUS['d'] = 15; B.FOCUS['k'] = .3
        B.PROJ["top"] = project(cam, tgt, fov, (-2.2, 11.9, 3)); B.PROJ["bot"] = project(cam, tgt, fov, (-2.2, 0, 3))
    elif i == 2:
        o.append(ground((.22, .34, .16))); o += street(); o += car((4.6, 0, .1), 0, (.2, .3, .55))
        lvl = lerp(-.3, .75, ease(t, .5, 7))
        o.append(BX((0, lvl - .5, 0), (40, .5, 40), None, (.22, .2, .14), mat=16))
        bc = (-.2 + .3 * math.sin(t * .6), lvl + .15 + .05 * math.sin(t * 2), -1.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 1.5))
        o += raincoat_blob(bc, s, R, smile=True)
        for k, a in enumerate(np.linspace(0, 2 * math.pi, 12, endpoint=False)):
            o.append(E((bc[0] + .55 * math.cos(a), lvl + .02, bc[2] + .55 * math.sin(a)), .17, None, (1, .45, .1) if k % 2 else (1, 1, 1)))
        dp = (1.2, lvl + .2, -.8); o += duck(dp, .4, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .6, 0))
        o += rain(t)
        B.FOCUS['d'] = 6.6; B.FOCUS['k'] = .4
    elif i == 3:
        dark = ease(t, .5, 3)
        light = (SUNO, lerp((1.15, 1.15, 1.2), (.6, .62, .7), dark), lerp((.3, .32, .37), (.16, .17, .22), dark))
        o.append(ground((.3, .25, .15)))
        for r in range(8):
            for c in range(9):
                rot = ease(t, 1 + .1 * c, 4)
                o.append(E((-6 + c * 1.5, .25 - .1 * rot, 2 + r * 1.6), (.12, .3 - .15 * rot, .12), rotm(.6 * rot, c, 0), lerp((.25, .55, .15), (.35, .3, .12), rot)))
        bc = (-.2, s * .93, -1.4); R = face_cam(bc, cam, (0, 1, 0))
        o += raincoat_blob(bc, s, R, smile=False, squint=.5 * (t > st[1] + 1))
        tray = part(bc, R, (.7 * s, -.3 * s, -.4 * s)); o.append(BX(tray, (.3, .04, .2), None, (.95, .95, .95)))
        for k in range(8): o.append(BX((tray[0] + (k % 4 - 1.5) * .12, tray[1] + .05, tray[2] + (k // 4 - .5) * .1), (.025, .02, .1), rotm(.9 * ease(t, st[1] + .5, 1.5), k, 0), (.9, .8, .5)))
        o += rain(t, 80)
        B.FOCUS['d'] = 6.4; B.FOCUS['k'] = .5
    elif i == 4:
        o.append(ground((.22, .4, .15))); o += car((2.2, 0, 2.5), .2, (.5, .5, .52))
        moss = ease(t, st[1], 3)
        rr = np.random.default_rng(6)
        for k in range(int(70 * moss)):
            o.append(E((2.2 + rr.uniform(-1.9, 1.9), rr.uniform(.6, 1.45), 2.5 + rr.uniform(-.9, .9)), rr.uniform(.12, .25), None, (.2, .42 + .1 * rr.random(), .12), mat=4))
        for k in range(4):
            fp = (-2.2 + k * .8, .17 + abs(math.sin(t * 3 + k)) * .4, .6 - .3 * k); o += frog(fp, .45, rotm(0, -1.3 + .3 * k, 0))
        for k in range(3): o += snail((-1.2 + k * 1.2, .02, -.7), .4, rotm(0, -1.6, 0))
        o += rain(t, 70)
        cam = (-.6 + d[0], 2.0 + d[1], -6.5); tgt = (.2, .9, 1.5)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .45
    elif i == 5:
        light = ((-40, 80, -30), (.9, .95, 1.0), (.25, .28, .3))
        o.append(ground((.2, .32, .14)))
        rr = np.random.default_rng(8)
        for k in range(14):
            x, z = rr.uniform(-9, 9), rr.uniform(5, 16)
            for j in range(5): o.append(E((x + .6 * math.cos(j * 1.26), .5, z + .6 * math.sin(j * 1.26)), (.8, .07, .25), rotm(0, -j * 1.26, .5), (.18, .45, .16)))
        o += trex((1.8, 1.25, 4.5), 1.0, rotm(0, math.pi + .4, 0), t)
        sp, head = sauropod((-4.5, 2.0, 10), 1.3, rotm(0, 0, 0), t); o += sp
        bc = (-.6, s * .93, .5); o += raincoat_blob(bc, s, face_cam(bc, cam, (0, 1, 0)))
        o += rain(t, 90, (-6, 6), (0, 10), 9)
        cam = (.3 + d[0], 2.5 + d[1], -8.5); tgt = (0, 1.8, 4)
        B.FOCUS['d'] = 9; B.FOCUS['k'] = .4
    elif i == 6:
        o.append(ground((.22, .34, .16))); o += street(); o += puddles(4)
        o.append(E((-.2, .13, -1.6), (1.1, .005, .7), None, (.1, .12, .14), mat=16))
        j0 = 1.2; u = (t - j0) % 2.4
        y = max(0, 2.2 * u - 2.2 * u * u) * 1.2 if t > j0 else 0
        bc = (-.2, .12 + s * .93 + y, -1.6); R = face_cam(bc, cam, (0, 1, 0))
        o += raincoat_blob(bc, s, R, smile=True)
        for ez in (-1, 1): o.append(BX(part(bc, np.eye(3), (ez * .2, -.45, 0)), (.1, .14, .12), None, (.15, .4, .2), mat=13))   # wellies
        if t > j0 and u > .95 and u < 1.9:
            k = u - .95
            for a in np.linspace(0, 2 * math.pi, 14, endpoint=False):
                o.append(E((-.2 + math.cos(a) * (.3 + k * 1.2), .13 + max(0, 1.6 * k - 3 * k * k), -1.6 + math.sin(a) * (.3 + k * .8)), .06, None, (.7, .8, .9), fade=.6, mat=3))
        dp = (1.1, .25, -1.4); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        o += rain(t)
        B.FOCUS['d'] = 6.2; B.FOCUS['k'] = .45
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF IT NEVER", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "STOPPED RAINING?", W / 2, 470, 100, CY, t, .9, st[1] - .2)
        ttext(cr, "FOREVER.", W / 2, 260, 140, Y, t, st[1] + .3, st[2] - .1)
        ttext(cr, "NEWCASTLE: UNBOTHERED", W / 2, 260, 76, CY, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "MAWSYNRAM, INDIA", W / 2, 230, 90, Y, t, .5)
        m = lerp(0, 11.9, ease(t, 2.2, 2.5))
        ttext(cr, f"{m:.1f} M OF RAIN A YEAR", W / 2, 330, 70, WH, t, 2.2)
        ttext(cr, "WETTEST PLACE ON EARTH", W / 2, 1230, 60, CY, t, 3.5, st[1] - .1)
    elif i == 2:
        ttext(cr, "RIVERS CAN'T KEEP UP", W / 2, 240, 86, Y, t, .5, st[1] - .1)
        ttext(cr, "FREE SWIMMING POOL", W / 2, 240, 90, CY, t, st[1] + 1.2)
    elif i == 3:
        ttext(cr, "NO SUN", W / 2, 240, 140, Y, t, .5, st[1] - .1)
        ttext(cr, "COLDER + DARKER", W / 2, 360, 86, WH, t, 1.8, st[1] - .1)
        ttext(cr, "CROPS: ROTTEN", W / 2, 240, 100, RD, t, st[1] + .2)
        ttext(cr, "CHIPS: SOGGY", W / 2, 350, 100, RD, t, st[1] + 1.3)
    elif i == 4:
        ttext(cr, "PARTY TIME", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "(for frogs + snails)", W / 2, 350, 60, WH, t, 1.4, st[1] - .1)
        ttext(cr, "MOSS: EVERYWHERE", W / 2, 240, 100, CY, t, st[1] + .2)
    elif i == 5:
        ttext(cr, "~230 MILLION YEARS AGO", W / 2, 230, 74, WH, t, .5)
        ttext(cr, "~1 MILLION YEARS OF RAIN", W / 2, 330, 70, Y, t, 3.5)
        ttext(cr, "DINOSAURS: THRIVING", W / 2, 1230, 70, CY, t, st[1] + .4)
    elif i == 6:
        ttext(cr, "SURVIVABLE? AYE", W / 2, 240, 106, Y, t, 1.2, st[1] - .1)
        ttext(cr, "(with wellies)", W / 2, 350, 64, WH, t, 2.4, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF THE OCEANS", W / 2, 340, 90, Y, t, st[1] + .4)
        ttext(cr, "DRIED UP?", W / 2, 460, 120, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
