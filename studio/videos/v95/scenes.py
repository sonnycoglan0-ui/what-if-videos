import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
STORM = ((-100, 300, -200), (.5, .55, .7), (.07, .08, .12))
def storm_clouds(o, seed=1):
    for k in range(4): puff(o, (-4 + 2.8 * k, 6.5 + .4 * (k % 2), 10 + k % 2 * 2), 2.0, seed + k, col=(.25, .27, .32))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = STORM; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.6, 4)
    fl = 1 if (t * 1.7) % 1 < .12 else 0
    if i in (0, 3, 4):
        grass(o, (.2, .3, .15)); storm_clouds(o, i); rain(o, t, 50)
        if fl or i == 4: bolt(o, (-1.5 + i * .3, 6.5, 11), (-1.0 + i * .3, 0, 11), seed=int(t * 1.7) + i)
        if fl: light = ((-1, 8, 11), (2.5, 2.6, 3.2), (.2, .22, .3))
        if i == 0: hero(o, -.3, 2.3, cam, squint=.4 * fl)
        if i == 3:
            o += dog((.7, .5, 3.0), .7, rotm(0, 2.9, 0), t); hero(o, -.5, 2.3, cam, squint=-.2)
            sound_rings(o, (-1.0, 2, 11), t, 3, (1, 1, 1), 3)
        if i == 4:
            g = ease(t, .5, 3)
            for k in range(7): o += flower(((k - 3) * .45, 0, 3.2 + (k % 2) * .4), .2 + .5 * g, [(1, .3, .3), (1, .8, .2), (.6, .4, 1)][k % 3])
            hero(o, -1.5, 2.2, cam, squint=-.2)
    elif i == 1:
        sky = 0; light = SPL; c = (.3, 1.4, 7); earth(o, c, 2.3, t); rr = np.random.default_rng(int(t * 6))
        for k in range(10):
            v = rr.normal(size=3); v[2] = -abs(v[2]) * 1.5; v /= np.linalg.norm(v); o.append(E(tuple(np.array(c) + v * 2.32), .08, None, (.8, .9, 1.4), emit=6))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        sky = 0; light = SPL; bolt(o, (-1.2, 4, 8), (-.8, -1, 8), seed=3, w=.09); sun7(o, (1.6, 1.6, 9), 1.2, (1, .85, .5), 2.5)
        bc = (-.2, .1, 2.2); floater(o, bc, cam, sc=.8, squint=.5)
    elif i == 5:
        sky = 4; grass(o, (.2, .3, .15)); storm_clouds(o, 5); o.append(BX((.8, 4, 12), (.5, 4, .5), None, (.5, .5, .55), mat=4)); o.append(BX((.8, 8.6, 12), (.05, .6, .05), None, (.7, .7, .7)))
        if fl: bolt(o, (.8, 7.5 + 2, 12), (.8, 9.2, 12), seed=int(t * 1.7), w=.07); light = ((1, 9, 11), (2.5, 2.6, 3.2), (.2, .22, .3))
        if fl or (t * 1.7) % 1 > .5: bolt(o, (.3, 14, 13), (.8, 9.2, 12), seed=int(t * 1.7) + 9, w=.07)
        hero(o, -.6, 2.3, cam, squint=-.3); tgt = (0, 2.2, 4)
    else:
        sky = 3; light = DAY; grass(o); trees(o, 4, 12); o += dog((.9, .5, 3.2), .7, rotm(0, 2.9, 0), t); hero(o, -.4, 2.3, cam); duck7(o, .2, 2.0, cam)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("LESS DRAMATIC STORMS", 84), ("QUIET STORMS.", "CALM DOGS."))
    if i == 1: two(cr, t, "~45 FLASHES", "EVERY SECOND", cb=CY)
    elif i == 2: two(cr, t, "5× HOTTER THAN", "THE SUN'S SURFACE", sb=96)
    elif i == 3: two(cr, t, "NO LIGHTNING", "NO THUNDER")
    elif i == 4: two(cr, t, "IT MAKES", "PLANT FOOD", cb=(.5, 1, .5))
    elif i == 5: two(cr, t, "SAME PLACE", "TWICE? EASY.", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
