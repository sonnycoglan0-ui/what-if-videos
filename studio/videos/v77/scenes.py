import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def strawberry(c, sz):
    o = [E(c, (.3 * sz, .38 * sz, .3 * sz), None, (.9, .08, .1), mat=13)]
    for k in range(5): a = k * 1.26; o.append(E((c[0] + .22 * sz * math.cos(a), c[1] + .45 * sz, c[2] + .22 * sz * math.sin(a)), (.14 * sz, .03 * sz, .06 * sz), rotm(0, -a, 0), (.2, .55, .15)))
    for k in range(10): a = k * .9; y = (-.2 + .4 * (k % 4) / 3) * sz; o.append(E((c[0] + .29 * sz * math.cos(a) * .9, c[1] + y, c[2] - .25 * sz * abs(math.sin(a)) - .02 * sz), .02 * sz, None, (1, .9, .4)))
    return o
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    kitchen(o)
    if i in (0, 6):
        o += bunch((.75, 1.05, 2.5), .45, rotm(0, .4, 0)); bc, R = hero(o, -.25, 2.3, cam, y0=.95, squint=.4 * (i == 0) * ease(t, st[1], .3))
        if i == 0:
            o.append(BX((-.3, .97, 1.9), (.25, .02, .2), None, (.95, .95, .95))); o.append(BX((-.3, 1.01, 1.9), (.18, .03, .15), None, (.85, .6, .3)))
        else: duck7(o, .2, 2.0, cam, y0=.95)
    elif i == 1:
        for k in range(5): o += banana((-1.2 + .6 * k, 1.35 + .05 * math.sin(t * 2 + k), 2.6), .35, rotm(0, .3, 0))
        hero(o, -.2, 2.0, cam, y0=.95, squint=-.3)
    elif i == 2:
        rp = ease(t, .8, 3.5); o += bunch((.35, 1.05, 2.5), .45, rotm(0, .3, 0), ripe=rp)
        for k in range(int(10 * rp)): o.append(E((.1 + .1 * (k % 5), 1.12 + .05 * (k // 5), 2.35 + .03 * k), .04, None, (.25, .3, .2), mat=4))
        hero(o, -.4, 2.2, cam, y0=.95, smile=False, squint=.5)
    elif i == 3:
        o.append(BX((.45, 1.35, 2.8), (.28, .38, .07), None, (.55, .55, .58), mat=4)); o.append(E((.45, 1.72, 2.8), (.28, .15, .07), None, (.55, .55, .58), mat=4))
        o += banana((.45, 1.0, 2.55), .4, rotm(0, 0, 0)); o.append(BX((.45, 1.0, 2.5), (.3, .02, .1), None, (.9, .85, .8)))
        hero(o, -.3, 2.2, cam, y0=.95, smile=False)
    elif i == 4:
        hc = (.4, 1.15, 2.4); o.append(E(hc, (.45, .16, .16), rotm(0, .3, 0), (.98, .95, .82)))
        for k in range(9): o.append(E((hc[0] - .35 + .09 * k, hc[1] + .02 * math.sin(k * 2), hc[2] - .13), .045, None, (.05, .04, .04), mat=13))
        bc, R = hero(o, -.3, 2.2, cam, y0=.95, squint=.7 * ease(t, st[1], .3), smile=t < st[1])
    elif i == 5:
        o += banana((-.55, 1.15, 2.4), .45, rotm(0, .2, 0)); o += strawberry((.6, 1.3, 2.4), .7)
        cam = (d[0], 1.7 + d[1], -1.0); tgt = (0, 1.25, 2.6)
    B.FOCUS['d'] = 3.4; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("NO BANANA ON TOAST", 80), ("KEEP CALM:", "TOUGHER BANANAS"))
    if i == 1: two(cr, t, "ONE TYPE:", "CAVENDISH", tb=.9); tt(cr, "ALL CLONES", W / 2, 470, 100, CY, t, st[1])
    elif i == 2: two(cr, t, "ONE FUNGUS", "COULD WIPE THEM OUT", sb=96)
    elif i == 3: two(cr, t, "1950s:", "GROS MICHEL GONE", tb=1.2)
    elif i == 4: two(cr, t, "WILD BANANAS:", "FULL OF SEEDS")
    elif i == 5: two(cr, t, "BANANA = BERRY", "STRAWBERRY = NOT", ca=Y, cb=RD, tb=1.6)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
