import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
FCOL = [(1, .4, .6), (.95, .95, .3), (.7, .5, 1), (1, .55, .2), (1, 1, 1)]

def meadow(o, seed=1, n=40, near=1.2):
    o.append(ground((.28, .5, .18)))
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-6, 6), rr.uniform(-1, 14)
        if abs(x) < near and z < 2.5: continue
        o += flower((x, 0, z), rr.uniform(.35, .7), FCOL[k % 5])
    for k in range(5): o += tree_r((rr.uniform(-14, 14), 0, rr.uniform(18, 30)), 1.6, seed=k)
def swarm(o, t, n, ctr, rad, fade=1., seed=2, sc=.22):
    rr = np.random.default_rng(seed)
    for k in range(n):
        a = t * rr.uniform(.8, 1.6) + rr.uniform(0, 6.28); r = rad * rr.uniform(.6, 1.1)
        c = (ctr[0] + r * math.cos(a), ctr[1] + .4 * math.sin(t * 2 + k) + rr.uniform(-.3, .3), ctr[2] + r * math.sin(a) * .6)
        if fade > .02: o += bee(c, sc * fade, rotm(0, -a - math.pi / 2, 0), t + k)
def cow(c, s, R, chew=0.):
    W_ = (.95, .95, .93); K = (.1, .1, .1)
    o = [E(part(c, R, (0, 0, 0)), (.9 * s, .5 * s, .45 * s), R, W_)]
    for p_ in ((.2, .25, .3), (-.4, .1, -.38), (-.1, .3, -.2)): o.append(E(part(c, R, (p_[0] * s, p_[1] * s, p_[2] * s)), (.28 * s, .22 * s, .2 * s), R, K))
    hc = part(c, R, (1.0 * s, .2 * s - .05 * chew * s, 0)); o.append(E(hc, (.32 * s, .28 * s, .26 * s), R, W_))
    o.append(E(part(c, R, (1.25 * s, .1 * s, 0)), (.14 * s, .15 * s, .2 * s), R, (1, .7, .7)))
    for ez in (-1, 1):
        o.append(E(part(c, R, (1.12 * s, .32 * s, ez * .14 * s)), .05 * s, R, K))
        o.append(E(part(c, R, (.95 * s, .48 * s, ez * .22 * s)), (.04 * s, .12 * s, .04 * s), R, (.9, .85, .7)))
    for lx in (-.6, .6):
        for lz in (-.25, .25): o.append(BX(part(c, R, (lx * s, -.65 * s, lz * s)), (.08 * s, .3 * s, .08 * s), R, W_))
    return o
def shelves(o, x0, full):
    rr = np.random.default_rng(5)
    o.append(BX((x0, 1.4, 3.5), (2.2, 1.4, .05), None, (.85, .86, .88), mat=13))
    for k in range(4):
        y = .3 + k * .65; o.append(BX((x0, y, 3.2), (2.2, .03, .35), None, (.8, .8, .82), mat=13))
        for j in range(10):
            if rr.random() > full: continue
            col = [(.9, .2, .2), (.95, .8, .2), (.3, .7, .3), (1, .55, .2), (.7, .3, .6)][(j + k) % 5]
            o.append(E((x0 - 2 + j * .44, y + .14, 3.1), (.16, .12, .16), None, col))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -5.0); tgt = (0, .9, 3)
    if i in (0, 6):
        meadow(o, 1); cam = (.3 + d[0], 1.3 + d[1], -3.6)
        bc = stand(0, 1.2, 0); R = face_cam(bc, cam, (0, 1, 0)); gone = ease(t, st[1] + 2.6, .4) if i == 0 else 0
        o += blob(bc, s, R, squint=.4 * gone, smile=gone < .5)
        swarm(o, t, 7, (bc[0], bc[1] + .5, bc[2] + .4), 1.3, 1 - gone)
        if i == 6:
            dp = stand(1.1, .9, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .4
    elif i == 1:
        o.append(ground((.28, .5, .18))); rr = np.random.default_rng(4)
        for k in range(14): o += flower((rr.uniform(-5, 5), 0, rr.uniform(4, 12)), rr.uniform(.4, .7), FCOL[k % 5])
        f1, f2 = (-.9, 0, 1.2), (.9, 0, 1.6)
        for f, col in ((f1, (1, .4, .6)), (f2, (.95, .95, .3))):
            o.append(E((f[0], .6, f[2]), (.04, .6, .04), None, (.2, .5, .15)))
            for k in range(8):
                a = k * math.pi / 4; o.append(E((f[0] + .28 * math.cos(a), 1.25, f[2] + .28 * math.sin(a)), (.24, .05, .24), rotm(0, -a, 0), col))
            o.append(E((f[0], 1.3, f[2]), .16, None, (1, .8, .15)))
        u = (math.sin(t * .7 - 1.2) + 1) / 2
        bp = (lerp(f1[0], f2[0], u), 1.65 + .25 * math.sin(u * math.pi), lerp(f1[2], f2[2], u))
        o += bee(bp, .35, rotm(0, 0 if math.cos(t * .7 - 1.2) > 0 else math.pi, 0), t)
        for k in range(6): o.append(E((bp[0] - .05 * k * (1 if math.cos(t * .7 - 1.2) > 0 else -1), bp[1] - .12 - .03 * k, bp[2]), .03, None, (1, .85, .2), emit=.3, fade=1 - k / 6))
        bc = stand(-.2, -.6, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0))
        cam = (0 + d[0], 1.7 + d[1], -6.2); tgt = (0, 1.0, 1.4)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .35
    elif i == 2:
        light = LAB; lab_set(o); sd = light[0]
        o.append(BX((0, .7, 1.5), (1.15, .05, .7), None, (.55, .38, .25), mat=4)); o.append(BX((0, .35, 1.5), (1.0, .35, .5), None, (.4, .28, .18), mat=4))
        y0 = .75; gone = ease(t, st[1] + 1.4, .6)
        o.append(E((-.8, y0 + .2, 1.2), .2, None, (.8, .1, .1), mat=13)); o.append(BX((-.8, y0 + .43, 1.2), (.015, .06, .015), None, (.3, .2, .1)))
        o.append(E((-.32, y0 + .16, 1.1), (.13, .16, .13), None, (.9, .12, .15), mat=13)); o.append(E((-.32, y0 + .31, 1.1), (.12, .04, .12), None, (.2, .6, .2)))
        for k in range(7): o.append(E((.05 + (k % 4) * .12, y0 + .05, 1.0 + (k // 4) * .13), (.07 * (1 - gone) + .001, .04 * (1 - gone) + .001, .05), rotm(0, k, 0), (.65, .42, .25)))
        o.append(E((.8, y0 + .18, 1.2), (.17, .17, .17), None, (.95, .95, .95), mat=13)); o.append(E((.8, y0 + .34, 1.2), (.14, .02, .14), None, (.25, .14, .07)))
        bc = stand(0, 1.95, .75); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), squint=.5 * gone, smile=gone < .5)
        cam = (0 + d[0], 2.0 + d[1], -3.0); tgt = (0, 1.0, 1.6)
        B.FOCUS['d'] = 3.9; B.FOCUS['k'] = .4
        for nm, p_ in (("apple", (-.8, y0 + .45, 1.2)), ("straw", (-.32, y0 + .35, 1.1)), ("almond", (.25, y0 + .12, 1.05)), ("coffee", (.8, y0 + .4, 1.2))): B.PROJ[nm] = project(cam, tgt, fov, p_)
    elif i == 3:
        o.append(ground((.55, .48, .22))); rr = np.random.default_rng(6)
        for k in range(160):
            x, z = rr.uniform(-5, 5), rr.uniform(1.5, 12); sw = .12 * math.sin(t * 2 + x * .5)
            o.append(E((x + sw * .5, .45, z), (.018, .45, .018), rotm(0, 0, sw), (.85, .7, .3)))
            o.append(E((x + sw, .95, z), (.04, .12, .04), rotm(0, 0, sw), (.9, .75, .3)))
        tray_of_chips(o, (.55, .9, .5)); o.append(BX((.55, .45, .5), (.05, .45, .05), None, (.4, .4, .42)))
        fall = ease(t, st[1] + 2.6, .5)
        bc = (-.4, .12 + s * .93 - .1 * fall, .4 + .35 * fall); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(1.2 * fall, 0, 0)
        o += blob(bc, s, R, squint=.3 + .5 * fall)
        cam = (.2 + d[0], 1.3 + d[1], -4.2); tgt = (0, .9, 1.5)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .4
    elif i == 4:
        o.append(BX((0, -.05, 3), (12, .05, 12), None, (.85, .85, .87), mat=8)); light = LAB; sd = light[0]
        o.append(BX((0, 3, 6), (12, 3, .1), None, (.9, .92, .95), mat=8))
        cw = ease(t, st[1] - .3, .8)
        shelves(o, lerp(-.3, -2.6, cw), lerp(.85, .3, ease(t, 1.0, 2.0)))
        if cw > 0:
            o.append(BX((1.8, .02, 2.2), (1.6, .02, 1.4), None, (.3, .55, .2), mat=8))
            for k in range(12): o += flower((.6 + (k % 4) * .6, 0, 1.0 + (k // 4) * .6), .2, (1, .8, .9))
            o += cow((1.9, .95, 2.4), .9 * cw + .01, rotm(0, math.pi + .5, 0), math.sin(t * 6))
        bc = stand(lerp(.0, .3, cw), .6, .12); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), squint=.4 * (1 - cw), smile=cw > .5)
        cam = (.2 + 1.2 * cw + d[0], 1.8 + d[1], -4.6); tgt = (1.2 * cw, 1.2, 2.5)
        B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .35
    elif i == 5:
        light = LAB; lab_set(o); sd = light[0]
        o.append(BX((0, .7, 1.5), (1.15, .05, .7), None, (.55, .38, .25), mat=4)); o.append(BX((0, .35, 1.5), (1.0, .35, .5), None, (.4, .28, .18), mat=4))
        fill = ease(t, .8, st[1] - 1.0)
        jc = (-.5, .75, 1.2)
        o.append(E((jc[0], jc[1] + .38, jc[2]), (.28, .38, .28), None, (.9, .95, 1), mat=3, fade=.25))
        o.append(E((jc[0], jc[1] + .02 + .35 * fill, jc[2]), (.25, .35 * fill + .01, .25), None, (1.0, .62, .1), emit=.6))
        o.append(E((jc[0], jc[1] + .8, jc[2]), (.27, .05, .27), None, (.85, .7, .2), mat=13))
        sp = (.45, .78, 1.0); o.append(E(sp, (.14, .035, .09), None, (.85, .85, .9), mat=13)); o.append(BX((sp[0] + .3, sp[1] + .01, sp[2]), (.25, .012, .025), None, (.85, .85, .9), mat=13))
        drop = ease(t, st[1] + 1.2, .8)
        o.append(E((sp[0], sp[1] + .03, sp[2]), .035 * drop + .001, None, (1, .62, .1), emit=.6))
        bp = (sp[0] + .5 - .5 * ease(t, st[1] + .3, 1), sp[1] + .35 + .05 * math.sin(t * 3), sp[2] - .2)
        o += bee(bp, .4, rotm(0, math.pi, 0), t)
        bc = stand(.35, 1.95, .75); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)))
        cam = (0 + d[0], 2.0 + d[1], -3.0); tgt = (0, 1.0, 1.6)
        B.FOCUS['d'] = 3.8; B.FOCUS['k'] = .4
        B.PROJ["spoon"] = project(cam, tgt, fov, sp)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF BEES", "DISAPPEARED?")
        ttext(cr, "GONE.", W / 2, 260, 150, RD, t, st[1] + 2.6, st[2] - .1)
        ttext(cr, "UH OH...", W / 2, 260, 110, CY, t, st[2])
    elif i == 1:
        ttext(cr, "POLLINATION", W / 2, 250, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "FLOWERS MAKE FRUIT", W / 2, 370, 66, WH, t, 2.2, st[1] - .1)
        ttext(cr, "NO BEES = CROPS STRUGGLE", W / 2, 260, 72, RD, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "NEED POLLINATORS", W / 2, 230, 96, Y, t, .4, st[1] + 3)
        for k, (nm, lb) in enumerate((("apple", "APPLES"), ("straw", "STRAWBERRIES"), ("almond", "ALMONDS"), ("coffee", "COFFEE"))):
            x, y = B.PROJ.get(nm, (360, 900)); ttext(cr, lb, clamp(x, 170, W - 170), y - 80 - 140 * (k % 2), 44, WH, t, .8 + k * .7, st[1] + 3)
        ttext(cr, "ALMONDS: BARELY ANY", W / 2, 360, 80, RD, t, st[1] + 1.6)
    elif i == 3:
        ttext(cr, "WIND-POLLINATED", W / 2, 240, 110, Y, t, .5, st[1] - .1)
        ttext(cr, "WHEAT + RICE: FINE", W / 2, 360, 76, WH, t, 1.8, st[1] - .1)
        ttext(cr, "CHIPS: SAFE!", W / 2, 260, 120, (.5, 1, .4), t, st[1] + .6)
        ttext(cr, "PHEW.", W / 2, 400, 96, WH, t, st[1] + 2.6)
    elif i == 4:
        p = lerp(1.20, 4.80, ease(t, 1.5, 3))
        ttext(cr, "EMPTIER SHELVES", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, f"FRUIT: £{p:.2f}", W / 2, 360, 96, RD, t, 1.5, st[1] - .1)
        ttext(cr, "COWS EAT CLOVER", W / 2, 240, 100, Y, t, st[1] + .3)
        ttext(cr, "SO EVEN MILK GETS TRICKY", W / 2, 360, 62, WH, t, st[1] + 2.5)
    elif i == 5:
        f = int(lerp(0, 1000000, ease(t, .8, st[1] - 1.2)))
        ttext(cr, "1 JAR OF HONEY", W / 2, 230, 100, Y, t, .4, st[1] - .1)
        ttext(cr, f"{f:,} FLOWERS", W / 2, 350, 90, WH, t, .8, st[1] - .1)
        x, y = B.PROJ.get("spoon", (600, 1000))
        ttext(cr, "1 BEE'S LIFE:", W / 2, 230, 90, WH, t, st[1] + .2)
        ttext(cr, "1/12 TEASPOON", W / 2, 350, 110, Y, t, st[1] + 1.0)
        ttext(cr, "ABSOLUTE GRAFTERS", W / 2, 470, 70, CY, t, st[1] + 3.0)
    elif i == 6:
        ttext(cr, "WITHOUT BEES?", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        ttext(cr, "BADLY.", W / 2, 370, 130, RD, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU", "NEVER SLEPT?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
