import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def pancake(o, c): o.append(E(c, (.5, .05, .5), None, (.9, .7, .35))); o.append(E((c[0], c[1] + .06, c[2]), (.12, .03, .12), None, (1, .95, .6)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    nc = (.8, 1.8, 10)
    if i in (0, 6):
        nstar(o, nc, .3, t * .6); bc = (-.4, .7 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam, squint=.3 * (i == 0))
        if i == 6: dp = (.5, .7 + .08 * math.sin(t * 1.1 + 1), 2.4); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        k = ease(t, .2, 2.2); o.append(E(nc, .5 + 5 * k, None, (1, .6, .3), emit=2 * (1 - k) + .1, fade=.5 * (1 - k) + .02)); nstar(o, nc, .25, t, beams=False)
        bc = (-.5, .3, 2.2); floater(o, bc, cam, sc=.8, squint=.4 * (1 - k))
    elif i == 2:
        nstar(o, (1.2, 1.5, 8), .5, t, beams=False); rr = np.random.default_rng(4)
        for k in range(12): h_ = rr.uniform(.2, .7); o.append(BX((-1.6 + .22 * k, .9 + h_ / 2, 8 + rr.uniform(-.3, .3)), (.09, h_ / 2, .09), None, (.6, .62, .7), mat=13)); o.append(BX((-.4, .88, 8), (1.5, .02, .5), None, (.3, .3, .35)))
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8, squint=-.3); tgt = (0, 1.0, 6)
    elif i == 3:
        sky = 0; light = LAB; lab_set(o); pull = ease(t, .8, .6) * .25
        o += spoon((.2, 1.1 - pull, 3.0), 1.4, rotm(0, 0, -.1 - pull)); o.append(E((.38, 1.14 - pull * 1.2, 3.0), .12, None, (.6, .8, 1.3), emit=4))
        hero(o, -.8, 2.4, cam, squint=.5 * ease(t, .8, .4))
    elif i == 4:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.35, .4, .55), mat=4)); o.append(E((0, 6, 30), 6, None, (.6, .8, 1.3), emit=1.5, fade=.3))
        sq = ease(t, .4, .3); bc = (-.3, .12 + s * (1 - .8 * sq), 2.3); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, stretch=1 - .75 * sq, squint=.8 * sq, smile=False)
        pancake(o, (.8, .05, 2.4))
    else:
        nstar(o, nc, .35, t * 8); bc = (-.5, .3, 2.2); R = floater(o, bc, cam, sc=.8, squint=.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SPOILER: YOU CAN'T", 90, RD), ("HEAVY. TINY.", "NO VISITORS."))
    if i == 1: two(cr, t, "A STAR'S CRUSHED CORE", "~20 KM ACROSS", sa=86, tb=st[1])
    elif i == 2: two(cr, t, "HEAVIER THAN THE SUN", "CITY SIZED", sa=86, cb=CY)
    elif i == 3: two(cr, t, "1 TEASPOON ≈", "1 BILLION TONNES", sb=100)
    elif i == 4: two(cr, t, "FLATTER THAN", "A PANCAKE", cb=RD)
    elif i == 5: two(cr, t, "100s OF SPINS", "EVERY SECOND", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
