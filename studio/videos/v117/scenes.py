import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def clocktower(o, c, h=6.):
    G = (.75, .65, .45); o.append(BX((c[0], c[1] + h / 2, c[2]), (.6, h / 2, .6), None, G, mat=12)); o.append(BX((c[0], c[1] + h + .6, c[2]), (.7, .6, .7), None, G, mat=4))
    o.append(E((c[0], c[1] + h + .6, c[2] - .72), (.4, .4, .03), None, (.95, .95, .9), emit=.4)); o.append(BX((c[0], c[1] + h + 1.6, c[2]), (.5, .4, .5), rotm(0, .785, 0), (.3, .35, .3), mat=14))
def kite(o, c): o.append(BX(c, (.3, .3, .01), rotm(0, 0, .785), (.95, .2, .3))); [o.append(E((c[0] - .1 * k, c[1] - .4 - .25 * k, c[2]), (.04, .06, .01), None, (1, .8, .2))) for k in range(5)]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], .9 + d[1], -3.0); tgt = (0, 1.5, 4)
    grass(o, (.25, .38, .18))
    if i in (0, 3, 5, 6):
        for k, (x, z) in enumerate(((-3, 9), (2.5, 8), (-6, 14), (5, 15), (0, 18))): redwood(o, (x, 0, z), 26, 2.2, k)
        if i == 0:
            for k in range(4): ph = (t * .35 + k / 4) % 1; o.append(E((-1 + .7 * k, 6 - 6 * ph, 3 + .3 * k), .08, None, (.5, .25, .1), mat=13))
            hero(o, -.3, 2.3, cam, squint=-.4)
        if i == 3: o.append(BX((0, .4, 5), (5, .4, .3), None, (.6, .58, .55), mat=4)); hero(o, -.4, 2.3, cam)
        if i == 5:
            for k in range(6): o.append(E((-4 + 1.6 * k, 4 + .4 * math.sin(t * .3 + k), 9), (1.6, .5, 2.5), None, (1, 1, 1), mat=15, fade=.4))
            hero(o, -.4, 2.3, cam, squint=-.3)
        if i == 6: kite(o, (2.0, 4.0, 7.6)); hero(o, -.4, 2.3, cam, smile=False); duck7(o, .5, 2.2, cam)
    elif i == 1:
        redwood(o, (-1.5, 0, 14), 23, 2.0); clocktower(o, (2.5, 0, 14), 13); hero(o, .0, 2.4, cam, squint=-.3); cam = (.2 + d[0], 1.0 + d[1], -4.0); tgt = (0, 6, 14)
    elif i == 2:
        redwood(o, (.6, 0, 7), 20, 1.4); lvl = ease(t, .4, st[1] + 1.2)
        for k in range(30): ph = (k / 30 + t * .2) % 1; y = 13 * lvl * ph; o.append(E((.6 + .12 * math.sin(k * 2), y, 6.6), .06, None, (.4, .7, 1.2), emit=2))
        o.append(BX((-.6, 13, 6), (2, .02, .02), None, (1, .4, .3), emit=2)); hero(o, -.8, 2.3, cam, squint=.3); tgt = (0, 3.5, 6)
    else:
        o.append(E((-1.1, 2.6, 6), (.9, 2.8, 1.2), None, (.5, .25, .15), mat=4)); o.append(E((1.1, 2.6, 6), (.9, 2.8, 1.2), None, (.5, .25, .15), mat=4)); o.append(BX((0, 4.6, 6), (1.5, .9, 1.1), None, (.5, .25, .15), mat=4))
        x = lerp(-4, 4, (t * .15) % 1); o += car((x, 0, 6), rot=0, col=(.2, .5, .9)); hero(o, -1.6, 2.4, cam, squint=-.3); tgt = (0, 1.8, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("CONKERS FROM THE CLOUDS", 80), ("BRILLIANT VIEWS.", "TERRIBLE FOR KITES."))
    if i == 1: two(cr, t, "TALLEST TREE:", "~116 METRES", tb=.9); tt(cr, "TALLER THAN BIG BEN", W / 2, 460, 80, CY, t, st[1])
    elif i == 2: two(cr, t, "WATER LIMIT:", "~130 METRES", cb=CY)
    elif i == 3: two(cr, t, "2,000+", "YEARS OLD", sa=130)
    elif i == 4: two(cr, t, "DRIVE-THROUGH", "TREES")
    elif i == 5: two(cr, t, "THEY DRINK", "FOG", cb=CY, sb=140)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
