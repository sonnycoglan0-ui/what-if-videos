import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
COF = (.25, .13, .06)
def bush(o, c, sz=1., seed=1, n=10):
    rr = np.random.default_rng(seed)
    o.append(BX((c[0], c[1] + .4 * sz, c[2]), (.05 * sz, .4 * sz, .05 * sz), None, (.38, .26, .16), mat=4))
    for k in range(6): o.append(E((c[0] + rr.uniform(-.5, .5) * sz, c[1] + (.9 + rr.uniform(-.2, .3)) * sz, c[2] + rr.uniform(-.3, .3) * sz), rr.uniform(.3, .45) * sz, None, (.12, .4, .14), mat=4))
    for k in range(n):
        a = rr.uniform(0, 6.3); o.append(E((c[0] + .55 * sz * math.cos(a), c[1] + (.85 + rr.uniform(-.25, .3)) * sz, c[2] - .3 * sz - .1 * abs(math.sin(a)) * sz), .06 * sz, None, (.8, .08, .1), mat=13))
def bean(c, sz, R): return [E(c, (.12 * sz, .08 * sz, .16 * sz), R, COF, mat=13), E(part(c, R, (0, .075 * sz, 0)), (.015 * sz, .01 * sz, .14 * sz), R, (.12, .06, .03))]
def bug(o, c, sz, R, t, dead=0.):
    R = R @ rotm(0, 0, math.pi * dead)
    o.append(E(c, (.16 * sz, .09 * sz, .22 * sz), R, (.1, .25, .12), mat=13)); o.append(E(part(c, R, (0, .01 * sz, -.24 * sz)), .08 * sz, R, (.05, .05, .05), mat=13))
    for k in (-1, 0, 1):
        for ex in (-1, 1):
            wig = .3 * math.sin(t * (20 if dead else 12) + k + ex)
            o.append(E(part(c, R, (ex * .2 * sz, -.05 * sz, k * .12 * sz)), (.12 * sz, .012 * sz, .012 * sz), R @ rotm(0, wig, ex * -.5), (.05, .05, .05)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.3, 4)
    if i in (0, 6):
        kitchen(o); o += kettle((1.0, .95, 2.9), .9, t)
        if i == 0:
            o += mug((.45, .95, 2.5), 1.2, steam=0)
            bc, R = hero(o, -.2, 2.3, cam, y0=.95, squint=.75, smile=False)
        else:
            o += mug((.42, .95, 2.5), 1.2, steam=1, t=t)
            k = ease(t, .4, .6); bc = (-.2, .95 + s * .93 - .3 * s * k, 2.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-1.1 * k, 0, .2 * k)
            o += blob(bc, s, R, astro=False, squint=.95 * k, smile=False)
            for kz in range(3): ph = (t * .5 + kz / 3) % 1; o.append(E((.15 + .3 * ph, 1.9 + .6 * ph, 2.3), .05 + .06 * ph, None, (.6, .8, 1.2), emit=1, fade=.7 * (1 - ph) + .05))
            duck7(o, .75, 2.4, cam, y0=.95)
        cam = (.2 + d[0], 1.9 + d[1], -2.6); tgt = (0, 1.6, 4)
    elif i == 1:
        kitchen(o); n = int(4 + 26 * ease(t, .2, 3.0))
        for k in range(n): o += mug((-1.5 + .42 * (k % 8), .95 + .34 * (k // 8), 3.1 + .02 * (k % 3)), .9, col=[(.85, .2, .25), (.2, .45, .8), (.95, .85, .3), (.9, .9, .9)][k % 4])
        bc, R = hero(o, -.25, 2.1, cam, y0=.95, squint=-.3); cam = (.2 + d[0], 1.9 + d[1], -2.6); tgt = (0, 1.7, 4)
    elif i == 2:
        grass(o, (.25, .42, .18)); hills(o); sky = 3
        for k, x in enumerate((-2.2, 1.7, 3.5)): bush(o, (x, 0, 6 + k), 1.6, seed=k + 1)
        cc = (.55, 1.0, 2.6); o.append(E(cc, .22, rotm(0, t * .5, 0), (.8, .08, .1), mat=13, fade=1 - .8 * ease(t, st[1], .8)))
        k = ease(t, st[1], .8)
        for ex in (-1, 1): o += bean((cc[0] + ex * .12 * k, cc[1], cc[2] - .05), 1.0, rotm(0, 0, ex * 1.57) @ rotm(0, t * .5, 0))
        hero(o, -.5, 2.4, cam, squint=-.3)
    elif i == 3:
        kitchen(o); bc, R = hero(o, -.2, 2.2, cam, y0=.95, squint=.7 * (1 - ease(t, st[1], .5)) - .3 * ease(t, st[1], .5), eyeglow=.0)
        for k in range(8):
            a = k * .8 + t * .6; ph = min(1, (t * .35 + k / 8) % 1.2); r = 1.6 - .9 * ph
            o.append(E((bc[0] + r * math.cos(a), bc[1] + .2 + .5 * math.sin(a), bc[2] + .2 * math.sin(a)), .07, None, (.45, .55, 1.2), emit=1.5))
        for k in range(6):
            a = k * 1.05 + t; o.append(E((bc[0] + .62 * math.cos(a), bc[1] + .2 + .45 * math.sin(a), bc[2] - .1), .06, None, COF, mat=13, fade=ease(t, .3, 1)))
        cam = (.2 + d[0], 1.9 + d[1], -2.6); tgt = (0, 1.6, 4)
    elif i == 4:
        light = ((-150, 300, -200), (2.8, 2.4, 1.9), (.2, .17, .14)); sky = 3.15; grass(o, (.5, .45, .25)); hills(o, (.5, .42, .25))
        sun7(o, (-4, 7, 30), 3.2, (1, .85, .5), 4); k = ease(t, .4, st[1] + 2)
        for j, x in enumerate((-2.4, -.9, 1.6, 3.0)): bush(o, (x, 0, 7 + j % 2), 1.5 * (1 - .6 * k) if j % 2 else 1.5, seed=j + 4)
        thermo(o, (1.1, .3, 3.0), .8 + 1.0 * k); hero(o, -.5, 2.4, cam, red=.3 * k, squint=.4)
        for j in range(3): ph = (t * .7 + j / 3) % 1; o.append(E((-.2 + .1 * j, 1.0 - .5 * ph, 2.1), (.03, .05, .03), None, (.7, .9, 1), mat=3, fade=.6))
    else:
        kitchen(o); o += bean((.3, 1.03, 2.5), 2.2, rotm(0, .5, 0))
        dead = ease(t, st[1] - .6, .4); x = lerp(1.3, .75, ease(t, .3, 1.5)); bug(o, (x, 1.05 + .05 * dead, 2.5), 1.0, rotm(0, -1.57, 0), t, dead)
        hero(o, -.35, 2.3, cam, y0=.95, squint=-.4 * dead); cam = (.2 + d[0], 1.9 + d[1], -2.6); tgt = (0, 1.5, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("NEWCASTLE: ASLEEP", 90), ("SLEEPY MORNINGS.", "GRUMPY PEOPLE."))
    if i == 1: two(cr, t, "2 BILLION+", "CUPS A DAY", sa=130)
    elif i == 2: two(cr, t, "BEANS ARE SEEDS", "OF A CHERRY", cb=RD)
    elif i == 3: two(cr, t, "CAFFEINE BLOCKS", "ADENOSINE", cb=CY)
    elif i == 4: two(cr, t, "COFFEE LAND", "HALVED BY 2050?", cb=RD)
    elif i == 5: two(cr, t, "CAFFEINE =", "NATURAL BUG KILLER", sb=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
