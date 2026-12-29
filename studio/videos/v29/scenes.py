import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.03, .03, .04))

def volcano(o, c, h, t, erupt=1., seed=1):
    r = h * 1.3
    for k in range(10):
        f = k / 10; o.append(E((c[0], c[1] + h * f + h * .05, c[2]), (r * (1 - f * .85), h * .09, r * (1 - f * .85)), None, (.3, .27, .25), mat=4))
    o.append(E((c[0], c[1] + h * 1.0, c[2]), (r * .16, h * .05, r * .16), None, (2.0, .7, .15), emit=1.8 * erupt + .2))
    rr = np.random.default_rng(seed)
    for k in range(7):
        ph = (t * .08 + k / 7) % 1
        o.append(E((c[0] + ph * h * .8 + rr.uniform(-.3, .3) * h, c[1] + h + ph * h * 2.2, c[2] + rr.uniform(-.2, .2) * h), h * (.25 + .45 * ph), None, (.28, .26, .26), mat=15, fade=erupt * (1 - ph * .6)))
    for k in range(4):
        a = k * 1.6 + seed; o.append(E((c[0] + r * .45 * math.cos(a), c[1] + h * .5, c[2] - r * .55 * abs(math.sin(a))), (h * .06, h * .45, h * .05), rotm(0, 0, .5 * math.cos(a)), (1.8, .55, .1), emit=1.2 * erupt))
def lava_ground(o, col=(.2, .18, .17)):
    o.append(ground(col))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = ((-100, 120, -200), (1.8, 1.5, 1.3), (.18, .14, .14)); sky = 3.3; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -5.0); tgt = (0, 1.6, 6)
    if i in (0, 6):
        lava_ground(o); volcano(o, (1.5, 0, 26), 6, t, 1 if i == 0 else .15, 1)
        for k, (x, z, h) in enumerate(((-14, 34, 4), (14, 36, 4.5), (-6, 44, 3.5), (22, 46, 4))): volcano(o, (x, 0, z), h, t, 1 if i == 0 else 0, k + 2)
        bc = stand(-.3, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .25, 0), astro=False, squint=.3 if i == 0 else 0)
        if i == 6: dp = stand(.45, 1.0, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        cam = (.3 + d[0], 1.3 + d[1], -3.6); tgt = (0, 1.25, 10)
        B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .35
    elif i == 1:
        lava_ground(o); volcano(o, (6, 0, 22), 4, t, .8, 3)
        rr = np.random.default_rng(5); adv = .25 * t
        for k in range(26):
            x = rr.uniform(-2.5, 3.5); z = rr.uniform(3, 7) - adv * (1 - (k % 3) * .2)
            o.append(E((x, .05, z), (rr.uniform(.4, .8), .12, rr.uniform(.3, .6)), rotm(0, rr.uniform(0, 3), 0), (1.7, .32 + .08 * math.sin(t * 2 + k), .05), emit=1.3))
            o.append(E((x + .1, .12, z + .1), (rr.uniform(.3, .5), .1, rr.uniform(.2, .4)), None, (.12, .1, .1), mat=4))
        walk = ease(t, st[1], 4)
        bc = stand(lerp(-.3, -1.6, walk), lerp(1.2, .6, walk)); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5 * walk, .1 * math.sin(t * 6) * walk), astro=False)
        cam = (.4 + d[0], 1.6 + d[1], -3.2); tgt = (-.2, .8, 3)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .35
    elif i == 2:
        sky = 3.1; light = ((-100, 300, -100), (1.0, 1.0, 1.05), (.2, .2, .22)); sd = light[0]
        o.append(ground((.35, .45, .25))); o.append(BX((0, .01, 8), (2.5, .01, 30), None, (.3, .3, .32), mat=8))
        o += airliner((1.2, 1.0, 10), .9, rotm(0, .5, 0))
        for k in range(10):
            o.append(E((-14 + k * 3.2, 6 + 2 * math.sin(k), 40), (5, 4 + k % 3, 3), None, (.1, .095, .095), mat=15))
        bc = stand(-.4, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.5, smile=False)
        tc = stand(-.95, 1.6, .12); o.append(BX((tc[0], .3, tc[2]), (.18, .18, .12), None, (.2, .3, .7), mat=13)); o.append(BX((tc[0] + .1, .62, tc[2]), (.012, .14, .012), None, (.2, .2, .2)))
        cam = (.3 + d[0], 1.4 + d[1], -3.8); tgt = (0, .85, 6)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .35
    elif i == 3:
        sky = 0; light = SPL; sd = light[0]
        haze = ease(t, .8, 3)
        o.append(E((.8, -.4, 8), 2.8, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        o.append(E((.8, -.4, 8), 2.95, None, (.55, .52, .48), mat=15, fade=.22 * haze))
        for k in range(6):
            ph = (t * .3 + k / 6) % 1; y = 2.5 - k * .6
            o.append(E((lerp(-6, -2.0, ph if ph < .5 else 1 - ph), y, lerp(5, 7, ph)), (.5, .02, .02), rotm(0, -.3, .3 if ph < .5 else -.3), (1.8, 1.6, .9), emit=2, fade=.7))
        bc = (-.55, -.1 + .06 * math.sin(t), 1.0); cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .3, 6)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .15
    elif i == 4:
        sky = 3.1; light = ((-100, 300, -100), (.6, .6, .65), (.14, .14, .16)); sd = light[0]
        o.append(E((0, -400, 0), 400, None, (.42, .36, .26), mat=8, aux=2))
        o += street(z_front=6.0)
        rr = np.random.default_rng(8)
        for k in range(30): o.append(E((rr.uniform(-4, 4), .15, rr.uniform(1, 5)), (.04, .15, .04), rotm(0, 0, rr.uniform(-1, 1)), (.45, .38, .2)))
        bc = stand(-.4, 1.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .04 * math.sin(t * 25))
        o += blob(bc, s, R, astro=False, squint=.6, smile=False, col=(.85, .55, .75)); o += scarf(bc, s, R, t)
        cam = (.3 + d[0], 1.4 + d[1], -4.2); tgt = (0, .8, 4)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .35
    elif i == 5:
        sky = 3; light = DAY; sd = SUN
        gap = .25 + .25 * ease(t, .5, 8)
        o.append(BX((-gap - 6, -.2, 6), (6, .2, 12), None, (.3, .34, .28), mat=8)); o.append(BX((gap + 6, -.2, 6), (6, .2, 12), None, (.3, .34, .28), mat=8))
        o.append(BX((0, -.5, 6), (gap + .02, .05, 12), None, (1.6, .35, .06), emit=1.0))
        for k in range(6): o.append(E((-gap - 1.5 - (k % 2) * 3, .0, 3 + k * 3), (.8, .5, .7), None, (.33, .3, .28), mat=4))
        bc = stand(0, 1.2, .12); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        o.append(BX((-gap - .7, .03, 1.2), (.6, .03, .02), None, (.9, .2, .2), emit=.3)); o.append(BX((gap + .7, .03, 1.2), (.6, .03, .02), None, (.2, .4, .9), emit=.3))
        cam = (.2 + d[0], 1.8 + d[1], -2.6); tgt = (0, .5, 3)
        B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EVERY", "VOLCANO ERUPTED?")
        n = int(lerp(0, 1000, ease(t, st[1] + .1, 1.5)))
        ttext(cr, f"{n:,}+ ACTIVE", W / 2, 240, 110, Y, t, st[1] + .1)
        ttext(cr, "ALL AT ONCE", W / 2, 355, 100, RD, t, st[1] + 1.4)
    elif i == 1:
        ttext(cr, "LAVA: SLOW", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "JUST WALK AWAY", W / 2, 240, 100, CY, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "FLIGHTS:", W / 2, 230, 100, WH, t, .4, st[1] - .1)
        ttext(cr, "CANCELLED", W / 2, 345, 120, RD, t, .8, st[1] - .1)
        ttext(cr, "ICELAND, 2010", W / 2, 240, 110, Y, t, st[1] + .2)
        ttext(cr, "...JUST ONE VOLCANO", W / 2, 355, 76, WH, t, st[1] + 1.6)
    elif i == 3:
        ttext(cr, "HAZE BOUNCES", W / 2, 230, 100, WH, t, .5, st[1] - .1)
        ttext(cr, "SUNLIGHT AWAY", W / 2, 345, 100, Y, t, 1.2, st[1] - .1)
        ttext(cr, "1815: ONE ERUPTION", W / 2, 230, 84, Y, t, st[1] + .1)
        ttext(cr, "1816: NO SUMMER", W / 2, 345, 100, CY, t, st[1] + 2.4)
    elif i == 4:
        ttext(cr, "YEARS OF COLD", W / 2, 240, 110, CY, t, .4, st[1] - .1)
        ttext(cr, "FAILED HARVESTS", W / 2, 355, 92, WH, t, 1.6, st[1] - .1)
        ttext(cr, "GREYER THAN", W / 2, 240, 104, WH, t, st[1] + .1)
        ttext(cr, "THE TOON", W / 2, 355, 120, Y, t, st[1] + .5)
    elif i == 5:
        cm = lerp(0, 2, ease(t, st[1] + .2, 1.5))
        ttext(cr, "ICELAND: GROWING", W / 2, 240, 96, Y, t, .4)
        ttext(cr, f"~{cm:.1f} CM / YEAR", W / 2, 355, 100, CY, t, st[1] + .2)
    elif i == 6:
        ttext(cr, "ALL AT ONCE?", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        ttext(cr, "NEVER GONNA HAPPEN", W / 2, 360, 80, Y, t, 1.8, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF OXYGEN", "DOUBLED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
