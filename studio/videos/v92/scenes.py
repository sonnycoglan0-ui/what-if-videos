import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def tank_(o, bc, R): o.append(E(part(bc, R, (0, .05, .55)), (.17, .4, .17), R, (.85, .85, .9), mat=13)); o.append(E(part(bc, R, (0, -.12, -.42)), (.12, .1, .08), R, (.3, .3, .35), mat=13))
def tent(o, c, col=(1, .5, .1)): o.append(BX((c[0], c[1] + .3, c[2]), (.42, .42, .6), rotm(0, 0, .785), col, mat=4))
def shell(o, c, sz):
    for k in range(26): a = k * .45; r = .03 + .012 * k; o.append(E((c[0] + r * math.cos(a) * sz, c[1] + r * math.sin(a) * sz, c[2]), (.05 + .006 * k) * sz, None, (.85, .78, .62), mat=4))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], .95 + d[1], -3.0); tgt = (0, 1.3, 5)
    snowy(o)
    if i != 5: mountain(o, (2.5, 0, 42), 10, snow=.4, seed=3, n=3, col=(.3, .28, .3))
    if i in (0, 6):
        bc, R = hero(o, -.35, 2.3, cam, squint=-.2); o += goggles(bc, s, R)
        if i == 6: mountain_flag(o, (.4, .12, 2.6), .8); duck7(o, .9, 2.4, cam)
    elif i == 1:
        for k in range(12): o.append(BX((-1.4, .3 + .45 * k, 4.5), (.25 if k % 2 else .15, .02, .02), None, (1, .85, .3), emit=1.5 * ease(t, .2 + .15 * k, .3)))
        o.append(BX((-1.4, 2.8, 4.5), (.02, 2.6, .02), None, (1, 1, 1), emit=.5)); hero(o, -.2, 2.3, cam, squint=-.3)
    elif i == 2:
        bc, R = hero(o, -.3, 2.3, cam, smile=False, squint=.4); tank_(o, bc, R)
    elif i == 3:
        snowfall(o, t, 80); bc, R = hero(o, -.3, 2.3, cam, col=(.65, .7, 1), squint=.7, smile=False, tilt=0)
        o.append(E(part(bc, R, (0, -.12 * s, -1.0 * s)), (.04, .12, .04), R @ rotm(0, 0, 0), (.85, .95, 1), mat=3))
    elif i == 4:
        for k in range(5): tent(o, (-2 + 1.1 * k, 0, 6 + (k % 2)), [(1, .5, .1), (.9, .2, .2), (.2, .5, .9), (1, .85, .2), (.3, .7, .3)][k])
        hero(o, -.4, 2.5, cam, squint=.3); o.append(BX((.7, .7, 2.6), (.3, .35, .02), None, (.95, .95, .95))); o.append(BX((.7, .98, 2.58), (.3, .07, .01), None, (.85, .2, .2)))
    else:
        sky = 3.2; o.append(E((0, -1.6, 4.5), (2.2, 2.2, 1.6), None, (.55, .52, .5), mat=4)); shell(o, (.2, .55, 3.0), 3.2)
        bc, R = hero(o, -1.0, 2.6, cam, squint=-.3, y0=.25); o += goggles(bc, s, R); cam = (.2 + d[0], 1.4 + d[1], -2.2); tgt = (0, .9, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("LET'S HAVE IT", 96), ("COLD. BREATHLESS.", "LONG WALK HOME."))
    if i == 1: two(cr, t, "~8,849 METRES", "≈ 440 ANGELS", tb=st[1]); tt(cr, "OF THE NORTH", W / 2, 455, 90, CY, t, st[1] + .3)
    elif i == 2: two(cr, t, "EACH BREATH:", "~1/3 THE OXYGEN", sb=100, cb=CY)
    elif i == 3: two(cr, t, "-20°C", "TO -30°C", ca=CY, cb=CY, sa=140, sb=120)
    elif i == 4: two(cr, t, "WEEKS GETTING", "USED TO THIN AIR")
    elif i == 5: two(cr, t, "SUMMIT ROCK WAS", "ONCE SEA FLOOR", sa=100, cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
