import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def pie(c, sz=1.): return [E(c, (.3 * sz, .08 * sz, .3 * sz), None, (.8, .55, .25), mat=4), E((c[0], c[1] + .06 * sz, c[2]), (.27 * sz, .04 * sz, .27 * sz), None, (.88, .65, .3))]
def dognose_blob(o, bc, R): o.append(E(part(bc, R, (0, .02 * s, -.95 * s)), (.15 * s, .11 * s, .08 * s), R, (.05, .04, .04), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    grass(o); trees(o, 4, 13)
    DR = rotm(0, 2.9, 0)
    if i in (0, 6):
        o += dog((.75, .5, 3.0), .7, DR, t); bc, R = hero(o, -.4, 2.3, cam, squint=-.2); dognose_blob(o, bc, R)
        if i == 0: chips(o, (1.6, .02, 2.6))
        if i == 6: duck7(o, .3, 2.0, cam)
    elif i == 1:
        dc = (.4, .5, 3.0); o += dog(dc, .9, DR, t); nose = part(dc, DR, (1.3 * .9, .4 * .9, 0))
        rr = np.random.default_rng(2)
        for k in range(40): v = rr.normal(size=3); r_ = .25 + .35 * rr.random(); o.append(E(tuple(np.array(nose) + v / np.linalg.norm(v) * r_), .015, None, (.4, .9, 1.2), emit=3 * ease(t, .3 + .02 * k, .3)))
        bc, R = hero(o, -.8, 2.0, cam, squint=.2); dognose_blob(o, bc, R)
    elif i == 2:
        for k in range(20): o.append(BX(((k % 5 - 2) * 1.3, .02, 3.5 + (k // 5) * 2.4), (.55, .02, 1.0), None, (.15, .45, .75), mat=16))
        o.append(E((1.3, .3 + .1 * math.sin(t * 3), 5.9), .07, None, (1, .3, .7), emit=4))
        cam = (d[0], 4.5 + d[1], -2.5); tgt = (0, 0, 7)
    elif i == 3:
        dc = (.6, .5, 3.2); o += dog(dc, .8, rotm(0, 3.4, 0), t); o += pie((-1.0, .1, 3.6))
        for side, col in ((-1, (.5, 1, .6)), (1, (1, .6, .3))):
            for k in range(12): f = k / 11; o.append(E((lerp(-.9, .0, f), .3 + .25 * f, 3.6 - .2 * f + side * .12 * f), .03, None, col, emit=2.5 * (.5 + .5 * math.sin(t * 5 - k))))
        cam = (.2 + d[0], 1.1 + d[1], -2.2); tgt = (0, .5, 3.4)
    elif i == 4:
        dc = (.2, .5, 3.0); o += dog(dc, .9, rotm(0, 3.5, 0), t); nose = part(dc, rotm(0, 3.5, 0), (1.3 * .9, .4 * .9, 0))
        for k in range(16):
            ph = (t * .9 + k / 16) % 1; side = 1 if k % 2 else -1
            o.append(E((nose[0] - .1 + (.6 * ph if k % 4 < 2 else -.6 + .6 * ph) * (-1), nose[1], nose[2] + side * .25 * (ph if k % 4 < 2 else 0)), .03, None, (.5, .9, 1.2) if k % 4 < 2 else (1, 1, 1), emit=2.5, fade=.8))
        cam = (.2 + d[0], 1.0 + d[1], -2.0); tgt = (0, .5, 3)
    else:
        o.append(E((0, 1.1, 3.2), (.9, .65, .55), None, (.06, .05, .05), mat=4)); o.append(E((-.35, 1.0, 2.68), (.16, .13, .05), rotm(0, 0, .3), (.01, .01, .01))); o.append(E((.35, 1.0, 2.68), (.16, .13, .05), rotm(0, 0, -.3), (.01, .01, .01)))
        mg = (-.9 + .3 * math.sin(t), 1.4, 2.4); o.append(ring(mg, .45, .85, rotm(1.57, 0, 0), (.8, .6, .2))); o.append(E(mg, (.4, .4, .02), None, (.85, .95, 1), mat=3, fade=.2))
        cam = (d[0], 1.2 + d[1], -1.4); tgt = (0, 1.1, 3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("WHO'S HAD CHIPS?", 90), ("BRILLIANT NOSE.", "RANK BUS."))
    if i == 1: two(cr, t, "300 MILLION", "VS 6 MILLION", cb=CY, tb=1.8)
    elif i == 2: two(cr, t, "1 DROP IN 20", "OLYMPIC POOLS", ca=Y, cb=CY, ta=st[1] - .2, tb=st[1] + .4)
    elif i == 3: two(cr, t, "EACH NOSTRIL", "WORKS ALONE")
    elif i == 4: two(cr, t, "BREATHES OUT", "THROUGH SIDE SLITS", sb=100)
    elif i == 5: two(cr, t, "NOSE PRINTS", "ARE UNIQUE", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
