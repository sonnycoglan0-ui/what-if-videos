import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def beans(o, c, n=14, seed=3):
    rr = np.random.default_rng(seed)
    for k in range(n): o.append(E((c[0] + rr.uniform(-.3, .3), c[1] + .04 + .03 * (k // 6), c[2] + rr.uniform(-.2, .2)), (.07, .04, .05), rotm(0, k, .2), (.4, .22, .12), mat=13))
def basket(o, c): o.append(E(c, (.4, .2, .3), None, (.6, .42, .22), mat=4)); o.append(E((c[0], c[1] + .12, c[2]), (.36, .05, .26), None, (.3, .2, .1))); o.append(ring((c[0], c[1] + .3, c[2]), .35, .9, rotm(0, 0, 1.57), (.6, .42, .22), fade=1))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    if i in (0, 3, 5, 6):
        kitchen(o, wall=(.9, .8, .75))
        if i == 0:
            o += choc_bar((.45, 1.0, 2.2), .8, rotm(.5, .3, 0)); o += egg((1.1, 1.25, 2.6), .9); hero(o, -.35, 2.3, cam, y0=.95, smile=False, squint=.5 * ease(t, st[1], .3))
        if i == 3: beans(o, (.4, .95, 2.4), 20); hero(o, -.4, 2.3, cam, y0=.95, squint=-.2)
        if i == 5:
            beans(o, (.5, .95, 2.3), 12, 5); o.append(E((1.1, 1.0, 2.5), (.15, .02, .15), rotm(1.4, 0, 0), (1, .75, .2), mat=13)); hero(o, -.4, 2.3, cam, y0=.95, squint=-.3)
        if i == 6: basket(o, (.6, 1.15, 2.5)); hero(o, -.4, 2.3, cam, y0=.95, smile=False); duck7(o, 1.2, 2.3, cam, y0=.95)
    elif i in (1, 4):
        light = DAY; grass(o, (.2, .38, .15)); cacao_tree(o, (.6, 0, 4.2), t); o += tree_r((-4, 0, 12), 1.5, seed=3); o += tree_r((4, 0, 14), 1.6, seed=5)
        if i == 4:
            for k in range(3): o.append(E((.55 + .2 * k, .9 + .3 * k, 3.95), .05, None, (1, 1, .95)))
            for k in range(6): a = t * 3 + k; o.append(E((.7 + .4 * math.cos(a), 1.1 + .3 * math.sin(a * 1.3), 3.7 + .2 * math.sin(a)), .025, None, (.1, .1, .1)))
            cam = (.2 + d[0], 1.3 + d[1], .6); tgt = (.6, 1.2, 4)
        else: cam = (.2 + d[0], 1.3 + d[1], -2.6); tgt = (0, 1.2, 4); hero(o, -.45, 2.3, cam, squint=-.3)
    else:
        sky = 0; light = SPL; Rr = rotm(.35, t * .06, 0); c = (.4, 1.3, 7); o.append(E(c, 2.2, Rr, (1, 1, 1), mat=1))
        o.append(ring(c, 2.32, .97, Rr, (1, .75, .3), fade=.9, emit=2)); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("EASTER: CANCELLED", 90, RD), ("SAD FACES.", "SPARE BASKETS."))
    if i == 1: two(cr, t, "COCOA BEANS", "GROW IN PODS")
    elif i == 2: two(cr, t, "ONLY NEAR", "THE EQUATOR", cb=(1, .75, .3))
    elif i == 3: two(cr, t, "MOSTLY FROM", "WEST AFRICA")
    elif i == 4: two(cr, t, "POLLINATED BY", "TINY MIDGES", cb=CY)
    elif i == 5: two(cr, t, "AZTEC MONEY:", "COCOA BEANS")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
