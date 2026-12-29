import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *
from shared import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
s = .45
def stand(x, z): return (x, .12 + s * .93, z)
FREEZE = {}

def frozen_t(i, t):
    """scene time that the world uses: stops after the click (scene 0) and stays stopped until scene 6."""
    st = LS(i)
    if i == 0: return min(t, st[1] + .9)
    if i == 6: return 5.0 + max(0, t - (st[0] + 1.0)) if t > st[0] + 1.0 else 5.0
    return 5.0

def street_scene(o, wt, chips=True, gull_on=True, ball=True):
    o.append(ground((.28, .42, .18))); o += street(); o += car((4.6, 0, .1), 0, (.55, .06, .08))
    if ball:
        u = (wt - 4) % 3.0 if wt < 5 else min(2.0, 1.0 + (wt - 5))
        bp = (-2.2 + .8 * u, .3 + 3.2 * u - 1.6 * u * u if u < 2 else .3, -2.4)
        o.append(E(bp, .22, rotm(u, u * 2, 0), (.95, .95, .95), mat=13))
    if gull_on:
        u = clamp(wt / 5.0)
        gp = (lerp(-3.5, .55, u), lerp(4.0, 1.35, u), lerp(-1, -1.3, u))
        if wt > 5:
            v = wt - 5; gp = (.55 + 2.2 * v, 1.35 - .3 * math.sin(min(v, 1.5) * 2) + .9 * max(0, v - 1), -1.3)
        o += gull(gp, 1.0, rotm(0, 0, -.35 * u), flap=.6 * math.sin(wt * 12))
        return gp
    return None

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 1.9 + d[1], -7.5); tgt = (0, 1.2, 1)
    wt = frozen_t(i, t)
    if i in (0, 3, 6):
        gp = street_scene(o, wt)
        tray_on = not (i == 3 and t > st[1] + 3.0) and not (i == 6)
        bc = stand(-.2, -1.3); R = face_cam(bc, cam, (0, 1, 0))
        if i == 3 and t > st[1] + 2.0:
            bc = stand(lerp(-.2, -1.6, ease(t, st[1] + 2.0, 2.0)), -1.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.4, 0)
        o += blob(bc, s, R, astro=False, smile=True, squint=.4 * (i == 0 and st[1] - .1 < t < st[1] + .6))
        tray = (.6, .95, -1.3)
        if i == 3 and t > st[1] + 2.0: tray = part(bc, R, (.7 * s, -.3 * s, -.4 * s))
        if i == 6: tray = part(bc, R, (.7 * s, -.3 * s, -.4 * s))
        o.append(BX(tray, (.3, .04, .2), None, (.95, .95, .95)))
        for k in range(8): o.append(BX((tray[0] + (k % 4 - 1.5) * .12, tray[1] + .07, tray[2] + (k // 4 - .5) * .1), (.025, .025, .09), rotm(0, k, 0), (1, .82, .35)))
        if i != 6: o.append(BX((.6, .5, -1.3), (.35, .45, .25), None, (.35, .3, .28), mat=4))   # bin the tray sits on
        if i == 3:
            rr = np.random.default_rng(2)
            for k in range(30): o.append(raindrop((rr.uniform(-4, 4), rr.uniform(.6, 5), rr.uniform(-2.5, 3)), .05))
        if i == 6 and gp is not None and t > st[0] + 1.0:   # gull hits the empty bin
            pass
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .5
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
        if gp: B.PROJ["gull"] = project(cam, tgt, fov, gp)
    elif i == 1:
        street_scene(o, wt)
        bc = stand(-.2, -1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .5
    elif i == 2:
        street_scene(o, wt, gull_on=False)
        push = ease(t, 1.0, 3.0)
        bc = stand(-.4 + .15 * push, -1.3); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, stretch=1 - .15 * push * (.5 + .5 * math.sin(t * 6)), squint=.8 * push, smile=False)
        rr = np.random.default_rng(5)
        for k in range(90):   # frozen air molecules, drawn huge
            p = (rr.uniform(-2.2, 2.4), rr.uniform(.1, 2.6), rr.uniform(-3.5, 1.0))
            if abs(p[0] - bc[0]) < .5 and abs(p[1] - bc[1]) < .5 and abs(p[2] - bc[2]) < .5: continue
            o.append(E(p, .055, None, (.55, .85, 1.0), emit=.35, fade=.8))
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .6
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 4:
        o += room()[:2]; o += sofa((0, 0, 4.5)); o += tv((.3, 0, 1.3), 0 if t > 1.5 else 1)
        mate = (-.55, .6 + .42 * .93, 4.3); o += blob(mate, .42, face_cam(mate, (.3, 1, 1.3), (0, 1, 0)), col=(.45, .9, .55), astro=False)
        swap = ease(t, 3.0, 1.2)
        o += pint_glass((lerp(-.05, -.1, swap), 1.05, 4.0), tea=swap > .5)
        bc = stand(lerp(1.8, .7, ease(t, .5, 2.0)), 3.5); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.6, 0)
        o += blob(bc, s, R, astro=False, smile=True)
        light = ((-2, 3, 1), (1.6, 1.5, 1.35), (.12, .12, .14)); sky = 3
        cam = (4.2 + d[0], 2.3 + d[1], -.6); tgt = (-.2, .9, 3.6)
        if t > st[1] + 2.2:   # EASTER EGG: the duck, frozen mid-waddle with its own cuppa
            dp = (1.6, .35, 4.6); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .3, 0)); o += pint_glass((1.95, .3, 4.5), tea=True)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .5
        B.PROJ["mate"] = project(cam, tgt, fov, mate)
    elif i == 5:
        sky = 0; light = ((-300, 120, -200), (2.4, 2.3, 2.15), (.02, .02, .03)); sd = light[0]
        cam = orbit_cam(lerp(25, 22, ease(t, 0, 11)), .3 + .02 * t, .2); tgt = (0, 0, 0)
        o.append(E((0, 0, 0), 4.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        for k in range(4):
            a = t * .25 + k * math.pi / 2; inc = .5 * (k % 2) + .2
            p = (5.4 * math.cos(a), 5.4 * math.sin(a) * math.sin(inc) + 2.2 * (k % 2), 5.4 * math.sin(a) * math.cos(inc))
            o += satellite(p, 1.1, rotm(0, -a, 0))
            B.PROJ[f"sat{k}"] = project(cam, tgt, fov, p)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    frozen = (i == 0 and t > st[1] + .9) or i in (1, 2, 3, 4) or (i == 6 and t < st[0] + 1.0)
    if frozen and i != 5:   # paused look: cool tint + pause icon
        cr.set_source_rgba(.4, .6, 1, .08); cr.paint()
        cr.set_source_rgba(1, 1, 1, .85)
        for dx in (0, 40): cr.rectangle(W - 130 + dx, 60, 24, 80); cr.fill()
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU COULD", W / 2, 360, 92, WH, t, .6, st[1] - .2)
        ttext(cr, "STOP TIME?", W / 2, 480, 130, CY, t, .9, st[1] - .2)
        ttext(cr, "*click*", W / 2 - 150, 640, 70, WH, t, st[1] + .7, st[1] + 2.2, rot=-.1)
        ttext(cr, "PAUSED", W / 2, 260, 140, CY, t, st[1] + 1.0, st[2] - .1)
        ttext(cr, "SOUNDS CANNY", W / 2, 260, 110, Y, t, st[2])
    elif i == 1:
        a = ease(t, st[1] - .3, 1.5)
        if a > 0: cr.set_source_rgba(0, 0, 0, .97 * a); cr.paint()
        ttext(cr, "LIGHT: STOPPED", W / 2, 240, 106, Y, t, .5, st[1] - .1)
        ttext(cr, "YOU: BLIND", W / 2, 260, 130, RD, t, st[1] + .8)
        ttext(cr, "o  o", W / 2, 900, 60, WH, t, st[1] + 2.5, rot=0)
    elif i == 2:
        ttext(cr, "AIR: FROZEN SOLID", W / 2, 240, 90, CY, t, .5, st[1] - .1)
        ttext(cr, "LIKE CONCRETE", W / 2, 240, 110, Y, t, st[1] + .2)
        ttext(cr, "BREATHING: NOPE", W / 2, 360, 86, RD, t, st[1] + 2.6)
    elif i == 3:
        ttext(cr, "(cheat mode on)", W / 2, 240, 70, WH, t, .4, st[1] - .1)
        ttext(cr, "NOW YOU'RE LAUGHING", W / 2, 340, 84, Y, t, 2.0, st[1] - .1)
        gx, gy = B.PROJ.get("gull", (W / 2, 600))
        label(cr, "SEAGULL (PAUSED)", clamp(gx, 300, W - 300), max(gy - 300, 560), gx, gy - 40, t, st[1] + .6, st[1] + 2.6)
        ttext(cr, "CHIPS: RESCUED", W / 2, 260, 106, Y, t, st[1] + 3.2)
    elif i == 4:
        ttext(cr, "PRANK TIME", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "PINT -> TEA", W / 2, 360, 96, WH, t, 3.4, st[1] - .1)
        ttext(cr, "PHYSICS DOESN'T FORGET", W / 2, 240, 76, RD, t, st[1] + .2)
    elif i == 5:
        ttext(cr, "TIME CAN BEND", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "GPS CLOCKS RUN FAST", W / 2, 240, 90, CY, t, st[1] + .2)
        us = int(lerp(0, 38, ease(t, st[1] + 1.4, 1.6)))
        ttext(cr, f"+{us} MICROSECONDS/DAY", W / 2, 350, 70, WH, t, st[1] + 1.4)
        ttext(cr, "UNFIXED: KMs OFF DAILY", W / 2, 1220, 70, RD, t, st[1] + 4.5)
    elif i == 6:
        ttext(cr, "*click*", W / 2 - 150, 640, 70, WH, t, st[0] + .6, st[0] + 1.8, rot=-.1)
        ttext(cr, "TIME: BACK ON", W / 2, 240, 106, Y, t, 1.2, st[1] - .1)
        gx, gy = B.PROJ.get("gull", (W / 2, 600))
        ttext(cr, "...where's me chips?", clamp(gx, 280, W - 280), gy - 120, 56, WH, t, 3.0, st[1] - .1, rot=-.06)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF EARTH", W / 2, 340, 100, Y, t, st[1] + .4)
        ttext(cr, "HAD NO MOON?", W / 2, 460, 110, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
