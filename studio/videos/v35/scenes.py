import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
NIGHT = ((-200, 400, -300), (.45, .5, .75), (.08, .09, .14))
DUSK = ((-100, 25, 300), (1.7, 1.1, .7), (.3, .22, .26))

def windows(o, z, lit, n=6, x0=-6.6):
    for k in range(n):
        for (dx, y) in ((-.5, 2.2), (.5, 2.2), (.5, 1.0)):
            on = 1 if k / n < lit else 0
            o.append(BX((x0 + k * 2.2 + dx, y, z - .06), (.34, .34, .02), None, (1.3, 1.0, .55) if on else (.06, .07, .1), emit=1.0 * on))
def deer(c, s_, R, t):
    BR = (.55, .38, .22); o = [E(c, (.6 * s_, .3 * s_, .25 * s_), R, BR)]
    nk = part(c, R, (.55 * s_, .4 * s_, 0)); o.append(E(nk, (.1 * s_, .3 * s_, .1 * s_), R @ rotm(0, 0, -.4), BR))
    hd = part(c, R, (.72 * s_, .7 * s_, 0)); o.append(E(hd, (.2 * s_, .12 * s_, .11 * s_), R, BR)); o.append(E(part(hd, R, (.2 * s_, -.02 * s_, 0)), .04 * s_, R, (.05, .05, .05)))
    for ez in (-1, 1):
        o.append(BX(part(hd, R, (-.05 * s_, .25 * s_, ez * .08 * s_)), (.015 * s_, .18 * s_, .015 * s_), R @ rotm(ez * .3, 0, -.2), (.4, .3, .2)))
        o.append(BX(part(hd, R, (.02 * s_, .35 * s_, ez * .15 * s_)), (.1 * s_, .015 * s_, .015 * s_), R @ rotm(ez * .3, 0, .4), (.4, .3, .2)))
        for x in (-.4, .4): o.append(BX(part(c, R, (x * s_, -.45 * s_, ez * .14 * s_)), (.03 * s_, .3 * s_, .03 * s_), R, BR))
    o.append(E(part(c, R, (-.62 * s_, .12 * s_, 0)), (.08 * s_, .1 * s_, .06 * s_), R, (.95, .95, .92)))
    return o
def shelf_shop(o, fresh_rot=0.):
    o.append(BX((0, -.05, 3), (12, .05, 12), None, (.85, .85, .87), mat=8)); o.append(BX((0, 3, 6), (12, 3, .1), None, (.9, .92, .95), mat=8))
    rr = np.random.default_rng(5)
    o.append(BX((0, 1.4, 4.5), (2.4, 1.4, .05), None, (.85, .86, .88), mat=13))
    for k in range(4):
        y = .3 + k * .65; o.append(BX((0, y, 4.2), (2.4, .03, .35), None, (.8, .8, .82), mat=13))
        for j in range(11):
            col = [(.9, .2, .2), (.95, .8, .2), (.2, .5, .9), (1, .55, .2), (.3, .7, .3)][(j + k) % 5]
            if k == 0: col = tuple(np.array((.9, .15, .1) if j % 2 else (.95, .8, .2)) * (1 - fresh_rot) + fresh_rot * np.array((.35, .25, .12)))
            o.append(BX((-2.2 + j * .44, y + .16, 4.1), (.15, .13, .08), None, col, mat=13) if k else E((-2.2 + j * .44, y + .12, 4.1), .12, None, col))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.2 + d[1], -3.2); tgt = (0, .9, 3)
    if i in (0, 6):
        if i == 6: sky = 3.3; light = DUSK; sd = light[0]
        street_set(o)
        o += car((-3.2, 0, .3), 0, (.6, .1, .12)); o += car((3.6, 0, .3), math.pi, (.2, .3, .6))
        tw = (lerp(4, -4, (t * .12) % 1), .25 + .1 * abs(math.sin(t * 4)), 1.4)
        if i == 0: o.append(E(tw, .25, rotm(t * 3, 0, t * 2), (.6, .5, .3), mat=4, fade=.8))
        bc = stand(-.1, 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.2, smile=i == 6)
        if i == 6:
            dp = stand(lerp(3, .75, ease(t, st[1] + .5, 2.5)), .9, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        cam = (.3 + d[0], 1.3 + d[1], -4.4); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .4
    elif i == 1:
        sky = 4; light = NIGHT; sd = light[0]; street_set(o)
        windows(o, 3.0, 1 - ease(t, .5, 7))
        for x in (-3, 0, 3):
            o.append(BX((x, 1.5, 2.4), (.04, 1.5, .04), None, (.2, .2, .22), mat=13))
            o.append(E((x, 3.0, 2.3), .14, None, (1.4, 1.1, .6), emit=2.0 * (1 - ease(t, 1.5 + x * .5 + 1.5, .3))))
        bc = stand(-.2, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        cam = (.3 + d[0], 1.2 + d[1], -3.6); tgt = (0, 1.4, 3)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    elif i == 2:
        light = LAB; sd = light[0]; shelf_shop(o, ease(t, st[1], 2))
        bc = stand(-.3, 2.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4 * (t > st[1] + 1), smile=t < st[1] + 1)
        n = int(lerp(0, 8, ease(t, .5, 3)))
        for k in range(n): o.append(E((.4 + (k % 4) * .2, .12 + (k // 4) * .2, 2.4), (.09, .12, .04), rotm(0, 0, .2 * k), [(.9, .2, .2), (.2, .5, .9), (.3, .7, .3), (.95, .8, .2)][k % 4], mat=13))
        cam = (.2 + d[0], 1.2 + d[1], -1.6); tgt = (0, .95, 3)
        B.FOCUS['d'] = 3.2; B.FOCUS['k'] = .35
    elif i == 3:
        g = ease(t, .3, 8)
        o.append(ground((.25, .45, .16))); o += street(z_front=4.0)
        rr = np.random.default_rng(4)
        for k in range(14):
            x = -6 + k * .9; o.append(E((x, 1.2 + rr.uniform(0, 1.5), 5.45), (.35 * g + .01, .6 * g + .01, .1), None, (.18, .4, .14)))
        for k in range(10): o.append(E((rr.uniform(-4, 4), .15 * g, rr.uniform(1, 3)), (.25 * g + .01, .2 * g + .01, .25 * g + .01), None, (.25, .5, .18)))
        for k in range(3): o += tree_r((-4 + k * 4, 0, 2.2 + (k % 2) * .5), .4 + .8 * g, seed=k)
        o += cat((.95, .3, 2.0), .6, rotm(0, math.pi + .4, 0), col=(.85, .4, .12))
        bc = stand(-.4, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.3 + d[0], 1.2 + d[1], -3.4); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    elif i == 4:
        o.append(ground((.3, .45, .2)))
        for r_ in range(3):
            o.append(BX((.6, .06, 2.0 + r_ * .7), (1.2, .06, .18), None, (.35, .24, .14), mat=4))
            for k in range(5): o.append(E((-.3 + k * .45, .2 + .15 * ease(t, .5 + k * .3, 1.5), 2.0 + r_ * .7), (.18, .16 * ease(t, .5 + k * .3, 1.5) + .01, .16), None, (.25, .55, .2)))
        for k in range(6): o.append(BX((.7 + (k % 3) * .22, .1 + (k // 3) * .2, 1.4), (.09, .1, .09), None, (.75, .75, .78), mat=13))
        bc = stand(-.3, 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False)
        if t > st[1]: o.append(E((.2, .7, 1.1), (.12, .09, .09), rotm(0, 0, .3), (.75, .6, .35), mat=4))
        cam = (.3 + d[0], 1.4 + d[1], -2.8); tgt = (.1, .55, 2.4)
        B.FOCUS['d'] = 3.2; B.FOCUS['k'] = .35
    elif i == 5:
        o.append(ground((.32, .45, .2))); rr = np.random.default_rng(3)
        for k in range(9): o += tree_r((rr.uniform(-8, 8), 0, rr.uniform(6, 16)), 1.3, seed=k)
        o.append(BX((3.5, 2.2, 14), (2.0, 2.2, 1.5), None, (.55, .55, .55), mat=4))
        o += deer((1.0, .85, 3.2), 1.0, rotm(0, math.pi + .5, 0), t)
        o += dog((-1.6 + .3 * t * .1, .45, 4.5), .8, rotm(0, .3, 0), t, col=(.45, .45, .47))
        bc = stand(-.4, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.3 + d[0], 1.2 + d[1], -2.8); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU WERE", "THE LAST PERSON?")
        ttext(cr, "JUST YOU.", W / 2, 260, 120, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "POWER: FAILING", W / 2, 240, 100, Y, t, .4, st[1] - .1)
        ttext(cr, "LIGHTS OUT", W / 2, 260, 120, CY, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "FREE CRISPS", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "FRESH STUFF:", W / 2, 230, 100, WH, t, st[1] + .1)
        ttext(cr, "GONE OFF", W / 2, 345, 120, RD, t, st[1] + .6)
    elif i == 3:
        ttext(cr, "NATURE MOVES IN", W / 2, 240, 100, Y, t, .4, st[1] - .1)
        ttext(cr, "CITIES TURN", W / 2, 230, 104, WH, t, st[1] + .1)
        ttext(cr, "INTO FORESTS", W / 2, 345, 104, (.5, 1, .4), t, st[1] + .5)
    elif i == 4:
        ttext(cr, "TINS LAST YEARS", W / 2, 240, 100, WH, t, .4, st[1] - .1)
        ttext(cr, "GROW YOUR OWN", W / 2, 355, 100, Y, t, 1.6, st[1] - .1)
        ttext(cr, "TATTIES FIRST", W / 2, 260, 110, Y, t, st[1] + .1)
    elif i == 5:
        ttext(cr, "CHERNOBYL:", W / 2, 230, 110, WH, t, .4)
        ttext(cr, "WILDLIFE CAME BACK", W / 2, 345, 84, (.5, 1, .4), t, 1.4)
        ttext(cr, "WOLVES. DEER. HORSES.", W / 2, 460, 66, Y, t, st[1] + .2)
    elif i == 6:
        ttext(cr, "QUIET ROADS", W / 2, 240, 110, Y, t, .4, st[1] - .1)
        ttext(cr, "I'D MISS YOU LOT", W / 2, 355, 96, CY, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "MORE COMING", "SOON")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
