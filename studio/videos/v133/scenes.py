import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
ICE = (.3, .62, .95)
def icewall(o, c, w, h, d=1.0, seed=1):
    rr = np.random.default_rng(seed)
    o.append(BX((c[0], c[1] + h / 2, c[2]), (w / 2, h / 2, d / 2), None, ICE, mat=3, fade=.85))
    for k in range(int(w * 2)): o.append(BX((c[0] - w / 2 + .5 * k + .25, c[1] + h * rr.uniform(.3, .95), c[2] - d / 2 - .02), (.05, h * .25, .02), rotm(0, 0, rr.uniform(-.2, .2)), (.85, .95, 1), mat=3, fade=.4))
def hut(o, c):
    o.append(BX((c[0], c[1] + .35, c[2]), (.4, .35, .35), None, (.7, .25, .2), mat=4)); o.append(BX((c[0], c[1] + .8, c[2]), (.45, .12, .4), rotm(0, 0, 0), (.3, .22, .18), mat=4))
    o.append(BX((c[0] - .1, c[1] + .25, c[2] - .36), (.1, .2, .01), None, (.35, .2, .1)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = ((-200, 300, -250), (2.0, 2.1, 2.3), (.12, .16, .22)); sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.15 + d[1], -3.0); tgt = (0, 1.1, 4)
    shv = .02 * math.sin(t * 40)
    if i in (0, 6):
        snowy(o); icewall(o, (.5, 0, 8), 10, 4.5, 1.5); mountain(o, (3, 0, 40), 9, snow=.5, seed=2, n=3, col=(.35, .33, .36))
        if i == 0: bc, R = hero(o, -.35 + shv, 2.4, cam, col=(.8, .6, 1), squint=.4, smile=False)
        else:
            k = ease(t, .5, .4); bc = (-.3 + .3 * k, .12 + s * .93 - .35 * s * k, 2.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(1.2 * k, 0, -.6 * k)
            o += blob(bc, s, R, astro=False, squint=.5 * k); duck7(o, .65, 2.3, cam)
            o.append(BX((0, .125, 2.6), (1.2, .01, .5), None, (.8, .92, 1), mat=3, fade=.5))
    elif i == 1:
        snowy(o); sl = .25 * t
        o.append(BX((0, .15, 6), (30, .15, 3), None, (.75, .9, 1), mat=3, fade=.7))
        for k in range(14): o.append(BX((-8 + 1.3 * k + sl, .31, 5 + (k % 3)), (.05, .02, 2), rotm(0, .3, 0), (.5, .7, .9), mat=3, fade=.6))
        hut(o, (.35 + sl * .4, .3, 4.6)); hero(o, -.4 + sl * .5, 2.5, cam, y0=.12, squint=-.2)
    elif i == 2:
        light = ((0, 300, -200), (1.2, 1.5, 1.9), (.25, .45, .6)); o.append(BX((0, -.05, 4), (8, .05, 8), None, (.75, .9, 1), mat=8, aux=1))
        icewall(o, (0, 0, 6.5), 9, 5, 1.2, seed=3); icewall(o, (-3, 0, 4), 1.2, 5, 6, seed=4); icewall(o, (3.4, 0, 4), 1.2, 5, 6, seed=5)
        o.append(BX((0, 4.2, 4.5), (4, .25, 3), None, ICE, mat=3, fade=.5))
        bc, R = hero(o, -.3, 2.6, cam, squint=-.4)
        for k in range(8): ph = (t * .2 + k / 8) % 1; o.append(E((-1.5 + .4 * k, 3.9 - 3.5 * ph, 3.5 + (k % 3) * .6), .03, None, (.9, .97, 1), emit=.6))
    elif i == 3:
        o.append(BX((0, -.05, 4), (8, .05, 8), None, (.55, .45, .35), mat=8)); o.append(BX((0, 2.5, 7), (8, 2.5, .1), None, (.3, .38, .48), mat=4))
        o.append(BX((.55, .55, 2.9), (1.1, .05, .5), None, (.5, .36, .25), mat=13))
        for j, x in enumerate((.0, .42, .88)):
            if j < 2: o.append(ice_cube((x, .8, 2.8), .17, rotm(0, .4 * j, 0)))
            else: o += glass_water((x, .6, 2.8), .8)
        hero(o, -.6, 2.2, cam, squint=-.3)
    elif i == 4:
        snowy(o); k = ease(t, .3, st[1])
        o.append(BX((1.2, 2.4 * k, 9), (2.2, 2.4 * k + .01, 1.5), None, ICE, mat=3, fade=.9))
        for j in range(6): o.append(BX((1.2, .8 * j * k + .02, 7.48), (2.2, .012, .01), None, (.9, .97, 1), mat=3, fade=.5))
        o.append(BX((1.6, .35, 7.45), (.22, .35, .02), None, (.55, .3, .15), fade=ease(t, st[1], .5)))
        bc, R = hero(o, -.5, 2.6, cam, squint=.5, smile=False)
        tgt = (0, 1.0, 5)
    else:
        o.append(BX((0, -.05, 4), (8, .05, 8), None, (.7, .8, .9), mat=8)); o.append(BX((0, 2.5, 7), (8, 2.5, .1), None, (.15, .2, .28), mat=4))
        cc = (.55, 1.25, 3.3); o.append(E(cc, (.9, .17, .17), rotm(0, .2, 0), (.6, .8, 1), mat=3, fade=.8)); rr = np.random.default_rng(8)
        for j in range(40): o.append(E((cc[0] + rr.uniform(-.8, .8), cc[1] + rr.uniform(-.12, .12), cc[2] + rr.uniform(-.1, .1)), rr.uniform(.008, .025), None, (1, 1, 1), mat=3, fade=.5))
        mg = (cc[0] + .3 * math.sin(t * .6), cc[1] + .1, cc[2] - .6); o.append(ring(mg, .35, .85, rotm(1.57, 0, 0), (.15, .15, .17), fade=1)); o.append(E(mg, (.3, .3, .02), None, (.85, .95, 1), mat=3, fade=.2))
        hero(o, -.7, 2.4, cam, squint=-.4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("THICK SOCKS, PET", 96), ("BLUE. FREEZING.", "VERY, VERY SLOW."))
    if i == 1: two(cr, t, "GLACIERS", "FLOW DOWNHILL", cb=CY)
    elif i == 2: two(cr, t, "THICK ICE", "LOOKS BLUE", cb=CY, sb=130)
    elif i == 3: two(cr, t, "~2/3 OF FRESH", "WATER IS ICE", cb=CY)
    elif i == 4: two(cr, t, "ANTARCTIC ICE:", "OVER 4 KM THICK", cb=CY)
    elif i == 5: two(cr, t, "800,000-YEAR", "OLD AIR", cb=CY, sb=130)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
