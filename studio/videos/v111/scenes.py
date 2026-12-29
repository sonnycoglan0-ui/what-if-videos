import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def bone(o, c, sz, R):
    W_ = (.92, .88, .78); o.append(E(c, (.9 * sz, .12 * sz, .12 * sz), R, W_, mat=4))
    for k in (-1, 1):
        for j in (-1, 1): o.append(E(part(c, R, (k * .9 * sz, j * .1 * sz, 0)), .18 * sz, R, W_, mat=4))
def feathers(o, c, s_, R, t):
    for k in range(14): o.append(E(part(c, R, ((-.8 + .15 * k) * s_, (.55 + .1 * math.sin(k)) * s_, 0)), (.12 * s_, .2 * s_, .05 * s_), R @ rotm(0, 0, .4), [(.9, .3, .2), (1, .7, .2), (.3, .5, .9)][k % 3]))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.3, 4)
    TR = rotm(0, 3.6, 0)
    if i in (0, 3, 4, 6):
        grass(o, (.32, .48, .2)); trees(o, 4, 14)
        sc = 1.6 if i == 4 else 1.0; tc = (1.4, 1.1 * sc, 8 if i == 4 else 6); o += trex(tc, sc, TR, t, bite=.3 + .3 * math.sin(t * 2), step=t * 2)
        if i == 3: feathers(o, tc, sc, TR, t)
        ch = (-.2, .3, 3.4 if i != 4 else 5.5); o += chicken(ch, .55, rotm(0, -.4, 0), t, peck=abs(math.sin(t * 3)) * .5)
        if i == 0: hero(o, -1.0, 2.4, cam, squint=-.2)
        if i == 4: tgt = (0, 2.4, 6); cam = (.2 + d[0], 1.6 + d[1], -4.0)
        if i == 6: hero(o, -.9, 2.3, cam); duck7(o, -.1, 2.0, cam)
    elif i == 1:
        grass(o, (.32, .48, .2)); ch = (.3, .3, 3.0); o += chicken(ch, .7, rotm(0, -.3, 0), t, peck=abs(math.sin(t * 2)) * .5)
        o.append(E((.0, .02, 4.6), (2.2, .01, .7), rotm(0, .3, 0), (0, 0, 0), fade=.4 * ease(t, st[1], .5), mat=7)); hero(o, -.9, 2.3, cam, squint=-.3)
    elif i == 2:
        sky = 0; light = LAB; lab_set(o); bone(o, (-.5, .5, 3.6), .8, rotm(0, .3, .2)); o += chicken((.8, .35, 3.4), .6, rotm(0, -.5, 0), t)
        hero(o, -1.2, 2.4, cam, squint=-.2)
    else:
        grass(o, (.32, .48, .2)); rr = np.random.default_rng(3)
        for k in range(22): x, z = rr.uniform(-3, 3), rr.uniform(3, 9); o += chicken((x, .3, z), .45, rotm(0, rr.uniform(-3, 3), 0), t + k, peck=abs(math.sin(t * 3 + k)) * .5)
        tgt = (0, .8, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("FAMILY REUNION", 96), ("AWKWARD, BUT", "DEFINITELY RELATED"))
    if i == 1: two(cr, t, "BIRDS ARE", "LIVING DINOSAURS", cb=(.5, 1, .5))
    elif i == 2: two(cr, t, "T. REX PROTEINS", "≈ CHICKEN PROTEINS", sb=96)
    elif i == 3: two(cr, t, "LOTS OF DINOS", "HAD FEATHERS")
    elif i == 4: two(cr, t, "T. REX: ~12 M", "CHICKEN: TOOTH-ISH", sb=100)
    elif i == 5: two(cr, t, "THE MOST COMMON", "BIRD ON EARTH", sa=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
