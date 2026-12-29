import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def gravel(o, seed=3):
    rr = np.random.default_rng(seed)
    for k in range(40):
        x, z = rr.uniform(-5, 5), rr.uniform(2.6, 14); r = rr.uniform(.05, .25)
        if abs(x) < 1.2 and z < 3.2: continue
        o.append(E((x, r * .3, z), (r, r * .6, r * .8), rotm(0, k, 0), (.55, .45, .38), mat=4))
def coat(o, bc, R): o.append(E(part(bc, R, (0, -.35 * s, 0)), (1.05 * s, .55 * s, 1.05 * s), R, (.25, .3, .55), mat=4)); o.append(E(part(bc, R, (0, -.05 * s, 0)), (1.0 * s, .14 * s, 1.0 * s), R, (.85, .2, .2)))
def bag(o, c): o.append(BX(c, (.15, .18, .08), None, (.95, .95, .9))); o.append(E((c[0], c[1] + .2, c[2]), (.08, .06, .01), None, (.95, .95, .9)))
HOTL = ((-150, 300, -200), (2.6, 2.3, 1.9), (.18, .16, .14))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = HOTL; sky = 3.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 1, 6):
        sandy(o); dune(o, (-5, 0, 16), 7, 3.5); dune(o, (5, 0, 22), 8, 4); sunball(o, (-6, 9, 40), 1.4, 7)
        bc, R = hero(o, -.35, 2.3, cam, shades=True, red=.2)
        if i == 0:
            for k in range(3): ph = (t * .7 + k / 3) % 1; o.append(E(part(bc, R, (.3 - .25 * k, .2 - .4 * ph, -.4)), .04, None, (.6, .85, 1), mat=3))
        if i == 1: sandcastle(o, (.7, 0, 2.8), .7)
        if i == 6: duck7(o, .5, 2.2, cam, shades=True)
    elif i == 2:
        sandy(o, (.62, .52, .42)); gravel(o); sunball(o, (-6, 9, 40), 1.4, 7); hero(o, -.3, 2.3, cam, squint=-.3)
    elif i == 3:
        sky = 4; light = NIGHT; sandy(o, (.5, .45, .45)); dune(o, (-5, 0, 16), 7, 3.5)
        bc, R = hero(o, -.25, 2.3, cam, squint=.5, smile=False); coat(o, bc, R); o.append(E((4, 6, 40), 1.0, None, (.9, .92, 1), mat=17))
    elif i == 4:
        sandy(o); o.append(E((1, -6, 14), (9, 11, 6), rotm(0, .3, 0), (.9, .68, .42), mat=8))
        k = ease(t, .4, 5); bc = (lerp(-1.5, -.2, k), .54 + lerp(0, 1.6, k), lerp(3.5, 5.2, k)); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.4, 0, 0); o += blob(bc, s * .8, R, astro=False, squint=.5, red=.3)
        bag(o, (bc[0] + .45, bc[1] - .1, bc[2] - .1)); cam = (.2 + d[0], 1.5 + d[1], -3.0); tgt = (0, 1.8, 5)
    else:
        sky = 3; light = DAY; grass(o, (.32, .52, .2)); o.append(BX((0, .01, 7), (30, .01, 2.5), None, (.08, .25, .35), mat=16))
        o += hippo((1.2, .45, 6.2), .7, rotm(0, 2.6, 0)); trees(o, 5, 12); hero(o, -.5, 2.4, cam, squint=-.4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]
HOTL = ((-150, 300, -200), (2.6, 2.3, 1.9), (.18, .16, .14))

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SUN CREAM. LOADS.", 90), ("HOT. DRY.", "SAND EVERYWHERE"))
    if i == 1: two(cr, t, "ABOUT THE SIZE", "OF THE USA")
    elif i == 2: two(cr, t, "ONLY ~1/4 DUNES", "MOSTLY GRAVEL", cb=CY)
    elif i == 3: two(cr, t, "DAY: 40°C+", "NIGHT: NEAR 0°C", ca=(1, .6, .3), cb=CY)
    elif i == 4: two(cr, t, "DUNES OVER", "100 METRES")
    elif i == 5: two(cr, t, "6,000 YEARS AGO:", "GREEN + HIPPOS", cb=(.5, 1, .5))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
