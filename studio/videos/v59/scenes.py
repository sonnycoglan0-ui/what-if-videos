import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def spider(c, s_, R, t, col=(.18, .14, .12), walk=1.):
    o = [E(part(c, R, (-.45 * s_, .1 * s_, 0)), (.5 * s_, .4 * s_, .42 * s_), R, col, mat=4), E(c, (.32 * s_, .25 * s_, .28 * s_), R, col, mat=4)]
    for k in range(8):
        side = 1 if k < 4 else -1; j = k % 4; ang = (-.9 + .6 * j); wig = .15 * math.sin(t * 8 * walk + k * 1.7) * walk
        b = part(c, R, (.05 * s_, 0, side * .22 * s_)); dirv = np.array((math.cos(ang + wig), 0, side * math.sin(ang + wig) + side * .9)); dirv /= np.linalg.norm(dirv)
        k1 = np.array(b) + R @ (dirv * .45 * s_ + np.array((0, .35 * s_, 0))); k2 = k1 + R @ (dirv * .5 * s_ + np.array((0, -.65 * s_, 0)))
        for a, bb in ((np.array(b), k1), (k1, k2)):
            m = (a + bb) / 2; v = bb - a; L_ = np.linalg.norm(v); yaw = math.atan2(-v[2], v[0]); pit = math.asin(max(-1, min(1, v[1] / L_)))
            o.append(E(tuple(m), (L_ / 2, .05 * s_, .05 * s_), rotm(0, yaw, pit), col, mat=4))
    for k in range(4): o.append(E(part(c, R, (.3 * s_, .12 * s_ + .05 * s_ * (k // 2), (-.06 + .12 * (k % 2)) * s_)), .045 * s_, R, (.9, .2, .2) if k < 2 else (.05, .05, .05), mat=13))
    return o
def bin_(o, c, col=(.15, .35, .2)):
    o.append(BX((c[0], .55, c[2]), (.3, .55, .3), None, col, mat=13)); o.append(BX((c[0], 1.13, c[2] - .02), (.32, .04, .33), rotm(-.15, 0, 0), col, mat=13))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -3.0); tgt = (0, .9, 4)
    if i in (0, 6):
        o.append(ground((.3, .5, .2))); o += tree_r((-3, 0, 9), 1.3, seed=1); o += tree_r((3, 0, 10), 1.4, seed=4)
        if i == 0: o += spider((.45, .6, 3.8), 1.0, rotm(0, math.pi / 2 + .5, 0), t)
        else: o += spider((.35, .05, 2.0), .1, rotm(0, math.pi / 2, 0), t)
        bc = stand(-.45, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 25) * (i == 0)); o += blob(bc, s, R, astro=False, squint=-.4 if i == 0 else 0, smile=i == 6)
        if i == 6: dp = stand(.8, 2.4, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        o.append(ground((.3, .5, .2))); o += spider((.3, .06, 2.0), .12, rotm(0, math.pi / 2 + t * .2, 0), t)
        bc = stand(-.4, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(.3, 0, 0), astro=False)
        cam = (.2 + d[0], 1.1 + d[1], -2.2); tgt = (0, .5, 3)
    elif i == 2:
        sky = 3.1; light = ((-200, 250, -250), (1.4, 1.5, 1.2), (.25, .3, .25)); o.append(ground((.25, .4, .18)))
        rr = np.random.default_rng(3)
        for k in range(9): x, z = rr.uniform(-4, 4), rr.uniform(4, 12); h = rr.uniform(1.5, 3); o.append(E((x, h / 2, z), (.15, h / 2, .15), None, (.3, .22, .12), mat=4)); o.append(E((x, h, z), (1.0, .25, 1.0), None, (.2, .45, .15), mat=4))
        dc = (lerp(2, -.2, ease(t, .2, 5)), 2.0 + .15 * math.sin(t * 2), 3.5); fl = .4 * math.sin(t * 30)
        o.append(E(dc, (.9, .07, .07), None, (.15, .4, .5), mat=13)); o.append(E((dc[0] - .9, dc[1], dc[2]), .13, None, (.2, .5, .6), mat=13))
        for k in (-1, 1):
            for dx in (-.35, -.6): o.append(E((dc[0] + dx, dc[1] + .03, dc[2] + k * .6), (.14, .01, .6), rotm(k * fl, 0, 0), (.8, .9, 1), mat=3, fade=.45))
        bc = stand(-.5, 2.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.3 + d[1], -2.8); tgt = (0, 1.1, 4)
    elif i == 3:
        o.append(ground((.4, .4, .42))); o.append(BX((0, 1.6, 5.5), (6, 1.6, .1), None, (.6, .3, .25), mat=12))
        for k, x in enumerate((-.2, .6, 1.4)): bin_(o, (x, 0, 4.6), [(.15, .35, .2), (.2, .25, .5), (.4, .4, .42)][k])
        sc = (lerp(2.5, .9, ease(t, .2, 3)), .55, 3.6); o += spider(sc, .8, rotm(0, math.pi, 0), t)
        bc = stand(-.75, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.3)
    elif i == 4:
        o.append(ground((.3, .5, .2))); o.append(BX((.8, .8, 6), (.8, .8, .7), None, (.45, .3, .18), mat=4)); o.append(BX((.8, 1.7, 6), (.9, .12, .8), rotm(0, 0, .1), (.3, .2, .12), mat=4))
        for k in range(7):
            a = k / 7 * math.pi; o.append(BX((.2 + .9 * math.cos(a), 1.1 + .9 * math.sin(a) * .9, 4.0), (.95, .04, .04), rotm(0, 0, a), (.95, .95, .92), mat=13))
        for r_ in (.35, .65):
            for k in range(14): a = k / 14 * 2 * math.pi; o.append(E((.2 + r_ * math.cos(a), 1.1 + r_ * math.sin(a), 3.98), (.12, .03, .03), rotm(0, 0, a + math.pi / 2), (.95, .95, .92)))
        bc = stand(-.6, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4, smile=False)
    else:
        o.append(BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4)); o.append(BX((0, 1.6, 6), (6, 1.6, .1), None, (.8, .75, .65), mat=4))
        o.append(BX((.2, .55, 3.4), (1.2, .04, .6), None, (.55, .38, .22), mat=4)); o.append(BX((.2, .27, 3.4), (1.1, .27, .55), None, (.45, .3, .18), mat=4))
        o.append(E((.35, .6, 3.3), (.38, .015, .38), None, (.97, .97, .97), mat=13))
        o += spider((.35, .68, 3.3), .28, rotm(0, math.pi / 2 + .3, 0), t, (.25, .18, .14), .4)
        bc = stand(-.75, 2.5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
        cam = (.1 + d[0], 1.5 + d[1], -2.2); tgt = (0, .7, 3.4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF SPIDERS", "WERE DOG-SIZED?")
        ttext(cr, "SORRY IN ADVANCE", W / 2, 260, 96, RD, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "GOOD NEWS:", W / 2, 230, 110, (.4, 1, .5), t, .4); ttext(cr, "PROBABLY IMPOSSIBLE", W / 2, 345, 84, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "MORE OXYGEN", W / 2, 230, 116, CY, t, .4); ttext(cr, "= GIANT BUGS", W / 2, 345, 110, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "LOADS OF FOOD", W / 2, 230, 110, WH, t, .4); ttext(cr, "BINS: RAIDED", W / 2, 345, 110, RD, t, 1.4)
    elif i == 4:
        ttext(cr, "SILK AS THICK", W / 2, 230, 110, WH, t, .4); ttext(cr, "AS ROPE", W / 2, 345, 120, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "GOLIATH BIRDEATER", W / 2, 230, 90, Y, t, .4); ttext(cr, "DINNER-PLATE WIDE", W / 2, 345, 86, WH, t, 1.2)
    else:
        ttext(cr, "KEEP THEM", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "TINY", W / 2, 355, 130, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "ON MERCURY?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
