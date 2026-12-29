import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        earth(o, (1.0, 1.9, 10), 3.0, t)
        bc = (-.4, .75 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam, squint=-.3 * (i == 0))
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        k = ease(t, st[1] - .3, 1.2); c = (.6, 1.4, 7); o.append(E(c, 1.8, rotm(.5, t * .05, 0), (1, 1, 1), mat=1, fade=1 - .7 * k))
        if k > .05: o.append(E(c, 1.7, None, (.05, .04, .06), fade=.6 * k))
        bc = (-.55, .55 + .25 * k + .05 * math.sin(t), 2.2); floater(o, bc, cam, squint=-.3 * k)
    elif i == 2:
        c = (0, 1.2, 4.5); o.append(E(c, 3.2, rotm(.5, t * .04, 0), (1, 1, 1), mat=1, fade=.25)); o.append(E(c, 3.1, None, (.35, .25, .2), mat=4, fade=.18))
        bc = (-.1 + .2 * math.sin(t * .7), 1.2 + .25 * math.sin(t * .9), 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.4 * math.sin(t * .5), 0, t * .6)
        o += blob(bc, s, R, astro=True, squint=-.4); o.append(helmet(bc, s))
        cam = (d[0], 1.2 + d[1], -2.0); tgt = (0, 1.2, 4)
    elif i == 3:
        c = (.6, 1.6, 9); o.append(E(c, 2.2, rotm(.5, t * .05, 0), (1, 1, 1), mat=1, fade=.35))
        rr = np.random.default_rng(4)
        for k in range(18):
            v = rr.normal(size=3); v /= np.linalg.norm(v); f = clamp((t - .6 - .12 * k) / 2.5); p = np.array(c) + v * 2.2 * (1 - .9 * f * f)
            o.append(E(tuple(p), .35, rotm(k, k * 2, 0), (.4, .33, .28), mat=4))
        bc = (-.55, .4 + .05 * math.sin(t * 8), 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 25)); o += blob(bc, s, R, astro=True, squint=.5, smile=False); o.append(helmet(bc, s))
    elif i == 4:
        c = (.3, 1.3, 7.5); core_cut(o, c, 2.1, t)
        src = (c[0] - 1.5, c[1] + 1.45, c[2] - .3); sound_rings(o, src, t, 3, (.6, 1, 1.2), 3.6, rotm(1.2, .2, .3))
        bc = (-.6, .2 + .06 * math.sin(t), 2.2); floater(o, bc, cam)
    else:
        core_cut(o, (-.8, 1.2, 7), 1.5, t); sun7(o, (1.6, 1.2, 7), 1.0, (1, .85, .5), 2.5)
        bc = (-.2, -.05 + .05 * math.sin(t), 2.2); floater(o, bc, cam, red=.4 * ease(t, st[1], .6), squint=.3)
        cam = (.2 + d[0], 1.0 + d[1], -3.2); tgt = (0, 1.0, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("A GIANT CHOCOLATE EGG", 80), ("FLOATY, BUT", "IT'D FALL TO BITS"))
    if i == 1: two(cr, t, "LESS MASS =", "LESS GRAVITY", tb=st[1])
    elif i == 2: two(cr, t, "INSIDE A SHELL:", "YOU'D FLOAT", ca=CY)
    elif i == 3: two(cr, t, "ROCK'S TOO WEAK", "IT'D COLLAPSE", cb=RD)
    elif i == 4: two(cr, t, "QUAKE WAVES", "PASS THROUGH")
    elif i == 5: two(cr, t, "CENTRE OF EARTH", "≈ SUN'S SURFACE", cb=(1, .6, .3))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
