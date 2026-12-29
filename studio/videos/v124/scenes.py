import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
HOT = ((-150, 300, -200), (3.0, 2.6, 2.0), (.2, .17, .14))
def parasol(o, c): o.append(E((c[0], c[1] + 2, c[2]), (1.3, .35, 1.3), None, (.95, .3, .3), mat=13)); o.append(BX((c[0], c[1] + 1, c[2]), (.03, 1, .03), None, (.9, .9, .9)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.3, 4)
    if i in (0, 4, 6):
        sky = 3.15; light = HOT; grass(o, (.5, .5, .25)); trees(o, 4, 12); sun7(o, (-4, 6, 30), 3.6, (1, .9, .6), 4)
        if i == 0: hero(o, -.3, 2.3, cam, red=.5, squint=.6, smile=False)
        if i == 4: chips(o, (.6, .03, 2.8)); hero(o, -.4, 2.3, cam, squint=-.3)
        if i == 6: parasol(o, (.1, 0, 3.0)); hero(o, -.4, 2.3, cam, shades=True); duck7(o, .5, 2.2, cam, shades=True)
    elif i == 1:
        sun7(o, (-1.3, 1.6, 9), .8); k = ease(t, .4, 1.5); sun7(o, (1.4, 1.6, 9), 1.0 + .3 * k, (1, .95, .8), 3 + 8 * k)
        bc = (-.5, .1, 2.2); floater(o, bc, cam, sc=.8, squint=.6 * k)
    elif i == 2:
        sun7(o, (-4, 2.5, 20), 4, (1, .9, .6), 5); ec = (.6, 1.3, 7); earth(o, ec, 1.4, t)
        for k in range(12): ph = (t * .4 + k / 12) % 1; v = np.array((math.cos(k), math.sin(k * 1.7), -.5)); v /= np.linalg.norm(v); o.append(E(tuple(np.array(ec) + v * (1.45 + 1.2 * ph)), .1 + .2 * ph, None, (1, 1, 1), fade=.4 * (1 - ph) + .02))
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8, red=.4, squint=.5)
    elif i == 3:
        k = ease(t, .4, st[1] + 2); sun7(o, (.4, 1.8, 9), 2.4 * (1 - .7 * k) + .1, lerp((1, .95, .8), (1, .4, .2), k), 4 * (1 - .6 * k)); clock(o, (-1.2, 2.6, 4), t * 8, .35, 4)
        bc = (-.5, .1, 2.2); floater(o, bc, cam, sc=.8, smile=False)
    else:
        sun7(o, (-.4, 1.8, 11), 3.2); [rocky(o, (2.2 + .5 * k, .6 + .2 * k, 7), .05 + .03 * k, (.5, .5, .55)) for k in range(4)]
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("TWICE THE SUNBURN", 92, RD), ("BRIGHTER. HOTTER.", "GONE TOO SOON."))
    if i == 1: two(cr, t, "2× THE MASS", "~10× BRIGHTER", tb=st[1])
    elif i == 2: two(cr, t, "EARTH WOULD", "ROAST", cb=RD, sb=140)
    elif i == 3: two(cr, t, "10 BILLION YEARS", "DOWN TO 1-2 BILLION", sa=96, sb=90, cb=RD)
    elif i == 4: two(cr, t, "4 BILLION YEARS", "TO GET CHIPS", sa=96)
    elif i == 5: two(cr, t, "THE SUN = ~99.8%", "OF ALL THE MASS", sa=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
