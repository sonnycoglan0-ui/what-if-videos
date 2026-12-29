import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *
from shared import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
SPACEL = ((-300, 120, -200), (2.4, 2.3, 2.15), (.02, .02, .03))
s = .45
MOONP = (7, 7.5, 90)

def beach(level=0.):
    return [BX((0, -.5, -30), (3000, .5, 30), None, (.78, .7, .52), mat=8),            # sand (toward camera)
            BX((0, -.5 + level, 30), (3000, .5, 30), None, (.02, .1, .16), mat=16),    # sea
            BX((0, -.45, 0), (3000, .45, 3000), None, (.62, .56, .42), mat=8)]          # wet sand under the water

def reef(t, seed=4):
    rr = np.random.default_rng(seed); o = [BX((0, -.5, 0), (3000, .5, 3000), None, (.75, .68, .5), mat=8)]
    for k in range(14):
        x, z = rr.uniform(-5, 5), rr.uniform(1.5, 10); col = [(1, .45, .5), (1, .6, .3), (.75, .5, 1), (.95, .9, .45)][k % 4]
        for j in range(5): o.append(E((x + rr.uniform(-.35, .35), .2 + j * .2, z + rr.uniform(-.35, .35)), rr.uniform(.15, .3), None, col, mat=4))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.4 + d[0], 1.7 + d[1], -7.5); tgt = (0, .45, 4)
    if i in (0, 2, 6):
        sky = 4; o += beach(.05)
        moon = 1.0 if i == 0 else 0.0
        if i == 0: moon = 1 - eout(t, st[1] + .4, .5)
        if moon > .01: o.append(E(MOONP, 6.0 * moon, None, (.9, .9, .88), emit=1.0, mat=4))
        light = ((MOONP[0], MOONP[1], -MOONP[2]), lerp((.04, .045, .07), (.6, .65, .85), moon), (.02, .025, .04)); sd = (0, -1, 0)
        bc = (-.2, s * .93, -1.2)
        look = ease(t, st[1] + .9, .4) if i == 0 else 0
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.35 * look, .25 * look, 0)
        torch_on = i in (2, 6) or (i == 0 and t > st[2] + .5)
        o += blob(bc, s, R, astro=False, smile=not (i == 0 and t > st[1] + .6), squint=0)
        if torch_on:
            tp = part(bc, R, (.62 * s, -.2 * s, -.45 * s))
            o.append(BX(tp, (.05, .05, .14), R, (.2, .2, .22))); o.append(E(part(tp, R, (0, 0, -.15)), .055, None, (1.4, 1.3, 1.0), emit=2))
            light = ((tp[0] + .3, tp[1] + 1.2, tp[2] - .6), (1.3, 1.15, .9), (.015, .02, .035))
        if i == 6:
            dp = (1.1, .38, -1.0); Rd = face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .4, 0); o += duck(dp, .4, Rd)
            o.append(E(part(dp, Rd, (.35, .1, -.2)), .05, None, (1.4, 1.3, 1.0), emit=2))
        B.FOCUS['d'] = 5.2; B.FOCUS['k'] = .4
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        tide = math.sin(t * 1.4) * (1.0 if t < st[1] else .33)
        o += beach(.15 + .45 * tide)
        bc = (-.2, s * .93, -1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * (t > st[1]))
        o += [BX((-3.5, 1.2, 1.5), (.08, 1.2, .08), None, (.6, .45, .3))]     # tide post
        for k in range(6): o.append(BX((-3.5, .1 + k * .4, 1.42), (.15, .01, .02), None, (1, 1, 1)))
        o.append(BX((-3.5, .3 + .45 * tide + .45, 1.4), (.25, .04, .04), None, (1, .3, .2), emit=.4))
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .4
        B.PROJ["tide"] = tide
    elif i == 3:
        sky = 0; light = SPACEL; sd = light[0]
        cam = orbit_cam(lerp(26, 22, ease(t, 0, 9)), .4 + .02 * t, .12); tgt = (0, 0, 0)
        gone = ease(t, .4, .6)
        wob = 0 if t < st[1] else .55 * math.sin((t - st[1]) * 2.2) * ease(t, st[1], 1)
        tilt = .41 + wob
        o.append(E((0, 0, 0), 4.0, rotm(tilt, t * .3, 0), (1, 1, 1), mat=1))
        o.append(BX((0, 0, 0), (.06, 6.2, .06), rotm(tilt, 0, 0), (1, .85, .3), emit=.6))
        if gone < .99:
            a = t * .3; o.append(E((11 * math.cos(a), 1.5, 11 * math.sin(a)), 1.1 * (1 - gone) + .01, None, (.65, .63, .6), mat=4))
        B.PROJ["tilt"] = math.degrees(tilt)
    elif i == 4:
        sky = 5; light = ((5, 60, -10), (1.25, 1.3, 1.25), (.16, .22, .26)); sd = (0, 1, 0)
        o += reef(t)
        cam = (.3 + d[0], 1.6 + d[1], -6); tgt = (0, 1.3, 4)
        spawn = 1 - ease(t, st[1] + 1.5, 1.0)
        rr = np.random.default_rng(7)
        for k in range(60):
            if rr.random() > spawn: continue
            x, z = rr.uniform(-4, 4), rr.uniform(2, 9); ph = (t * .25 + k * .07) % 1
            o.append(E((x + .2 * math.sin(t + k), .3 + ph * 4, z), .045, None, (1, .75, .85), emit=.8, fade=.9))
        bc = (-.6, 1.1 + .1 * math.sin(t * 1.3), 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, smile=spawn > .5)
        o.append(E(bc, s * 1.32, None, (.8, .9, 1), fade=.16, mat=3))
        B.FOCUS['d'] = 6.2; B.FOCUS['k'] = .4
    elif i == 5:
        sky = 0; light = SPACEL; sd = light[0]
        cam = (0 + d[0], 7 + d[1], -36); tgt = (-3, 0, 0)
        hit = 3.2
        o.append(E((0, 0, 0), 4.0, rotm(.4, t * .2, 0), (.35, .2, .15), emit=.15, mat=4))
        if t < hit:
            u = t / hit; tp = (lerp(-18, -5.2, u), lerp(5, 1.2, u), lerp(-4, 0, u))
            o.append(E(tp, 2.2, rotm(0, t, 0), (1, 1, 1), mat=5))
        else:
            k = t - hit
            o.append(E((-3.6, 1, 0), .5 + 2.5 * eout(t, hit, .5), None, (1.7, .9, .35), emit=2.5, fade=max(.02, 1 - k * .6)))
            rr = np.random.default_rng(3); form = ease(t, hit + 3.0, 4.0)
            for j in range(70):
                a = rr.uniform(0, 6.28) + k * .35 * (1 + j % 3 * .1); r = lerp(4.6 + rr.uniform(0, 3.5) * min(1, k), 9.0, form)
                pa = a if form < .1 else lerp(a, 1.0, form)
                p = (r * math.cos(pa), rr.uniform(-.4, .4) * (1 - form), r * math.sin(pa))
                o.append(E(p, .22 + .1 * (j % 3), None, (1.4, .6, .2) if form < .5 else (.6, .58, .55), emit=1.2 * (1 - form), mat=4))
            if form > .5: o.append(E((9 * math.cos(1.0), 0, 9 * math.sin(1.0)), 1.3 * form, None, (.65, .63, .6), mat=4))
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF EARTH", W / 2, 360, 100, WH, t, .6, st[1] - .2)
        ttext(cr, "HAD NO MOON?", W / 2, 480, 120, CY, t, .9, st[1] - .2)
        ttext(cr, "*pop*", W / 2 - 200, 560, 70, WH, t, st[1] + .4, st[1] + 1.6, rot=-.1)
        ttext(cr, "...where's it gone?", W / 2, 260, 76, Y, t, st[1] + 1.2, st[2] - .1)
    elif i == 1:
        ttext(cr, "TIDES", W / 2, 240, 140, Y, t, .5, st[1] - .1)
        ttext(cr, "MOSTLY THE MOON'S WORK", W / 2, 360, 70, WH, t, 1.6, st[1] - .1)
        ttext(cr, "SUN ONLY:", W / 2, 240, 100, WH, t, st[1] + .2)
        ttext(cr, "LESS THAN HALF", W / 2, 360, 110, CY, t, st[1] + .8)
    elif i == 2:
        ttext(cr, "PROPER DARK", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "BRING A TORCH, MAN", W / 2, 240, 90, CY, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "THE MOON KEEPS", W / 2, 230, 90, WH, t, .5, st[1] - .1)
        ttext(cr, "OUR TILT STEADY", W / 2, 340, 100, Y, t, 1.0, st[1] - .1)
        if t > st[1]: ttext(cr, f"TILT: {B.PROJ.get('tilt', 23):.0f}°", W / 2, 260, 120, RD, t, st[1])
        ttext(cr, "SEASONS: ALL OVER THE SHOP", W / 2, 1220, 62, Y, t, st[1] + 3.0)
    elif i == 4:
        ttext(cr, "CORAL SPAWNING", W / 2, 240, 110, Y, t, .5, st[1] + 1.2)
        ttext(cr, "SET OFF BY MOONLIGHT", W / 2, 350, 70, WH, t, 1.5, st[1] + 1.2)
        ttext(cr, "PARTY: CANCELLED", W / 2, 260, 100, RD, t, st[1] + 1.6)
    elif i == 5:
        ttext(cr, "4.5 BILLION YEARS AGO", W / 2, 230, 80, WH, t, .4, st[1] - .1)
        ttext(cr, "A MARS-SIZED PLANET", W / 2, 330, 84, Y, t, 1.2, st[1] - .1)
        ttext(cr, "SPLATTER -> MOON", W / 2, 260, 110, Y, t, st[1] + .3)
        ttext(cr, "MENTAL.", W / 2, 390, 120, RD, t, st[1] + 2.8)
    elif i == 6:
        ttext(cr, "STRANGER EARTH", W / 2, 240, 120, Y, t, 1.5, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF IT NEVER", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "STOPPED RAINING?", W / 2, 460, 100, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
