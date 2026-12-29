import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def pyramid(o, c, h, col=(.85, .72, .48)):
    for k in range(8): w = h * (1 - k / 8); o.append(BX((c[0], c[1] + h * .55 * (k + .5) / 8, c[2]), (w, h * .55 / 16, w), rotm(0, .5, 0), col, mat=8))
def helix(o, c, t, h=2.4):
    for k in range(36):
        f = k / 35; a = f * 12 + t
        for ph, col in ((0, (.3, .8, 1.2)), (math.pi, (1, .4, .8))): o.append(E((c[0] + .35 * math.cos(a + ph), c[1] + h * f, c[2] + .35 * math.sin(a + ph)), .05, None, col, emit=2))
        if k % 3 == 0: o.append(E((c[0], c[1] + h * f, c[2]), (.35, .015, .015), rotm(0, -a, 0), (.9, .9, .9), emit=.6))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -3.2); tgt = (0, 1.4, 5)
    MR = rotm(0, 2.6, 0)
    if i in (0, 1, 6):
        snowy(o); hills(o, (.9, .92, .96))
        if i == 1: snowfall(o, t, 60)
        o += mammoth((.9 + .1 * math.sin(t * .5), 1.55, 6.5), .9, MR, t)
        bc, R = hero(o, -.6, 2.4, cam, squint=.4 * (i == 1))
        if i == 1: o.append(E(part(bc, R, (0, -.5 * s, 0)), (1.0 * s, .16 * s, 1.0 * s), R, (.8, .1, .12)))
        if i == 6: o += car((-2.6, 0, 7), rot=.2, col=(.2, .4, .85)); duck7(o, .2, 2.0, cam)
    elif i == 2:
        sky = 3; light = WARM; sandy(o); pyramid(o, (2, 0, 16), 5); pyramid(o, (-4, 0, 22), 4)
        o.append(E((-1.2, .02, 5), (1.8, .03, 1), None, (.2, .4, .7), mat=16)); o += mammoth((-1.2, 1.2, 6), .6, MR, t)
        hero(o, .5, 2.4, cam, squint=-.3)
    elif i == 3:
        sky = 0; light = LAB; lab_set(o); helix(o, (-1.1, .2, 4), t)
        ec = (.7, 1.2, 4.5); o += elephant(ec, .6, rotm(0, 2.4, 0), t); o.append(E((ec[0], ec[1] + .25, ec[2]), (.8, .55, .52), rotm(0, 2.4, 0), (.38, .22, .1), mat=4))
        cam = (.2 + d[0], 1.4 + d[1], -2.2); tgt = (0, 1.2, 4)
    elif i == 4:
        snowy(o); o += mammoth((.3, 1.55, 6.5), .9, rotm(0, 3.14, 0), t); o += car((2.2, 0, 7.5), rot=3.14, col=(.85, .85, .9))
        hero(o, -1.0, 2.6, cam, squint=.3)
    else:
        snowy(o); ic = (.4, 1.3, 5); o.append(ice_cube(ic, 1.3, rotm(.1, .3, 0))); o += mammoth(ic, .55, MR, 0)
        hero(o, -.9, 2.4, cam, squint=.5 * ease(t, st[1], .3), smile=t < st[1])
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("IN NORTHUMBERLAND", 86), ("HAIRY. HUGE.", "CAN'T PARK."))
    if i == 1: two(cr, t, "ICE AGE GIANTS", "TINY EARS, BIG FUR", sb=96)
    elif i == 2: two(cr, t, "LAST ONES: ~4,000", "YEARS AGO", tb=.9); tt(cr, "AFTER THE PYRAMIDS!", W / 2, 470, 84, CY, t, st[1])
    elif i == 3: two(cr, t, "USING DNA", "ELEPHANT + FUR", cb=CY)
    elif i == 4: two(cr, t, "TUSKS OVER", "4 METRES")
    elif i == 5: two(cr, t, "FROZEN SO WELL", "THE MEAT WAS RED", cb=RD)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
