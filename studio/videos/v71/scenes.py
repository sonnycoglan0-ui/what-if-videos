import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
exec(open("../../engine/sea_inc.py").read())
WB = (.35, .45, .6)

def whale(c, s_, R, t, wings=False, flap=0.):
    o = [E(c, (2.2 * s_, .6 * s_, .65 * s_), R, WB, mat=13), E(part(c, R, (1.2 * s_, -.18 * s_, 0)), (1.2 * s_, .38 * s_, .55 * s_), R, (.75, .8, .85), mat=13)]
    sw = .25 * math.sin(t * 2)
    tc = part(c, R, (-2.3 * s_, .05 * s_, 0)); o.append(E(tc, (.6 * s_, .12 * s_, .14 * s_), R @ rotm(0, 0, sw), WB, mat=13))
    for k in (-1, 1):
        o.append(E(part(c, R, (-2.8 * s_, .12 * s_ + .2 * s_ * math.sin(t * 2), k * .45 * s_)), (.28 * s_, .05 * s_, .4 * s_), R @ rotm(k * .4, 0, 0), WB, mat=13))
        o.append(E(part(c, R, (.9 * s_, -.4 * s_, k * .6 * s_)), (.5 * s_, .06 * s_, .2 * s_), R @ rotm(k * .5, 0, -.3), WB, mat=13))
        o.append(E(part(c, R, (1.55 * s_, .05 * s_, k * .52 * s_)), .06 * s_, R, (.05, .05, .05)))
        if wings:
            for j in range(5): o.append(E(part(c, R, ((.6 - .25 * j) * s_, (.5 + 1.2 * abs(math.sin(flap)) * 0) * s_ + .3 * s_, k * (1.5 + .3 * j) * s_)), (.35 * s_, .05 * s_, 1.6 * s_), R @ rotm(k * (.6 * math.sin(flap) + .1), 0, .1 * j), (.95, .95, .97), mat=4))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, 2.0, 8)
    if i in (0, 1, 6):
        o.append(ground((.3, .5, .2))); o += tree_r((-4, 0, 14), 1.4, seed=1); o += tree_r((4, 0, 16), 1.5, seed=3)
        wc = (lerp(-4, 4, (t * .08) % 1), 4.6 + .3 * math.sin(t), 12); o += whale(wc, 1.6, rotm(0, 0, .05 * math.sin(t)), t, wings=(i == 6), flap=t * 3)
        o.append(E((wc[0] - 1, .02, wc[2] - 3), (3.5, .01, 1.0), None, (.12, .2, .08)))
        bc = stand(-.35, 2.6); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.35, 0, 0); o += blob(bc, s, R, astro=False, squint=-.4 * (i == 0))
        if i == 6:
            top = part(bc, R, (.35 * s, 1.5 * s, 0)); o.append(E(top, (.55, .18, .55), None, (.9, .2, .25), mat=13)); o.append(BX((top[0], top[1] - .4, top[2]), (.012, .4, .012), None, (.3, .3, .3)))
            dp = stand(.55, 2.4, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(-.3, 0, 0))
            for k in range(14): ph = (t * .6 + k / 14) % 1; o.append(E((-1.5 + .25 * k, 5 - 5 * ph, 4 + k % 3), .03, None, (.7, .85, 1), mat=3))
    elif i == 2:
        sky = 3; o.append(ground((.3, .5, .2)))
        o += whale((.6, 3.4 + .3 * math.sin(t * 3), 9), 1.1, rotm(0, -.4, .1), t, wings=True, flap=t * 4)
        bc = stand(-.4, 2.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False, squint=.3)
        cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, 2.0, 8)
    elif i in (3, 5):
        sky = 5; light = SEA; seabed(o)
        wc = (.6, .4 + .1 * math.sin(t), 7); o += whale(wc, 1.0, rotm(0, -.3, 0), t)
        if i == 5:
            for r in range(3):
                rr_ = ((t * .5 + r / 3) % 1) * 6
                for k in range(24): a = k / 24 * 2 * math.pi; o.append(E((wc[0] + 2 + rr_ * math.cos(a), wc[1] + rr_ * math.sin(a), wc[2]), .04, None, (.7, .95, 1), emit=2.5, fade=1 - rr_ / 6 + .01))
        bc = (-.6, -.6 + .08 * math.sin(t), 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True)
        cam = (.2 + d[0], .2 + d[1], -2.6); tgt = (0, 0, 6)
    else:
        o.append(BX((0, -.05, 3), (6, .05, 6), None, (.4, .4, .42), mat=8)); o.append(BX((0, 1.6, 6), (6, 1.6, .1), None, (.75, .78, .85), mat=4))
        hc = (.6, .75, 3.8); beat = 1 + .06 * math.sin(t * 6)
        for k in (-1, 1): o.append(E((hc[0] + .28 * k, hc[1] + .25, hc[2]), .38 * beat, None, (.8, .12, .15), mat=13))
        o.append(BX((hc[0], hc[1] - .05, hc[2]), (.4 * beat, .4 * beat, .35), rotm(0, 0, .785), (.8, .12, .15), mat=13))
        bcar = (-.7, 0, 4.0); o.append(BX((bcar[0], .25, bcar[2]), (.45, .17, .3), None, (.2, .6, .9), mat=13)); o.append(E((bcar[0], .12, bcar[2]), (.55, .1, .4), None, (.15, .15, .15)))
        o.append(BX((bcar[0] - .3, .55, bcar[2]), (.02, .25, .02), None, (.7, .7, .7)))
        bc = stand(-.4, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.3)
        cam = (.1 + d[0], 1.3 + d[1], -1.8); tgt = (0, .7, 3.8)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF WHALES", "COULD FLY?")
        ttext(cr, "LOOK UP. BIGGER.", W / 2, 260, 100, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "BLUE WHALE:", W / 2, 230, 116, CY, t, .4); ttext(cr, "100+ TONNES", W / 2, 345, 116, Y, t, 1.0)
    elif i == 2:
        ttext(cr, "WINGS NEEDED:", W / 2, 230, 110, WH, t, .4); ttext(cr, "GIGANTIC", W / 2, 345, 130, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "WATER HOLDS", W / 2, 230, 116, WH, t, .4); ttext(cr, "THEM UP", W / 2, 345, 120, CY, t, 1.0)
    elif i == 4:
        ttext(cr, "HEART SIZE:", W / 2, 230, 116, RD, t, .4); ttext(cr, "A BUMPER CAR", W / 2, 345, 110, WH, t, 1.0)
    elif i == 5:
        ttext(cr, "HEARD HUNDREDS", W / 2, 230, 104, WH, t, .4); ttext(cr, "OF KM AWAY", W / 2, 345, 116, CY, t, 1.0)
    else:
        ttext(cr, "BIG SHADOW", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "BRING A BROLLY", W / 2, 355, 104, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF CLOUDS", "WERE SOLID?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
