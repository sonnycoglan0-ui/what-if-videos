import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def sun(o, c, r, t):
    o.append(E(c, r, None, (1, .78, .4), emit=4)); o.append(E(c, r * 1.15, None, (1, .6, .2), emit=1.5, fade=.25))
    for k in range(16):
        f = k / 15; a = math.pi * f; amp = 1 + .3 * math.sin(t * 2)
        o.append(E((c[0] - r * .7 + 1.4 * r * f * .6, c[1] + r * .75 + .9 * amp * math.sin(a), c[2] - r * .6), .14, None, (1, .6, .2), emit=4))
def aurora(o, t, z=14, n=34):
    for k in range(n):
        x = -7 + 14 * k / n; y = 5.5 + .5 * math.sin(k * .5 + t); h = 2.2 + .8 * math.sin(k * .3 + t * .7)
        o.append(E((x, y, z + 1.5 * math.sin(k * .25 + t * .3)), (.28, h, .1), None, (.2, 1, .5) if k % 5 else (.7, .3, 1), emit=1.6, fade=.35))
def poles(o, t, spark):
    for k in range(4):
        x = -2.4 + 1.8 * k; o.append(BX((x, 1.3, 5), (.06, 1.3, .06), None, (.35, .25, .15), mat=4)); o.append(BX((x, 2.45, 5), (.35, .03, .03), None, (.35, .25, .15), mat=4))
    for y in (2.48,): o.append(BX((0, y, 5), (3.5, .008, .008), None, (.1, .1, .1)))
    if spark:
        rr = np.random.default_rng(int(t * 10))
        for k in range(10): o.append(E((rr.uniform(-2.5, 2.5), 2.48 + rr.uniform(-.1, .1), 5), .05, None, (.6, .8, 1), emit=8))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .4, 7)
    if i == 0:
        sun(o, (.6, .9, 10), 2.4, t)
        bc = (-.7, -.4 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, shades=True); o.append(helmet(bc, s))
    elif i == 1:
        sun(o, (1.5, 2.0, 14), 2.4, t); rr = np.random.default_rng(2)
        for k in range(50):
            ph = (rr.random() + t * .25) % 1; p0 = np.array((1.5, 2.0, 14)); p1 = np.array((rr.uniform(-2, 2), rr.uniform(-1.5, 1.5), 1))
            p = p0 * (1 - ph) + p1 * ph; o.append(E(tuple(p), .04 + .03 * ph, None, (1, .7, .4), emit=3, fade=.8))
        bc = (-.7, -.4 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=-.3); o.append(helmet(bc, s))
    elif i == 2:
        earth(o, (.3, -2.6, 9), 3.2, t); a = t * .2
        sc = (.4 + .4 * math.cos(a), 1.5, 4.5); o += satellite(sc, .55, rotm(0, a, .25 * math.sin(t * 9)))
        if int(t * 6) % 2:
            for k in range(5): o.append(E((sc[0] + .4 * math.cos(k), sc[1] + .3 * math.sin(k * 2), sc[2] - .3), .04, None, (.6, .8, 1), emit=7))
        bc = (-.7, -.2 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.4); o.append(helmet(bc, s))
    elif i == 3:
        E0 = (.4, .3, 8); earth(o, E0, 1.6, t)
        for side in (-1, 1):
            for L_ in (2.2, 3.0, 3.8):
                for k in range(18):
                    th = .25 + (math.pi - .5) * k / 17; r_ = L_ * math.sin(th) ** 2
                    o.append(E((E0[0] + side * r_ * math.sin(th), E0[1] + r_ * math.cos(th), E0[2] - .3), .045, None, (.4, .7, 1), emit=4))
        rr = np.random.default_rng(5)
        for k in range(24):
            ph = (rr.random() + t * .35) % 1; y = rr.uniform(-2, 2.5); x = 6 - 9 * ph
            if abs(x - E0[0]) < 3.2: y = y + (1 if y > .3 else -1) * (3.2 - abs(x - E0[0])) * .9
            o.append(E((x, y, E0[2] - .5), .05, None, (1, .7, .4), emit=3))
        bc = (-.75, -.6 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True); o.append(helmet(bc, s))
    elif i in (4, 6):
        sky = 4; light = NIGHT; o.append(ground((.12, .18, .1))); aurora(o, t, 18)
        o.append(BX((0, -.4, 6.5), (30, .45, 1.2), None, (.05, .1, .14), mat=16))
        bc = stand(-.35, 3.4); o += blob(bc, s, face_cam(bc, (.2, 1.0, -2.6), (0, 1, 0)) @ rotm(-.35, 0, 0), astro=False)
        if i == 6: dp = stand(.5, 3.1, .12); o += duck(dp, .26, face_cam(dp, (.2, 1.0, -2.6), (0, 1, 0)) @ rotm(-.4, 0, 0))
        cam = (.2 + d[0], 1.0 + d[1], -2.6); tgt = (0, 1.5, 8)
    else:
        sky = 4; light = NIGHT; o.append(ground((.3, .3, .2))); aurora(o, t, 18); poles(o, t, int(t * 4) % 3 != 0)
        bc = stand(-.3, 2.2); o += blob(bc, s, face_cam(bc, (.2, 1.2, -2.6), (0, 1, 0)), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.2 + d[1], -2.6); tgt = (0, 1.6, 6)
    B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF A SOLAR", "FLARE HIT EARTH?")
        ttext(cr, "SUN TANTRUM", W / 2, 260, 116, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "HUGE BURST", W / 2, 230, 116, Y, t, .4); ttext(cr, "OF ENERGY", W / 2, 345, 116, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "SATELLITES +", W / 2, 230, 110, WH, t, .4); ttext(cr, "POWER GRIDS: HIT", W / 2, 345, 96, RD, t, 1.0)
    elif i == 3:
        ttext(cr, "MAGNETIC FIELD", W / 2, 230, 110, CY, t, .4); ttext(cr, "= OUR SHIELD", W / 2, 345, 110, WH, t, 1.0)
    elif i == 4:
        ttext(cr, "NORTHERN LIGHTS", W / 2, 230, 100, (.4, 1, .6), t, .4); ttext(cr, "OVER THE TYNE", W / 2, 345, 104, WH, t, 1.2)
    elif i == 5:
        ttext(cr, "1859:", W / 2, 230, 120, Y, t, .4); ttext(cr, "CARRINGTON EVENT", W / 2, 345, 92, WH, t, 1.0)
    else:
        ttext(cr, "PRETTY SKY", W / 2, 240, 116, (.4, 1, .6), t, .4, st[1] - .1); ttext(cr, "BROKEN GADGETS", W / 2, 355, 100, RD, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "AT THE NORTH POLE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
