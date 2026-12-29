import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def planet_ring(o, c, r, col, fade=.6, emit=1.): o.append(ring(c, r, .99, rotm(.35, 0, 0), col, fade=fade, emit=emit))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        sky = 3.15; light = ((-150, 300, -200), (2.8, 2.4, 1.9), (.18, .16, .14)); grass(o, (.5, .5, .25)); trees(o, 4, 12); sunball(o, (-4, 6, 30), 2.6, 9)
        bc, R = hero(o, -.3, 2.3, cam, shades=True, red=.3 if i == 6 else 0)
        if i == 6:
            for k in range(3): ph = (t * .7 + k / 3) % 1; o.append(E(part(bc, R, (.3 - .25 * k, .2 - .4 * ph, -.4)), .04, None, (.6, .85, 1), mat=3))
            duck7(o, .5, 2.2, cam, shades=True)
    elif i in (1, 4):
        sc = (0, 1.4, 9); sun7(o, sc, .5); o.append(ring(sc, 2.6, .78, rotm(.35, 0, 0), (.3, 1, .4), fade=.35, emit=1.2 * (i == 1)))
        for r_, col, sp in ((1.4, (.95, .85, .5), .5), (2.25, (.3, .5, 1), .35 * (3 if i == 4 else 1)), (3.3, (.9, .4, .2), .2)):
            planet_ring(o, sc, r_, (.5, .5, .6), .4, .3); a = t * sp + r_; o.append(E((sc[0] + r_ * math.cos(a), sc[1] + r_ * math.sin(a) * math.sin(.35) * -1, sc[2] + r_ * math.sin(a) * math.cos(.35)), .18, None, col, mat=13))
        bc = (-.5, .1, 2.2); R = floater(o, bc, cam, sc=.8)
        if i == 4: party_hat(o, bc, R, .8)
    elif i == 2:
        sky = 3.15; light = ((-150, 300, -200), (2.8, 2.4, 1.9), (.18, .16, .14)); sea(o, (.08, .22, .28)); sunball(o, (-4, 6, 30), 2.6, 9)
        for k in range(14): ph = (t * .3 + k / 14) % 1; o.append(E(((k % 7 - 3) * 1.2, 3 * ph, 4 + (k % 3) * 2), .3 + .6 * ph, None, (1, 1, 1), fade=.35 * (1 - ph) + .02))
        bc = (-.3, .25, 2.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, red=.5, squint=.5, smile=False)
    elif i == 3:
        o.append(E((.4, 1.4, 8), 2.3, rotm(.2, t * .05, 0), (.95, .82, .5), mat=19)); bc = (-.6, .15, 2.2); floater(o, bc, cam, sc=.8, squint=.5, red=.3)
    else:
        sky = 3; light = COLD; snowy(o); snowfall(o, t, 50); sunball(o, (-4, 4, 30), 1.6, 6)
        bc, R = hero(o, -.3, 2.3, cam, squint=.4); o.append(E(part(bc, R, (0, -.5 * s, 0)), (1.0 * s, .16 * s, 1.0 * s), R, (.8, .1, .12)))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SUMMER HOLS AT HOME", 88), ("SHORT YEARS.", "SWEATY PLANET."))
    if i == 1: two(cr, t, "THE GOLDILOCKS", "ZONE", cb=(.5, 1, .5), sb=130)
    elif i == 2: two(cr, t, "OCEANS EVAPORATE", "VAPOUR TRAPS HEAT", sa=96, sb=96, cb=RD)
    elif i == 3: two(cr, t, "LIKE VENUS:", "HOT ENOUGH TO MELT LEAD", sb=84)
    elif i == 4: two(cr, t, "SHORTER YEARS", "MORE BIRTHDAYS")
    elif i == 5: two(cr, t, "CLOSEST TO THE SUN", "IN JANUARY!", sa=90, cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
