import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def lattice(o, c, t, n=4, sp=.55, jig=.05):
    for x in range(n):
        for y in range(n):
            for z in range(2):
                p = (c[0] + (x - (n - 1) / 2) * sp + jig * math.sin(t * 13 + x * 3 + y * 7 + z), c[1] + y * sp + jig * math.sin(t * 11 + x * 5 + y + z * 2), c[2] + z * sp + jig * math.sin(t * 12 + x + y * 4))
                o.append(E(p, .2, None, (.4, .7, 1) if (x + y + z) % 2 else (.9, .4, .5), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = LAB; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i == 0:
        lab_set(o); k = ease(t, st[1] - .2, 1.2); hero(o, -.2, 2.4, cam, sc=1 - .9 * k, squint=-.4)
    elif i == 1:
        sky = 0; light = SPL; o.append(E((0, 1.3, 6), (6, .25, .25), rotm(0, 0, .15), (.35, .22, .12), mat=4))
        for k in range(24): o.append(E((-2.6 + .22 * k, 1.3 + .15 * (-2.6 + .22 * k) * .15, 5.7), .09, None, (.4, .8, 1.2), emit=2))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.6)
    elif i == 2:
        sky = 0; light = SPL; c = (.5, 1.5, 6); atom(o, c, 2.2, t)
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.7, squint=-.3)
    elif i == 3:
        sky = 0; light = SPL
        for k in range(80): x = -6 + .15 * k; o.append(E((x, 1.4 + 1.6 * math.sin(x * .9 - t * 2), 7), .07, None, (.5, 1, .5), emit=3))
        bc = (-.2, .9, 2.4); floater(o, bc, cam, sc=.25, squint=.4)
    elif i == 4:
        sky = 0; light = SPL; lattice(o, (.5, .3, 5), t); bc = (-.9, .3, 2.2); floater(o, bc, cam, sc=.6, squint=.3)
    elif i == 5:
        sky = 0; light = SPL; rr = np.random.default_rng(7)
        for k in range(90): a = rr.uniform(0, 6.3) + t * .2; r = rr.uniform(1.5, 5); o.append(E((r * math.cos(a), 1.5 + rr.uniform(-2, 2.5), 7 + r * math.sin(a)), .1, None, (.4, .8, 1.2) if k % 3 else (1, .5, .6), emit=2))
        bc = (-.4, .3, 2.2); floater(o, bc, cam, sc=.9, squint=-.4)
    else:
        lab_set(o); hero(o, -.4, 2.3, cam); duck7(o, .5, 2.2, cam)
        for k in range(12): a = t + k * .52; o.append(E((1.2 * math.cos(a), 2.2 + .3 * math.sin(a * 2), 4 + .6 * math.sin(a)), .05, None, (.4, .8, 1.2), emit=3))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SMALLER THAN SMALL", 92), ("DARK. JIGGLY.", "MOSTLY EMPTY."))
    if i == 1: two(cr, t, "A MILLION ATOMS", "ACROSS ONE HAIR", tb=st[1])
    elif i == 2: two(cr, t, "MOSTLY", "EMPTY SPACE", cb=CY, sb=130)
    elif i == 3: two(cr, t, "LIGHT WAVES", "BIGGER THAN YOU", cb=(.5, 1, .5))
    elif i == 4: two(cr, t, "ATOMS NEVER", "STOP MOVING")
    elif i == 5: two(cr, t, "7 BILLION BILLION", "BILLION ATOMS", sa=96, sb=110, cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
