import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SAND = (.78, .7, .52)
def heart(o, c, sz, beat=1., col=(1, .15, .25)):
    for k in (-1, 1): o.append(E((c[0] + .28 * sz * k, c[1] + .25 * sz, c[2]), .38 * sz * beat, None, col, emit=.8, mat=13))
    o.append(BX((c[0], c[1] - .05 * sz, c[2]), (.4 * sz * beat, .4 * sz * beat, .25 * sz), rotm(0, 0, .785), col, emit=.8, mat=13))
def crown(o, bc, R, sc=1.):
    G = (1, .75, .2); o.append(E(part(bc, R, (0, .95 * s * sc, 0)), (.38 * s * sc, .1 * s * sc, .38 * s * sc), R, G, mat=13))
    for k in range(5): a = k * 1.256; o.append(E(part(bc, R, (.3 * s * sc * math.cos(a), 1.1 * s * sc, .3 * s * sc * math.sin(a))), (.05 * s * sc, .12 * s * sc, .05 * s * sc), R, G, mat=13))
def floor(o): o.append(BX((0, -.5, 0), (3000, .5, 3000), None, SAND, mat=8))
def rocks(o, seed=2):
    rr = np.random.default_rng(seed)
    for k in range(6): o.append(E((rr.uniform(-5, 5), .1, rr.uniform(6, 14)), (rr.uniform(.5, 1.2), rr.uniform(.4, .9), rr.uniform(.5, 1)), rotm(0, k, 0), (.4, .38, .35), mat=4))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SEAL; sky = 5
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    floor(o); rocks(o, i)
    OC = (.9, .35, .35); R0 = rotm(0, .3, 0)
    if i in (0, 6):
        o += octopus((.7, .25, 3.4), .65, R0, t); bc = (-.45, .85 + .06 * math.sin(t), 2.3); floater(o, bc, cam)
        if i == 6: dp = (.15, 1.45 + .08 * math.sin(t * 1.1), 2.6); o += duck(dp, .22, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .22 * .9, .02))
    elif i == 1:
        o += octopus((.4, .1, 3.6), .75, R0, t)
        for k in range(3):
            if t > .5 + .4 * k: heart(o, (-.4 + .8 * k, 2.15 + .05 * math.sin(t * 3 + k), 3.4), .22, 1 + .12 * math.sin(t * 8 + k))
        bc = (-.7, .45, 2.2); floater(o, bc, cam, squint=-.3)
    elif i == 2:
        k = ease(t, .6, 1.5); o += octopus((.6, .2, 3.5), .7, R0, t, col=lerp(OC, (.2, .35, .95), k))
        bc = (-.55, .65, 2.2); R = floater(o, bc, cam, shades=t > st[1]); 
        if t > st[1]: crown(o, bc, R)
    elif i == 3:
        o += octopus((.3, .2, 3.6), .75, R0, t)
        for a in range(8):
            ang = a / 8 * 2 * math.pi + .2; p = part((.3, .2, 3.6), R0, (math.cos(ang) * .85, .0, math.sin(ang) * .85))
            o.append(E(p, .08 + .02 * math.sin(t * 6 + a), None, (1, .6, .9), emit=2.5 * ease(t, .5 + .1 * a, .4)))
        bc = (-.7, .55, 2.1); floater(o, bc, cam, squint=-.4)
    elif i == 4:
        k = ease(t, .8, .8); o += octopus((.6, .15, 3.6), .7, R0, t, col=lerp(OC, (.62, .56, .42), k))
        o.append(E((-.65, .25, 2.9), (.6, .5, .4), None, (.4, .38, .35), mat=4))
        bc = (-.65, .55 + .35 * (1 - ease(t, st[1], .5)), 3.2); floater(o, bc, cam, squint=.4)
    else:
        for x in (-.75, .75): o.append(E((x, .6, 4.0), (.62, .8, .6), None, (.4, .38, .35), mat=4))
        sq = ease(t, .6, 2.5); o += octopus((0, .15 + .9 * sq, 4.3 - 1.0 * sq), .55, R0 @ rotm(0, 0, 0), t, squash=-.4 * math.sin(sq * 3.14))
        o.append(E((.9, .9, 2.6), (.16, .16, .02), rotm(0, .3, 0), (1, .75, .2), mat=13))
        bc = (-.9, 1.3, 2.4); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("8 ARMS. NO REMOTE.", 84), ("CLEVER. SQUISHY.", "HIDE & SEEK PRO"))
    if i == 1: two(cr, t, "THREE", "HEARTS", ca=RD, sa=130, sb=130)
    elif i == 2: two(cr, t, "BLUE BLOOD", "COPPER, NOT IRON", ca=CY)
    elif i == 3: two(cr, t, "2/3 OF ITS BRAIN", "IS IN ITS ARMS")
    elif i == 4: two(cr, t, "COLOUR CHANGE", "IN A SPLIT SECOND")
    elif i == 5: two(cr, t, "ANY GAP BIGGER", "THAN ITS BEAK", tb=.9)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
