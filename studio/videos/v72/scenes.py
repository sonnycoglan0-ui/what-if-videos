import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def cloud(o, c, sc=1., seed=1, col=(.97, .97, 1)):
    rr = np.random.default_rng(seed)
    for k in range(9):
        o.append(E((c[0] + rr.uniform(-1.2, 1.2) * sc, c[1] + rr.uniform(-.1, .4) * sc, c[2] + rr.uniform(-.5, .5) * sc), rr.uniform(.5, .85) * sc, None, col, mat=15))
def sky_bg(o, seed=3):
    rr = np.random.default_rng(seed)
    for k in range(5): cloud(o, (rr.uniform(-10, 10), rr.uniform(-3, 2), rr.uniform(18, 30)), rr.uniform(1.2, 2.2), k + 10)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.4 + d[1], -2.8); tgt = (0, .9, 4)
    if i in (0, 6): cam = (.2 + d[0], 1.6 + d[1], -3.4); tgt = (0, .8, 4)
    if i in (0, 6):
        sky_bg(o); cloud(o, (0, -.9, 3.6), 1.2, 1)
        bc = (-.3, .55 + s * .93 * .9, 3.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, stretch=.9, astro=False, squint=.9 if i == 6 else 0); o += nightcap(bc, s, R) if i == 6 else []
        if i == 6: dp = (.5, .65, 3.1); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        sky_bg(o); cloud(o, (.4, 1.2, 6), 1.4, 2)
        rr = np.random.default_rng(4)
        for k in range(40): o.append(E((rr.uniform(-1.6, 1.6), rr.uniform(-.4, 2.2), rr.uniform(2, 4)), .05 + .03 * rr.random(), None, (.85, .93, 1), mat=3, fade=.8))
        bc = (-.6, -.2 + .06 * math.sin(t), 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], .8 + d[1], -2.4); tgt = (0, .6, 4)
    elif i == 2:
        sky = 3; o.append(ground((.3, .5, .2))); cloud(o, (.2, 4.2, 10), 1.8, 3)
        for k, x in enumerate((-.1, .7, 1.5)): o += elephant((x, .95 * .45, 5.2 + .3 * k), .45, rotm(0, math.pi + .3, 0), t)
        bc = stand(-.6, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.0 + d[1], -2.6); tgt = (0, 1.6, 6)
    elif i == 3:
        sky = 3; o.append(ground((.3, .5, .2))); fall = ease(t, .8, 1.6)
        cloud(o, (.6, lerp(6, .9, fall * fall), 6), 1.2, 5)
        run = ease(t, .4, 2.5); bc = stand(lerp(.3, -1.4, run), 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .2 * run), astro=False, squint=-.5)
        cam = (.2 + d[0], 1.2 + d[1] + (.05 * math.sin(t * 60) if fall > .98 and t < 3 else 0), -3.2); tgt = (0, 1.4, 6)
    elif i == 4:
        sky_bg(o, 5)
        for k, (x, y, z) in enumerate(((-2.0, .8, 9), (1.8, -.2, 12), (-.6, -1.6, 15))): o.append(BX((x, y, z), (1.4, .8, 1.2), rotm(0, .3 * k, 0), (.97, .97, 1), mat=13))
        a = t * .5; o += airliner((1.0 * math.sin(a * 1.5), .5 + .5 * math.sin(a * 2.3), 7), .45, rotm(0, -math.pi / 2, .4 * math.cos(a * 1.5)))
        bc = (-.6, -.7 + .06 * math.sin(t), 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.3)
        cam = (.2 + d[0], .6 + d[1], -2.6); tgt = (0, .3, 6)
    else:
        sky = 3; o.append(ground((.3, .45, .22)))
        for k in range(8): cloud(o, (1.0 + .1 * math.sin(k), 1.0 + 1.6 * k, 22), 1.4 + .25 * k * (k < 6) - .3 * max(0, k - 5), k + 20, (.85, .86, .9))
        o.append(E((-2.2, -.3, 16), (1.6, 2.4, 1.6), None, (.5, .45, .45), mat=4)); o.append(E((-2.2, 1.6, 16), (.6, .6, .6), None, (.95, .95, 1), mat=8, aux=1))
        bc = stand(-.4, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.35, 0, 0), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.0 + d[1], -2.6); tgt = (0, 3.0, 14)
        B.PROJ = {"ev": project(cam, tgt, fov, (-2.2, 2.5, 16))}
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF CLOUDS", "WERE SOLID?")
        ttext(cr, "NAP TIME", W / 2, 260, 120, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "TINY WATER", W / 2, 230, 116, CY, t, .4); ttext(cr, "DROPLETS", W / 2, 345, 120, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "~500 TONNES", W / 2, 230, 116, Y, t, .4); ttext(cr, "≈ 100 ELEPHANTS", W / 2, 345, 100, WH, t, 1.2)
    elif i == 3:
        ttext(cr, "SOLID =", W / 2, 230, 120, WH, t, .4); ttext(cr, "IT FALLS", W / 2, 345, 130, RD, t, 1.0)
    elif i == 4:
        ttext(cr, "PLANES DODGING", W / 2, 230, 104, WH, t, .4); ttext(cr, "SKY BOULDERS", W / 2, 345, 110, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "STORM CLOUDS:", W / 2, 230, 110, WH, t, .4); ttext(cr, "10+ KM TALL", W / 2, 345, 116, Y, t, 1.0)
        if "ev" in B.PROJ: x, y = B.PROJ["ev"]; ttext(cr, "EVEREST", x, y - 40, 40, WH, t, 1.5)
    else:
        ttext(cr, "COMFY NAP", W / 2, 240, 116, CY, t, .4, st[1] - .1); ttext(cr, "TERRIBLE LANDING", W / 2, 355, 96, RD, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "HEAR EVERYTHING?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
