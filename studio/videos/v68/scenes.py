import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.4 + d[1], -3.4); tgt = (0, 1.3, 4)
    B.PROJ = {}
    if i in (0, 1, 6): cam = (.2 + d[0], 2.0 + d[1], -6.2); tgt = (0, 1.5, 4)
    if i in (0, 6):
        street_set(o); lift = ease(t, .5, 1.2)
        bc = stand(-.1, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * lift)
        o += car((-.1 - .05, (bc[1] + s * .93) * lift + 0 * (1 - lift), 2.6), .15 + .05 * math.sin(t * 2) * lift, (.85, .2, .2)) if lift > .01 else car((1.6, 0, 2.6), .15, (.85, .2, .2))
        if i == 6 and lift > .9: dp = (-.1, bc[1] + s * .93 + 1.6, 2.6); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        street_set(o); sq = ease(t, 1.2, .5)
        bc = stand(-.1, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, stretch=1 - .45 * sq, squint=.7 * sq, smile=sq < .5)
        o += car((-.15, (bc[1] + s * .93) * (1 - .45 * sq) + .05, 2.6), .15, (.2, .4, .8))
    elif i == 2:
        o.append(ground((.3, .5, .2))); a = t * .3
        ac = (lerp(-.8, .6, ease(t, .2, 6)), .18, 2.4); o += ant(ac, .25, rotm(0, 0, 0), t, 1.)
        o.append(E((ac[0] - .05, .72, ac[2]), (.5, .05, .32), rotm(0, 0, .15 + .05 * math.sin(t * 6)), (.3, .65, .2), mat=4))
        bc = stand(-.7, 3.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.3)
        cam = (.2 + d[0], 1.0 + d[1], -1.8); tgt = (0, .5, 3)
    elif i == 3:
        o.append(BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4)); o.append(BX((0, 1.6, 6), (6, 1.6, .1), None, (.85, .8, .7), mat=4))
        o.append(BX((.2, .5, 3.3), (1.2, .04, .6), None, (.6, .42, .25), mat=4)); o.append(BX((.2, .25, 3.3), (1.1, .25, .55), None, (.5, .35, .2), mat=4))
        n = int(lerp(1, 9, ease(t, .3, 4)))
        for k in range(n): tray_of_chips(o, (-.5 + .45 * (k % 4), .55 + .1 * (k // 4), 3.1 + .25 * ((k // 2) % 2)))
        bc = stand(-.55, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
        cam = (.1 + d[0], 1.6 + d[1], -1.6); tgt = (0, .7, 3.3)
    elif i == 4:
        street_set(o); mv = ((t * .35) % 1)
        bc = stand(lerp(-.9, 1.0, mv), 1.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        top = bc[1] + s * .93
        o += [BX((bc[0], top + .3, bc[2]), (.6, .25, .3), None, (.3, .4, .7), mat=4), BX((bc[0], top + .75, bc[2]), (.3, .45, .3), None, (.95, .95, .97), mat=13)]
        for k, x in enumerate((-.75, .75)): mc = stand(x, 2.9); o += blob(mc, s * .8, face_cam(mc, cam, (0, 1, 0)), col=[(.45, .6, 1), (1, .75, .3)][k], astro=False)
        B.PROJ = {"m0": project(cam, tgt, fov, (-.75, 1.25, 2.9)), "m1": project(cam, tgt, fov, (.75, 1.25, 2.9))}
    else:
        o.append(ground((.3, .5, .2))); o += tree_r((2.5, 0, 9), 1.3, seed=2)
        ch = .5 + .5 * math.sin(t * 9)
        bc = stand(-.2, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, stretch=1 - .06 * ch, squint=.3 * ch)
        bite = ease(t, 1.2, .3); ac = part(bc, R, (.0, -.25 * s, -1.05 * s))
        o.append(E(ac, (.17 * (1 - .4 * bite), .17, .17), None, (.85, .15, .15), mat=13)); o.append(BX((ac[0], ac[1] + .2, ac[2]), (.01, .05, .01), None, (.3, .2, .1)))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU HAD", "SUPER STRENGTH?")
        ttext(cr, "LIFT A CAR. EASY.", W / 2, 260, 100, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "STRONG MUSCLES", W / 2, 230, 104, WH, t, .4); ttext(cr, "WEAK BONES = OUCH", W / 2, 345, 92, RD, t, 1.4)
    elif i == 2:
        ttext(cr, "ANTS CARRY MANY", W / 2, 230, 100, WH, t, .4); ttext(cr, "TIMES THEIR WEIGHT", W / 2, 345, 90, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "FUEL REQUIRED:", W / 2, 230, 110, WH, t, .4); ttext(cr, "FAMILY-SIZE CHIPS", W / 2, 345, 90, Y, t, 1.2)
    elif i == 4:
        ttext(cr, "MOVING HOUSE:", W / 2, 230, 110, WH, t, .4); ttext(cr, "5 MINUTES", W / 2, 345, 120, Y, t, 1.0)
        for k, txt in ((0, "MY PIANO?"), (1, "MY SOFA?")):
            if f"m{k}" in B.PROJ and t > 2: x, y = B.PROJ[f"m{k}"]; ttext(cr, txt, x, y, 46, WH, t, 2.0 + .4 * k)
    elif i == 5:
        ttext(cr, "JAW MUSCLE:", W / 2, 230, 116, WH, t, .4); ttext(cr, "STRONG FOR ITS SIZE", W / 2, 345, 86, Y, t, 1.0)
    else:
        ttext(cr, "HANDY. HUNGRY.", W / 2, 240, 104, Y, t, .4, st[1] - .1); ttext(cr, "FAVOURS FOREVER", W / 2, 355, 100, WH, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "ON A COMET?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
