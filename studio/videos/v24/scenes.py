import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
NIGHT = ((-200, 400, -300), (.45, .5, .75), (.08, .09, .14))
WARM = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2))

def walls(wall=(.82, .78, .66), floor=(.45, .32, .22)):
    return [BX((0, -.05, 3), (6, .05, 6), None, floor, mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, wall, mat=8)]
def bedroom(o, lamp=1.):
    o += walls(wall=(.45, .5, .68), floor=(.42, .3, .22))
    o.append(BX((-1.6, .3, 4.2), (1.0, .3, 1.6), None, (.85, .85, .9), mat=4)); o.append(BX((-1.6, .65, 4.2), (1.0, .08, 1.55), None, (.35, .45, .8), mat=4))
    o.append(BX((-1.6, .8, 5.5), (.6, .12, .25), None, (.95, .95, .97), mat=4)); o.append(BX((-1.6, .7, 5.85), (1.05, .7, .08), None, (.4, .28, .2), mat=4))
    o.append(BX((.2, .3, 5.5), (.35, .3, .3), None, (.45, .32, .22), mat=4))
    o.append(E((.2, .8, 5.5), (.18, .2, .18), None, (1.4, 1.15, .7), emit=1.2 * lamp))
    o.append(BX((1.8, 2.0, 5.95), (.7, .5, .02), None, (.05, .06, .12), emit=.3)); o.append(BX((1.8, 2.0, 5.93), (.72, .02, .03), None, (.9, .9, .9)))
def clock(o, c, h):
    o.append(E((c[0], c[1], c[2] - .03), (.4, .4, .03), None, (.95, .95, .93), mat=13)); o.append(E((c[0], c[1], c[2] + .01), (.45, .45, .03), None, (.15, .15, .17)))
    for k, (ln, a) in enumerate(((.22, h / 12 * 2 * math.pi), (.32, h * 2 * math.pi))):
        o.append(BX((c[0] + ln / 2 * math.sin(a), c[1] + ln / 2 * math.cos(a), c[2] - .075), (.02, ln / 2, .01), rotm(0, 0, -a), (.1, .1, .1)))
def desk(o, c):
    o.append(BX((c[0], .75, c[2]), (1.2, .04, .5), None, (.55, .4, .28), mat=4))
    for x in (-1.1, 1.1): o.append(BX((c[0] + x, .37, c[2]), (.04, .37, .45), None, (.45, .32, .22), mat=4))
    o.append(BX((c[0] + .5, 1.15, c[2] + .2), (.45, .3, .02), None, (.08, .08, .1), mat=13)); o.append(BX((c[0] + .5, 1.15, c[2] + .18), (.4, .26, .01), None, (.4, .7, 1), emit=.8))
def bin_(o, c, lid=0.):
    o.append(BX((c[0], .55, c[2]), (.35, .55, .4), None, (.15, .3, .18), mat=13)); o.append(BX((c[0], 1.12, c[2] - .05 * lid), (.37, .03, .42), rotm(-.6 * lid, 0, 0), (.12, .25, .14), mat=13))
    for x in (-.3, .3): o.append(E((c[0] + x, .08, c[2] - .38), (.02, .08, .08), None, (.08, .08, .08)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.6 + d[1], -2.4); tgt = (0, 1.0, 3)
    if i in (0, 6):
        light = NIGHT; sky = 4; sd = light[0]; bedroom(o)
        h = lerp(2, 5, ease(t, 1, 6)) if i == 0 else 23
        clock(o, (.6, 2.2, 5.86), h)
        if i == 0:
            bc = stand(.9, 3.6, .12); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, smile=True)
            o.append(E(part(bc, R, (.2 * s, .2 * s, -.9 * s)), .001, None, (1, 1, 1)))
        else:
            bc = (-1.6, .95, 4.9); R = face_cam(bc, (bc[0], bc[1] + 3, bc[2] - 1.2), (0, 1, 0)) @ rotm(-.9, 0, 0)
            o += blob(bc, s * .9, R, squint=1.0, smile=True)
            dp = (-1.05, 1.0, 5.4); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.4, 0))
            cam = (.4 + d[0], 2.0 + d[1], 1.2); tgt = (-1.2, .8, 5.0)
        B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .3
        B.PROJ["clock"] = project(cam, tgt, fov, (.6, 2.2, 5.92))
    elif i == 1:
        o += walls()
        o.append(BX((0, .45, 3.2), (1.4, .05, .6), None, (.6, .45, .3), mat=4)); o.append(BX((0, .22, 3.2), (1.2, .2, .5), None, (.5, .36, .24), mat=4))
        tip = ease(t, 3.0, .4); mc = (.5 + .3 * tip, .58 - .45 * ease(t, 3.3, .3), 3.0 - .3 * tip)
        o += pint_glass(mc, tea=True)
        if t > 3.5: o.append(E((.75, .51, 2.75), (.4 * ease(t, 3.5, .6), .01, .25), None, (.55, .35, .18)))
        wob = .12 * math.sin(t * 2.3) + .08 * math.sin(t * 3.7)
        fall = ease(t, st[1] + 1.2, .5)
        bc = (-.4 + .2 * fall, .12 + s * .93, 2.2 + .3 * fall); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-1.4 * fall, 0, wob * (1 - fall))
        o += blob(bc, s, R, squint=.5, smile=False)
        cam = (.4 + d[0], 1.5 + d[1], -1.6); tgt = (0, .6, 3)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .35
    elif i == 2:
        o += walls(); desk(o, (0, 0, 3.5))
        nap = 1.0 if (t % 2.6) > 2.0 else 0.0
        bc = (-.2, .9 + s * .6 - .08 * nap, 2.9); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.3 * nap, 0, 0)
        o += blob(bc, s, R, squint=.55 + .45 * nap, smile=False)
        o.append(BX((-.2, .45, 2.75), (.35, .04, .3), None, (.3, .3, .35), mat=13))
        cam = (.4 + d[0], 1.7 + d[1], -.8); tgt = (0, 1.1, 3.2)
        B.FOCUS['d'] = 3.8; B.FOCUS['k'] = .35
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 3:
        o += walls()
        o.append(BX((.3, 1.8, 5.88), (.75, .9, .02), None, (.97, .97, .95), mat=13)); o.append(BX((.3, 2.55, 5.86), (.75, .15, .02), None, (.85, .15, .15), mat=13))
        bc = stand(-.55, 3.2, .12); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 1.5))
        o += blob(bc, s, R, squint=.75, smile=False)
        for ex in (-.37, .37): o.append(E(part(bc, R, (ex * s, -.02 * s, -.93 * s)), (.17 * s, .06 * s, .03 * s), R, (.55, .35, .5)))
        cam = (0 + d[0], 1.4 + d[1], -1.4); tgt = (0, 1.0, 5)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .3
        B.PROJ["cal"] = project(cam, tgt, fov, (.3, 1.7, 5.85))
    elif i == 4:
        o.append(ground((.42, .42, .44))); o.append(BX((0, 1.5, 7), (8, 1.5, .2), None, (.55, .35, .28), mat=12))
        lid = ease(t, st[1] + 1.0, .6); bin_(o, (.9, 0, 3.0), lid)
        n = int(lerp(0, 18, ease(t, st[1] + .5, 5))); rr = np.random.default_rng(3)
        for k in range(18):
            p_ = (rr.uniform(-.2, 2.2), 0, rr.uniform(2.2, 4.2)); r = rr.uniform(.22, .32)
            if k < n: o.append(E((p_[0], r * .8 + (k // 6) * .3, p_[2]), (r, r * .85, r), rotm(0, rr.uniform(0, 3), 0), (.08, .08, .09), mat=13))
        bc = stand(-.6, 1.5, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), squint=.3 * ease(t, st[1], 2), smile=t < st[1])
        o.append(E((-.6, 1.4, 1.1), (.22, .2, .2), None, (1, .8, .9), emit=.25 * (1 - ease(t, st[1], .5)), fade=.6 * (1 - ease(t, st[1], .5))))
        light = DAY; sd = SUN; cam = (.3 + d[0], 1.6 + d[1], -3.6); tgt = (.3, .55, 3)
        B.FOCUS['d'] = 5.6; B.FOCUS['k'] = .35
    elif i == 5:
        sky = 5; light = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3)); sd = light[0]
        o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8))
        dc = (lerp(2.5, -.8, ease(t, .3, 7)), .3 + .15 * math.sin(t * 1.3), 2.5)
        Rd = rotm(0, math.pi, .08 * math.sin(t * 1.3))
        o += dolphin(dc, 1.0, Rd)
        o.append(E(part(dc, Rd, (.75, .05, -.25)), (.05, .013, .03), Rd, (.55, .6, .66)))
        bc = (-.75, -.3 + .1 * math.sin(t), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=True)
        cam = (.3 + d[0], .6 + d[1], -3.8); tgt = (0, 0, 2.5)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .3
        B.PROJ["dol"] = project(cam, tgt, fov, dc)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU", "NEVER SLEPT?")
        ttext(cr, "+8 HOURS A DAY", W / 2, 260, 100, Y, t, st[1] + .2, st[2] - .1)
        ttext(cr, "WHAT COULD GO WRONG?", W / 2, 260, 76, CY, t, st[2])
    elif i == 1:
        ttext(cr, "NIGHT 1", W / 2, 240, 120, Y, t, .4, st[1] - .1)
        ttext(cr, "REACTIONS ≈ A FEW PINTS", W / 2, 360, 66, WH, t, 1.6, st[1] - .1)
        for k, w_ in enumerate(("CLUMSY", "GRUMPY", "FORGETFUL")): ttext(cr, w_, W / 2, 240 + 110 * k, 90, [RD, Y, CY][k], t, st[1] + .2 + .6 * k)
    elif i == 2:
        bx, by = B.PROJ.get("blob", (360, 800))
        ttext(cr, "MICROSLEEPS", W / 2, 240, 120, Y, t, .5)
        if (t % 2.6) > 2.0: ttext(cr, "zZz", clamp(bx + 150, 150, W - 150), by - 220, 80, WH, t, t - (t % 2.6) + 2.0, t - (t % 2.6) + 2.6)
        ttext(cr, "YOU DON'T EVEN NOTICE", W / 2, 360, 68, WH, t, st[1] + .2)
    elif i == 3:
        cx, cy = B.PROJ.get("cal", (600, 700))
        dd = int(lerp(1, 11, ease(t, .5, 3.5)))
        ttext(cr, f"DAY {dd}", clamp(cx, 200, W - 200), cy + 20, 120, (.15, .15, .2), t, .3)
        ttext(cr, "RECORD: ~11 DAYS", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, "(1964)", W / 2, 350, 70, WH, t, 2.4, st[1] - .1)
        ttext(cr, "BRAIN: BUFFERING...", W / 2, 260, 86, RD, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "SLEEP =", W / 2, 230, 96, WH, t, .4, st[1] - .1)
        ttext(cr, "BRAIN BIN DAY", W / 2, 345, 110, Y, t, 1.0, st[1] - .1)
        ttext(cr, "SKIP IT = PILE UP", W / 2, 260, 96, RD, t, st[1] + .4)
    elif i == 5:
        dx, dy = B.PROJ.get("dol", (500, 800))
        ttext(cr, "DOLPHINS:", W / 2, 230, 100, WH, t, .4)
        ttext(cr, "HALF-BRAIN NAPS", W / 2, 345, 100, CY, t, 1.2)
        ttext(cr, "CLEVER BUGGERS", W / 2, 460, 80, Y, t, st[1] + 1.8)
    elif i == 6:
        ttext(cr, "LIVE WITHOUT SLEEP?", W / 2, 240, 90, WH, t, .5, st[1] - .1)
        ttext(cr, "NO CHANCE.", W / 2, 360, 120, RD, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF ALIENS", "VISITED EARTH?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
