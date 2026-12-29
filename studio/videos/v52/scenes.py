import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
COLS = [(1, .42, .6), (.45, .6, 1), (1, .75, .3), (.5, .9, .5), (.8, .5, 1), (1, .55, .35)]

def jump_h(t, ph=0., per=1.2):
    x = ((t + ph) % per) / per; return max(0, math.sin(x * math.pi * 1.2)) * .9 if x < .83 else 0
def crowd(o, t, cam, n, sync, seed=1, zr=(2.5, 7), xr=(-2.2, 2.2), sc=.7, stripe=False):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(*xr), rr.uniform(*zr); ph = 0 if sync else rr.uniform(0, 1.2)
        c = (x, .12 + s * sc * .93 + jump_h(t, ph), z); R = face_cam(c, cam, (0, 1, 0))
        o += blob(c, s * sc, R, col=(.95, .95, .95) if stripe and k % 2 else ((.12, .12, .14) if stripe else COLS[k % 6]), astro=False)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.4 + d[1], -2.8); tgt = (0, 1.1, 4)
    if i in (0, 6): cam = (.2 + d[0], 2.0 + d[1], -2.8); tgt = (0, 1.0, 4)
    if i in (0, 6):
        o.append(ground((.3, .5, .2))); o += tree_r((-4, 0, 12), 1.3, seed=1); o += tree_r((4, 0, 13), 1.4, seed=3)
        crowd(o, t, cam, 14, i == 6 or t > st[1], seed=2)
        c = (-.3, .12 + s * .93 + jump_h(t), 1.9); o += blob(c, s, face_cam(c, cam, (0, 1, 0)), astro=False)
        if i == 6: dp = (.45, .12 + .14 + .8 * jump_h(t), 1.5); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        sky = 0; light = SPL; o.append(E((.3, .2 + .0 * t, 7), 2.3, rotm(.5, -1.0 + t * .05, 0), (1, 1, 1), mat=1))
        bc = (-.6, -.55 + .08 * math.sin(t), 1.5); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
    elif i == 2:
        o.append(ground((.3, .5, .2)))
        o.append(BX((0, .4, 4), (.12, .4, .12), None, (.4, .3, .2), mat=4)); o.append(BX((0, .82, 4), (1.2, .035, .2), rotm(0, 0, -.22), (.5, .35, .2), mat=4))
        o.append(E((1.05, .56 + .62, 4), .6, rotm(.4, t * .2, 0), (1, 1, 1), mat=1))
        for k in range(9):
            x = -1.12 + .15 * (k % 3); y = 1.2 + .17 * (k // 3); c = (x, y, 3.9 - .08 * (k % 2)); o += blob(c, s * .18, face_cam(c, cam, (0, 1, 0)), col=COLS[k % 6], astro=False)
        bc = stand(-.65, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.2)
        cam = (.1 + d[0], 1.5 + d[1], -2.8); tgt = (-.1, 1.1, 4)
    elif i == 3:
        sh = .03 * math.sin(t * 60) * (jump_h(t + .9, 0) == 0 and (t % 1.2) < .35)
        o.append(BX((0, -.05, 3), (8, .05, 8), None, (.25, .55, .2), mat=8))
        for k in range(4): o.append(BX((0, .4 + .55 * k, 6 + 1.0 * k), (6, .28, .5), None, (.45, .45, .48), mat=4))
        rr = np.random.default_rng(4)
        for k in range(22):
            row = k % 4; x = -2.3 + (k // 4) * .85 + rr.uniform(-.1, .1); c = (x, .7 + .55 * row + s * .5 * .93 + .6 * jump_h(t, 0), 6 + row)
            o += blob(c, s * .5, face_cam(c, cam, (0, 1, 0)), col=(.95, .95, .95) if k % 2 else (.1, .1, .12), astro=False)
        bc = stand(-.3, 2.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
        cam = (.2 + d[0], 1.4 + d[1] + sh, -2.4); tgt = (0, 1.15, 6)
    elif i == 4:
        o.append(ground((.3, .5, .2))); o.append(BX((0, .005, 8), (4, .01, 14), None, (.18, .18, .2), mat=8))
        for r in range(4):
            for k, x in enumerate((-1.2, 1.2)):
                o += car((x, 0, 4 + 4.8 * r), math.pi / 2, [(.8, .2, .2), (.2, .4, .8), (.9, .85, .8), (.3, .3, .32), (.95, .75, .2)][(r + k) % 5])
        bc = (1.1, 1.62 + .04 * math.sin(t * 4), 4.2); o += blob(bc, s * .6, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5, smile=False)
        cam = (.1 + d[0], 3.2 + d[1], -2.6); tgt = (0, .8, 8)
    else:
        o.append(ground((.3, .5, .2))); o.append(E((0, -8, 30), (40, 9, 14), None, (.3, .5, .25), mat=8))
        rr = np.random.default_rng(6)
        for k in range(320):
            x, z = rr.uniform(-4, 4), rr.uniform(2.6, 12)
            o.append(E((x, .1, z), .1, None, COLS[k % 6], mat=13))
        bc = stand(-.2, 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3, stretch=.9)
        for k, x in enumerate((-.85, .45)): c = stand(x, 2.0); o += blob(c, s * .8, face_cam(c, cam, (0, 1, 0)), col=COLS[k + 1], astro=False, squint=.3)
        cam = (.2 + d[0], 1.6 + d[1], -2.4); tgt = (0, .8, 5)
    B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EVERYONE", "JUMPED AT ONCE?")
        ttext(cr, "8 BILLION. JUMP!", W / 2, 260, 104, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "EARTH MOVES", W / 2, 230, 116, WH, t, .4); ttext(cr, "LESS THAN AN ATOM", W / 2, 345, 90, CY, t, 1.2)
    elif i == 2:
        ttext(cr, "EARTH:", W / 2, 230, 116, CY, t, .4); ttext(cr, "WAY HEAVIER", W / 2, 345, 116, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "BIG RUMBLE", W / 2, 230, 120, Y, t, .4); ttext(cr, "WHERE IT'S PACKED", W / 2, 345, 90, WH, t, 1.2)
    elif i == 4:
        ttext(cr, "GETTING HOME?", W / 2, 230, 110, WH, t, .4); ttext(cr, "TRAFFIC JAM", W / 2, 345, 116, RD, t, 1.2)
    elif i == 5:
        ttext(cr, "EVERYONE FITS IN", W / 2, 230, 96, WH, t, .4); ttext(cr, "NORTHUMBERLAND", W / 2, 345, 100, Y, t, 1.2)
    else:
        ttext(cr, "BIG LAUGH", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "TINY WOBBLE", W / 2, 355, 110, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU RAN", "AS FAST AS A CAR?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
