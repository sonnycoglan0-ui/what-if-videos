import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SUNC = (1, .78, .4)
def sweat(o, bc, t, n=3):
    for j in range(n): ph = (t * .8 + j / n) % 1; o.append(E((bc[0] - .25 + .25 * j, bc[1] + .1 - .5 * ph, bc[2] - .3), (.03, .05, .03), None, (.7, .9, 1), mat=3, fade=.6))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = ((-50, 60, 300), (2.4, 2.0, 1.5), (.08, .05, .04)); sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    FRONT = ((-300, 150, -250), (2.3, 2.1, 1.8), (.05, .04, .04))
    if i in (0, 6):
        light = FRONT; sun7(o, (1.4, 2.3, 16), 5.0, SUNC, 3.5)
        bc = (-.35, .75 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam, shades=True, red=.25); sweat(o, bc, t)
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t)), shades=True); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        light = FRONT; sp = (-.8, 2.6, 16); sun7(o, sp, 1.6, SUNC, 4)
        o.append(ring(sp, 5, .995, rotm(.35, 0, .1), (.6, .7, 1), fade=.5, emit=.6))
        a = -1.9 + t * .25; ec = (sp[0] + 5 * math.cos(a), sp[1] - 1.7 * math.sin(a) * .35, sp[2] + 5 * math.sin(a))
        earth(o, ec, .45, t)
        for j in range(12): b = a - .04 * (j + 1); o.append(E((sp[0] + 5 * math.cos(b), sp[1] - 1.7 * math.sin(b) * .35, sp[2] + 5 * math.sin(b)), .12 * (1 - j / 12), None, (.5, .7, 1.2), emit=1.5, fade=.5))
        bc = (-.5 + .15 * math.sin(t * .5), .6, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -.5)
        o += blob(bc, s * .8, R, astro=True, squint=.3); o.append(helmet(bc, s * .8))
    elif i == 2:
        light = ((0, 400, 0), (2.6, 2.0, 1.3), (.2, .12, .06)); sun7(o, (0, -30, 24), 31, (1, .7, .3), 3)
        for j in range(8): ph = (t * .3 + j / 8) % 1; o.append(E((-3 + .9 * j, -1 + 3 * ph, 10 + (j % 3) * 2), .6 + .8 * ph, None, (1, .5, .2), emit=2, fade=.35 * (1 - ph) + .02))
        k = ease(t, st[1], 1.2); cc = (.7, .6 + .3 * k, 2.6)
        if k < 1:
            for j in range(8): o.append(BX((cc[0] + (j % 4 - 1.5) * .1, cc[1] + .2 * k * (j % 3), cc[2] + (j // 4 - .5) * .1), (.025, .025, .09), rotm(0, j + 3 * k, 0), (1, .82, .35), fade=1 - k))
        for j in range(int(10 * k)): ph = (t * .6 + j / 10) % 1; o.append(E((cc[0] + .2 * math.sin(j), cc[1] + .8 * ph, cc[2]), .05 + .08 * ph, None, (1, 1, 1), fade=.35 * (1 - ph) + .02))
        bc = (-.45, .5, 2.2); floater(o, bc, cam, red=.55, squint=.5, smile=False); sweat(o, bc, t, 4)
    elif i == 3:
        light = FRONT; sc_ = (.8, 1.8, 12); sun7(o, sc_, 1.8, SUNC, 4)
        for j in range(4): o.append(E(sc_, 1.8 * (1.4 + .5 * j) + .05 * math.sin(t * 2 + j), None, (1, .85, .7), emit=.8, fade=.09))
        thermo(o, (-1.3, 1.6, 4.5), .3 + 1.6 * ease(t, .4, st[1] + 1.5))
        bc = (-.35, .35, 2.2); floater(o, bc, cam, squint=.5 * ease(t, st[1], .6), smile=t < st[1])
    elif i == 4:
        light = FRONT; sc_ = (.9, 2.2, 13); sun7(o, sc_, 3.2, SUNC, 3.5); rr = np.random.default_rng(5)
        n = int(20 + 160 * ease(t, .3, st[1] + 1))
        for j in range(n): o.append(E((sc_[0] + rr.uniform(-2.4, 2.4), sc_[1] + rr.uniform(-2.2, 2.6), 8.5 + rr.uniform(0, .8)), .06, None, (.25, .5, 1), mat=13, emit=.4))
        bc = (-.5, .25, 2.2); floater(o, bc, cam, sc=.9, squint=-.3)
    else:
        light = FRONT; sc_ = (.6, 1.9, 9); o.append(E(sc_, 2.2, None, (1, .7, .35), emit=1.2, fade=.35)); o.append(E(sc_, .5, None, (1, .95, .8), emit=5, mat=2))
        rr = np.random.default_rng(3); p = np.array(sc_, float)
        for j in range(60): p = p + rr.normal(size=3) * .16; p = np.array(sc_) + (p - np.array(sc_)) * min(1, 1.9 / max(np.linalg.norm(p - np.array(sc_)), 1e-3)); o.append(E(tuple(p), .04, None, (1, 1, .6), emit=3, fade=.2 + .8 * (j > 60 - int(60 * ((t * .3) % 1)))))
        if t > st[1]:
            k = min(1, (t - st[1]) / .8); q = lerp((sc_[0] - 2.2, sc_[1], sc_[2]), (-.3, 1.0, 2.6), k); o.append(E(q, .08, None, (1, 1, .6), emit=6))
        clock(o, (2.0, .2, 5), t * 30, .35, 4)
        bc = (-.5, .25, 2.2); floater(o, bc, cam, sc=.9, squint=-.4 if t > st[1] + .8 else 0)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("FACTOR A MILLION", 96, RD), ("HARD TO DO.", "OVER IN A FLASH."))
    if i == 1: two(cr, t, "EARTH MOVES", "~30 KM A SECOND", tb=1.2)
    elif i == 2: two(cr, t, "SURFACE:", "~5,500°C", cb=RD, sb=140)
    elif i == 3: two(cr, t, "CORONA:", "1,000,000°C+", cb=RD, sb=130)
    elif i == 4: two(cr, t, "OVER A MILLION", "EARTHS FIT INSIDE", sb=100, cb=CY)
    elif i == 5: two(cr, t, "THOUSANDS OF YEARS", "OUT. 8 MINS TO US.", sa=96, sb=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
