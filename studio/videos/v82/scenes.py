import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def tea_bush(o, c, sz=1., seed=1):
    rr = np.random.default_rng(seed)
    for k in range(9): o.append(E((c[0] + rr.uniform(-.5, .5) * sz, c[1] + (.3 + rr.uniform(0, .4)) * sz, c[2] + rr.uniform(-.4, .4) * sz), rr.uniform(.25, .4) * sz, None, (.15, .42, .15), mat=4))
def pylon(o, c, h=6, t=0.):
    for sx in (-1, 1):
        for sz_ in (-1, 1): o.append(BX((c[0] + sx * .45, c[1] + h / 2, c[2] + sz_ * .45), (.05, h / 2, .05), rotm(sz_ * .08, 0, -sx * .08), (.55, .57, .6)))
    for k in range(5): o.append(BX((c[0], c[1] + 1 + k * 1.1, c[2]), (.6 - .06 * k, .03, .03), None, (.55, .57, .6)))
    o.append(BX((c[0], c[1] + h - .4, c[2]), (1.6, .05, .05), None, (.55, .57, .6)))
    for sx in (-1.5, 1.5): o.append(BX((c[0] + sx, c[1] + h - .5, c[2] - 4), (.02, .02, 4), rotm(.05, 0, 0), (1, .9, .4), emit=2 * (.5 + .5 * math.sin(t * 8))))
def biscuit(c, sz=1.): return [E(c, (.14 * sz, .025 * sz, .14 * sz), None, (.8, .6, .3), mat=4)]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    if i in (0, 3, 5, 6):
        kitchen(o, wall=(.8, .85, .78))
        if i == 0: o += mug((.55, .95, 2.4), 1.4, steam=1 - ease(t, st[1], 1.5), t=t); o += teapot((1.2, .95, 2.8), 1.1); hero(o, -.3, 2.3, cam, y0=.95, squint=.5 * ease(t, st[1], .4), smile=t < st[1])
        if i == 3: o += teapot((.4, .95, 2.5), 1.3, (.85, .85, .9)); o += mug((1.1, .95, 2.3), 1.2, (.9, .9, .95), steam=1, t=t); o += bottle((-.9, .95, 2.6), .7, (1, 1, 1), .85); hero(o, -.35, 2.2, cam, y0=.95, squint=-.2)
        if i == 5:
            o += mug((.4, .95, 2.4), 1.6, (.95, .95, .95), steam=1, t=t); y = 1.45 - .35 * abs(math.sin(t * 2.5)); o.append(BX((.4, y, 2.4), (.09, .1, .02), None, (.95, .92, .85), fade=.9))
            o.append(BX((.4, y + .35, 2.4), (.004, .3, .004), None, (.9, .9, .9))); o.append(BX((.4, y + .66, 2.39), (.06, .05, .005), None, (.9, .75, .3))); hero(o, -.4, 2.3, cam, y0=.95, squint=-.3)
        if i == 6:
            o.append(E((.5, .97, 2.4), (.35, .02, .35), None, (.95, .95, .95), mat=13))
            for k in range(4): o += biscuit((.5 + .15 * math.cos(k * 1.6), 1.0 + .02 * k, 2.4 + .15 * math.sin(k * 1.6)))
            hero(o, -.4, 2.3, cam, y0=.95, smile=False); duck7(o, 1.1, 2.3, cam, y0=.95)
    elif i == 1:
        kitchen(o, wall=(.8, .85, .78)); cols = [(.85, .2, .25), (.2, .4, .8), (.95, .95, .95), (.2, .6, .3), (1, .75, .2)]
        for k in range(18): o += mug((-1.7 + .42 * (k % 9), .95, 2.2 + .45 * (k // 9)), 1.0, cols[k % 5], steam=.5, t=t + k)
        cam = (d[0], 2.1 + d[1], -1.2); tgt = (0, 1.0, 2.5)
    elif i == 2:
        grass(o, (.25, .45, .18)); hills(o)
        for k in range(5): tea_bush(o, ((k - 2) * 1.6, 0, 5 + (k % 2) * 1.2), 1.4, k)
        hero(o, -.3, 2.4, cam, squint=-.3); cam = (.2 + d[0], 1.3 + d[1], -3.0)
    else:
        kitchen(o, wall=(.8, .85, .78))
        for k in range(5): o += kettle((-1.4 + .7 * k, .95, 2.6), 1.0, t + k * .3, ease(t, .3 + .2 * k, .5))
        pylon(o, (2.2, 0, 9), 6, t); cam = (d[0], 1.95 + d[1], -1.9); tgt = (.3, 1.4, 3)
    B.FOCUS['d'] = 3.4; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BRITAIN WOULD STOP", 84), ("PANIC. CHAOS.", "SAD BISCUITS."))
    if i == 1: two(cr, t, "100 MILLION", "CUPS A DAY")
    elif i == 2: two(cr, t, "ALL FROM ONE PLANT", "CAMELLIA SINENSIS", ca=WH, cb=(.5, 1, .5), sa=96, sb=96)
    elif i == 3: two(cr, t, "FIRST DRUNK", "IN CHINA")
    elif i == 4: two(cr, t, "TELLY ENDS:", "KETTLES ON!", cb=CY)
    elif i == 5: two(cr, t, "TEA BAGS:", "AN ACCIDENT")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
