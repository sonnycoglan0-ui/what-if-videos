import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def wellies(o, bc):
    for k in (-1, 1): o.append(E((bc[0] + .2 * k, .14, bc[2]), (.13, .16, .15), None, (.1, .35, .15), mat=13))
def castle(o, c):
    G = (.5, .48, .45); o.append(BX((c[0], c[1] + .5, c[2]), (1.4, .5, .6), None, G, mat=4))
    for k in range(7): o.append(BX((c[0] - 1.3 + .43 * k, c[1] + 1.08, c[2] - .55), (.12, .08, .05), None, G, mat=4))
    for x in (-1.2, 1.2): o.append(BX((c[0] + x, c[1] + .9, c[2]), (.3, .9, .3), None, G, mat=4))
    o.append(BX((c[0] + .3, c[1] + 1.3, c[2]), (.12, .3, .12), None, G)); o.append(BX((c[0] + .45, c[1] + 1.5, c[2]), (.15, .09, .005), None, (.2, .3, .8)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DUSK; sky = 3.3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.4, 4)
    if i in (0, 4, 6):
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.18, .15, .14), mat=8)); volcano(o, (2.5, 0, 34), 8, 11, t, erupt=.5 if i == 6 else 0)
        if i == 4: lava_pool(o, (.6, .03, 4.5), 1.4, t)
        bc, R = hero(o, -.35, 2.3, cam, squint=.3, red=.25)
        if i == 0:
            for k in range(3): ph = (t * .7 + k / 3) % 1; o.append(E(part(bc, R, (.3 - .2 * k, .25 - .4 * ph, -.4)), .04, None, (.6, .85, 1), mat=3))
        if i == 6: wellies(o, bc); dp = duck7(o, .5, 2.2, cam)
    elif i == 1:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.15, .13, .12), mat=8)); lava_pool(o, (.6, .03, 3.8), 1.6, t); thermo(o, (-1.0, .4, 3.0), ease(t, .4, 2) * 1.8)
        hero(o, -.5, 2.0, cam, squint=.4, red=.3)
    elif i == 2:
        sky = 0; light = ((0, 3, 4), (1.6, .8, .4), (.08, .05, .05))
        o.append(BX((0, -.5, 0), (40, .5, 40), None, (.2, .15, .13), mat=4)); o.append(BX((0, 4, 9), (40, 4, .5), None, (.18, .14, .12), mat=4))
        o.append(E((.6, 1.3, 6), (2.4, 1.3, 1.6), None, (1, .4, .08), emit=2.4)); o.append(E((.6, 1.3, 6), (2.7, 1.6, 1.9), None, (1, .5, .1), emit=.8, fade=.25))
        hero(o, -.6, 2.2, cam, squint=-.2)
    elif i == 3:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.2, .18, .14), mat=8)); volcano(o, (2.5, 0, 34), 8, 11, t)
        for k in range(8):
            ph = (t * .25 + k / 8) % 1; o.append(E((-2 + 4 * ph, .6 + .8 * math.sin(k), 3 + k * .5), .5 + .3 * ph, None, (.75, .8, .3), fade=.35, mat=4))
        hero(o, -.3, 2.3, cam, squint=.8, smile=False, col=(.85, .6, .5))
    else:
        sky = 3; light = WARM; o.append(ground((.3, .42, .2))); o.append(E((.8, -1.2, 9), (4, 3.5, 2.5), None, (.3, .28, .26), mat=4)); castle(o, (.8, 2.1, 9))
        hero(o, -.5, 2.4, cam, squint=-.3, shades=True); cam = (.2 + d[0], 1.4 + d[1], -3.0); tgt = (0, 1.9, 6)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("COSY. TOO COSY.", 90), ("HOT. STINKY.", "GET GOOD WELLIES"))
    if i == 1: two(cr, t, "LAVA: OVER", "1,000°C", cb=(1, .55, .2), sb=140)
    elif i == 2: two(cr, t, "MAGMA CHAMBER:", "MELTED ROCK", cb=(1, .55, .2))
    elif i == 3: two(cr, t, "VOLCANO GAS", "ROTTEN EGGS", cb=(.8, 1, .4))
    elif i == 4: two(cr, t, "LAVA LAKES", "BUBBLE FOR YEARS", cb=(1, .55, .2))
    elif i == 5: two(cr, t, "EDINBURGH CASTLE", "SITS ON A VOLCANO", sa=100, sb=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
