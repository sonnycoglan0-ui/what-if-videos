import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def rings(o, c, t, n=3, rmax=1.6, col=(.5, .9, 1), speed=.6, plane='xy', size=.035):
    for r in range(n):
        rr_ = ((t * speed + r / n) % 1) * rmax
        for k in range(28):
            a = k / 28 * 2 * math.pi
            p = (c[0] + rr_ * math.cos(a), c[1] + rr_ * math.sin(a), c[2]) if plane == 'xy' else (c[0] + rr_ * math.cos(a), c[1], c[2] + rr_ * math.sin(a))
            o.append(E(p, size, None, col, emit=2.5, fade=1 - rr_ / rmax + .01))
def bat(o, c, t):
    fl = math.sin(t * 14); o.append(E(c, (.12, .15, .1), None, (.1, .08, .1), mat=13))
    for k in (-1, 1):
        o.append(E((c[0] + k * .3, c[1] + .1 * fl, c[2]), (.3, .02, .15), rotm(0, 0, k * .5 * fl), (.12, .1, .12), mat=13))
        o.append(E((c[0] + .06 * k, c[1] + .17, c[2]), (.03, .07, .03), None, (.1, .08, .1)))
def earmuffs(o, bc, R):
    for k in (-1, 1): o.append(E(part(bc, R, (k * .95 * s, .1 * s, 0)), (.2 * s, .3 * s, .25 * s), R, (.95, .3, .4), mat=4))
    o.append(E(part(bc, R, (0, .85 * s, 0)), (1.0 * s, .07 * s, .07 * s), R, (.3, .3, .35), mat=13))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -2.8); tgt = (0, .9, 4)
    B.PROJ = {}
    if i in (0, 6):
        street_set(o); bc = stand(-.25, 2.2); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.5 * (i == 6), smile=i != 0 or t < 3)
        if i == 0: rings(o, (bc[0], bc[1], bc[2] + .1), t, 3, 1.6)
        if i == 6: earmuffs(o, bc, R); dp = stand(.55, 2.2, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        o.append(ground((.3, .5, .2))); o += dog((.6, .3, 3.2), .8, rotm(0, math.pi / 2 + .4, 0), t)
        rings(o, (.4, .9, 3.0), t * 2, 4, 1.0, (1, .5, 1), .8, size=.025)
        bc = stand(-.5, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False)
        o.append(BX(part(bc, R, (.5 * s, -.15 * s, -.8 * s)), (.12, .02, .02), R @ rotm(0, .6, 0), (.8, .82, .85), mat=13))
    elif i == 2:
        sky = 3; light = ((-200, 160, -250), (1.6, 1.4, 1.1), (.25, .22, .2)); o.append(ground((.7, .6, .35)))
        for k, x in enumerate((.3, 1.6)): o += elephant((x, 1.5 * .55, 5 + .8 * k), .55, rotm(0, math.pi + .4, 0), t)
        rings(o, (.8, .03, 5.4), t, 3, 3.5, (1, .8, .4), .3, 'xz', .05)
        bc = stand(-.6, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 1.6 + d[1], -2.8); tgt = (0, .9, 5)
    elif i == 3:
        sky = 4; light = NIGHT; o.append(ground((.25, .22, .2)))
        o.append(E((-3, 1, 9), (2.5, 3, 2), None, (.3, .27, .25), mat=4)); o.append(E((3.4, 1.4, 10), (2.5, 3.4, 2), None, (.3, .27, .25), mat=4))
        bc_ = (.4 + .6 * math.sin(t * .7), 2.0 + .3 * math.sin(t * 1.3), 4); bat(o, bc_, t)
        for r in range(3):
            rr_ = ((t * .7 + r / 3) % 1) * 1.6
            for k in range(9): a = -.6 + 1.2 * k / 8; o.append(E((bc_[0] + rr_ * math.cos(a), bc_[1] + rr_ * math.sin(a), bc_[2]), .03, None, (.5, 1, .8), emit=2.5, fade=1 - rr_ / 1.6 + .01))
        o.append(E((2.4, 2.0 + .2 * math.sin(t * 3), 4.2), (.05, .04, .08), None, (.3, .3, .3)))
        bc = stand(-.5, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.25, 0, 0), astro=False)
        cam = (.2 + d[0], 1.3 + d[1], -2.6); tgt = (0, 1.4, 4)
    elif i == 4:
        o += [BX((0, -.05, 3), (5, .05, 5), None, (.45, .32, .22), mat=4), BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.75, .7, .6), mat=4)]
        o += tv((-1.0, 0, 4.4)); o.append(BX((.95, .9, 4.6), (.4, .9, .35), None, (.92, .92, .94), mat=13))
        mc = stand(.8, 3.0); o += blob(mc, s * .7, face_cam(mc, cam, (0, 1, 0)), col=(.45, .6, 1), astro=False, squint=.3 * (math.sin(t * 9) > 0))
        bc = stand(-.25, 2.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 20)); o += blob(bc, s, R, astro=False, squint=.6, smile=False)
        B.PROJ = {"tv": project(cam, tgt, fov, (-1.0, 1.8, 4.4)), "fr": project(cam, tgt, fov, (.8, 2.0, 4.6)), "ch": project(cam, tgt, fov, (.6, 1.2, 3.0))}
    else:
        o += [BX((0, -.05, 3), (5, .05, 5), None, (.45, .32, .22), mat=4), BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.8, .8, .82), mat=4)]
        o.append(BX((.2, .5, 3.3), (1.2, .04, .6), None, (.6, .42, .25), mat=4)); o.append(BX((.2, .25, 3.3), (1.1, .25, .55), None, (.5, .35, .2), mat=4))
        o.append(E((-.05, .58, 3.2), (.12, .035, .035), None, (.97, .96, .9), mat=13))
        sc = (.5, .57, 3.2); o += [BX((sc[0], sc[1], sc[2]), (.12, .015, .04), None, (.9, .85, .7), mat=4), BX((sc[0] - .1, sc[1] + .09, sc[2]), (.015, .09, .015), rotm(0, 0, -.2), (.9, .85, .7), mat=4), BX((sc[0] + .1, sc[1] + .09, sc[2]), (.015, .09, .015), rotm(0, 0, .2), (.9, .85, .7), mat=4), E((sc[0], sc[1] + .18, sc[2]), (.06, .03, .03), None, (.9, .85, .7), mat=4)]
        bc = stand(-.7, 2.5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
        cam = (.1 + d[0], 1.1 + d[1], 1.4); tgt = (.2, .6, 3.3)
        B.PROJ = {"r": project(cam, tgt, fov, (-.05, .7, 3.2)), "b": project(cam, tgt, fov, (.5, .85, 3.2))}
    B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "HEAR EVERYTHING?")
        ttext(cr, "SUPER HEARING", W / 2, 260, 110, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "DOGS HEAR", W / 2, 230, 120, WH, t, .4); ttext(cr, "MUCH HIGHER", W / 2, 345, 116, (1, .5, 1), t, 1.0)
    elif i == 2:
        ttext(cr, "ELEPHANTS:", W / 2, 230, 116, WH, t, .4); ttext(cr, "LOW RUMBLES", W / 2, 345, 116, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "BATS SEE", W / 2, 230, 120, WH, t, .4); ttext(cr, "WITH ECHOES", W / 2, 345, 116, (.5, 1, .8), t, 1.0)
    elif i == 4:
        ttext(cr, "EXHAUSTING", W / 2, 230, 120, RD, t, .4)
        for k, (key, txt) in enumerate((("tv", "TELLY!"), ("fr", "HUMMMM"), ("ch", "CHOMP CHOMP"))):
            if key in B.PROJ: x, y = B.PROJ[key]; ttext(cr, txt, x, y, 50, Y, t, 1.0 + .5 * k)
    elif i == 5:
        ttext(cr, "SMALLEST BONE:", W / 2, 230, 110, WH, t, .4); ttext(cr, "THE STIRRUP", W / 2, 345, 116, Y, t, 1.0)
        if "r" in B.PROJ: x, y = B.PROJ["r"]; ttext(cr, "RICE", x, y - 30, 46, WH, t, 1.4)
        if "b" in B.PROJ: x, y = B.PROJ["b"]; ttext(cr, "STIRRUP", x, y - 30, 46, WH, t, 1.6)
    else:
        ttext(cr, "AMAZING", W / 2, 240, 120, Y, t, .4, st[1] - .1); ttext(cr, "BRING EARPLUGS", W / 2, 355, 104, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH", "WAS A CUBE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
