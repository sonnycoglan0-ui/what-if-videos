import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def axis_earth(o, c, r, tilt, t):
    R = rotm(0, 0, tilt); o.append(E(c, r, R @ rotm(0, t * .3, 0), (1, 1, 1), mat=1)); o.append(E(c, (.04, r * 1.45, .04), R, (1, .85, .3), emit=1.5))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    ec = (.4, 1.4, 8)
    if i in (0, 1):
        axis_earth(o, ec, 2.0, 0 if i == 0 else .41 * ease(t, .5, 1.2), t); sun7(o, (-9, 2, 20), 1.2)
        bc = (-.6, .2 + .06 * math.sin(t), 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    elif i == 2:
        sky = 3.1; light = ((-100, 300, -200), (1.1, 1.1, 1.15), (.15, .16, .18)); grass(o, (.35, .42, .3)); trees(o, 4, 12, col=(.25, .32, .25))
        hero(o, -.3, 2.3, cam, smile=False, squint=.3)
    elif i == 3:
        axis_earth(o, ec, 2.0, 0, t); sun7(o, (-9, 2, 20), 1.2); clock(o, (-1.1, 2.6, 4), t, .4, 1); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 4:
        sky = 3; light = DAY; o.append(BX((-15, -.5, 0), (15, .5, 3000), None, (.92, .94, .98), mat=8, aux=1)); o.append(BX((15, -.5, 0), (15, .5, 3000), None, (.88, .72, .48), mat=8))
        o.append(E((-1.6, .55, 4), (.35, .4, .35), None, (.97, .97, 1))); o.append(E((-1.6, 1.15, 4), .25, None, (.97, .97, 1))); sunball(o, (8, 6, 40), 1.4, 7)
        bc, R = hero(o, -.05, 2.3, cam, squint=.4)
    elif i == 5:
        R = rotm(0, 0, 1.71); uc = (.4, 1.5, 9); a = t * .4; gas(o, uc, 1.8, (.55, .85, .95), R @ rotm(0, a, 0)); o.append(ring(uc, 3.0, .85, R, (.7, .8, .9), fade=.6)); o.append(E(uc, (.04, 2.8, .04), R, (1, .85, .3), emit=1.5))
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    else:
        sky = 3; light = DAY; grass(o); trees(o, 4, 12); o.append(BX((1.2, .4, 3.4), (.35, .4, .25), None, (.15, .15, .15), mat=13)); o.append(BX((1.2, .82, 3.4), (.4, .02, .3), None, (.5, .5, .5)))
        for k in range(3): ph = (t * .5 + k / 3) % 1; o.append(E((1.2, 1 + 1.2 * ph, 3.4), .1 + .15 * ph, None, (.7, .7, .7), fade=.4 * (1 - ph) + .01))
        hero(o, -.4, 2.3, cam, smile=False); duck7(o, .4, 2.2, cam)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("VERY TIDY", 110), ("NO SEASONS.", "NO BARBECUES."))
    if i == 1: two(cr, t, "TILTED ~23.5°", "= SEASONS")
    elif i == 2: two(cr, t, "NO SUMMER", "NO WINTER", cb=RD)
    elif i == 3: two(cr, t, "12 HRS DAY", "12 HRS NIGHT", cb=CY)
    elif i == 4: two(cr, t, "POLES: FROZEN", "TROPICS: ROASTING", ca=CY, cb=(1, .6, .3), sb=96)
    elif i == 5: two(cr, t, "URANUS:", "ON ITS SIDE", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
