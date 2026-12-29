import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
HON = (.85, .48, .05)
def wave_bumps(o, t, n=6):
    for k in range(n): x = -6 + 2.4 * k + (t * .3) % 2.4; o.append(E((x, -.05, 5 + (k % 2)), (1.2, .35 + .1 * math.sin(t * .5 + k), .9), None, HON, mat=13))
def pyramid(o, c, h, col=(.85, .72, .48)):
    for k in range(8): w = h * (1 - k / 8); o.append(BX((c[0], c[1] + h * .55 * (k + .5) / 8, c[2]), (w, h * .55 / 16, w), rotm(0, .5, 0), col, mat=8))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 2, 6):
        sandy(o); o.append(BX((0, -.15, 9), (3000, .2, 6), None, HON, mat=16))
        if i == 2:
            wave_bumps(o, t); bc = (-.2, .45 + .05 * math.sin(t * .5), 3.2); o.append(BX((bc[0], .1, bc[2]), (.6, .04, .18), rotm(0, .2, 0), (1, .3, .2), mat=13))
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6, smile=False); cam = (.2 + d[0], 1.4 + d[1], -1.4)
        else:
            bc, R = hero(o, -.35, 2.3, cam, squint=.4 * (i == 0))
            if i == 6:
                o += bee((.6 + .3 * math.sin(t), 1.5 + .2 * math.sin(t * 2), 2.8), .35, rotm(0, 2.8, 0), t); duck7(o, .5, 2.2, cam)
    elif i in (1, 4):
        kitchen(o, wall=(.9, .85, .7)); o += jar((.5, .95, 2.4), 1.0, HON); o += glass_water((-.2, .95, 2.5), 1.0, .8)
        if i == 4:
            for k in range(8): a = t * 2 + k * .8; o.append(E((.5 + .4 * math.cos(a), 1.3 + .3 * math.sin(a * 1.3), 2.2), .02, None, (1, .9, .5), emit=4))
        cam = (.1 + d[0], 1.7 + d[1], -.3); tgt = (.2, 1.25, 2.5)
    elif i == 3:
        o.append(BX((0, -.05, 4), (8, .05, 8), None, (.7, .75, .8), mat=13)); o.append(BX((0, .02, 3.5), (2.5, .05, 1.5), None, (.75, .55, .15), mat=16))
        bc = (lerp(-1.6, 1.4, (t * .15) % 1), .25, 3.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.5, 0, .2 * math.sin(t * 4)); o += blob(bc, s, R, astro=False, squint=.4, red=.2)
        cam = (.2 + d[0], 1.8 + d[1], -1.8); tgt = (0, .3, 3.4)
    else:
        sandy(o); pyramid(o, (1.5, 0, 14), 6); pyramid(o, (-4, 0, 20), 4.5); o += jar((.4, 0, 3.0), 1.2, HON)
        hero(o, -.7, 2.4, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("STICKY. VERY STICKY.", 88, Y), ("SLOW WAVES.", "HAPPY BEARS."))
    if i == 1: two(cr, t, "THOUSANDS OF TIMES", "THICKER THAN WATER", sa=90, sb=90)
    elif i == 2: two(cr, t, "SLOW, GLOOPY", "WAVES")
    elif i == 3: two(cr, t, "SYRUP SWIM TEST:", "SAME SPEED!", cb=CY)
    elif i == 4: two(cr, t, "BACTERIA CAN'T", "GROW IN HONEY")
    elif i == 5: two(cr, t, "ANCIENT HONEY", "IN EGYPTIAN TOMBS", sb=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
