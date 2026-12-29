import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
UVL = ((-100, 300, -200), (1.1, .8, 1.8), (.12, .06, .2))
def bars(o, c, t):
    cols = [(1, .2, .2), (1, .55, .1), (1, .95, .2), (.3, .9, .3), (.2, .5, 1), (.55, .25, 1), (.7, .4, 1)]
    for k, col in enumerate(cols): o.append(BX((c[0] - 1.8 + .6 * k, c[1], c[2]), (.28, 1.0, .05), None, col if k < 6 else (.08, .05, .12), emit=1.5 if k < 6 else .3 * (1 + math.sin(t * 3))))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    uv = (math.sin(t * 1.5) > 0) * 1.0 if i in (0, 6) else (1.0 if i == 2 and t > st[1] - .5 else 0)
    if i in (0, 2, 6):
        grass(o); trees(o, 4, 13)
        if uv: light = UVL
        for k in range(7): flower_uv(o, ((k - 3) * .5, 0, 3.4 + (k % 2) * .5), .5 + .1 * (k % 3), uv, [(1, .9, .2), (1, .5, .6), (1, 1, 1)][k % 3])
        if i == 2: o += bee((.0 + .3 * math.sin(t), 1.0 + .1 * math.sin(t * 3), 3.4), .35, rotm(0, 2.8, 0), t); cam = (.2 + d[0], 1.4 + d[1], 1.2); tgt = (0, .6, 3.6)
        else:
            bc, R = hero(o, -.5, 2.3, cam, shades=True, col=(.8, .5, 1) if uv else (1, .42, .6))
            if i == 6: duck7(o, .5, 2.2, cam, shades=True)
    elif i == 1:
        sky = 0; light = LAB; lab_set(o); bars(o, (.3, 1.6, 5), t); hero(o, -.9, 2.4, cam, squint=-.3)
    elif i == 3:
        sky = 3; grass(o); trees(o, 4, 13)
        for k in range(2):
            gc = (-.6 + 1.4 * k, 1.8 + .2 * math.sin(t + k), 4); o += gull(gc, .9, rotm(0, 2.8 - 3.14 * k, 0), math.sin(t * 6 + k) * .5)
            o.append(E((gc[0], gc[1] + .05, gc[2] - .05), (.25, .12, .12), None, (.6, .3, 1), emit=2 * ease(t, st[1], .5), fade=.6))
    elif i == 4:
        sky = 3.1; light = COLD; snowy(o); o += deer((.3, 0, 4), .55, rotm(0, -.4, 0), t); o += wolf((2.8, .55, 8), .7, rotm(0, 2.6, 0), t)
        o.append(E((2.8, .7, 8), 1.0, None, (.6, .3, 1), emit=1 * ease(t, st[1], .5), fade=.3)); hero(o, -1.0, 2.4, cam, squint=-.2)
    else:
        sky = 4; light = ((-100, 300, -200), (.3, .2, .5), (.04, .03, .08)); sandy(o, (.4, .35, .3)); g = ease(t, .5, .8)
        o += scorpion((.4, .1, 3.0), 1.0, rotm(0, 2.6, 0), t, glow=g); hero(o, -.8, 2.3, cam, squint=-.4 * g)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("SECRET COLOURS", 100, (.8, .6, 1)), ("SECRET PATTERNS.", "GLOWING SCORPIONS."))
    if i == 1: two(cr, t, "SHORTER WAVES", "THAN VIOLET", cb=(.8, .6, 1))
    elif i == 2: two(cr, t, "LANDING STRIPS", "FOR BEES", cb=(.8, .6, 1))
    elif i == 3: two(cr, t, "HIDDEN BIRD", "PATTERNS", cb=(.8, .6, 1))
    elif i == 4: two(cr, t, "REINDEER", "SEE UV", cb=(.8, .6, 1), sb=130)
    elif i == 5: two(cr, t, "SCORPIONS", "GLOW!", cb=(.4, 1, .8), sb=140)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
