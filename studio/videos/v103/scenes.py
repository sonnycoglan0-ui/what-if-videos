import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def grains(o, c, n=40, seed=2, rough=True):
    rr = np.random.default_rng(seed); cols = [(.9, .78, .55), (.75, .6, .45), (.95, .93, .88), (.55, .45, .4), (.85, .7, .5)]
    for k in range(n):
        p = (c[0] + rr.uniform(-1.6, 1.6), c[1] + rr.uniform(0, .5), c[2] + rr.uniform(-.8, .8)); r = rr.uniform(.08, .2)
        if rough: o.append(BX(p, (r, r * .8, r * .7), rotm(k, k * 2, k * 3), cols[k % 5], mat=4))
        else: o.append(E(p, r, None, cols[k % 5], mat=13))
def tent(o, c, col=(1, .5, .1)): o.append(BX((c[0], c[1] + .3, c[2]), (.42, .42, .6), rotm(0, 0, .785), col, mat=4))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        rocky_ = i == 6 or ease(t, st[1] - .5, 1.2) > .5
        if not rocky_: sandy(o, (.88, .76, .55)); sandcastle(o, (.8, 0, 3), .7)
        else:
            o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.35, .33, .32), mat=4)); rr = np.random.default_rng(3)
            for k in range(30): o.append(E((rr.uniform(-6, 6), .05, rr.uniform(2.6, 9)), (rr.uniform(.15, .5), rr.uniform(.1, .25), rr.uniform(.15, .4)), rotm(0, k, 0), (.4, .38, .36), mat=4))
        o.append(BX((0, .02, 14), (3000, .1, 5), None, (.06, .2, .26), mat=16)); bc, R = hero(o, -.35, 2.3, cam, squint=.4 * rocky_ * (i == 0))
        if i == 6: duck7(o, .5, 2.2, cam)
    elif i == 1:
        sky = 0; light = LAB; o.append(BX((0, -.05, 3), (8, .05, 8), None, (.5, .45, .4), mat=8)); grains(o, (0, .1, 3.2))
        hero(o, -1.1, 2.4, cam, sc=.7, squint=-.3); cam = (.2 + d[0], 1.4 + d[1], -.8); tgt = (0, .3, 3.2)
    elif i == 2:
        sky = 0; light = WARM; lab_set(o); o.append(E((.9, .6, 4), (.7, .6, .7), None, (1, .5, .1), emit=2.5)); window(o, (-.4, 1.3, 4.2), 1.0); o += bottle((.2, 0, 3.0), .8, (.4, .8, .5), .6)
        hero(o, -1.2, 2.4, cam, squint=-.2)
    elif i == 3:
        grass(o, (.4, .42, .35)); o += town(0, 18, n=16, seed=2, spread=10)
        if t > st[1]: tent(o, (.8, 0, 3.6)); tent(o, (1.8, 0, 4.5), (.2, .5, .9))
        hero(o, -.5, 2.3, cam, squint=.3 * (t > st[1]))
    elif i == 4:
        sandy(o); o.append(E((.8, -.5, 9), (5, 4.5, 4), None, (.88, .76, .55), mat=8))
        for k in range(3): o += car((-2 + 2.2 * k, 0, 5.5), rot=.3, col=(1, .75, .1))
        hero(o, -.6, 2.3, cam, squint=-.3); tgt = (0, 1.6, 5)
    else:
        sandy(o, (.92, .7, .45)); dune(o, (-3, 0, 12), 6, 3); grains(o, (.5, .7, 3.6), 16, 4, rough=False)
        hero(o, -1.0, 2.3, cam, squint=.3); cam = (.2 + d[0], 1.3 + d[1], -2.2); tgt = (0, 1.0, 3.6)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("WHITLEY BAY = ROCKS", 86), ("NO BEACHES.", "NO SANDCASTLES."))
    if i == 1: two(cr, t, "TINY BITS OF", "ROCK & SHELL")
    elif i == 2: two(cr, t, "GLASS =", "MELTED SAND", cb=CY)
    elif i == 3: two(cr, t, "CONCRETE", "NEEDS SAND TOO")
    elif i == 4: two(cr, t, "TENS OF BILLIONS", "OF TONNES A YEAR", sa=96, sb=96)
    elif i == 5: two(cr, t, "DESERT SAND:", "TOO SMOOTH", cb=RD)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
