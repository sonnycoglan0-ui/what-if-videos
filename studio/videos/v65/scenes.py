import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
MOONL = ((-150, 250, -300), (1.1, 1.1, 1.25), (.12, .13, .2))

def coast(o, lvl=0.):
    o.append(BX((0, -.5, -20), (3000, .5, 22), None, (.75, .68, .5), mat=8))
    o.append(BX((0, -.5 + lvl, 30), (3000, .5, 28), None, (.03, .12, .18), mat=16))
def moon(o, c, r): o.append(E(c, r, rotm(.2, 2.6, 0), (1.15, 1.15, 1.1), mat=17))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = MOONL; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, 1.6, 8)
    if i in (0, 6):
        coast(o); moon(o, (1.2, 7.5, 40), 6.0)
        bc = stand(-.35, 2.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False, squint=-.3 * (i == 0))
        if i == 6: dp = stand(.5, 2.4, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(-.3, 0, 0))
    elif i == 1:
        coast(o); g = ease(t, 1.0, 2.5); moon(o, (1.0, 7, 40), 3.0 * (1 + g))
        bc = stand(-.35, 2.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0), astro=False, squint=-.4 * g)
    elif i == 2:
        lvl = .35 + .3 * math.sin(t * 1.1); coast(o, lvl); moon(o, (1.2, 7.5, 40), 6.0)
        bc = stand(-.35, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.3 + d[1], -3.0); tgt = (0, 1.0, 8)
    elif i == 3:
        lvl = .2 + .55 * ease(t, .5, 3); coast(o, lvl); moon(o, (1.2, 8, 45), 6.0)
        o.append(BX((0, .4, 3.2), (6, .4, .15), None, (.6, .58, .55), mat=4)); o += town(0, -4, n=8, seed=9, spread=6) if False else []
        for k in range(10): ph = (t * .8 + k * .13) % 1; o.append(E((-2.5 + .55 * k, .8 + .8 * math.sin(ph * math.pi) * ease(t, .8, 2), 3.3 - .4 * ph), .08 + .05 * ph, None, (.85, .92, 1), mat=3, fade=.7))
        bc = stand(-.3, 2.6, .02); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5, smile=False)
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.1, 8)
    elif i == 4:
        sky = 0; light = SPL; earth(o, (-1.2, .6, 9), 1.6, t)
        mx = lerp(1.6, 2.6, ease(t, .4, 4)); moon(o, (mx, 1.4, 9), .45)
        for k in range(14): o.append(E((-1.2 + (mx + 1.2) * k / 14, 1.0 + .4 * k / 14, 8.6), .02, None, (.8, .8, .9), emit=1.5))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    else:
        sky = 0; light = SPL; E0 = (.3, .8, 9); earth(o, E0, 1.3, t)
        a = t * .7; mc = (E0[0] + 3.0 * math.cos(a), E0[1], E0[2] + 3.0 * math.sin(a) * .5)
        o.append(E(mc, .5, rotm(0, -a, 0), (1.15, 1.15, 1.1), mat=17))
        fc = (mc[0] - .45 * math.cos(a), mc[1], mc[2] - .45 * math.sin(a) * .5); o.append(E(fc, .12, None, (1, .3, .3), emit=3))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THE MOON", "WAS CLOSER?")
        ttext(cr, "HALF THE DISTANCE", W / 2, 260, 92, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "TWICE AS WIDE", W / 2, 230, 116, Y, t, .4); ttext(cr, "IN THE SKY", W / 2, 345, 110, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "TIDES:", W / 2, 230, 120, WH, t, .4); ttext(cr, "~8× STRONGER", W / 2, 345, 116, CY, t, 1.0)
    elif i == 3:
        ttext(cr, "WHITLEY BAY", W / 2, 230, 116, Y, t, .4); ttext(cr, "NEEDS A BIGGER WALL", W / 2, 345, 84, WH, t, 1.2)
    elif i == 4:
        ttext(cr, "MOON DRIFTING AWAY", W / 2, 230, 88, WH, t, .4); ttext(cr, "~4 CM A YEAR", W / 2, 345, 110, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "SAME SIDE", W / 2, 230, 120, Y, t, .4); ttext(cr, "ALWAYS FACES US", W / 2, 345, 100, WH, t, 1.0)
    else:
        ttext(cr, "GORGEOUS VIEW", W / 2, 240, 104, Y, t, .4, st[1] - .1); ttext(cr, "SOGGY COAST", W / 2, 355, 110, CY, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF PLANTS", "COULD WALK?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
