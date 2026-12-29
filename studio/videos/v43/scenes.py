import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
DUSK = ((-150, 40, 300), (2.0, 1.3, .8), (.35, .25, .28))

def star(o, c, r, col): o.append(E(c, r, None, col, emit=1.4)); o.append(E(c, r * 1.35, None, col, emit=.5, fade=.25))
def desert(o, seed=2):
    o.append(ground((.75, .55, .35))); rr = np.random.default_rng(seed)
    for k in range(6): o.append(E((rr.uniform(-25, 25), 0, rr.uniform(25, 45)), (rr.uniform(3, 7), rr.uniform(1, 3), rr.uniform(2, 4)), None, (.7, .5, .32), mat=4))
def two_shadows(o, bc, k=1.):
    for dx in (-.55, .55): o.append(E((bc[0] + dx * k, .125, bc[2] + .5), (.35, .005, .55), rotm(0, -dx, 0), (.1, .07, .06), fade=.5))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DUSK; sky = 3.3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -3.6); tgt = (0, 1.2, 6)
    if i in (0, 2, 6):
        desert(o); star(o, (-6, 3.5, 40), 1.6, (2.0, 1.2, .5)); star(o, (5, 6.0, 45), 1.1, (1.8, 1.7, 1.5))
        bc = stand(-.2, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, shades=(i != 0)); two_shadows(o, bc)
        if i == 6:
            dp = stand(.8, 1.3, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
            o.append(BX((-.9, .3, 1.0), (.08, .18, .05), None, (1, .6, .15), mat=13)); o.append(BX((-.9, .52, 1.0), (.04, .04, .04), None, (.95, .95, .95)))
    elif i in (1, 3, 5):
        sky = 0; light = SPL
        a = t * .6; c0 = (0, .6, 9)
        star(o, (c0[0] + 1.2 * math.cos(a), c0[1], c0[2] + 1.2 * math.sin(a)), .7, (2.0, 1.2, .5)); star(o, (c0[0] - 1.6 * math.cos(a), c0[1], c0[2] - 1.6 * math.sin(a)), .5, (1.7, 1.7, 2.0))
        if i == 3:
            b = t * .35
            for k in range(50):
                q = k / 50 * 2 * math.pi; r = 4 + .8 * math.sin(q * 3); o.append(E((c0[0] + r * math.cos(q), c0[1] + .3 * math.sin(q * 3), c0[2] + r * math.sin(q) * .5), .03, None, (.5, .8, 1.2), emit=1, fade=.5))
            r = 4 + .8 * math.sin(b * 3); o.append(E((c0[0] + r * math.cos(b), c0[1] + .3 * math.sin(b * 3), c0[2] + r * math.sin(b) * .5), .4, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        if i == 5:
            b = t * .4; o.append(E((c0[0] + 3.5 * math.cos(b), c0[1], c0[2] + 3.5 * math.sin(b) * .5), .5, rotm(0, t * .3, 0), (1, 1, 1), mat=18))
        if i == 1: star(o, (-3.5, 2.8, 14), .35, (2.0, 1.6, .7))
        bc = (-.6, .15 + .08 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, (0, .6, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .5, 7)
        B.PROJ = {"sun": project(cam, tgt, fov, (-3.5, 2.8, 14))}
    elif i == 4:
        desert(o, 3); heat = ease(t, .4, 4)
        star(o, (-3, 5, 30), 2.6, (2.0, 1.2, .5)); star(o, (4, 6, 32), 2.0, (1.8, 1.7, 1.5))
        light = ((-50, 120, 200), (2.8, 2.2, 1.6), (.4, .3, .3))
        bc = (-.2, .12 + s * .93 * (1 - .15 * heat), 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, red=.5 * heat, squint=.6, smile=False, stretch=1 - .15 * heat); two_shadows(o, bc)
        for k in range(4):
            ph = (t * .7 + k / 4) % 1; o.append(E((bc[0] - .3 + .2 * k, bc[1] + .2 - .5 * ph, bc[2] - .4), .035, None, (.6, .85, 1), mat=3, fade=.6 * (1 - ph)))
    B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH HAD", "TWO SUNS?")
        ttext(cr, "DOUBLE TROUBLE", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "BINARY STARS", W / 2, 240, 120, Y, t, .4, st[1] - .1)
        if "sun" in B.PROJ: x, y = B.PROJ["sun"]; ttext(cr, "OUR SUN: A LONER", clamp(x + 60, 250, W - 250), y + 90, 56, WH, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "TWO SHADOWS", W / 2, 230, 110, WH, t, .4); ttext(cr, "DOUBLE SUNSETS", W / 2, 345, 104, Y, t, 1.6)
    elif i == 3:
        ttext(cr, "WOBBLY ORBIT", W / 2, 230, 110, CY, t, .4); ttext(cr, "WEIRD SEASONS", W / 2, 345, 104, Y, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "2× SUNLIGHT", W / 2, 230, 120, RD, t, .4, st[1] - .1); ttext(cr, "SCORCHIO", W / 2, 240, 140, Y, t, st[1] + .2)
    elif i == 5:
        ttext(cr, "REAL PLANETS", W / 2, 230, 110, WH, t, .4); ttext(cr, "ORBIT 2 STARS", W / 2, 345, 104, Y, t, 1.0)
    else:
        ttext(cr, "GORGEOUS SUNSETS", W / 2, 240, 96, Y, t, .4, st[1] - .1); ttext(cr, "2× THE SUN CREAM", W / 2, 355, 92, CY, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF ANOTHER", "ICE AGE STARTED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
