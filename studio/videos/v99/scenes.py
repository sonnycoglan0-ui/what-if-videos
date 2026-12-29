import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def nuggets(o, c, n=30, seed=2, sp=1.):
    rr = np.random.default_rng(seed)
    for k in range(n): o.append(E((c[0] + rr.uniform(-1, 1) * sp, c[1] + rr.uniform(0, .25), c[2] + rr.uniform(-.6, .6) * sp), rr.uniform(.06, .14), rotm(k, k * 2, 0), (.95, .62, .12), mat=13))
def phone_open(o, c):
    o.append(BX(c, (.45, .8, .04), rotm(-.3, .2, 0), (.15, .15, .17), mat=13)); o.append(BX(part(c, rotm(-.3, .2, 0), (0, 0, -.05)), (.38, .7, .01), rotm(-.3, .2, 0), (.1, .4, .2)))
    for k in range(12): o.append(BX(part(c, rotm(-.3, .2, 0), ((k % 3 - 1) * .2, (k // 3 - 1.5) * .3, -.07)), (.04, .02, .01), rotm(-.3, .2, 0), (1, .75, .2), mat=13, emit=.3))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        grass(o); o += house_t(.6, 7, rot=0); o += house_t(-1.6, 7, rot=0, door=(.55, .1, .1)); o.append(BX((.0, .03, 3.8), (2.5, .03, 2.2), None, (.95, .62, .12), mat=13))
        if i == 0: hero(o, -.3, 2.3, cam, shades=True, y0=.18)
        else: nuggets(o, (.8, .05, 3.2), 25); hero(o, -.4, 2.3, cam, y0=.18, smile=False); duck7(o, .3, 2.1, cam, y0=.18)
    elif i == 1:
        grass(o)
        for k in range(5):
            x = -2.2 + 1.1 * k; o.append(BX((x, .03, 5), (.45, .03, 1.0), None, (.2, .5, .8), mat=16)); fill = 1 if k < 4 else .5
            o.append(BX((x, .1, 5 - 1.0 * (1 - fill)), (.42, .08, .95 * fill), None, (.95, .62, .12), mat=13))
        cam = (d[0], 3.2 + d[1], -2.0); tgt = (0, 0, 5.5)
    elif i == 2:
        sky = 0; light = LAB; lab_set(o); o += gold_bar((-.5, .2, 3.2), 1.5, rotm(0, .3, 0)); o.append(BX((.9, .15, 3.2), (.45, .12, .2), rotm(0, -.3, 0), (.45, .22, .1), mat=4))
        for k in range(8): o.append(E((.7 + .1 * k, .28, 3.0 + .03 * k), .05, None, (.55, .28, .12), mat=4))
        cam = (.2 + d[0], 1.1 + d[1], -.6); tgt = (0, .3, 3.2)
    elif i == 3:
        sky = 0; light = LAB; lab_set(o); bend = ease(t, .6, 1.5)
        o += spoon((.2, 1.2, 3.0), 1.2, rotm(0, 0, -.6 * bend), (.95, .62, .12)); hero(o, -.8, 2.4, cam, squint=.4 * bend)
    elif i == 4:
        sky = 0; light = LAB; lab_set(o); phone_open(o, (.3, 1.2, 3.4)); hero(o, -.9, 2.4, cam, squint=-.3)
    else:
        sky = 0; light = SPL; a = t * 2.0 + .5 * t * t; r = max(.15, 1.2 - .15 * t)
        for k in (0, 1): nstar(o, (.3 + r * math.cos(a + k * math.pi), 1.5, 7 + r * math.sin(a + k * math.pi)), .22, t, beams=False)
        rr = np.random.default_rng(1)
        for k in range(30): v = rr.normal(size=3); v /= np.linalg.norm(v); ph = (rr.random() + t * .4) % 1; o.append(E(tuple(np.array((.3, 1.5, 7)) + v * (.6 + 3 * ph)), .05, None, (1, .75, .2), emit=3 * (1 - ph)))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("GOLD DRIVEWAYS!", 96, Y), ("SHINY. SOFT.", "TOTALLY WORTHLESS."))
    if i == 1: two(cr, t, "ALL GOLD EVER MINED", "≈ 4.5 POOLS", sa=90)
    elif i == 2: two(cr, t, "RARE + NEVER RUSTS", "= VALUABLE", sa=96)
    elif i == 3: two(cr, t, "PURE GOLD", "IS SOFT")
    elif i == 4: two(cr, t, "A BIT OF GOLD", "IN YOUR PHONE")
    elif i == 5: two(cr, t, "GOLD FROM", "CRASHING DEAD STARS", sb=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
