import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
MOSS = (.2, .45, .15)
def moss(o, seed=1, n=26, z0=3.5):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-5, 5), rr.uniform(z0, 14); r = rr.uniform(.3, 1.1)
        o.append(E((x, r * .2, z), (r, r * .9, r), None, tuple(np.array(MOSS) * rr.uniform(.7, 1.3)), mat=4))
        o.append(E((x + .2 * r, r * 1.0, z), (.04, r * .3, .04), None, (.4, .5, .2)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SEAL; sky = 5
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    TR = rotm(0, 2.7, 0)
    if i in (0, 1, 2, 6):
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.3, .38, .2), mat=8)); moss(o, i + 1)
        tc = (.6, .62, 3.4); o += tardigrade(tc, .75, TR, t)
        if i == 0: hero(o, -.6, 2.3, cam, astro=True, squint=-.2)
        if i == 1:
            o.append(BX((.6, .05, 2.6), (1.2, .03, .12), None, (.95, .9, .5), mat=13))
            for k in range(9): o.append(BX((-.55 + .29 * k, .1, 2.5), (.008, .04 if k % 2 else .07, .005), None, (.1, .1, .1)))
            hero(o, -1.0, 2.0, cam, astro=True, sc=.8)
        if i == 2: cam = (.4 + d[0], .6 + d[1], 1.2); tgt = (.6, .3, 3.4)
        if i == 6: hero(o, -.7, 2.3, cam, astro=True); dp = (.1, 1.4 + .06 * math.sin(t), 2.5); o += duck(dp, .22, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .22 * .9, .02))
    elif i == 3:
        sky = 3; light = WARM; sandy(o, (.6, .5, .38)); tun = ease(t, 1.0, 1.2); tc = (.4, .42 - .1 * tun, 3.2)
        o += tardigrade(tc, .75, TR, t * (1 - tun), tun=tun * 1.0 if tun > .5 else 0, col=lerp((.82, .7, .6), (.6, .5, .4), tun)); hero(o, -.8, 2.4, cam, squint=.3)
    elif i == 4:
        sky = 0; light = SPL; earth(o, (2.5, -3.5, 14), 6.5, t)
        tc = (.5, 1.0 + .08 * math.sin(t), 3.0); o += tardigrade(tc, .6, TR @ rotm(0, 0, .3 * math.sin(t * .5)), t, col=(.85, .75, .65))
        bc = (-.6, .7 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam, squint=-.3)
    else:
        sky = 3; light = DAY; grass(o); o.append(BX((0, .8, 4.5), (6, .8, .3), None, (.55, .3, .22), mat=12))
        for k in range(7): o.append(E((-2.6 + .9 * k, 1.45 + .12 * math.sin(k * 3), 4.2), (.35, .22, .12), None, MOSS, mat=4))
        mg = (.3 + .3 * math.sin(t * .8), 1.45, 3.7); o.append(ring(mg, .55, .85, rotm(1.57, 0, 0), (.8, .6, .2))); o.append(E(mg, (.5, .5, .02), None, (.85, .95, 1), mat=3, fade=.15))
        o += tardigrade((mg[0], mg[1] - .05, mg[2] + .08), .12, TR, t)
        hero(o, -1.2, 2.4, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BASICALLY UNKILLABLE", 84), ("TINY. TOUGH.", "HARD TO KILL."))
    if i == 1: two(cr, t, "ABOUT 0.5 MM", "AKA WATER BEARS", tb=st[1])
    elif i == 2: two(cr, t, "8 STUBBY LEGS", "MOSS PIGLETS", tb=st[1])
    elif i == 3: two(cr, t, "DRIED OUT?", "CURL UP & WAIT", cb=CY)
    elif i == 4: two(cr, t, "SURVIVED SPACE", "WITH NO SUIT", cb=CY)
    elif i == 5: two(cr, t, "IN THE MOSS", "ON YOUR WALL")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
