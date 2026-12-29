import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def runway(o, t, v=8., road=True):
    o.append(ground((.3, .5, .2)))
    if road:
        o.append(BX((0, .005, 3.2), (40, .01, 1.3), None, (.2, .2, .22), mat=8))
        for k in range(14): x = ((k * 2.0 - v * t) % 28) - 14; o.append(BX((x, .02, 3.2), (.45, .005, .06), None, (.95, .95, .9)))
    for k in range(8):
        x = ((k * 4.0 - v * .5 * t) % 32) - 16; o += tree_r((x, 0, 9 + 2 * (k % 2)), 1.1, seed=k)
def speedlines(o, t, y0=.6, n=10):
    rr = np.random.default_rng(1)
    for k in range(n): x = 2 - ((rr.random() + t * 2.5) % 1) * 5; o.append(BX((x, y0 + rr.uniform(0, 1.2), rr.uniform(1.2, 2.2)), (.35, .008, .008), None, (1, 1, 1), emit=1.5, fade=.6))
def runner(o, c, t, R, col=(1, .42, .6), **kw):
    st_ = abs(math.sin(t * 14)); c = (c[0], c[1] + .06 * st_, c[2]); o += blob(c, s, R @ rotm(0, 0, -.15), col=col, astro=False, **kw)
    for k in (-1, 1): o.append(E((c[0] + .25 * k * math.sin(t * 14), .08, c[2] + .15 * k), (.14, .07, .1), None, (.95, .95, .97), mat=13))
def cheetah(o, c, t, s_=1.):
    o += cat(c, s_, rotm(0, math.pi, 0) @ rotm(0, 0, .05 * math.sin(t * 12)), (.9, .7, .3))
    rr = np.random.default_rng(3)
    for k in range(14): o.append(E((c[0] + rr.uniform(-.6, .6) * s_, c[1] + rr.uniform(-.1, .3) * s_, c[2] - .34 * s_), .035 * s_, None, (.1, .08, .05)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .04, .25, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.4); tgt = (0, .9, 4)
    R0 = face_cam((0, 0, 0), (0, 0, -1), (0, 1, 0)) @ rotm(0, -.6, 0)
    if i in (0, 6):
        runway(o, t); speedlines(o, t)
        o += car((.8, 0, 3.6), 0, (.8, .15, .15))
        bc = (-.35, .12 + s * .93, 2.0); runner(o, bc, t, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        if i == 6: dp = (-.95, .3 + .08 * abs(math.sin(t * 14)), 2.1); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.6, 0))
    elif i == 1:
        runway(o, t, 7, road=False); o.append(BX((0, .005, 3), (40, .01, 1.6), None, (.75, .3, .2), mat=8))
        for z in (2.2, 3.8): o.append(BX((0, .02, z), (40, .005, .03), None, (1, 1, 1)))
        p = ease(t, .4, 3); bc = (lerp(-.8, .4, p), .12 + s * .93, 2.6); runner(o, bc, t, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        oc = (lerp(.6, -.9, p), .12 + s * .8 * .93, 3.4); o += blob(oc, s * .8, face_cam(oc, cam, (0, 1, 0)) @ rotm(0, -.5, 0), col=(.45, .6, 1), astro=False, squint=.4)
    elif i == 2:
        runway(o, t, 10); speedlines(o, t, .7, 18)
        bc = (-.1, .12 + s * .93, 1.8); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.3, 0)
        runner(o, bc, t, R, stretch=.85, squint=.7)
        for k in range(4): o.append(E((bc[0] - .4 - .25 * k, bc[1] + .35, bc[2] + .1 * k), (.06, .02, .02), None, (.6, .85, 1), mat=3, fade=.7))
    elif i == 3:
        o.append(BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4)); o.append(BX((0, 1.6, 6), (6, 1.6, .1), None, (.85, .8, .7), mat=4))
        o.append(BX((0, .5, 3.2), (1.2, .04, .6), None, (.6, .42, .25), mat=4)); o.append(BX((0, .25, 3.2), (1.1, .25, .55), None, (.5, .35, .2), mat=4))
        for k, x in enumerate((-.6, .1, .8)): tray_of_chips(o, (x, .56, 3.2 + .15 * (k % 2)))
        bc = stand(-.4, 2.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
        cam = (.1 + d[0], 1.6 + d[1], -1.9); tgt = (0, .7, 3.2)
    elif i == 4:
        runway(o, t, 10 * (1 - ease(t, 1.0, 1.5))); fall = ease(t, 1.0, 1.2)
        bc = (lerp(-.3, .6, fall), .12 + s * .93 - .1 * math.sin(fall * math.pi), 2.0)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -fall * 4.5); o += blob(bc, s, R, astro=False, squint=-.4 * fall, smile=fall < .3)
        if fall > .2:
            for k in range(6): o.append(E((bc[0] - .5 - .2 * k, .1 + .05 * k, 2.1), .08 + .03 * k, None, (.75, .7, .6), fade=.6 - .08 * k))
    else:
        o.append(ground((.75, .65, .35)))
        for k in range(5): o += tree_r(((k * 4.0 - 5 * t) % 24 - 12, 0, 10 + (k % 2) * 2), 1.0, col=(.4, .45, .15), seed=k)
        rr = np.random.default_rng(2)
        for k in range(10): x = ((k * 2.3 - 6 * t) % 20) - 10; o.append(E((x, .15, rr.uniform(4, 8)), (.3, .25, .2), None, (.6, .55, .3), mat=4))
        cheetah(o, (.5, .42 * 1.0 + .05 * abs(math.sin(t * 12)), 3.2), t, 1.0)
        bc = (-.5, .12 + s * .93, 2.2); runner(o, bc, t, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.5, 0), squint=.5)
        speedlines(o, t)
    B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU RAN", "AS FAST AS A CAR?")
        ttext(cr, "60 MPH. ON FOOT.", W / 2, 260, 104, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "FASTEST HUMAN: ~27", W / 2, 230, 90, WH, t, .4); ttext(cr, "YOU: 60 MPH", W / 2, 345, 116, Y, t, 1.6)
    elif i == 2:
        ttext(cr, "WIND IN YOUR FACE", W / 2, 230, 92, CY, t, .4); ttext(cr, "LIKE A GALE", W / 2, 345, 116, WH, t, 1.2)
    elif i == 3:
        ttext(cr, "THOUSANDS OF", W / 2, 230, 110, WH, t, .4); ttext(cr, "CALORIES A DAY", W / 2, 345, 104, Y, t, 1.0)
    elif i == 4:
        ttext(cr, "STOPPING:", W / 2, 230, 120, WH, t, .4); ttext(cr, "TERRIFYING", W / 2, 345, 120, RD, t, 1.4)
    elif i == 5:
        ttext(cr, "CHEETAHS:", W / 2, 230, 120, Y, t, .4); ttext(cr, "60-70 MPH", W / 2, 345, 120, WH, t, 1.0)
    else:
        ttext(cr, "MINT COMMUTE", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "RUBBISH KNEES", W / 2, 355, 104, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF IT WAS", "ALWAYS DAYTIME?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
