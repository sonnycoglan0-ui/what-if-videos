import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.03, .03, .04))

def streaks(o, t, n=40, sp=6., col=(.6, .9, 1.4), seed=1, dirx=1):
    rr = np.random.default_rng(seed)
    for k in range(n):
        y, z = rr.uniform(-3, 4), rr.uniform(1, 12); x = 8 - ((rr.random() + t * sp / 16) % 1) * 16
        o.append(E((x * dirx, y, z), (.9, .012, .012), None, col, emit=1.2, fade=.6))
def lightship(c, t, R=None):
    R = rotm(0, 0, 0) if R is None else R
    o = [E(c, (.9, .28, .32), R, (.85, .87, .9), mat=13), E(part(c, R, (.55, .12, 0)), (.35, .2, .26), R, (.5, .8, 1), mat=3, fade=.3)]
    o.append(E(part(c, R, (-1.0, 0, 0)), (.25 + .05 * math.sin(t * 30), .16, .18), R, (.6, .9, 1.6), emit=2.0))
    for z in (-1, 1): o.append(BX(part(c, R, (-.4, -.1, z * .45)), (.25, .03, .18), R, (.85, .2, .25), mat=13))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -5.5); tgt = (0, .5, 3)
    if i in (0, 3):
        streaks(o, t, sp=6 if i == 0 else 3 + 6 * ease(t, .5, 8))
        sc = (0, .2 + .05 * math.sin(t * 2), 1.5); o += lightship(sc, t, rotm(0, 0, .05 * math.sin(t)))
        bc = (.45, .62, 1.5); o += blob(bc, s * .55, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=(.2 if i == 0 else .3 + .5 * ease(t, 1, 6)), stretch=1.)
        if i == 0: o.append(E((-6, -1, 14), 3.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        cam = (.4 + d[0], 1.0 + d[1], -3.6); tgt = (0, .5, 1.5)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .25
    elif i == 1:
        o.append(E((0, 0, 6), 2.2, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        for k in range(48):
            a = k / 48 * 2 * math.pi - t * 18; r = 2.7
            o.append(E((r * math.cos(a), .4 * math.sin(a), 6 + r * math.sin(a) * .9), .05, None, (.6, .95, 1.5), emit=2.0, fade=.25 + .75 * (k / 48)))
        bc = (-1.35, 1.0 + .06 * math.sin(t), 2.2); cam = (0 + d[0], .8 + d[1], -5.5); tgt = (0, .6, 6)
        o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.5 * ease(t, st[1] + .4, .4))
        B.FOCUS['d'] = 8; B.FOCUS['k'] = .15
    elif i == 2:
        sunp = ease(t, st[1] - .2, 1.0)
        o.append(E((-3.2 + -3 * sunp, -.3, 7), 1.4, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        o.append(E((2.6 + 4 * sunp, .8, 9), .5, rotm(0, t * .1, 0), (.75, .74, .72), mat=17))
        if sunp > 0: o.append(E((lerp(12, 3.2, sunp), 1.6, 16), 2.6, None, (1.4, 1.0, .45), emit=1.3 * sunp))
        ph = (t * .6) % 1 if t < st[1] - .2 else (t * .25) % 1
        a0, a1 = ((-2.0, -.1, 7), (2.2, .75, 9)) if t < st[1] - .2 else ((-4.6, -.1, 7), (1.5, 1.4, 14))
        o.append(E(lerp(a0, a1, ph), .1, None, (1.8, 1.7, 1.2), emit=3.0))
        bc = (-.2, -.9 + .06 * math.sin(t), 2.0); cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .3, 6)
        o += blob(bc, s * .8, face_cam(bc, cam, (0, 1, 0)), astro=True)
        B.FOCUS['d'] = 7; B.FOCUS['k'] = .15
    elif i == 4:
        sky = 3; light = DAY; sd = SUN; street_set(o)
        back = ease(t, st[1] - .3, .8)
        bc = stand(-.5, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.3 * back)
        if back > 0:
            mc = stand(.6, 1.3, .12 - .06); Rm = face_cam(mc, cam, (0, 1, 0)) @ rotm(0, -.4, 0)
            o += blob(mc, s * .92 * back + .001, Rm, col=(.45, .6, 1.0), astro=False, squint=.6)
            o.append(E(part(mc, Rm, (0, -.22 * s, -.9 * s)), (.42 * s, .1 * s, .06 * s), Rm, (.95, .95, .95)))
            for ex in (-1, 1): o.append(E(part(mc, Rm, (ex * .35 * s, .32 * s, -.85 * s)), (.17 * s, .04 * s, .05 * s), Rm, (.95, .95, .95)))
            o.append(BX((mc[0] + .5, .5, mc[2] - .1), (.018, .45, .018), rotm(0, 0, -.1), (.4, .25, .12)))
        cam = (.2 + d[0], 1.3 + d[1], -4.0); tgt = (0, .9, 3)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .4
    elif i == 5:
        o.append(E((-2.5, -.5, 10), .6, None, (1.4, 1.0, .45), emit=1.4)); o.append(E((4.0, 3.5, 40), .3, None, (1.4, .55, .3), emit=1.4))
        ph = (t * .08) % 1; o.append(E(lerp((-1.9, -.4, 10.5), (3.8, 3.4, 39), ph), .06, None, (1.8, 1.7, 1.2), emit=3.0))
        bc = (.6, .25 + .06 * math.sin(t), 1.0); cam = (0 + d[0], .8 + d[1], -5); tgt = (0, .6, 8)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.4)
        B.PROJ["sun"] = project(cam, tgt, fov, (-2.5, -.5, 10)); B.PROJ["star"] = project(cam, tgt, fov, (4.0, 3.5, 40))
        B.FOCUS['d'] = 6; B.FOCUS['k'] = .15
    elif i == 6:
        streaks(o, t, n=24, sp=2)
        bc = (-.6, .4 + .08 * math.sin(t * 1.2), .5); cam = (0 + d[0], .8 + d[1], -5); tgt = (0, .5, 5)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        dp = (.3, .1 + .06 * math.sin(t * 1.5 + 1), .2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU WENT", "LIGHT SPEED?")
        km = int(lerp(0, 300000, ease(t, st[1] + .1, 2)))
        ttext(cr, f"{km:,} KM/S", W / 2, 260, 110, Y, t, st[1] + .1)
    elif i == 1:
        n = lerp(0, 7.5, ease(t, .5, 2.5))
        ttext(cr, f"{n:.1f}× ROUND EARTH", W / 2, 230, 92, Y, t, .4, st[1] - .1)
        ttext(cr, "EVERY SECOND", W / 2, 345, 92, WH, t, 1.0, st[1] - .1)
        ttext(cr, "DON'T BLINK", W / 2, 260, 120, CY, t, st[1] + .3)
    elif i == 2:
        ttext(cr, "MOON: 1.3 SEC", W / 2, 240, 110, WH, t, .4, st[1] - .2)
        ttext(cr, "SUN: ~8 MIN", W / 2, 240, 120, Y, t, st[1] + .1)
    elif i == 3:
        p = lerp(50, 99.99, eout(t, .5, 7))
        ttext(cr, f"SPEED: {p:.2f}%", W / 2, 240, 100, Y, t, .4)
        ttext(cr, "NEVER QUITE 100", W / 2, 355, 92, RD, t, st[1] + .4)
    elif i == 4:
        ttext(cr, "YOUR CLOCK: SLOW", W / 2, 230, 92, CY, t, .4, st[1] - .3)
        ttext(cr, "HOME: NORMAL", W / 2, 340, 92, WH, t, 1.2, st[1] - .3)
        ttext(cr, "YOUR MATE:", W / 2, 230, 100, WH, t, st[1] + .2)
        ttext(cr, "...OLDER THAN YOU", W / 2, 345, 88, Y, t, st[1] + .9)
    elif i == 5:
        sx, sy = B.PROJ.get("sun", (300, 900)); px, py = B.PROJ.get("star", (600, 600))
        ttext(cr, "SUN", clamp(sx, 120, W - 120), sy + 90, 50, Y, t, .4)
        ttext(cr, "NEXT STAR", clamp(px, 200, W - 200), py + 70, 46, WH, t, .9)
        ttext(cr, "4+ YEARS", W / 2, 240, 130, Y, t, .5)
        ttext(cr, "AT LIGHT SPEED", W / 2, 365, 84, WH, t, 1.2)
        ttext(cr, "SPACE IS MASSIVE", W / 2, 480, 70, CY, t, st[1] + .2)
    elif i == 6:
        ttext(cr, "NOT QUITE...", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        ttext(cr, "BUT CLOSE = MINT", W / 2, 360, 96, Y, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF AN", "ASTEROID HIT?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
