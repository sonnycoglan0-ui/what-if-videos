import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 3.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 1, 2, 5):
        earth(o, (0, -60, 40), 58.5, t)
        if i == 0: capsule(o, (.8, .8, 3.6), 1.0, ease(t, .5, 1)); balloon(o, (.8, 3.6, 6), 1.6); bc, R = hero(o, -.4, 2.3, cam, astro=True, y0=.25)
        if i == 1:
            for k, (y, col) in enumerate(((3.0, (1, .4, .4)), (1.4, (1, .85, .3)))): o.append(BX((0, y, 6), (4, .015, .015), None, col, emit=2 * ease(t, .4 + k * (st[1] - .4), .5)))
            bc = (-.6, .6, 2.2); floater(o, bc, cam, sc=.8); tgt = (0, 1.6, 6)
        if i == 2: bc = (-.1, .85, 1.6); floater(o, bc, cam, squint=-.2); o.append(E((bc[0], bc[1] - .45, bc[2] + .2), (.42, .25, .38), None, (.92, .93, .95), mat=4))
        if i == 5: bc = (-.6, .5 + .05 * math.sin(t), 2.2); floater(o, bc, cam, shades=True); cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, .3, 6)
    elif i == 3:
        sky = 3.2; earth(o, (0, -60, 40), 58.5 - 1.5 * t, t); stream(o, t, (0, -3, 3), (0, 6, 3), n=60, col=(1, 1, 1), r=.02, sp=2.5, spread=1.4)
        bc = (-.1, .9, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.3, 0, .1 * math.sin(t * 9)); o += blob(bc, s, R, astro=True, squint=.6, stretch=.92); o.append(helmet(bc, s))
        o.append(ring((bc[0], bc[1] - .6, bc[2]), .9, .9, rotm(0, 0, 0), (.85, .95, 1), fade=.4, emit=.8))
    elif i == 4:
        sky = 3; light = DAY; o.append(E((0, -60, 40), 58.5, None, (.3, .5, .25), mat=8)); hills(o)
        k = ease(t, .8, 1.2); bc = (-.1, 1.3 - .2 * k, 2.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=-.3 * k); o.append(helmet(bc, s))
        if k > .02: parachute(o, (bc[0], bc[1] + .4, bc[2] + .2), .6 * k + .01)
        tgt = (0, 1.6, 4)
    else:
        sky = 3; light = DAY; grass(o); trees(o, 4, 12); parachute(o, (1.6, -1.3, 4.5), .9, (1, .4, .2))
        hero(o, -.4, 2.3, cam, astro=True); duck7(o, .5, 2.2, cam, helm=True)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("DON'T LOOK DOWN", 96), ("FAST. FREEZING.", "BEST VIEW GOING."))
    if i == 1: two(cr, t, "SPACE: ~100 KM", "RECORDS: ~40 KM", ca=(1, .5, .5), tb=st[1])
    elif i == 2: two(cr, t, "FULL", "PRESSURE SUIT", cb=CY)
    elif i == 3: two(cr, t, "FASTER THAN", "SOUND", cb=RD, sb=140)
    elif i == 4: two(cr, t, "THICKER AIR", "SLOWS YOU DOWN")
    elif i == 5: two(cr, t, "YOU CAN SEE", "EARTH'S CURVE", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
