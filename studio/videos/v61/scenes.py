import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
exec(open("../../engine/sea_inc.py").read())
DIM = ((-150, 250, -250), (.5, .45, .45), (.1, .09, .12))

def lounge(o):
    o += [BX((0, -.05, 3), (5, .05, 5), None, (.45, .32, .22), mat=4), BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.6, .55, .5), mat=4)]
def candle(o, c, t):
    o.append(E((c[0], c[1] + .15, c[2]), (.05, .15, .05), None, (.95, .93, .85), mat=4))
    o.append(E((c[0], c[1] + .36 + .01 * math.sin(t * 13), c[2]), (.035, .06, .035), None, (1, .75, .3), emit=8))
def bolt(o, a, b, seed=1, w=.05):
    rr = np.random.default_rng(seed); pts = [np.array(a)]
    for k in range(1, 9): f = k / 9; pts.append(np.array(a) * (1 - f) + np.array(b) * f + np.array((rr.uniform(-.5, .5), 0, 0)))
    pts.append(np.array(b))
    for p, q in zip(pts[:-1], pts[1:]):
        m = (p + q) / 2; v = q - p; L_ = np.linalg.norm(v); ang = math.atan2(v[0], -v[1])
        o.append(E(tuple(m), (w, L_ / 2, w), rotm(0, 0, ang), (.85, .9, 1), emit=9))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DIM; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -2.6); tgt = (0, .9, 4)
    if i in (0, 6):
        lounge(o); o += tv((1.2, 0, 4.4), on=1 - ease(t, .8, .2) if i == 0 else 0); o += sofa((-.6, 0, 3.4), (.3, .4, .7))
        candle(o, (.5, .0, 2.3), t)
        bc = (-.6, .6 + s * .93, 3.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * (i == 0 and t > 1))
        if i == 6: dp = (.1, .6 + .14, 3.2); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        lounge(o); o.append(BX((0, .45, 3.6), (1.2, .04, .5), None, (.55, .38, .22), mat=4)); o.append(BX((0, .22, 3.6), (1.1, .22, .45), None, (.45, .3, .18), mat=4))
        candle(o, (0, .49, 3.6), t)
        for k, x in enumerate((-.75, .75)): c = (x, .5 + s * .7 * .93, 4.2); o += blob(c, s * .7, face_cam(c, cam, (0, 1, 0)), col=[(.45, .6, 1), (1, .75, .3)][k], astro=False)
        bc = stand(-.3, 2.4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.4, smile=False)
        o.append(BX(part(bc, R, (.55 * s, -.1 * s, -.6 * s)), (.08, .14, .015), R, (.05, .05, .06), mat=13))
    elif i == 2:
        lounge(o); fx = (.6, 0, 4.0)
        o.append(BX((fx[0], .9, fx[2]), (.45, .9, .4), None, (.92, .92, .94), mat=13)); o.append(BX((fx[0] - .5, .9, fx[2] - .45), (.03, .85, .4), rotm(0, -1.1, 0), (.9, .9, .92), mat=13))
        for k in range(5): ph = (t * .3 + k * .2) % 1; o.append(E((fx[0] - .2 + .2 * math.sin(k + t), .9 + 1.2 * ph, fx[2] - .5), .12 + .15 * ph, None, (.5, .8, .3), fade=.4 * (1 - ph) + .01))
        bc = stand(-.5, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.7, smile=False, col=(.75, .85, .5))
    elif i == 3:
        sky = 0; light = SPL; bc = (0, .9, 2.4); R = face_cam(bc, (0, 1.0, -2.0), (0, 1, 0)); o += blob(bc, s * 1.2, R, astro=False, fade=.55)
        for k in range(6):
            ph = (t * .6 + k / 6) % 1; a = k * 1.05
            o.append(E((bc[0] + .45 * math.cos(a) * (1 - ph), bc[1] + .55 - 1.1 * ph, bc[2] - .1), .04, None, (.4, .9, 1), emit=6))
        cam = (0 + d[0], 1.0 + d[1], -2.0); tgt = (0, .8, 3)
    elif i == 4:
        sky = 5; light = SEA; seabed(o); seagrass(o, t, .6)
        for k in range(14): f = k / 13; o.append(E((1.2 - 2.0 * f + .1 * math.sin(t * 3 + k * .6), -.2 + .15 * math.sin(t * 2 + k * .5), 3.6), (.17, .13 - .05 * f, .13 - .05 * f), None, (.25, .3, .2), mat=13))
        o.append(E((1.35, -.18, 3.55), .03, None, (0, 0, 0)))
        if int(t * 3) % 2: bolt(o, (.6, .5, 3.5), (.2, -.5, 3.4), int(t * 3), .025)
        bc = (-.7, -.7 + .08 * math.sin(t), 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=-.3)
        cam = (.2 + d[0], .1 + d[1], -2.4); tgt = (0, -.4, 4)
    else:
        sky = 4; light = NIGHT; o.append(ground((.15, .2, .12))); o += town(0, 16, n=12, seed=5, spread=9)
        if int(t * 2.5) % 3 == 0: bolt(o, (1.2, 9, 24), (.8, 0, 24), int(t * 2.5), .12)
        bc = stand(-.3, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.25, 0, 0), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.1 + d[1], -2.6); tgt = (0, 1.8, 8)
    B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THERE WAS", "NO ELECTRICITY?")
        ttext(cr, "KETTLE: COLD", W / 2, 260, 110, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "NO PHONES", W / 2, 230, 116, WH, t, .4); ttext(cr, "NO WIFI. NO TELLY.", W / 2, 345, 90, RD, t, 1.0)
    elif i == 2:
        ttext(cr, "NO FRIDGE", W / 2, 230, 120, WH, t, .4); ttext(cr, "FOOD GOES OFF", W / 2, 345, 104, (.6, 1, .4), t, 1.0)
    elif i == 3:
        ttext(cr, "YOUR NERVES", W / 2, 230, 116, CY, t, .4); ttext(cr, "RUN ON ELECTRICITY", W / 2, 345, 86, WH, t, 1.0)
    elif i == 4:
        ttext(cr, "ELECTRIC EEL:", W / 2, 230, 110, Y, t, .4); ttext(cr, "HUNDREDS OF VOLTS", W / 2, 345, 90, WH, t, 1.2)
    elif i == 5:
        ttext(cr, "LIGHTNING:", W / 2, 230, 116, Y, t, .4); ttext(cr, "~5× THE SUN'S SURFACE", W / 2, 345, 76, WH, t, 1.2)
    else:
        ttext(cr, "CANDLES, COLD TEA", W / 2, 240, 92, Y, t, .4, st[1] - .1); ttext(cr, "AND NO YOU", W / 2, 355, 110, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "SEE IN THE DARK?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
