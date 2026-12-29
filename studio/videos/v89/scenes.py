import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def splash(o, c, t, ph):
    for r in range(2): q = (ph + r * .5) % 1; o.append(ring((c[0], .03, c[2]), .1 + .6 * q, .85, None, (.9, .95, 1), fade=.7 * (1 - q) + .01))
def flippers(o, bc):
    for k in (-1, 1): o.append(E((bc[0] + .18 * k, bc[1] - s * .9, bc[2] - .2), (.12, .03, .3), None, (1, .5, .1), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i != 5:
        sea(o, (.06, .2, .26)); o += arch_bridge(z0=28, span=30, rise=12); o.append(BX((0, .5, 45), (60, 1.5, 10), None, (.3, .42, .2), mat=8))
    if i in (0, 6):
        bob = abs(math.sin(t * 6)) * .1; bc = (-.3, .5 + bob, 2.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 6)); o += blob(bc, s, R, astro=False, squint=-.2)
        for k in range(2): splash(o, (bc[0] + .2 * (k - .5), 0, bc[2]), t, (t * 1.5 + k * .5) % 1)
        if i == 6: o += lizard((.8, .12, 2.6), .5, rotm(0, 2.6, 0), t); duck7(o, .3, 2.1, cam, y0=-.05)
    elif i == 1:
        lc = (lerp(-1.4, 1.4, (t * .14) % 1), .15, 3.0); o += lizard(lc, .7, rotm(0, 0, 0), t, run=1)
        for k in range(3): splash(o, (lc[0] - .5 * k, 0, lc[2]), t, (t * 2 + k * .33) % 1)
        cam = (.2 + d[0], .9 + d[1], -1.6); tgt = (0, .4, 3)
    elif i == 2:
        lc = (0, .15, 2.6); o += lizard(lc, .9, rotm(0, -.4, 0), t * .4, run=1)
        for k in range(4): splash(o, (-.3 + .25 * k, 0, 2.6 + .15 * (k % 2)), t, (t * .7 + k * .25) % 1)
        cam = (.6 + d[0], .7 + d[1], -.6); tgt = (0, .2, 2.6)
    elif i == 3:
        bc = (lerp(-2, 2, (t * .3) % 1), .5 + abs(math.sin(t * 14)) * .06, 2.6); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -.4); o += blob(bc, s, R, astro=False, squint=.6, stretch=.9)
        stream(o, t, (bc[0] + 3, .9, 2.6), (bc[0] + .5, .9, 2.6), n=24, col=(1, 1, 1), r=.02, sp=2, spread=.3)
        for k in range(3): splash(o, (bc[0] - .6 * k, 0, 2.6), t, (t * 3 + k * .3) % 1)
    elif i == 4:
        bc = (-.2, .5, 2.4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, red=.4, squint=.6, stretch=1 + .05 * math.sin(t * 6))
        lift = .25 + .2 * abs(math.sin(t * 2)); o.append(BX((bc[0], bc[1] + lift + .4, bc[2] - .3), (.7, .02, .02), None, (.5, .5, .55), mat=13))
        for k in (-1, 1): o.append(E((bc[0] + .7 * k, bc[1] + lift + .4, bc[2] - .3), (.06, .2, .2), None, (.1, .1, .1), mat=13))
    else:
        sky = 0; light = SPL; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.55, .55, .55), mat=17)); earth(o, (5, 6, 40), 2)
        o.append(E((0, .01, 4), (3, .02, 1.6), None, (.2, .4, .6), mat=16))
        bc = (lerp(-1.6, 1.6, (t * .25) % 1), .55 + .3 * abs(math.sin(t * 3)), 4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=-.3); o.append(helmet(bc, s)); flippers(o, bc)
        cam = (.2 + d[0], 1.6 + d[1], -2.0)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("THE TYNE = MY TRACK", 86), ("LIZARDS: YES", "US: NOPE"))
    if i == 1: two(cr, t, "THE BASILISK", "RUNS ON WATER", cb=(.5, 1, .5))
    elif i == 2: two(cr, t, "SLAP FAST", "MAKE AIR POCKETS", cb=CY)
    elif i == 3: two(cr, t, "YOU'D NEED", "100+ KM/H", cb=RD, sb=130)
    elif i == 4: two(cr, t, "LEGS 15×", "STRONGER")
    elif i == 5: two(cr, t, "MOON GRAVITY", "+ FLIPPERS = YES", cb=(.5, 1, .5))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
