import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
LOW = ((-300, 60, -200), (1.7, 1.2, .8), (.25, .22, .3))

def clock(o, c, t, r=.45, spin=1.):
    o.append(E(c, (r, r, .04), None, (.97, .97, .95), mat=13)); o.append(E((c[0], c[1], c[2] + .02), (r * 1.08, r * 1.08, .03), None, (.85, .2, .25), mat=13))
    for k in range(12): a = k / 12 * 2 * math.pi; o.append(E((c[0] + .82 * r * math.sin(a), c[1] + .82 * r * math.cos(a), c[2] - .045), .025, None, (.1, .1, .1)))
    for L_, w, sp in ((.55, .025, 1), (.8, .015, 12)):
        a = t * sp * spin; o.append(BX((c[0] + .5 * L_ * r * math.sin(a), c[1] + .5 * L_ * r * math.cos(a), c[2] - .05), (w, .5 * L_ * r, .01), rotm(0, 0, -a), (.1, .1, .1)))
def owl(o, c, t, sq=0.):
    o.append(E(c, (.35, .45, .3), None, (.55, .38, .22), mat=4)); o.append(E((c[0], c[1] - .05, c[2] - .2), (.25, .3, .12), None, (.85, .75, .6), mat=4))
    for k in (-1, 1):
        e = (c[0] + .14 * k, c[1] + .2, c[2] - .26); o.append(E(e, (.12, .12 * (1 - .85 * sq) + .01, .05), None, (1, .85, .2)))
        o.append(E((e[0], e[1], e[2] - .04), (.05, .05 * (1 - .9 * sq) + .005, .03), None, (0, 0, 0)))
        o.append(E((c[0] + .2 * k, c[1] + .45, c[2]), (.06, .12, .05), rotm(0, 0, -.3 * k), (.5, .34, .2), mat=4))
    o.append(E((c[0], c[1] + .08, c[2] - .3), (.04, .06, .04), None, (.9, .7, .2)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i in (0, 6):
        o.append(ground((.3, .5, .2))); o += tree_r((-3, 0, 9), 1.3, seed=1); o += tree_r((3, 0, 11), 1.4, seed=4)
        bc = stand(-.35, 2.0); tired = i == 6
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, shades=True, smile=not tired)
        if i == 6:
            o.append(BX((.6, .5, 2.6), (.4, .04, .25), None, (.15, .15, .15), mat=13)); o.append(BX((.6, .25, 2.6), (.05, .25, .05), None, (.2, .2, .2)))
            for k in range(3): o.append(E((.4 + .2 * k, .58, 2.6), (.08, .03, .03), rotm(0, .3, 0), (.6, .3, .2), mat=4))
            for k in range(4): o.append(E((.6 + .05 * math.sin(t * 2 + k), .7 + ((t * .4 + k * .25) % 1) * 1.0, 2.6), .06 + .06 * ((t * .4 + k * .25) % 1), None, (.8, .8, .82), fade=.4))
            dp = stand(.85, 2.9, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        o.append(ground((.3, .5, .2))); o += tree_r((2.5, 0, 9), 1.3, seed=2)
        clock(o, (.5, 1.9, 3.2), t, .5, 1 + 3 * ease(t, 1.5, 2))
        bc = stand(-.45, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .12 * math.sin(t * 3)), astro=False, squint=.3)
    elif i == 2:
        o.append(BX((0, -.05, 3), (5, .05, 5), None, (.4, .3, .25), mat=4)); o.append(BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.7, .75, .85), mat=4))
        o.append(BX((.2, 1.7, 5.08), (.9, .7, .02), None, (1, 1, .9), emit=2.5))
        cl = ease(t, .8, 1.2)
        for k in (-1, 1): o.append(BX((.2 + k * (1.0 - .55 * cl), 1.7, 4.98), (.5 * cl + .05, .8, .03), None, (.12, .12, .2), mat=4))
        o.append(BX((-.3, .22, 3.2), (1.0, .22, .7), None, (.85, .85, .9), mat=4)); o.append(BX((-1.2, .45, 3.2), (.08, .45, .7), None, (.4, .28, .18), mat=4))
        bc = (-.5, .44 + s * .93 * .85, 2.8); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, stretch=.85, astro=False, shades=True, smile=False); o += nightcap(bc, s, R)
        cam = (.4 + d[0], 1.4 + d[1], -1.6); tgt = (-.1, .9, 3.6)
    elif i == 3:
        sky = 3.3; light = LOW; o.append(ground((.92, .94, .98), snow=1.0))
        o.append(E((-30, 3, 120), 5, None, (1, .8, .5), emit=5))
        for k in range(3): o.append(E((-6 + 6 * k, -2, 30 + 4 * k), (7, 5, 5), None, (.8, .82, .9), mat=8, aux=1))
        bc = stand(-.2, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
    elif i == 4:
        o.append(ground((.3, .5, .2))); o.append(BX((0, 1.6, 4.2), (2.5, .08, .08), rotm(0, 0, .05), (.4, .28, .16), mat=4))
        o += tree_r((-3.2, 0, 5), 1.8, seed=3)
        owl(o, (.5, 2.12, 4.15), t, .85 + .1 * math.sin(t * 2))
        for k in range(3): o.append(E((-.4 + .5 * k, 1.7 + .05 * math.sin(t * 5 + k), 4.2), (.13, .1, .06), rotm(0, 0, math.pi), (.15, .12, .14), mat=13))
        bc = stand(-.45, 2.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, 0, 0), astro=False)
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.1, 4)
    else:
        sky = 3.3; light = LOW; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.08, .22, .3), mat=16))
        o.append(E((-30, 4, 120), 5, None, (1, .8, .5), emit=5))
        for x in (-5, 5): o.append(E((x, -1, 14), (3.5, 6, 9), None, (.3, .35, .3), mat=4))
        o.append(BX((0, .05, 1.6), (2, .1, .8), None, (.5, .35, .2), mat=4))
        bc = (-.3, .15 + s * .93, 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6, smile=False)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF IT WAS", "ALWAYS DAYTIME?")
        ttext(cr, "NO NIGHT. EVER.", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "YOUR BODY CLOCK", W / 2, 230, 100, WH, t, .4); ttext(cr, "NEEDS THE DARK", W / 2, 345, 104, CY, t, 1.2)
    elif i == 2:
        ttext(cr, "SLEEP: RUINED", W / 2, 230, 110, RD, t, .4); ttext(cr, "BLACKOUT CURTAINS", W / 2, 345, 90, WH, t, 1.2)
    elif i == 3:
        ttext(cr, "MIDNIGHT SUN", W / 2, 230, 116, Y, t, .4); ttext(cr, "00:00", W / 2, 345, 120, WH, t, 1.0)
    elif i == 4:
        ttext(cr, "OWLS AND BATS:", W / 2, 230, 104, WH, t, .4); ttext(cr, "NOT IMPRESSED", W / 2, 345, 104, RD, t, 1.2)
    elif i == 5:
        ttext(cr, "NORWAY:", W / 2, 230, 120, WH, t, .4); ttext(cr, "~2 MONTHS OF SUN", W / 2, 345, 96, Y, t, 1.0)
    else:
        ttext(cr, "BBQS: MINT", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "SLEEP: NONE", W / 2, 355, 110, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH HAD", "NO TREES?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
