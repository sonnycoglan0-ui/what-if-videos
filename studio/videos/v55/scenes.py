import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
GREYD = ((-200, 250, -250), (1.3, 1.3, 1.35), (.28, .28, .3))
MUD = (.4, .3, .2)

def stumps(o, seed=1, n=7):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-4, 4), rr.uniform(4, 14)
        if abs(x) < 1.2 and z < 6: continue
        o.append(BX((x, .15, z), (.18, .15, .18), rotm(0, rr.uniform(0, 3), 0), (.45, .32, .2), mat=4)); o.append(E((x, .3, z), (.18, .02, .18), None, (.8, .7, .5), mat=4))
def rain(o, t, n=40):
    rr = np.random.default_rng(2)
    for k in range(n): o.append(BX((rr.uniform(-3, 3), 3.5 - ((rr.random() + t * .8) % 1) * 3.7, rr.uniform(1, 7)), (.006, .12, .006), None, (.7, .8, .9), fade=.6))
def squirrel(o, c, t):
    R = rotm(0, math.pi / 2, 0); col = (.8, .32, .12)
    o.append(E(c, (.16, .2, .14), R, col, mat=4)); h = (c[0], c[1] + .22, c[2] - .03); o.append(E(h, .11, R, col, mat=4))
    for k in (-1, 1):
        o.append(E((h[0] + .06 * k, h[1] + .1, h[2]), (.03, .07, .02), None, col)); o.append(E((h[0] + .045 * k, h[1] + .02, h[2] - .09), .022, None, (.02, .02, .02)))
    for k in range(6): o.append(E((c[0] + .05 * math.sin(t * 2 + k * .3), c[1] - .05 + .09 * k, c[2] + .22 + .03 * math.sin(k)), .1 + .02 * math.sin(k), None, col, mat=4))
    o.append(E((c[0], c[1] - .02, c[2] - .13), (.08, .1, .04), None, (.95, .9, .8)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = GREYD; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i == 0:
        o.append(ground(MUD)); stumps(o)
        bc = stand(-.3, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4, smile=False)
    elif i == 1:
        sky = 3; light = DAY; o.append(ground((.3, .5, .2))); gone = ease(t, st[1] - .6, .6)
        if gone < .99: o += tree_r((.7, 0, 4.5), 1.4 * (1 - gone) + .01, seed=2)
        for k in range(8):
            ph = (t * .3 + k / 8) % 1; o.append(E((.7 + .6 * math.sin(k * 2.1), 2.0 + 2.0 * ph, 4.0), .06 + .05 * ph, None, (.8, .95, 1), mat=3, fade=(1 - ph) * (1 - gone) + .01))
        bc = stand(-.5, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5 * gone)
    elif i == 2:
        o.append(ground(MUD)); rain(o, t); stumps(o, 3)
        o.append(BX((0, .02, 4), (6, .02, .6 + .3 * ease(t, .5, 3)), rotm(0, .2, 0), (.35, .25, .15), mat=13))
        bc = stand(-.35, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5, smile=False)
        o.append(E((bc[0] + .05, bc[1] + .62, bc[2]), (.5, .06, .5), None, (.2, .5, .9), mat=13)); o.append(BX((bc[0] + .05, bc[1] + .3, bc[2]), (.01, .3, .01), None, (.3, .3, .3)))
    elif i == 3:
        sky = 3; light = DAY; o.append(ground((.3, .5, .2))); o += tree_r((2.6, 0, 6), 1.6, seed=4)
        o.append(BX((.5, 1.9, 4.5), (1.8, .07, .07), rotm(0, 0, .08), (.4, .28, .16), mat=4))
        squirrel(o, (.4, 2.2, 4.45), t)
        bc = stand(-.45, 2.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, 0, 0), astro=False)
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.1, 4)
    elif i == 4:
        o.append(BX((0, -.05, 3), (5, .05, 5), None, (.6, .6, .62), mat=8)); o.append(BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.8, .8, .82), mat=4))
        ck = ease(t, st[1] - .2, .3); o.append(E((.6, .14 + 1.0 * (1 - ck) if ck < 1 else .14, 2.4), .14 * (1 - ease(t, st[1] + .8, .3)) + .001, None, (.45, .2, .08), mat=13))
        bc = stand(-.4, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4, smile=False)
        cam = (.2 + d[0], 1.4 + d[1], -2.4); tgt = (0, .9, 4)
    elif i == 5:
        sky = 3; light = DAY; o.append(ground((.25, .45, .18)))
        rr = np.random.default_rng(9)
        for k in range(26):
            x, z = rr.uniform(-6, 6), rr.uniform(4, 22)
            if abs(x) < 1.0 and z < 6: continue
            o += tree_r((x, 0, z), rr.uniform(.9, 1.5), seed=k)
        bc = stand(-.3, 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
    else:
        sky = 3; light = DAY; o.append(ground(MUD))
        o.append(E((.3, .02, 2.6), (.4, .06, .3), None, (.3, .22, .14), mat=4))
        g = ease(t, .4, 2.5); o.append(BX((.3, .25 * g + .01, 2.6), (.025, .25 * g + .01, .025), None, (.4, .28, .16), mat=4))
        for k in range(3): o.append(E((.3 + .1 * (k - 1), .5 * g + .05 * k, 2.6), (.09 * g + .01, .05 * g + .01, .06 * g + .01), rotm(0, 0, .5 * (k - 1)), (.3, .65, .2)))
        bc = stand(-.4, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        dp = stand(.9, 2.4, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
        o.append(E((dp[0] - .2, .35, dp[1] * 0 + 2.4), (.06, .1, .06), rotm(0, 0, .5), (.6, .6, .65), mat=13))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH HAD", "NO TREES?")
        ttext(cr, "NOT A SINGLE ONE", W / 2, 260, 100, RD, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "TREES MAKE", W / 2, 230, 116, WH, t, .4); ttext(cr, "OXYGEN", W / 2, 345, 130, CY, t, 1.0)
    elif i == 2:
        ttext(cr, "ROOTS HOLD", W / 2, 230, 116, WH, t, .4); ttext(cr, "THE SOIL", W / 2, 345, 120, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "RED SQUIRRELS", W / 2, 230, 110, (1, .55, .3), t, .4); ttext(cr, "NORTHUMBERLAND", W / 2, 345, 100, WH, t, 1.2)
    elif i == 4:
        ttext(cr, "NO WOOD. NO PAPER.", W / 2, 230, 90, WH, t, .4); ttext(cr, "NO CONKERS.", W / 2, 345, 110, RD, t, st[1] - .1)
    elif i == 5:
        ttext(cr, "~3 TRILLION TREES", W / 2, 230, 96, Y, t, .4); ttext(cr, "~400 EACH", W / 2, 345, 116, (.5, 1, .5), t, 1.4)
    else:
        ttext(cr, "PLANT ONE, PET", W / 2, 240, 110, (.5, 1, .5), t, .4, st[1] - .1)
        ttext(cr, "THAT'S ANOTHER TWENTY", W / 2, 230, 80, Y, t, st[1] + .1); ttext(cr, "STAY CURIOUS, PET", W / 2, 345, 90, CY, t, st[1] + 1.0)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
