import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SAT = (.85, .72, .5)
def saturn(o, c, r, t):
    gas(o, c, r, SAT, rotm(.35, t * .02, .12)); o.append(ring(c, r * 2.2, .62, rotm(.28, 0, .15), (.85, .78, .62), fade=.7))
def iceground(o, y=0., stripes=True):
    o.append(BX((0, y - .5, 0), (3000, .5, 3000), None, (.9, .94, 1.0), mat=8, aux=1))
    if stripes:
        for k in range(4): o.append(BX((-3 + 2.2 * k, y + .01, 9 + 1.5 * k), (.12, .02, 4), rotm(0, .5 + .1 * k, 0), (.35, .6, .9), emit=.15))
def jet(o, c, t, h=6., n=26, seed=1):
    rr = np.random.default_rng(seed)
    for k in range(n):
        ph = (rr.random() + t * .35) % 1; sp = .1 + .9 * ph
        o.append(E((c[0] + rr.uniform(-1, 1) * sp * .8, c[1] + h * ph, c[2] + rr.uniform(-1, 1) * sp * .5), .06 + .14 * ph, None, (.92, .97, 1), emit=.9, fade=.6 * (1 - ph) + .06))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.2, 4)
    if i in (0, 6):
        iceground(o); saturn(o, (2.8, 6.5, 45), 5, t)
        bc, R = hero(o, -.35, 2.4, cam, astro=True, squint=-.3)
        if i == 6: duck7(o, .5, 2.3, cam, helm=True); jet(o, (2.5, 0, 12), t, 7, seed=3)
    elif i == 1:
        earth(o, (1.9, 2.0, 12), 3.0, t); ec = (-.4, 2.2, 7); o.append(E(ec, .25, rotm(.2, t * .2, 0), (.95, .97, 1), mat=13))
        o.append(BX((-.4, 1.75, 7), (.26 * ease(t, .5, .8), .015, .015), None, (1, .85, .2), emit=1))
        bc = (-.5, .35, 2.2); floater(o, bc, cam, squint=-.2)
    elif i == 2:
        mc = (.7, 2.2, 8); o.append(E(mc, 1.5, rotm(0, t * .1, 0), (1, 1, 1), mat=13, emit=.9)); o.append(E(mc, 1.9, None, (.85, .95, 1), emit=.5, fade=.12))
        sun7(o, (-30, 20, 200), 2.5)
        bc = (-.5, .3, 2.2); floater(o, bc, cam, shades=t > st[1], squint=.8 if t < st[1] else 0)
    elif i == 3:
        sky = 7; light = ((-100, 300, -200), (.8, 1.1, 1.5), (.08, .14, .26))
        o.append(BX((0, 3.0, 5), (20, .6, 20), None, (.9, .95, 1), mat=4))
        for k in range(10): o.append(E((-3 + .7 * k, 2.35, 3 + (k % 4) * 1.5), (.25, .2, .25), None, (.85, .92, 1), mat=3, fade=.7))
        up = ease(t, st[1] - 1, .6) - ease(t, st[1] - .3, .4); bc = (-.3, 1.2 + .8 * up + .04 * math.sin(t * 2), 2.5)
        R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=.8 * (ease(t, st[1] - .4, .2) - ease(t, st[1] + .8, .3))); o.append(helmet(bc, s))
        for k in range(8): ph = (t * .4 + k / 8) % 1; o.append(E((bc[0] + .3 * math.sin(k), bc[1] + .5 + 1.2 * ph, bc[2] + .3), .03 + .02 * ph, None, (.8, .95, 1), mat=3, fade=.4))
        cam = (.2 + d[0], 1.6 + d[1], -3.0); tgt = (0, 1.5, 4)
    elif i == 4:
        iceground(o); saturn(o, (-3.5, 7.5, 50), 4.5, t)
        for k, x in enumerate((-1.5, .6, 2.6)): jet(o, (x, 0, 6 + 1.2 * k), t, 6, seed=k + 1)
        bc, R = hero(o, -.5, 2.4, cam, astro=True, squint=-.4)
    else:
        h = 5.0 * ease(t, .4, st[1] + 1.5); iceground(o, -h); saturn(o, (2.8, 6.5 - h * .1, 45), 5, t)
        bc = (-.2, .12 + s * .93, 2.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t * 1.5))
        o += blob(bc, s, R, astro=True, squint=-.5); o.append(helmet(bc, s))
        for k in range(5): o.append(E((-1 + .5 * k, -h + .05, 3 + .3 * k), (.15, .05, .12), None, (.8, .85, .9), mat=4))
        for k in range(10): o.append(E((-.2 + .15 * math.sin(k * 2), bc[1] - .6 - h * k / 10, 2.4), .06, None, (.9, .95, 1), fade=.5 * (1 - k / 10) * min(1, h)))
        tgt = (0, 1.2 - .1 * h, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SATURN'S SNOWBALL", 92), ("ICY. SHINY.", "MAYBE LIFE?"))
    if i == 1: two(cr, t, "ONLY ~500 KM", "WIDE", sb=140)
    elif i == 2: two(cr, t, "ONE OF THE", "SHINIEST THINGS", cb=CY)
    elif i == 3: two(cr, t, "A SALTY OCEAN", "UNDER THE ICE", cb=CY)
    elif i == 4: two(cr, t, "GEYSERS SHOOT", "WATER INTO SPACE", sb=100)
    elif i == 5: two(cr, t, "ONE JUMP:", "~40 METRES UP", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
