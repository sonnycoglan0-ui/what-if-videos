import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def wedge(c, sz, col, R=None):
    R = R if R is not None else np.eye(3); o = []
    for k in range(5): w = (1 - k / 5) * .5 * sz; o.append(BX(part(c, R, (.25 * sz - w / 2 + .25 * sz * 0, 0, 0)), (w, .2 * sz, .25 * sz), R, col)) if False else o.append(BX(part(c, R, ((k / 5) * .25 * sz, 0, 0)), (max(.02, .25 * sz - (k / 5) * .25 * sz), .2 * sz, .22 * sz), R, col))
    return o
def pot(o, c): o.append(E(c, (.35, .4, .35), None, (.55, .3, .18), mat=4)); o.append(E((c[0], c[1] + .38, c[2]), (.22, .06, .22), None, (.5, .28, .16), mat=4))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    if i in (0, 1, 3, 4, 6):
        kitchen(o, wall=(.92, .86, .7))
        if i == 0: k = ease(t, st[1] - .3, 1); chips(o, (.5, .95, 2.4), cheese_=k < .5); hero(o, -.4, 2.3, cam, y0=.95, smile=k < .5, squint=.5 * k)
        if i == 1:
            o += bottle((-.1, .95, 2.6), .7, (1, 1, 1), .9); o += cheese_wheel((.7, 1.15, 2.6), .6); hero(o, -.55, 2.2, cam, y0=.95, squint=-.2)
        if i == 3: pot(o, (.4, 1.35, 2.6)); o += cheese((1.1, 1.08, 2.4), .4, rotm(0, .3, 0)); hero(o, -.45, 2.2, cam, y0=.95)
        if i == 4:
            o += cheese((.5, 1.2, 2.4), .9, rotm(0, .4, 0))
            for k in range(6): ph = (t * .6 + k / 6) % 1; o.append(E((.3 + .1 * k, 1.5 + .6 * ph, 2.2), .03 + .03 * ph, None, (.9, .95, 1), mat=3, fade=.6 * (1 - ph) + .02))
            hero(o, -.5, 2.2, cam, y0=.95, squint=-.3)
        if i == 6:
            o += pizza((.5, .96, 2.4), 1.1, cheesy=0); hero(o, -.45, 2.3, cam, y0=.95, smile=False, squint=.4); duck7(o, 1.1, 2.3, cam, y0=.95)
    elif i == 2:
        o.append(BX((0, -.05, 4), (8, .05, 8), None, (.5, .4, .3), mat=8)); o.append(BX((0, 2.4, 5.5), (8, 2.4, .1), None, (.55, .42, .3), mat=4))
        cols = [(1, .8, .25), (1, .95, .7), (.95, .6, .2), (.95, .9, .8), (.9, .75, .35)]
        for row in range(3):
            o.append(BX((0, .5 + .7 * row, 5.0), (2.4, .03, .4), None, (.45, .32, .2)))
            for k in range(6): o += cheese((-1.9 + .76 * k, .67 + .7 * row, 5.0), .38, rotm(0, .3 * k, 0), cols[(k + row) % 5])
        hero(o, -.4, 2.6, cam, squint=-.4); cam = (.2 + d[0], 1.3 + d[1], -2.4); tgt = (0, 1.2, 4)
    else:
        sky = 0; light = LAB; o.append(BX((0, -.05, 4), (8, .05, 8), None, (.45, .45, .47), mat=13)); o.append(BX((0, 2.4, 6), (8, 2.4, .1), None, (.55, .55, .58), mat=13))
        for r_ in range(3):
            for k in range(5): o += cheese_wheel((-1.6 + .8 * k, .25 + .45 * r_, 5.2), .6, (.95, .75, .35))
        o += gold_bar((1.3, 0, 3.4), 1.0); hero(o, -.7, 2.6, cam, squint=-.2); cam = (.2 + d[0], 1.3 + d[1], -2.4); tgt = (0, 1.0, 4)
    B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("CHEESY CHIPS = JUST CHIPS", 76, RD), ("NO PIZZA.", "NO TOASTIES."))
    if i == 1: two(cr, t, "CURDLED, PRESSED,", "THEN AGED", sa=96)
    elif i == 2: two(cr, t, "1,000+ KINDS", "700+ IN BRITAIN", tb=st[1])
    elif i == 3: two(cr, t, "7,000+ YEARS", "OLDER THAN WRITING", sb=96)
    elif i == 4: two(cr, t, "HOLES = GAS", "FROM BACTERIA")
    elif i == 5: two(cr, t, "A BANK THAT", "TAKES PARMESAN", cb=(1, .8, .3))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
