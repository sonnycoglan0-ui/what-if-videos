import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
SOIL = (.3, .21, .13)

def ant(c, s, R, t=0., walk=0.):
    K = (.09, .05, .035); o = []
    o.append(E(part(c, R, (.9 * s, .15 * s, 0)), (.42 * s, .36 * s, .34 * s), R, K, mat=13))           # head
    o.append(E(part(c, R, (.2 * s, .12 * s, 0)), (.42 * s, .2 * s, .2 * s), R, K, mat=13))              # thorax
    o.append(E(part(c, R, (-.25 * s, .1 * s, 0)), (.1 * s, .14 * s, .1 * s), R, K, mat=13))             # waist
    o.append(E(part(c, R, (-.85 * s, .2 * s, 0)), (.6 * s, .42 * s, .42 * s), R @ rotm(0, 0, -.15), K, mat=13))  # abdomen
    for ez in (-1, 1):
        o.append(E(part(c, R, (1.18 * s, .25 * s, ez * .2 * s)), .07 * s, R, (.02, .02, .02)))
        o.append(E(part(c, R, (1.25 * s, .65 * s, ez * .35 * s)), (.04 * s, .4 * s, .04 * s), R @ rotm(ez * .5, 0, -.5 + .1 * math.sin(t * 6 + ez)), K))
        for k in range(3):
            sw = .35 * math.sin(walk + k * 2.1 + (0 if ez > 0 else math.pi))
            o.append(E(part(c, R, ((.45 - k * .28) * s + sw * .15 * s, -.15 * s, ez * .45 * s)), (.04 * s, .45 * s, .04 * s), R @ rotm(ez * .9, 0, sw), K))
    return o

def grass(seed=1, n=70, area=(-14, 14, 1, 30), h=(4, 9)):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        x, z = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3]); hh = rr.uniform(*h)
        if abs(x) < 2.2 and z < 6: x += 4 * (1 if x >= 0 else -1)
        col = tuple(np.array((.22, .48, .14)) * rr.uniform(.75, 1.2))
        o.append(E((x, hh * .5, z), (.22, hh * .5, .04), rotm(rr.uniform(-.15, .15), rr.uniform(0, 3), rr.uniform(-.25, .25)), col, mat=4))
    return o

def pebbles(seed=2, n=18):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        x, z = rr.uniform(-10, 10), rr.uniform(2, 20); s = rr.uniform(.3, 1.4)
        if abs(x) < 2.5 and z < 5: continue
        o.append(E((x, s * .35, z), (s, s * .7, s * .85), rotm(rr.uniform(0, 3), rr.uniform(0, 3), 0), tuple(np.array((.55, .5, .45)) * rr.uniform(.7, 1.2)), mat=4))
    return o

def soil(): return BX((0, -.5, 0), (3000, .5, 3000), None, SOIL, mat=8)

def cat_head(c, r, t, blink=0.):
    F = (.85, .5, .2); o = [E(c, (r, r * .85, r * .9), None, F, mat=4)]
    for ex in (-1, 1):
        o.append(E((c[0] + ex * .6 * r, c[1] + .85 * r, c[2]), (.3 * r, .45 * r, .15 * r), rotm(0, 0, ex * -.3), F, mat=4))
        o.append(E((c[0] + ex * .38 * r, c[1] + .15 * r, c[2] - .78 * r), (.18 * r, .2 * r * (1 - blink) + .01, .08 * r), None, (.55, .8, .25), emit=.15))
        o.append(E((c[0] + ex * .38 * r, c[1] + .15 * r, c[2] - .84 * r), (.05 * r, .17 * r * (1 - blink) + .01, .04 * r), None, (.02, .02, .02)))
    o.append(E((c[0], c[1] - .15 * r, c[2] - .88 * r), (.09 * r, .06 * r, .05 * r), None, (.9, .5, .55)))
    return o

def raindrop(c, r): return E(c, (r, r * 1.05, r), None, (.6, .8, 1), fade=.35, mat=3)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 1.3 + d[1], -6); tgt = (0, 1.0, 3)
    s = .45
    if i == 0:
        o.append(soil()); o += grass(); o += pebbles()
        bc = (-.4, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.5 * ease(t, st[1] + 2.0, .4), 0)
        o += blob(bc, s, R, astro=False, smile=t < st[1] + 2, squint=.6 * (t > st[1] + 2.3))
        ap = (1.0 + .2 * math.sin(t * .5), .3, .4); o += ant(ap, .55, face_cam(ap, cam, (0, 1, 0)) @ rotm(0, -math.pi / 2 + .5, 0), t, t * 6)
        rise = eout(t, st[1] + 1.4, 1.4)
        o += cat_head((1.8, lerp(-9, 4.2, rise), 24), 8.0, t, blink=1 if st[1] + 4.0 < t < st[1] + 4.15 else 0)
        B.FOCUS['d'] = 6.1; B.FOCUS['k'] = 1.6
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        land = st[1] + 3.0
        y = max(0, lerp(14, 0, clamp(t / land)))
        bc = (.3 * math.sin(t * 1.3), s * .93 + y, 0)
        R = face_cam(bc, (0, bc[1] + 1, -6), (0, 1, 0)) @ rotm(.15 * math.sin(t * 2), 0, .2 * math.sin(t * 1.7) * (y > 0))
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.5, .5, .5), mat=8))
        o += arch_bridge(45, 40, 22, 0); o += river(30, 10, (.05, .14, .18))
        o += blob(bc, s, R, astro=False, smile=True, squint=.3 * (y > 0))
        for k in range(5):   # bits of fluff drifting with him
            fp = (bc[0] + 1.5 * math.cos(k * 1.3 + t * .4), bc[1] + .6 * math.sin(k * 2 + t), 1.2 + .4 * k)
            o.append(E(fp, .06, None, (1, 1, 1), fade=.5))
        cam = (.6 + d[0], bc[1] + .5 + d[1], -6); tgt = (0, bc[1] + .1, 3)
        walk = clamp((t - land - .4) / 2) if t > land else 0
        if walk: bc2 = (bc[0] + 1.5 * walk, bc[1], bc[2])
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = 1.0
        B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["y"] = y
    elif i == 2:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.75, .72, .66), mat=8))
        for k in range(-3, 4): o.append(BX((k * 9.0, .005, 10), (.12, .005, 40), None, (.35, .33, .3)))   # floor tile grout
        for k in range(0, 5): o.append(BX((0, .005, k * 9.0 - 1.5), (40, .005, .12), None, (.35, .33, .3)))
        lift = ease(t, st[1] + 2.3, 1.0)
        bc = (.3, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.5 * (st[1] + 2 < t < st[1] + 3.2), smile=t > st[1] + 3.2)
        chip = (lerp(1.9, .3, lift), lerp(.45, 1.27, lift), lerp(.6, 0, lift)); light = ((-50, 60, -60), (2.2, 2.0, 1.75), (.12, .14, .2)); sd = light[0]
        o.append(BX(chip, (1.6, .38, .38), rotm(0, .4 * (1 - lift), .05 * math.sin(t * 3) * lift), (.92, .72, .32), mat=4))
        ap = (2.6, .3, 2.0); o += ant(ap, .5, rotm(0, 2.4, 0), t, t * 7)
        o.append(E(part(ap, rotm(0, 2.4, 0), (.8 * .5, .5, 0)), (.32, .2, .25), None, (.95, .92, .85), mat=4))   # its crumb
        # EASTER EGG: the duck — now normal-sized, so absolutely massive
        o += duck((-6, 4.5, 22), 9.0, rotm(0, .6, 0))
        cam = (.4 + d[0], 2.3 + d[1], -6.2); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = 1.3
        B.PROJ["chip"] = project(cam, tgt, fov, chip)
    elif i == 3:
        o.append(soil()); o += grass(5, 50); o += pebbles(6, 10)
        stick = st[0] + 2.2
        bc = (-.2, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        grab = ease(t, stick, .6) * (1 - ease(t, st[1] - .4, .5))
        o += blob(bc, s, R, astro=False, squint=.7 * grab, smile=grab < .3)
        if t < st[1]:
            dp = (lerp(1.6, bc[0] + .05, ease(t, .8, 1.4)), lerp(2.6, bc[1] + .2, ease(t, .8, 1.4)), 0)
            o.append(raindrop(dp, lerp(.35, .62, grab)))
        rr = np.random.default_rng(3)
        if t > st[1] - .3:
            for k in range(9):   # rain: beach-ball drops falling
                x, z = rr.uniform(-4, 4), rr.uniform(.5, 10); ph = (t * .9 + k * .37) % 1
                o.append(raindrop((x, 9 - ph * 10, z), .55))
            big = (.6, lerp(9, .5, clamp((t - st[1] - 3.3) / .7)), .3)
            if t > st[1] + 3.3: o.append(raindrop(big, .8))
        cam = (.4 + d[0], 1.5 + d[1], -5.6); tgt = (0, 1.2, 3)
        B.FOCUS['d'] = 5.7; B.FOCUS['k'] = 1.2
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 4:
        o.append(soil()); o += grass(8, 55); o += pebbles(9, 12)
        cold = ease(t, .5, 3)
        shiv = .025 * math.sin(t * 45) * cold
        bc = (-.2 + shiv, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        chew = int(t * 7) % 2 == 0 and t < st[1]
        o += blob(bc, s, R, astro=False, col=lerp((1, .42, .6), (.7, .75, 1), cold * .8), squint=.4, smile=not chew)
        rr = np.random.default_rng(4)
        for k in range(12):
            if k / 12 < 1 - clamp(t / st[1]): o.append(E((.9 + rr.uniform(-.4, .4), .12, -.3 + rr.uniform(-.4, .4)), .1, rotm(k, k, 0), (.9, .75, .45), mat=4))
        blur = ease(t, st[1] + 1.0, .8)
        B.FOCUS['d'] = lerp(6.0, 60, blur); B.FOCUS['k'] = lerp(1.2, 4.0, blur)
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        o.append(soil()); o += grass(11, 40); o += pebbles(12, 8)
        cam = (.5 + d[0], 3.6 + d[1], -6.5); tgt = (0, .3, 3)
        for k in range(26):   # the march
            u = (t * .55 + k * .9) % 24 - 12; z = 1.0 + .35 * math.sin(u * .4) + (k % 2) * .25
            ap = (u, .28, z + 1.5); o += ant(ap, .45, rotm(0, -math.atan2(.14 * math.cos(u * .4), 1), 0), t, t * 7 + k)
        join = st[1] + 2.5
        bx = lerp(-1.6, 1.4, clamp((t - join) / 6)) if t > join else -1.6
        bc = (bx, s * .93, .9); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False)
        if t > join - .5:
            for ez in (-1, 1): o.append(E(part(bc, R, (ez * .25 * s, 1.15 * s, 0)), (.03 * s, .35 * s, .03 * s), R @ rotm(0, 0, ez * -.35), (.1, .06, .04)))
        B.FOCUS['d'] = 7.5; B.FOCUS['k'] = .9
    elif i == 6:
        sky = 3.3; SUNS = (60, 22, 400); light = (SUNS, (1.8, 1.15, .7), (.1, .09, .14)); sd = SUNS
        o.append(soil()); o += grass(14, 60); o += pebbles(15, 10)
        o += duck((5, 4.5, 30), 9.0, rotm(0, .3, 0))
        ax = lerp(-2.5, 1.5, clamp(t / 11)); ap = (ax, .32, .8); Ra = rotm(0, 0, 0); o += ant(ap, .8, Ra, t, t * 6)
        bc = part(ap, Ra, (.0, .62 + s * .9, 0)); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, shades=True)
        cam = (ax - .6 + d[0], 1.5 + d[1], -5.6); tgt = (ax + .4, 1.2, 4)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = 1.2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU SHRANK", W / 2, 360, 90, WH, t, .6, st[1] - .2)
        ttext(cr, "TO THE SIZE OF AN ANT?", W / 2, 470, 78, CY, t, .9, st[1] - .2)
        mm = lerp(1700, 3, ease(t, st[1] + .1, 1.2))
        ttext(cr, f"{mm / 1000:.2f} M" if mm > 100 else f"{round(mm)} MM", W / 2, 260, 150, Y, t, st[1], st[1] + 2.6)
        ttext(cr, "THE CAT.", W / 2, 260, 140, RD, t, st[1] + 2.8, st[2] - .1)
        ttext(cr, "LET'S HAVE A LOOK", W / 2, 260, 96, CY, t, st[2])
    elif i == 1:
        ttext(cr, "FALLING: HARMLESS", W / 2, 240, 90, Y, t, .5, st[1] - .1)
        ttext(cr, "AIR SLOWS YOU DOWN", W / 2, 350, 70, WH, t, 2.0, st[1] - .1)
        ttext(cr, "TYNE BRIDGE DROP", W / 2, 240, 90, Y, t, st[1] + .2)
        ttext(cr, "NOT A SCRATCH", W / 2, 350, 90, CY, t, st[1] + 3.2)
    elif i == 2:
        ttext(cr, "MEGA STRONG", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "(for your size)", W / 2, 350, 60, WH, t, 1.4, st[1] - .1)
        ttext(cr, "1 CHIP = 1 SOFA", W / 2, 240, 110, Y, t, st[1] + .3)
        ttext(cr, "MINT.", W / 2, 370, 130, CY, t, st[1] + 3.4)
    elif i == 3:
        ttext(cr, "WATER = DANGER", W / 2, 240, 110, RD, t, .5, st[1] - .1)
        ttext(cr, "CLINGS LIKE JELLY", W / 2, 350, 76, WH, t, 2.4, st[1] - .1)
        ttext(cr, "RAINDROP = BEACH BALL", W / 2, 240, 84, Y, t, st[1] + .2)
        ttext(cr, "SERIOUS BOTHER.", W / 2, 350, 90, RD, t, st[1] + 3.6)
    elif i == 4:
        ttext(cr, "FREEZING", W / 2, 240, 130, CY, t, .5, st[1] - .1)
        ttext(cr, "+ STARVING", W / 2, 360, 110, Y, t, 2.2, st[1] - .1)
        ttext(cr, "EYESIGHT:", W / 2, 240, 110, WH, t, st[1] + .3)
        ttext(cr, "BLURRY", W / 2, 360, 140, Y, t, st[1] + 1.2)
    elif i == 5:
        n = ease(t, .8, 2.5)
        ttext(cr, "ANTS ON EARTH:", W / 2, 240, 96, WH, t, .5, st[1] - .1)
        ttext(cr, f"{int(20 * n)} QUADRILLION", W / 2, 360, 96, Y, t, .8, st[1] - .1)
        ttext(cr, "20,000,000,000,000,000", W / 2, 460, 60, CY, t, 3.3, st[1] - .1)
        ttext(cr, "2.5 MILLION EACH", W / 2, 240, 106, Y, t, st[1] + .3)
        ttext(cr, "(+1 blob)", W / 2, 360, 70, WH, t, st[1] + 3.0)
    elif i == 6:
        ttext(cr, "FREE FALLS: AYE", W / 2, 240, 96, Y, t, 2.6, st[1] - .1)
        ttext(cr, "RAIN: ABSOLUTELY NOT", W / 2, 350, 76, RD, t, 4.2, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF YOU COULD", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "STOP TIME?", W / 2, 460, 120, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
