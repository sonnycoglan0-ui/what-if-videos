import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def forest(o, n=10, seed=2, col=(.12, .25, .12)):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-7, 7), rr.uniform(7, 18)
        if abs(x) < 1.5 and z < 9: continue
        o += tree(((x, 0, z)), rr.uniform(1.1, 1.6))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.2, 4)
    WR = rotm(0, 2.8, 0)
    if i in (0, 6):
        sky = 4; light = NIGHT; grass(o, (.18, .26, .14)); forest(o, 12); o.append(E((3, 7, 40), 2.0, None, (1, 1, .95), emit=2))
        if i == 0:
            o += wolf((.8, .55, 4.0), .8, WR, t, howl=ease(t, .5, .6)); hero(o, -.5, 2.4, cam, squint=-.2)
        else:
            for k in range(3): o += sheep((-1.2 + 1.2 * k, .5, 5.5), .7, rotm(0, 2.6 + .1 * math.sin(t * 8 + k), 0))
            hero(o, -.4, 2.3, cam); duck7(o, .5, 2.2, cam)
    elif i == 1:
        grass(o, (.25, .4, .18)); forest(o, 12, 3); o += wolf((.6 + .6 * math.sin(t * .3), .55, 4.5), .8, WR, t); hero(o, -.7, 2.4, cam, squint=-.2)
    elif i == 2:
        grass(o, (.4, .45, .22)); hills(o, (.45, .45, .3)); g = ease(t, st[1], 3)
        for k in range(5): o += tree_r((-4 + 2 * k, 0, 12 + (k % 2) * 3), .4 + .9 * g, seed=k)
        o += wolf((-1.0, .55, 5), .8, rotm(0, 0, 0), t); o += deer((1.2 + .6 * ease(t, .6, 2), 0, 6), .45, rotm(0, -.3, 0), t)
    elif i == 3:
        grass(o, (.25, .4, .18)); forest(o, 12, 4)
        for k, (x, z, sc) in enumerate(((-.8, 4, .8), (.6, 4.4, .8), (1.6, 5.5, .6), (-1.8, 5.5, .55))): o += wolf((x, .55 * sc / .8, z), sc, rotm(0, 2.8 + .3 * math.sin(k), 0), t + k)
        cam = (.2 + d[0], 1.4 + d[1], -2.2)
    elif i == 4:
        grass(o, (.25, .4, .18)); forest(o, 12, 5); wx = .6 + 2.5 * ease(t, .8, 3); o += wolf((wx, .55, 4.4), .8, rotm(0, -.2, 0), t); hero(o, -.5, 2.4, cam, squint=-.2)
    else:
        grass(o); trees(o, 4, 12); o += wolf((.9, .55, 4.0), .8, WR, t); o += dog((-.2, .3, 3.2), .35, WR, t, (.95, .92, .85)); hero(o, -1.1, 2.4, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("HOWLING OVER KIELDER", 84), ("WILDER FORESTS.", "NERVOUS SHEEP."))
    if i == 1: two(cr, t, "WILD FOR", "THOUSANDS OF YEARS", sb=96, tb=.9); tt(cr, "GONE FOR CENTURIES", W / 2, 460, 80, RD, t, st[1])
    elif i == 2: two(cr, t, "YELLOWSTONE:", "DEER CHANGED", tb=1.6)
    elif i == 3: two(cr, t, "PACKS ARE", "FAMILIES")
    elif i == 4: two(cr, t, "ATTACKS:", "VERY RARE", cb=CY)
    elif i == 5: two(cr, t, "EVERY DOG CAME", "FROM WOLVES", sa=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
