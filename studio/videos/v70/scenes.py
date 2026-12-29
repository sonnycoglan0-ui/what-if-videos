import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
MOONL = ((-150, 250, -300), (1.1, 1.1, 1.25), (.12, .13, .2))

def coast(o, lvl=0.):
    o.append(BX((0, -.5, -20), (3000, .5, 22), None, (.75, .68, .5), mat=8)); o.append(BX((0, -.5 + lvl, 30), (3000, .5, 28), None, (.03, .12, .18), mat=16))
def moon(o, c, r, rot=2.6): o.append(E(c, r, rotm(.2, rot, 0), (1.15, 1.15, 1.1), mat=17))
def owl(o, c, t, sq=0.):
    o.append(E(c, (.35, .45, .3), None, (.55, .38, .22), mat=4)); o.append(E((c[0], c[1] - .05, c[2] - .2), (.25, .3, .12), None, (.85, .75, .6), mat=4))
    for k in (-1, 1):
        e = (c[0] + .14 * k, c[1] + .2, c[2] - .26); o.append(E(e, (.12, .12 * (1 - .85 * sq) + .01, .05), None, (1, .85, .2)))
        o.append(E((e[0], e[1], e[2] - .04), (.05, .05 * (1 - .9 * sq) + .005, .03), None, (0, 0, 0)))
        o.append(BX((c[0] + .14 * k, c[1] + .36, c[2] - .28), (.12, .02, .01), rotm(0, 0, -.4 * k), (.2, .1, .05)))
    o.append(E((c[0], c[1] + .08, c[2] - .3), (.04, .06, .04), None, (.9, .7, .2)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = MOONL; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, 1.6, 8)
    if i in (0, 6):
        coast(o); moon(o, (2.2, 8, 40), 3.6); moon(o, (-3.0, 10.5, 45), 2.0, 1.0)
        bc = stand(-.35, 2.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False)
        if i == 6: dp = stand(.5, 2.6, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(-.3, 0, 0))
    elif i == 1:
        light = ((-150, 250, -300), (1.5, 1.5, 1.65), (.2, .2, .28)); o.append(ground((.15, .25, .12))); moon(o, (2.2, 8, 40), 3.6); moon(o, (-3.0, 10.5, 45), 2.0, 1.0)
        o.append(BX((.5, 1.6, 4.2), (1.5, .07, .07), None, (.4, .28, .16), mat=4)); owl(o, (.7, 2.1, 4.15), t, .85)
        bc = stand(-.45, 2.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.3, 4)
    elif i == 2:
        lvl = .3 + .2 * math.sin(t * 1.3) + .15 * math.sin(t * 3.1); coast(o, lvl); moon(o, (2.2, 8, 40), 3.6); moon(o, (-3.0, 10.5, 45), 2.0, 1.0)
        bc = stand(-.35, 2.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4 * math.sin(t * 2), 0), astro=False, squint=.4)
        cam = (.2 + d[0], 1.3 + d[1], -3.0); tgt = (0, 1.2, 8)
    elif i == 3:
        sky = 0; light = SPL; cl = ease(t, .3, st[1] - .8)
        moon(o, (lerp(-2.2, -.35, cl), 1.0, 9), 1.0); moon(o, (lerp(2.4, .4, cl), 1.2, 9), .6, 1.0)
        if cl > .95:
            for k in range(14): a = k * .45; r_ = .3 + 2 * ease(t, st[1] - .8, 1.0); o.append(E((.0 + r_ * math.cos(a), 1.1 + r_ * math.sin(a), 8.6), .12, None, (1, .7, .3), emit=4, fade=.7))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=-.4 * (cl > .95)); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    elif i == 4:
        sky = 0; light = SPL; moon(o, (.4, 1.0, 9), 1.8, 3.5 + t * .1)
        for k in range(6): o.append(E((.4 + 1.4 * math.cos(k * .8 + 3.6), 1.0 + 1.3 * math.sin(k * .8 + 3.6) * .8 + .5, 8.0), (.45, .25, .3), rotm(0, k, k), (.8, .78, .75), mat=17))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    else:
        sky = 0; light = SPL; M = (.4, 1.0, 9); o.append(E(M, 1.5, rotm(.3, t * .1, 0), (1, 1, 1), mat=5))
        for k, (r_, sp, sz) in enumerate(((2.3, .9, (.22, .16, .17)), (3.3, .5, (.13, .1, .11)))):
            a = t * sp + k * 2; o.append(E((M[0] + r_ * math.cos(a), M[1] + .3 * math.sin(a), M[2] + r_ * math.sin(a) * .5), sz, rotm(a, a, 0), (.55, .5, .45), mat=4))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH HAD", "TWO MOONS?")
        ttext(cr, "DOUBLE MOONLIGHT", W / 2, 260, 96, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "BRIGHTER NIGHTS", W / 2, 230, 104, Y, t, .4); ttext(cr, "OWLS: FUMING", W / 2, 345, 110, RD, t, 1.4)
    elif i == 2:
        ttext(cr, "MESSY TIDES", W / 2, 230, 116, CY, t, .4); ttext(cr, "TIDE TIMES: ???", W / 2, 345, 104, WH, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "CRASH", W / 2, 230, 130, RD, t, .4); ttext(cr, "OR FLUNG AWAY", W / 2, 345, 104, WH, t, 1.0)
    elif i == 4:
        ttext(cr, "MAYBE WE HAD", W / 2, 230, 110, WH, t, .4); ttext(cr, "A SECOND MOON", W / 2, 345, 110, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "MARS: 2 MOONS", W / 2, 230, 110, (1, .6, .4), t, .4); ttext(cr, "JUPITER: ~100", W / 2, 345, 110, Y, t, st[1] + .1)
    else:
        ttext(cr, "PRETTY SKY", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "MESSY TIDES", W / 2, 355, 116, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF WHALES", "COULD FLY?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
