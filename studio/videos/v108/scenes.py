import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def tongue(o, a, b, k, sz=1.):
    a, b = np.array(a), np.array(b); e = a + (b - a) * k
    for j in range(20): o.append(E(tuple(a + (e - a) * j / 19), .035 * sz, None, (1, .45, .55)))
    o.append(E(tuple(e), .08 * sz, None, (1, .4, .5), mat=13)); return tuple(e)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    CR = rotm(0, 2.9, 0)
    if i in (0, 3):
        kitchen(o, wall=(.85, .8, .7)); cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6); light = WARM
        bc, R = hero(o, -.8, 2.3, cam, y0=.95, squint=.4)
        if i == 0:
            chips(o, (1.3, .95, 2.9)); k = ease(t, st[1] - .3, .4) * (1 - ease(t, st[1] + 1.2, .3)); tongue(o, part(bc, R, (0, -.1, -.4)), (1.3, 1.05, 2.9), k)
        else:
            window(o, (.6, 1.6, 3.2), 1.0); k = ease(t, .5, .3); tongue(o, part(bc, R, (0, -.1, -.4)), (.5, 1.55, 3.15), k)
    else:
        grass(o, (.25, .45, .18)); o += tree_r((-4, 0, 12), 1.4, seed=1); o += tree_r((4, 0, 14), 1.5, seed=2)
        o.append(BX((-.2, .9, 3.6), (2.5, .06, .06), rotm(0, 0, .05), (.4, .28, .18)))
        if i in (1, 2, 5, 6):
            sc = .45 if i == 5 else .8; cc = (-.6, .9 + .38 * sc, 3.6); fly = (1.3, 1.5, 3.4)
            k = 1 if i == 1 else (ease(t, 1.0, .12) * (1 - ease(t, 1.5, .2)) if i in (2, 5) else 0)
            o += chameleon(cc, sc, CR @ rotm(0, math.pi, 0), t, tongue=k, target=fly)
            if k < .95: o += bee(fly, .15, rotm(0, 0, 0), t)
            if i == 6: hero(o, .6, 2.4, cam); duck7(o, 1.2, 2.3, cam)
            cam = (.2 + d[0], 1.4 + d[1], -1.4); tgt = (.2, 1.2, 3.6)
        else:
            cc = (-.2, 1.28, 3.6); o += chameleon(cc, .8, CR @ rotm(0, math.pi, 0), t * 2); o += tv((1.6, .0, 4.5))
            o += kettle((-1.7, 0, 4.2), 1.6, t, 1); cam = (.2 + d[0], 1.4 + d[1], -1.4); tgt = (0, 1.1, 3.6)
    B.FOCUS['d'] = 3.8; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("GRAB THE LAST CHIP", 92), ("HANDY FOR SNACKS.", "RUBBISH FOR KISSES."))
    if i == 1: two(cr, t, "UP TO 2× ITS BODY", "= 3 M FOR YOU", sa=96, tb=st[1])
    elif i == 2: two(cr, t, "FASTER THAN", "A BLINK", cb=CY)
    elif i == 3: two(cr, t, "STICKY TIP", "LIKE A SUCTION CUP", sb=96)
    elif i == 4: two(cr, t, "EYES MOVE", "SEPARATELY")
    elif i == 5: two(cr, t, "TINY ONES:", "MORE POWER", cb=(.5, 1, .5))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
