import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SOFT = ((-150, 300, -250), (1.4, 1.3, 1.15), (.3, .28, .26))
ROCK = (.42, .33, .26)
SAND = (.85, .55, .32)

def cave(o, col=ROCK):
    o += [BX((0, -.05, 3), (5, .05, 5), None, (.38, .3, .24), mat=4), BX((0, 1.8, 5.2), (5, 1.8, .2), None, col, mat=4),
          BX((-3.2, 1.8, 3), (.2, 1.8, 3), None, col, mat=4), BX((3.2, 1.8, 3), (.2, 1.8, 3), None, col, mat=4)]
    rr = np.random.default_rng(5)
    for k in range(10): o.append(E((rr.uniform(-3, 3), rr.uniform(0, 3.4), 5.0), rr.uniform(.3, .6), None, tuple(np.array(col) * rr.uniform(.8, 1.1)), mat=4))
def lamp(o, c, col=(1, .8, .45), e=3): o.append(E(c, .1, None, col, emit=e)); o.append(BX((c[0], c[1] + .4, c[2]), (.01, .35, .01), None, (.1, .1, .1)))
def thermo(o, c, f):
    o.append(BX((c[0], c[1] + .6, c[2]), (.07, .6, .03), None, (.95, .95, .97), mat=13))
    o.append(E((c[0], c[1], c[2] - .02), .1, None, (.9, .15, .1), mat=13)); o.append(BX((c[0], c[1] + .1 + .5 * f / 2, c[2] - .03), (.03, .5 * f / 2 + .02, .01), None, (.9, .15, .1)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SOFT; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -2.6); tgt = (0, 1.0, 3)
    if i in (0, 6):
        cave(o); lamp(o, (-1.2, 2.2, 3.2)); lamp(o, (1.3, 2.3, 4.0)); o += sofa((.5, 0, 4.2), (.25, .45, .4))
        if i == 0:
            dig = ease(t, .3, 1.2); bc = (-.4, lerp(-.8, .12 + s * .93, dig), 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
            o.append(E((-.4, .02, 2.0), (.7 * (1 - .4 * dig), .08, .5), None, (.3, .22, .15), mat=4))
            for k in range(4): o.append(E((-.9 + .35 * k, .06 + .02 * k, 1.6 + .2 * (k % 2)), .12, None, (.32, .24, .17), mat=4))
        else:
            o += tv((.5, 0, 1.8)); bc = (.1, .6 + s * .93, 4.0); R = face_cam(bc, (.5, 1.1, 1.8), (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.5); o += nightcap(bc, s, R)
            dp = (.9, .6 + .14, 4.0); o += duck(dp, .26, face_cam(dp, (.5, 1.1, 1.8), (0, 1, 0)))
            cam = (-1.8 + d[0], 1.7 + d[1], -.4); tgt = (.3, .9, 4.0)
    elif i == 1:
        cave(o); lamp(o, (.9, 2.2, 3.4))
        bc = stand(-.35, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        thermo(o, (.6, .9, 2.4), 1.0 + .05 * math.sin(t * 2))
    elif i == 2:
        cave(o, (.3, .28, .3)); grey = ease(t, .5, 3)
        for k in range(4): o += flower((.2 + .5 * k, 0, 3.4 + .3 * (k % 2)), .7 + .1 * k, [(1, .3, .4), (1, .8, .2), (.6, .4, 1), (1, .5, .2)][k])
        for x in (.4, 1.4): o.append(BX((x, 2.0, 3.6), (.35, .04, .12), None, (.9, .3, 1.0), emit=4))
        col = tuple(np.array((1, .42, .6)) * (1 - grey) + grey * np.array((.6, .6, .62)))
        bc = stand(-.3, 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), col=col, astro=False, squint=.4 * grey, smile=grey < .5)
    elif i == 3:
        sky = 3; light = DAY; o.append(ground(SAND))
        o.append(E((0, -2.5, 9), (9, 5, 4), None, (.82, .5, .3), mat=4))
        for k, x in enumerate((-2.2, 0, 2.2)):
            o.append(BX((x, .9, 5.05), (.42, .9, .06), None, [(.15, .3, .55), (.6, .2, .12), (.2, .45, .25)][k], mat=4)); o.append(E((x + .25, .9, 4.98), .05, None, (.9, .8, .3), mat=13))
            o.append(BX((x, 2.0, 5.2), (.06, .3, .06), None, (.9, .88, .85), mat=4))
        bc = stand(-.3, 3.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, shades=True)
        cam = (.2 + d[0], 1.0 + d[1], -3.0); tgt = (0, 1.2, 5)
    elif i == 4:
        sky = 4; light = ((-50, 300, -100), (.5, .5, .55), (.05, .05, .07))
        o.append(BX((0, -.05, 8), (3, .05, 10), None, (.3, .28, .25), mat=4))
        for x in (-1.3, 1.3): o.append(BX((x, 1.2, 8), (.1, 1.2, 10), None, (.55, .45, .35), mat=12))
        for k in range(8):
            z = 1 + 2 * k; o.append(BX((0, 2.45, z), (1.4, .08, .15), None, (.5, .4, .32), mat=12))
            o.append(E((0, 2.2, z + 1), .08, None, (1, .8, .5), emit=3))
        boo = ease(t, st[1] - 1.5, .4); bc = stand(-.3, 3.2)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 30) * boo), astro=False, squint=-.3 * boo, smile=boo < .5)
        gc = (.7, 1.6 + .1 * math.sin(t * 2), lerp(9, 4, boo)); o.append(E(gc, (.3, .4, .3), None, (.9, .95, 1.0), fade=.5 * boo + .01))
        for ex in (-.1, .1): o.append(E((gc[0] + ex, gc[1] + .1, gc[2] - .28), .05, None, (0, 0, 0), fade=boo + .01))
        cam = (.1 + d[0], 1.3 + d[1], -1.0); tgt = (0, 1.1, 8)
    else:
        sky = 3; light = DAY; o.append(ground((.45, .4, .3)))
        o.append(E((.5, 0, 3.2), (.9, .02, .9), None, (0, 0, 0), mat=7))
        o.append(BX((.5, .04, 3.2), (1.0, .04, 1.0), None, (.5, .45, .4), mat=4)); o.append(E((.5, .06, 3.2), (.88, .05, .88), None, (0, 0, 0), mat=7))
        fall = ease(t, 2.0, 1.0); dp = (.5, .3 - 1.5 * fall * fall, 3.2); o += duck(dp, .25, rotm(0, 0, 3 * fall))
        bc = stand(-.45, 2.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.4, .5, 0); o += blob(bc, s, R, astro=False, squint=-.4 * fall)
        cam = (-.3 + d[0], 2.0 + d[1], -1.4); tgt = (0, .2, 3)
    B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "UNDERGROUND?")
        ttext(cr, "MOLE MODE: ON", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "SAME TEMP", W / 2, 230, 120, Y, t, .4); ttext(cr, "ALL YEAR ROUND", W / 2, 345, 96, CY, t, 1.2)
    elif i == 2:
        ttext(cr, "GROW LAMPS", W / 2, 230, 120, (1, .5, 1), t, .4); ttext(cr, "OR GO GREY", W / 2, 345, 104, WH, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "COOBER PEDY", W / 2, 230, 116, Y, t, .4); ttext(cr, "AUSTRALIA", W / 2, 345, 96, WH, t, 1.2)
    elif i == 4:
        ttext(cr, "VICTORIA TUNNEL", W / 2, 230, 104, Y, t, .4); ttext(cr, "UNDER NEWCASTLE", W / 2, 345, 96, CY, t, 1.2)
    elif i == 5:
        k = lerp(0, 12, ease(t, .4, 2.5)); ttext(cr, f"{k:.0f}+ KM DEEP", W / 2, 230, 116, Y, t, .4); ttext(cr, "DEEPEST HOLE EVER", W / 2, 345, 86, WH, t, 1.2)
    else:
        ttext(cr, "COSY AND QUIET", W / 2, 240, 104, Y, t, .4, st[1] - .1); ttext(cr, "NO SUN THOUGH", W / 2, 355, 96, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "ON TITAN?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
