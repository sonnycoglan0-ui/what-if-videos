import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def jungle(o, n=16, seed=1, z0=6):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-7, 7), rr.uniform(z0, 18)
        if abs(x) < 1.6 and z < z0 + 2: continue
        o += tree_r((x, 0, z), rr.uniform(1.2, 1.8), col=(.08, .3 + .1 * rr.random(), .1), seed=k + seed)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = ((-100, 300, -200), (1.6, 1.7, 1.4), (.12, .16, .12)); sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.4, 4)
    if i in (0, 2, 4, 6):
        grass(o, (.15, .3, .1)); jungle(o, 18, i)
        if i == 0: rain(o, t, 60); bc, R = hero(o, -.3, 2.3, cam, squint=.3); o += umbrella(part(bc, R, (0, 1.4 * s, 0)), .6, rotm(0, 0, .1))
        if i == 2: o += frog((.5, .2, 3.0), .5, rotm(0, 2.6, 0)); o.append(E((.5, .35, 3.0), (.32, .18, .3), None, (.2, .6, 1), mat=13)); hero(o, -.7, 2.3, cam, squint=-.3)
        if i == 4:
            for k in range(16): ph = (t * .2 + k / 16) % 1; o.append(E(((k % 8 - 3.5) * 1.6, 2 + 6 * ph, 9 + (k % 3) * 2), .8 + 1.2 * ph, None, (1, 1, 1), mat=15, fade=.35 * (1 - ph) + .02))
            hero(o, -.4, 2.3, cam, squint=-.2); tgt = (0, 2.2, 4)
        if i == 6:
            light = NIGHT; sky = 4
            for k in range(20): a = t + k; o.append(E((math.sin(a * .7 + k) * 3, 1 + .8 * math.sin(a * 1.1), 4 + (k % 5)), .03, None, (1, 1, .4), emit=5 * (.5 + .5 * math.sin(t * 5 + k))))
            hero(o, -.4, 2.3, cam); duck7(o, .5, 2.2, cam)
    elif i == 1:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.12, .3, .1), mat=8)); rr = np.random.default_rng(2)
        for k in range(120): o.append(E((rr.uniform(-25, 25), .6, rr.uniform(5, 60)), rr.uniform(.8, 1.6), None, (.08, .3 + .12 * rr.random(), .1), mat=4))
        o.append(BX((2, .05, 25), (1.2, .05, 40), rotm(0, .3, 0), (.45, .35, .2), mat=16)); cam = (d[0], 9 + d[1], -6); tgt = (0, 0, 20)
    elif i == 3:
        grass(o, (.15, .3, .1)); o.append(BX((0, .02, 9), (3000, .05, 5), None, (.45, .35, .2), mat=16)); jungle(o, 12, 9, 13)
        hero(o, -.3, 2.3, cam, squint=-.3)
    else:
        sky = 0; light = SPL; c = (.4, 1.3, 8); o.append(E(c, 2.3, rotm(.3, .2 + t * .03, 0), (1, 1, 1), mat=1))
        stream(o, t, (2.0, 2.0, 6), (-1.0, 1.2, 6), n=50, col=(1, .7, .4), r=.03, sp=.4, spread=.25)
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BRING A BROLLY", 100), ("WET. WILD.", "NOISY AT NIGHT."))
    if i == 1: two(cr, t, "BIGGEST RAINFOREST", "~22× THE UK", sa=90, tb=st[1])
    elif i == 2: two(cr, t, "1 IN 10", "KNOWN SPECIES", cb=(.5, 1, .5))
    elif i == 3: two(cr, t, "MORE WATER THAN", "ANY OTHER RIVER", sb=96)
    elif i == 4: two(cr, t, "TREES MAKE", "THEIR OWN RAIN", cb=CY)
    elif i == 5: two(cr, t, "SAHARA DUST", "FEEDS THE AMAZON", sb=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
