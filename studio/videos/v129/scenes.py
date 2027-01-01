import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], .95 + d[1], -3.0); tgt = (0, 1.3, 5)
    if i in (0, 6):
        snowy(o); h = 10 + 10 * ease(t, st[1] - .6, 1.5) if i == 0 else 20
        mountain(o, (2.0, 0, 60), h, snow=.35, seed=3, n=3, col=(.3, .28, .3))
        bc, R = hero(o, -.35, 2.3, cam, squint=-.2 if i == 6 else .3 * ease(t, st[1], .5)); o += goggles(bc, s, R)
        if i == 6: mountain_flag(o, (.4, .12, 2.6), .8); duck7(o, .9, 2.4, cam)
        else: o.append(E((.55, .5, 2.4), (.18, .1, .06), rotm(0, 0, .2), (.95, .85, .6), mat=4)); o.append(E((.55, .55, 2.36), (.17, .02, .05), rotm(0, 0, .2), (.5, .8, .3), mat=4))
    elif i == 1:
        snowy(o); mountain(o, (1.5, 0, 40), 10, snow=.4, seed=5, n=2, col=(.3, .28, .3)); snowfall(o, t, 50)
        k = ease(t, .3, st[1] + 1.5); n = int(14 * (1 - .66 * k)) + 1
        for j in range(n): a = j * 2.4 + t * .8; o.append(E((-.35 + .8 * math.cos(a), 1.0 + .5 * math.sin(a * 1.3), 2.5 + .3 * math.sin(a)), .06, None, (.4, .85, 1.2), emit=1.2))
        fallen(o, -.35, 2.5, cam, t, st[1] + 1.2, smile=False); tgt = (0, 1.0, 5)
    elif i == 2:
        sky = 3.2; light = ((-200, 300, -250), (2.4, 2.3, 2.1), (.2, .25, .35))
        for j in range(12): puff(o, (-6 + 1.2 * j + .3 * math.sin(t * .2 + j), -1.0, 4 + (j % 3) * 3), 1.4, seed=j, n=5)
        mountain(o, (-.35, -3.0, 3.4), 3.3, snow=.45, seed=4, n=1, col=(.34, .3, .32))
        bc, R = hero(o, -.35, 2.6, cam, y0=.38, shades=True); cam = (.2 + d[0], 1.3 + d[1], -3.0); tgt = (0, .9, 5)
    elif i == 3:
        snowy(o); k = ease(t, .3, st[1]); sq = ease(t, st[1], 2.0)
        o.append(BX((1.4, .5 - .45 * sq, 22), (2.2 + 2.0 * sq, .5, 1.6 + .6 * sq), None, (.42, .36, .32), mat=4))
        mountain(o, (1.4, 1.0 - .9 * sq, 22), 3 + 4 * k - 2 * sq, snow=.3, seed=2, n=1, col=(.34, .3, .3))
        rk = ease(t, st[1] + .4, .5); bc = (-.35, .12 + s * .93 * (1 - .3 * rk), 2.4); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s * (1 + .15 * rk), R, astro=False, stretch=1 - .3 * rk, squint=.8 * rk, smile=False)
        rocky(o, (bc[0], lerp(4, bc[1] + s * .93 * (1 - .3 * rk) + .28, rk), bc[2]), .32)
    elif i == 4:
        snowy(o); mountain(o, (1.5, 0, 14), 5 * (1 - .15 * ease(t, .3, st[1] + 2)), snow=.3, seed=7, n=2, col=(.34, .3, .3))
        rain(o, t, 60, area=(-4, 4, 0, 10)); rr = np.random.default_rng(2)
        for j in range(6): ph = (t * .3 + j / 6) % 1; rocky(o, (1.5 - 2.5 * ph + .3 * j, 2.6 - 2.5 * ph, 10 - 3 * ph), .12 + .04 * (j % 3), R=rotm(t * 3 + j, t + j, 0))
        bc, R = hero(o, -.45, 2.4, cam, squint=.2); o += umbrella((bc[0], bc[1] + .95, bc[2]), .7, rotm(0, 0, .15))
    else:
        light = MARS; sky = 1.2; mars_ground(o)
        o.append(E((3, -2.2, 30), (20, 4.6, 12), None, (.66, .36, .22), mat=4)); o.append(E((3, 2.3, 27), (4, .3, 2.5), None, (.45, .22, .14), mat=4))
        mountain(o, (1.1, 0, 14), 1.5, snow=.35, seed=1, n=1, col=(.3, .28, .3))
        bc, R = hero(o, -.4, 2.4, cam, astro=True, squint=-.4); tgt = (0, 1.25, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("EVEREST: ~18 KM", 96), ("BREATHLESS.", "FREEZING. LONG WALK."))
    if i == 1: two(cr, t, "EACH BREATH:", "~1/3 THE OXYGEN", sb=100, cb=CY)
    elif i == 2: two(cr, t, "ABOVE NEARLY", "ALL THE WEATHER", cb=CY)
    elif i == 3: two(cr, t, "ROCK GETS", "SQUASHED", cb=RD, sb=140)
    elif i == 4: two(cr, t, "ICE, WIND & RAIN", "WEAR THEM DOWN", sa=100)
    elif i == 5: two(cr, t, "OLYMPUS MONS", "~2.5× EVEREST", cb=(1, .55, .3))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
