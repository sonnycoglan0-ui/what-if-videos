import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.03, .03, .04))

def rock(c, r, R, seed=1, hot=0.):
    rr = np.random.default_rng(seed); o = [E(c, (r, r * .8, r * .9), R, (.42, .38, .34), mat=4)]
    for k in range(7):
        v = rr.normal(size=3); v = v / np.linalg.norm(v) * r * .6
        o.append(E(part(c, R, tuple(v)), r * rr.uniform(.35, .55), R, (.4, .36, .32), mat=4))
    if hot > 0: o.append(E(part(c, R, (0, 0, -r * .6)), (r * 1.05, r * .9, r * .6), R, (2.0, .8, .25), emit=2.0 * hot, fade=.5 * hot))
    return o
def prehist(o, seed=2, burn=0.):
    o.append(ground((.42, .45, .22))); rr = np.random.default_rng(seed)
    for k in range(7):
        c = (rr.uniform(-12, 12), 0, rr.uniform(10, 22)); o += tree_r(c, 1.4, col=(.16, .3, .12) if burn < .5 else (.15, .1, .06), seed=k)
        if burn > 0: o.append(E((c[0], 2.6, c[2]), (.9, 1.2, .9), None, (2.0, .7, .15), emit=1.5 * burn, fade=.5 * burn))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -5.0); tgt = (0, .9, 3)
    if i == 0:
        o.append(E((2.2, -1.2, 12), 3.2, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        ac = (lerp(-1.8, -.9, ease(t, 0, 8)), 1.9, lerp(4.5, 6.0, ease(t, 0, 8))); o += rock(ac, .9, rotm(t * .3, t * .2, 0), seed=3)
        bc = (-.3, .45 + .06 * math.sin(t * 1.3), .5); cam = (0 + d[0], .9 + d[1], -5.5); tgt = (0, .5, 5)
        o += blob(bc, s, face_cam(bc, (ac[0], ac[1], ac[2] - 3), (0, 1, 0)) if t < st[1] else face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.4 * ease(t, st[1], 1))
        B.FOCUS['d'] = 6; B.FOCUS['k'] = .2
    elif i == 1:
        sky = 3; light = DAY; sd = SUN; prehist(o)
        sp_, _h = sauropod((4.5, 2.0, 17), 1.3, rotm(0, math.pi + .3, 0), t); o += sp_
        k_ = ease(t, .5, 7)
        ac = (lerp(-9, 1, k_), lerp(11, 5.5, k_), 30); o += rock(ac, .5, rotm(t, t, 0), seed=3, hot=1)
        for j in range(8): o.append(E((ac[0] - .6 * j, ac[1] + .33 * j, ac[2]), .35 + .1 * j, None, (1.6, .9, .5), emit=1.2, fade=.5 * (1 - j / 8)))
        bc = stand(-.3, 2.3); o += blob(bc, s, face_cam(bc, (ac[0], ac[1] * .3, ac[2]), (0, 1, 0)), astro=False, squint=.3)
        cam = (.3 + d[0], 1.2 + d[1], -3.8); tgt = (0, 1.3, 6)
        B.FOCUS['d'] = 4.5; B.FOCUS['k'] = .3
    elif i == 2:
        sky = 3.3; light = ((-100, 25, 300), (2.2, 1.0, .5), (.35, .15, .1)); sd = light[0]; prehist(o, 3, burn=ease(t, st[1] - .5, 2))
        o.append(E((3, 0, 40), (22, 6 + 2 * math.sin(t), 4), None, (2.2, .9, .3), emit=2.0 * ease(t, 0, 1), fade=.6))
        rr = np.random.default_rng(9)
        for k in range(30):
            x, z = rr.uniform(-8, 8), rr.uniform(4, 20); y = 14 - ((rr.random() + t * .15) % 1) * 15
            o.append(E((x, y, z), .07, None, (2.0, .7, .2), emit=2.5))
            o.append(E((x + .1, y + .3, z), (.03, .3, .03), rotm(0, 0, -.3), (1.6, .6, .2), emit=1.5, fade=.5))
        bc = stand(-.4, .8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.7, smile=False, red=.3)
        cam = (.3 + d[0], 1.1 + d[1], -3.6); tgt = (0, 1.4, 6)
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    elif i == 3:
        sky = 4; light = ((-100, 300, -100), (.5, .52, .6), (.1, .1, .13)); sd = light[0]
        o.append(ground((.85, .87, .9), snow=.6))
        rr = np.random.default_rng(4)
        for k in range(7): o += tree_r((rr.uniform(-12, 12), 0, rr.uniform(10, 22)), 1.4, col=(.12, .1, .08), seed=k)
        o += trex((1.9, 1.15, 7), 1.0, rotm(0, math.pi + .6, 0), t)
        for k in range(40):
            x, z = rr.uniform(-4, 4), rr.uniform(0, 8); y = 5 - ((rr.random() + t * .08) % 1) * 5.5
            o.append(E((x + .2 * math.sin(t + k), y, z), .03, None, (.9, .9, .92)))
        bc = stand(-.35, 2.1); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 25))
        o += blob(bc, s, R, astro=False, squint=.5, smile=False, col=(.85, .55, .75))
        o += scarf(bc, s, R, t)
        cam = (.3 + d[0], 1.3 + d[1], -3.6); tgt = (0, 1.2, 4)
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    elif i == 4:
        sky = 4; light = ((-200, 400, -300), (.5, .55, .8), (.08, .09, .14)); sd = light[0]
        o.append(ground((.2, .26, .18)))
        o.append(E((1.6, 0, 5.5), (1.6, 1.6, 1.6), None, (.85, .87, .9), mat=13)); o.append(BX((1.6, 1.25, 4.4), (.3, .35, .3), rotm(.4, 0, 0), (.1, .1, .12), mat=13))
        tc = (-.3, .95, 1.8); o.append(E(tc, (.09, .55, .09), rotm(-.9, .3, 0), (.85, .85, .9), mat=13))
        for k in range(3): o.append(BX((-.3 + .25 * math.cos(k * 2.1), .45, 1.8 + .25 * math.sin(k * 2.1)), (.015, .45, .015), None, (.3, .3, .32)))
        bc = stand(-.55, 1.0); o += blob(bc, s, face_cam(bc, (tc[0], tc[1] + 1.5, tc[2] + 3), (0, 1, 0)) if t < st[1] else face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.1 + d[0], 1.3 + d[1], -4.4); tgt = (.2, 1.2, 3.5)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .3
    elif i == 5:
        bigc = (1.2, .8, 8); o += rock(bigc, .9, rotm(t * .1, t * .15, 0), seed=5)
        hit = st[1] + .2; a = t * .5
        mc = (bigc[0] + 2.0 * math.cos(a) * (1 + .15 * ease(t, hit + .3, 2)), bigc[1], bigc[2] + 2.0 * math.sin(a)); o += rock(mc, .25, rotm(t, 0, 0), seed=6)
        if t < hit: o += satellite(lerp((-6, -1, 2), mc, clamp(t / hit)), .2, rotm(0, -.4, 0))
        fl = ease(t, hit, .15) * (1 - ease(t, hit + .4, 1.2))
        if fl > 0: o.append(E(mc, .5 + 1.2 * ease(t, hit, 1.2), None, (2.4, 2.0, 1.4), emit=3 * fl, fade=.7 * fl))
        bc = (-.7, .15 + .06 * math.sin(t), 1.0); cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .4, 6)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.3 * fl)
        B.FOCUS['d'] = 7; B.FOCUS['k'] = .15
    elif i == 6:
        o.append(E((2.0, -.3, 9), 3.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        bc = (-.8, .5 + .08 * math.sin(t * 1.2), .5); cam = (0 + d[0], .8 + d[1], -5); tgt = (0, .5, 5)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        dp = (.15, .2 + .06 * math.sin(t * 1.5 + 1), .2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF AN", "ASTEROID HIT?")
        ttext(cr, "THE DINO KILLER", W / 2, 260, 100, RD, t, st[1] + .2)
    elif i == 1:
        w = int(lerp(0, 10, ease(t, .4, 1.5))); v = int(lerp(0, 20, ease(t, 1.2, 1.5)))
        ttext(cr, f"{w} KM WIDE", W / 2, 230, 110, Y, t, .4, st[1] - .1)
        ttext(cr, f"{v} KM PER SECOND", W / 2, 345, 84, WH, t, 1.2, st[1] - .1)
        ttext(cr, "66 MILLION", W / 2, 230, 110, Y, t, st[1] + .2)
        ttext(cr, "YEARS AGO", W / 2, 345, 100, WH, t, st[1] + .5)
    elif i == 2:
        ttext(cr, "RED-HOT RAIN", W / 2, 240, 120, RD, t, .5, st[1] - .1)
        ttext(cr, "FORESTS ON FIRE", W / 2, 240, 104, Y, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "SUNLIGHT: BLOCKED", W / 2, 230, 90, WH, t, .4, st[1] - .1)
        ttext(cr, "COLD + DARK", W / 2, 345, 110, CY, t, 1.6, st[1] - .1)
        ttext(cr, "BYE, DINOS", W / 2, 260, 120, RD, t, st[1] + .2)
    elif i == 4:
        n = int(lerp(0, 30000, ease(t, st[1] + .2, 2.5)))
        ttext(cr, "BIG ONES: VERY RARE", W / 2, 240, 86, Y, t, .4, st[1] - .1)
        ttext(cr, f"TRACKED: {n:,}+", W / 2, 240, 110, CY, t, st[1] + .1)
    elif i == 5:
        ttext(cr, "NASA DART, 2022", W / 2, 230, 100, Y, t, .4)
        ttext(cr, "ORBIT: CHANGED", W / 2, 345, 100, CY, t, st[1] - .2)
        ttext(cr, "COSMIC BUMPER CARS", W / 2, 460, 72, WH, t, st[1] + 1.0)
    elif i == 6:
        ttext(cr, "WORRY? NAH.", W / 2, 260, 120, Y, t, .5, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EVERY", "VOLCANO ERUPTED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
