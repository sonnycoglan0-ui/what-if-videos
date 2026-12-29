import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
SIDE = ((400, 30, 100), (2.4, 2.3, 2.1), (.02, .02, .03))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i in (0, 6, 5):
        sky = 0; light = SPL
        spin = (t * .8 if i != 0 else .8 * min(t, st[1]) - .4 * max(0, t - st[1]) ** 2 * 0)
        earth(o, R=rotm(.4, -1.0 + (t * .6 if i == 6 else min(t, st[1] - .3) * .6), 0))
        bc = (-.65, -.55 + .08 * math.sin(t), 1.5); R = face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True)
        if i == 5: o.append(E((2.4, 2.4, 11), .6, rotm(0, t * .1, 0), (.8, .8, .8), mat=17))
        if i == 6: dp = (.45, -.55 + .06 * math.sin(t * 1.3), 1.4); o += duck(dp, .26, face_cam(dp, (0, .5, -5), (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t)))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
    elif i == 1:
        o.append(ground((.3, .5, .2))); o += town(0, 14, n=12, seed=4, spread=8)
        go = ease(t, st[1] - .8, .5); sh = .04 * math.sin(t * 50) * go
        for k, (x, z, col) in enumerate(((-1.0, 3.5, (.2, .3, .25)), (.8, 4.2, (.6, .2, .2)), (0, 5.5, (.3, .3, .8)))):
            fx = x + 9 * go * go; o.append(BX((fx, .45 + 1.5 * go * math.sin(k + 1), z), (.25, .45, .25), rotm(0, 0, -3 * go), col, mat=4))
        bc = stand(-.3 + 3 * go * go, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -2 * go), astro=False, squint=-.4 * go)
        cam = (.2 + d[0], 1.2 + d[1] + sh, -3.0)
    elif i == 2:
        sky = 3.1; o.append(ground((.3, .45, .22)))
        rr = np.random.default_rng(2)
        for k in range(30): x = ((rr.random() + t * 1.6) % 1) * 10 - 5; o.append(BX((x, rr.uniform(.2, 3), rr.uniform(1, 7)), (.5, .01, .01), None, (1, 1, 1), emit=1.2, fade=.5))
        for k in range(6): x = ((rr.random() + t * 1.1) % 1) * 12 - 6; o.append(E((x, .5 + rr.uniform(0, 2), rr.uniform(3, 8)), .12, rotm(t * 5, k, 0), (.4, .6, .2), mat=4))
        o += tree_r((2.5, 0, 9), 1.3, seed=3)
        bc = stand(-.25, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .25), astro=False, stretch=.85, squint=.7)
    elif i == 3:
        sky = 0; light = SIDE; earth(o, (0, .3, 7), 2.4, R=rotm(.4, -1.0, 0))
        bc = (.75, -.6 + .08 * math.sin(t), 1.5); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)), astro=True)
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
    else:
        sky = 3.1; o.append(ground((.3, .45, .22))); o += town(0, 9, n=14, seed=7, spread=7)
        lv = .1 + .35 * ease(t, .3, 3); o.append(BX((0, lv - .5, 5), (30, .5, 30), None, (.08, .22, .28), mat=16))
        bc = stand(-.3, 2.0, lv - .1); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.3)
        for k in (-1, 1): o.append(BX((bc[0] + .18 * k, lv - .05, bc[2]), (.1, .2, .14), None, (.15, .4, .2), mat=13))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH", "STOPPED SPINNING?")
        ttext(cr, "HOLD ON", W / 2, 260, 120, RD, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "EQUATOR SPEED:", W / 2, 230, 104, WH, t, .4); ttext(cr, "~1,000 MPH", W / 2, 345, 120, Y, t, 1.0)
    elif i == 2:
        ttext(cr, "WINDS FASTER THAN", W / 2, 230, 92, WH, t, .4); ttext(cr, "ANY HURRICANE", W / 2, 345, 104, RD, t, 1.0)
    elif i == 3:
        ttext(cr, "1 DAY = 1 YEAR", W / 2, 230, 116, Y, t, .4); ttext(cr, "6 MONTHS DARK", W / 2, 345, 104, CY, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "OCEANS SLIDE", W / 2, 230, 116, CY, t, .4); ttext(cr, "TO THE POLES", W / 2, 345, 110, WH, t, 1.0)
    elif i == 5:
        ttext(cr, "EARTH IS SLOWING", W / 2, 230, 100, WH, t, .4); ttext(cr, "~2 MS PER CENTURY", W / 2, 345, 96, Y, t, 1.2)
    else:
        ttext(cr, "KEEP SPINNING,", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "EARTH", W / 2, 355, 120, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU FELL", "INTO A BLACK HOLE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
