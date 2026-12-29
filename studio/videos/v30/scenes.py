import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def o2(o, t, n, ctr, rad, seed=3, sc=.09, col=(.95, .2, .2)):
    rr = np.random.default_rng(seed)
    for k in range(n):
        a = t * rr.uniform(.3, .8) + rr.uniform(0, 6.28); r = rad * rr.uniform(.4, 1.0)
        c = (ctr[0] + r * math.cos(a), ctr[1] + rr.uniform(-.8, 1.2) + .2 * math.sin(t + k), ctr[2] + r * math.sin(a) * .5)
        R = rotm(t + k, k, 0)
        o.append(E(part(c, R, (-sc * .7, 0, 0)), sc, R, col, mat=13)); o.append(E(part(c, R, (sc * .7, 0, 0)), sc, R, col, mat=13))
def park(o, seed=1):
    o.append(ground((.3, .5, .2))); rr = np.random.default_rng(seed)
    for k in range(6): o += tree_r((rr.uniform(-10, 10), 0, rr.uniform(8, 20)), 1.3, seed=k)
def dragonfly(c, s_, R, t):
    o = [E(c, (1.1 * s_, .09 * s_, .09 * s_), R, (.15, .45, .55), mat=13), E(part(c, R, (1.1 * s_, 0, 0)), (.18 * s_, .16 * s_, .2 * s_), R, (.15, .45, .55), mat=13)]
    for ez in (-1, 1): o.append(E(part(c, R, (1.2 * s_, .08 * s_, ez * .12 * s_)), .09 * s_, R, (.1, .7, .3), mat=13))
    fl = .35 * math.sin(t * 40)
    for x in (.55, .2):
        for ez in (-1, 1):
            Rw = R @ rotm(ez * fl, 0, 0)
            o.append(E(part(c, R, (x * s_, .1 * s_, ez * .75 * s_)), (.18 * s_, .02 * s_, .7 * s_), Rw, (.8, .9, 1), mat=3, fade=.35))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -3.8); tgt = (0, 1.0, 3)
    if i in (0, 1, 4, 6):
        park(o, i + 1)
        bounce = abs(math.sin(t * 5)) * .35 * ease(t, .3, .5) if i == 1 else 0
        bc = stand(-.2, 1.6, .12 + bounce); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=(.5 * ease(t, st[1], 1) if i == 4 else 0), smile=not (i == 4 and t > st[1]))
        o2(o, t, 12 if i != 4 else 26, (bc[0], bc[1], bc[2] + .6), 1.6 if i != 4 else 1.0)
        if i == 1: o += sparkles((bc[0], bc[1] + .3, bc[2]), t, n=14, r=.8)
        if i == 6: dp = stand(.85, 1.3, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .35
    elif i == 2:
        park(o, 3); burn = ease(t, 1.0, 3)
        rr = np.random.default_rng(4)
        for k in range(5):
            c = (-3 + k * 1.6, 0, 6 + (k % 2) * 2); o += tree_r(c, 1.1, col=(.16, .3, .12) if burn < .4 else (.12, .1, .07), seed=k)
            for j in range(3):
                fy = 1.0 + j * .9 + .15 * math.sin(t * 9 + k + j)
                o.append(E((c[0] + .2 * math.sin(t * 7 + j), fy, c[2] - .2), (.45 - .1 * j, .6, .4), None, (2.2, .42 - .1 * j, .06), emit=1.5 * burn, fade=.6 * burn))
        sp = (.9, .35, 2.2); o.append(E(sp, .05, None, (2.4, 1.6, .5), emit=3 * (1 - ease(t, .9, .3))))
        bc = stand(-.2, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6 * burn, smile=burn < .3, red=.2 * burn)
        cam = (.3 + d[0], .85 + d[1], -3.6); tgt = (0, 1.1, 4)
        B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .35
    elif i == 3:
        o.append(ground((.28, .4, .2))); o += street(z_front=5.0)
        o.append(BX((-2.2, 3.0, 6.4), (1.0, .25, .04), None, (.1, .15, .45), emit=.5))
        tray_of_chips(o, (.55, .95, .9)); o.append(BX((.55, .47, .9), (.05, .47, .05), None, (.4, .4, .42)))
        fx = lerp(2.5, -1.5, ease(t, .6, 6)); fc = (fx, 1.9 + .2 * math.sin(t * 2), 1.3)
        o += dragonfly(fc, 1.0, rotm(0, math.pi, .1 * math.sin(t * 3)), t)
        bc = stand(-.45, 2.0); o += blob(bc, s, face_cam(bc, fc, (0, 1, 0)), astro=False, squint=.3)
        cam = (.2 + d[0], .9 + d[1], -3.4); tgt = (0, 1.25, 3)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .35
    elif i == 5:
        sky = 5; light = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3)); sd = light[0]
        o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8))
        rr = np.random.default_rng(6)
        for k in range(90):
            p_ = (rr.uniform(-3, 3), rr.uniform(-1.5, 3.5) + .1 * math.sin(t + k), rr.uniform(0, 6))
            o.append(E(p_, rr.uniform(.02, .05), None, (.3, 1.2, .5), emit=1.0 + .6 * math.sin(t * 2 + k)))
        bc = (-.3, .75 + .1 * math.sin(t), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (.3 + d[0], .6 + d[1], -3.4); tgt = (0, .6, 3)
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF OXYGEN", "DOUBLED?")
        p = int(lerp(21, 42, ease(t, st[1] + .3, 2)))
        ttext(cr, f"OXYGEN: {p}%", W / 2, 260, 120, Y, t, st[1] + .1)
    elif i == 1:
        ttext(cr, "FULL OF BEANS", W / 2, 250, 120, Y, t, .4)
        ttext(cr, "(AT FIRST)", W / 2, 370, 80, WH, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "FIRE LOVES IT", W / 2, 240, 120, RD, t, .4, st[1] - .1)
        ttext(cr, "FASTER + HOTTER", W / 2, 360, 96, Y, t, 1.4, st[1] - .1)
        ttext(cr, "ONE SPARK...", W / 2, 260, 120, RD, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "300 MILLION", W / 2, 230, 110, Y, t, .4, 3.0)
        ttext(cr, "YEARS AGO", W / 2, 345, 100, WH, t, .8, 3.0)
        ttext(cr, "SEAGULL-SIZED", W / 2, 230, 110, CY, t, 3.2, st[1] - .1)
        ttext(cr, "AT THE CHIPPY", W / 2, 260, 120, Y, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "YEARS OF EXTRA OXYGEN?", W / 2, 240, 74, WH, t, .4, st[1] - .1)
        ttext(cr, "NOT GREAT FOR LUNGS", W / 2, 355, 82, RD, t, 1.6, st[1] - .1)
        ttext(cr, "TOO MUCH OF", W / 2, 240, 104, WH, t, st[1] + .1)
        ttext(cr, "A GOOD THING", W / 2, 355, 104, Y, t, st[1] + .4)
    elif i == 5:
        ttext(cr, "~HALF YOUR OXYGEN", W / 2, 230, 90, WH, t, .4)
        ttext(cr, "= TINY PLANKTON", W / 2, 345, 100, (.4, 1, .5), t, 1.4)
        ttext(cr, "CHEERS, PLANKTON", W / 2, 460, 76, Y, t, st[1] + .2)
    elif i == 6:
        ttext(cr, "MASSIVE BUGS", W / 2, 240, 110, Y, t, .5, st[1] - .1)
        ttext(cr, "+ EVERYTHING ON FIRE", W / 2, 355, 78, RD, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU WERE", "100 M TALL?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
