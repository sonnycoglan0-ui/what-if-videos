import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/sea_inc.py").read())
DEEP = ((-200, 300, -300), (.35, .45, .6), (.04, .07, .1))

def sub(o, c, t, lamp=True):
    o.append(E(c, (.75, .55, .6), None, (1, .8, .1), mat=13)); o.append(E((c[0], c[1] + .1, c[2] - .3), .5, None, (.75, .88, 1), fade=.2, mat=3))
    o.append(E((c[0] - .85, c[1], c[2]), (.15, .35, .06), rotm(0, 0, .3 * math.sin(t * 6)), (.2, .2, .22), mat=13))
    if lamp: o.append(E((c[0] + .55, c[1] + .45, c[2] - .25), .08, None, (1, .95, .8), emit=5))
def angler(o, c, t, s_=1.):
    o.append(E(c, (.4 * s_, .32 * s_, .25 * s_), rotm(0, math.pi, 0), (.12, .12, .14), mat=13))
    for k in range(5): o.append(BX((c[0] - .22 * s_ + .1 * k * s_, c[1] - .12 * s_, c[2] - .2 * s_), (.01 * s_, .05 * s_, .01), rotm(0, 0, .3), (.95, .95, .9)))
    o.append(BX((c[0] - .2 * s_, c[1] + .4 * s_, c[2]), (.01, .2 * s_, .01), rotm(0, 0, .6), (.2, .2, .2)))
    o.append(E((c[0] - .35 * s_, c[1] + .55 * s_ + .03 * math.sin(t * 3), c[2]), .07 * s_, None, (.4, 1, .9), emit=6))
    o.append(E((c[0] - .25 * s_, c[1] + .1 * s_, c[2] - .22 * s_), .05 * s_, None, (.9, .9, .2), emit=1))
def jelly(o, c, t, col):
    p = 1 + .15 * math.sin(t * 2.5); o.append(E(c, (.3 * p, .2 / p, .3 * p), None, col, emit=1.6, fade=.6))
    for k in range(5): o.append(BX((c[0] - .2 + .1 * k, c[1] - .35, c[2]), (.008, .25, .008), rotm(0, 0, .1 * math.sin(t * 2 + k)), col, emit=1.2))
def snow_part(o, t, n=50, seed=4):
    rr = np.random.default_rng(seed)
    for k in range(n): o.append(E((rr.uniform(-3, 3), 3 - ((rr.random() + t * .03) % 1) * 5, rr.uniform(1, 7)), .015, None, (.7, .8, .85), emit=.4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SEA; sky = 5
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], .2 + d[1], -3.0); tgt = (0, -.1, 4)
    if i == 0:
        school(o, t, 10, (0, 1.2, 6), 2.0); dn = ease(t, .2, 5)
        sc = (-.2, lerp(1.5, -.1, dn), 2.0); sub(o, sc, t, False)
        bc = (sc[0], sc[1] + .1, sc[2] - .3); o += blob(bc, s * .75, face_cam(bc, cam, (0, 1, 0)), astro=False)
    elif i == 1:
        light = DEEP; sky = 7; snow_part(o, t)
        o.append(E((.8, -6, 11), (4, 7.5, 4), None, (.5, .45, .42), emit=.25, mat=4)); o.append(E((.8, 1.2, 11), (1.0, .55, 1.0), None, (.95, .97, 1), emit=.4, mat=8, aux=1))
        sc = (-.6, -1.2, 3.5); sub(o, sc, t); bc = (sc[0], sc[1] + .1, sc[2] - .3); o += blob(bc, s * .75, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], -.4 + d[1], -4.0); tgt = (0, -.6, 6)
    elif i == 2:
        sky = 7; light = DEEP; snow_part(o, t); dk = ease(t, .4, 3)
        sc = (-.2, -.3, 2.2); sub(o, sc, t, dk > .5); bc = (sc[0], sc[1] + .1, sc[2] - .3); o += blob(bc, s * .75, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * dk)
    elif i == 3:
        sky = 7; light = DEEP; snow_part(o, t); sq = ease(t, 1.0, .5) - ease(t, st[1] + .5, .5)
        o.append(BX((0, -1.4, 3), (6, .1, 6), None, (.3, .3, .32), mat=8))
        sc = (.9, -.6, 3.2); sub(o, sc, t)
        bc = (-.3, -1.3 + s * .93 * (1 - .55 * sq), 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), stretch=1 - .55 * sq, astro=True, squint=.6 * sq)
        cam = (.2 + d[0], -.4 + d[1], -2.4); tgt = (0, -.9, 4)
    elif i == 4:
        sky = 7; light = DEEP; snow_part(o, t)
        angler(o, (lerp(1.6, .5, ease(t, .3, 4)), -.1, 3.0), t)
        for k, (x, y, z) in enumerate(((-1.4, 1.2, 5), (1.3, 1.6, 6), (-.6, 2.2, 7))): jelly(o, (x, y + .1 * math.sin(t + k), z), t + k, [(1, .4, .9), (.4, .8, 1), (.6, 1, .5)][k])
        bc = (-.35, -.6, 2.0); o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=True, eyeglow=.0)
        cam = (.2 + d[0], .3 + d[1], -2.6); tgt = (0, .1, 4)
    elif i == 5:
        sky = 7; light = DEEP; snow_part(o, t); dn = ease(t, .2, st[1])
        c = (.3, lerp(1.5, .4, dn), 4.0)
        o.append(E(c, (1.4, .45, .45), None, (.75, .78, .8), mat=13)); o.append(E((c[0], c[1] - .7, c[2] - .1), .35, None, (.55, .58, .6), mat=13))
        o.append(BX((c[0], c[1] + .5, c[2]), (.15, .1, .15), None, (.6, .62, .65), mat=13)); o.append(E((c[0] + .2, c[1] - .7, c[2] - .44), .06, None, (1, .95, .8), emit=4))
        bc = (-.6, -.9, 2.2); o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=True)
        cam = (.1 + d[0], .1 + d[1], -2.6); tgt = (0, 0, 4)
    else:
        sky = 7; light = DEEP; snow_part(o, t); o.append(BX((0, -1.4, 3), (6, .1, 6), None, (.3, .3, .32), mat=8))
        sc = (-.2, -.75, 2.6); sub(o, sc, t); bc = (sc[0], sc[1] + .1, sc[2] - .3); o += blob(bc, s * .75, face_cam(bc, cam, (0, 1, 0)), astro=False)
        dp = (.9, -1.0 + .05 * math.sin(t * 2), 2.2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .25, .05))
        cam = (.2 + d[0], -.3 + d[1], -2.2); tgt = (0, -.7, 4)
    B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU WENT", "TO THE OCEAN FLOOR?")
        ttext(cr, "MARIANA TRENCH", W / 2, 260, 104, CY, t, st[1] + .2)
    elif i == 1:
        k = lerp(0, 11, ease(t, .4, 2.5)); ttext(cr, f"~{k:.0f} KM DEEP", W / 2, 230, 116, CY, t, .4); ttext(cr, "EVEREST FITS", W / 2, 345, 104, WH, t, st[1] + .1)
    elif i == 2:
        m = int(lerp(0, 200, ease(t, .4, 2.5))); ttext(cr, f"{m} M:", W / 2, 230, 116, WH, t, .4); ttext(cr, "LIGHTS OUT", W / 2, 345, 116, Y, t, 1.4)
    elif i == 3:
        ttext(cr, "1,000×", W / 2, 240, 150, RD, t, .4); ttext(cr, "THE PRESSURE", W / 2, 360, 96, WH, t, .9)
    elif i == 4:
        ttext(cr, "NATURE'S", W / 2, 230, 116, (.4, 1, .9), t, .4); ttext(cr, "DISCO", W / 2, 345, 130, (1, .5, .9), t, 1.0)
    elif i == 5:
        ttext(cr, "TRIESTE, 1960", W / 2, 230, 110, Y, t, .4); ttext(cr, "FIRST TO THE BOTTOM", W / 2, 345, 86, WH, t, 1.2)
    else:
        ttext(cr, "DARK, SQUISHED", W / 2, 240, 104, CY, t, .4, st[1] - .1); ttext(cr, "FULL OF WEIRDOS", W / 2, 355, 96, Y, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH HAD", "NO ATMOSPHERE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
