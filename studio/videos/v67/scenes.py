import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def flake(o, c, r, t, kind=0, R0=None):
    R = (R0 if R0 is not None else np.eye(3)) @ rotm(0, 0, t * .3)
    for k in range(6):
        a = k * math.pi / 3; Ra = R @ rotm(0, 0, a)
        o.append(BX(part(c, Ra, (r * .5, 0, 0)), (r * .5, r * .05, r * .03), Ra, (.85, .93, 1), mat=3, fade=.85))
        for j, f in enumerate((.45, .75) if kind == 0 else ((.6,) if kind == 1 else (.3, .55, .8))):
            for sg in (-1, 1):
                Rb = Ra @ rotm(0, 0, sg * (.9 if kind != 2 else .6)); L_ = r * (.25 if kind == 0 else .35 if kind == 1 else .15)
                o.append(BX(part(c, Ra, (r * f, 0, 0)) if False else tuple(np.array(part(c, Ra, (r * f, 0, 0))) + Rb @ np.array((L_, 0, 0))), (L_, r * .035, r * .02), Rb, (.85, .93, 1), mat=3, fade=.85))
    o.append(E(c, (r * .14, r * .14, r * .04), R, (.9, .95, 1), mat=3))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i == 0:
        street_set(o, True); snowfall(o, t)
        bc = stand(-.3, 1.6, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
    elif i == 1:
        sky = 0; light = SPL; o.append(E((.3, .1, 7), 2.3, rotm(.5, -1.0 + t * .05, 0), (1, 1, 1), mat=1, aux=.15 + .7 * ease(t, .5, 4)))
        bc = (-.65, -.45 + .08 * math.sin(t), 1.5); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.4)
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
    elif i == 2:
        o.append(ground((.92, .94, .98), 1.0)); snowfall(o, t)
        for k, (x, z) in enumerate(((.6, 4.5), (-1.6, 6.5))):
            o += car((x, 0, z), .1, [(.8, .2, .2), (.2, .4, .8)][k]); o.append(E((x, .9, z), (2.4, .75, 1.2), None, (.95, .96, 1), mat=8, aux=1))
        bc = stand(-.35, 2.7, .05); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4, smile=False)
    elif i == 3:
        sky = 4; light = NIGHT; o.append(ground((.85, .88, .95), 1.0))
        o.append(E((.5, 0, 4.0), (1.3, 1.1, 1.3), None, (.95, .96, 1), mat=8, aux=1))
        for k in range(4): o.append(E((.5, .27 * (k + 1), 4.0), (1.3 * math.cos(.27 * (k + 1) / 1.1 * 1.4) + .01, .012, 1.3 * math.cos(.27 * (k + 1) / 1.1 * 1.4) + .01), None, (.75, .8, .9)))
        o.append(E((.5, .35, 2.95), (.38, .38, .12), None, (1, .7, .35), emit=2.5))
        bc = (.5, .1 + s * .6 * .93, 2.65); o += blob(bc, s * .6, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.1 + d[0], 1.1 + d[1], -2.2); tgt = (.3, .7, 4)
    elif i == 4:
        sky = 0; light = SPL; flake(o, (0, .9, 4), 1.4, t)
        bc = (-.75, -.3 + .06 * math.sin(t), 1.8); o += blob(bc, s, face_cam(bc, (0, .8, -3), (0, 1, 0)), astro=False, squint=-.3)
        cam = (0 + d[0], .8 + d[1], -3); tgt = (0, .6, 4)
    elif i == 5:
        sky = 0; light = SPL
        for k, (x, y) in enumerate(((-.7, 1.6), (.8, 1.1), (-.1, .1))): flake(o, (x, y, 5), .75, t + k, k)
        bc = (-.8, -.6 + .06 * math.sin(t), 1.8); o += blob(bc, s, face_cam(bc, (0, .8, -3), (0, 1, 0)), astro=False)
        cam = (0 + d[0], .8 + d[1], -3); tgt = (0, .6, 4)
    else:
        o.append(ground((.92, .94, .98), 1.0)); snowfall(o, t, 60)
        sl = ease(t, .3, 4); bc = (lerp(-2, .3, sl), .25 + s * .93, 1.9); o.append(BX((bc[0], .18, bc[2]), (.45, .04, .25), None, (.6, .15, .1), mat=4))
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6, smile=False, col=(.8, .6, .85))
        dp = (bc[0] - .42, .22 + .3 * .93 * .6, bc[2]); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF IT SNOWED", "EVERY DAY?")
        ttext(cr, "SNOW DAY. AGAIN.", W / 2, 260, 100, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "SNOW REFLECTS", W / 2, 230, 110, WH, t, .4); ttext(cr, "SUNLIGHT AWAY", W / 2, 345, 110, CY, t, 1.0)
    elif i == 2:
        ttext(cr, "ROADS:", W / 2, 230, 120, WH, t, .4); ttext(cr, "BLOCKED", W / 2, 345, 130, RD, t, 1.0)
    elif i == 3:
        ttext(cr, "SNOW IS MOSTLY AIR", W / 2, 230, 86, WH, t, .4); ttext(cr, "= COSY IGLOO", W / 2, 345, 110, Y, t, 1.2)
    elif i == 4:
        ttext(cr, "CLEAR ICE THAT", W / 2, 230, 110, WH, t, .4); ttext(cr, "LOOKS WHITE", W / 2, 345, 116, CY, t, 1.0)
    elif i == 5:
        ttext(cr, "NO TWO", W / 2, 230, 130, WH, t, .4); ttext(cr, "ALIKE", W / 2, 345, 130, CY, t, .8)
    else:
        ttext(cr, "BRILLIANT FOR A WEEK", W / 2, 240, 84, Y, t, .4, st[1] - .1); ttext(cr, "THEN MISERY", W / 2, 355, 110, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU HAD", "SUPER STRENGTH?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
