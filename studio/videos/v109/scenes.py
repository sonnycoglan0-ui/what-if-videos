import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def cracked(o): o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.6, .45, .3), mat=8)); [o.append(BX((x, .005, z), (1.2, .005, .02), rotm(0, a, 0), (.3, .2, .12))) for x, z, a in ((-1, 3.5, .3), (1, 4, -.6), (0, 5, 1.2), (-2, 6, -.2), (2, 7, .8), (.5, 3, 2.0))]
def blanket(o, c): o.append(BX(c, (.9, .01, .7), rotm(0, .2, 0), (.85, .2, .25))); [o.append(BX((c[0] - .9 + .3 * k, c[1] + .012, c[2]), (.02, .002, .7), rotm(0, .2, 0), (1, 1, 1))) for k in range(7)]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3.15
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.2, 4)
    if i == 0:
        street_set(o); sunball(o, (-5, 7, 40), 1.4, 7); hero(o, -.3, 2.2, cam, shades=True, squint=-.2)
    elif i == 1:
        sky = 3; puff(o, (.3, 2.0, 7), 1.4, 3); rr = np.random.default_rng(1)
        for k in range(40): v = rr.normal(size=3); o.append(E(tuple(np.array((.3, 2.1, 5.6)) + v * .5), .04, None, (.7, .85, 1), mat=3, fade=.7))
        grass(o); hero(o, -.6, 2.4, cam, squint=-.3)
    elif i == 2:
        cracked(o); sunball(o, (-5, 7, 40), 1.4, 7)
        for k in range(5): o.append(E((-2 + k, .25, 5 + (k % 2)), (.04, .25, .04), rotm(0, 0, .6), (.45, .35, .15)))
        hero(o, -.3, 2.3, cam, smile=False, squint=.4, red=.2)
    elif i == 3:
        grass(o, (.45, .5, .25)); sunball(o, (-3, 6, 30), 2.0, 8); hot = ease(t, .5, 2); hero(o, -.3, 2.3, cam, red=.6 * hot, squint=.5 * hot, smile=False)
    elif i == 4:
        sky = 4; light = NIGHT; grass(o, (.15, .2, .12)); trees(o, 4, 12, col=(.08, .15, .08)); bc, R = hero(o, -.3 + .02 * math.sin(t * 30), 2.3, cam, col=(.75, .6, 1), squint=.6, smile=False)
        o.append(E(part(bc, R, (0, -.5 * s, 0)), (1.0 * s, .16 * s, 1.0 * s), R, (.8, .1, .12)))
    elif i == 5:
        sky = 3; grass(o); puff(o, (0, 4.2, 10), 3.0, 5)
        for k in range(5): o += elephant((-2.4 + 1.2 * k, 3.6 + .3 * math.sin(t + k), 8.5), .35, rotm(0, 2.6, 0), t)
        hero(o, -.6, 2.4, cam, squint=-.4); tgt = (0, 2.0, 5)
    else:
        sky = 3.15; grass(o); trees(o, 4, 12); blanket(o, (.2, .02, 3.0)); chips(o, (.6, .03, 2.8))
        hero(o, -.4, 2.3, cam, shades=True); duck7(o, .9, 2.4, cam)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SUN. IN NEWCASTLE.", 90), ("SUNNY. DRY.", "NOWT TO LOOK AT."))
    if i == 1: two(cr, t, "TINY DROPS OF", "WATER OR ICE", cb=CY)
    elif i == 2: two(cr, t, "NO CLOUDS =", "NO RAIN", cb=RD)
    elif i == 3: two(cr, t, "CLOUDS REFLECT", "SUNLIGHT")
    elif i == 4: two(cr, t, "AT NIGHT, CLOUDS", "ARE A BLANKET", sa=100, cb=CY)
    elif i == 5: two(cr, t, "A CLOUD WEIGHS", "~100 ELEPHANTS")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
