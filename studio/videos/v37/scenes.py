import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
WHT = (.9, .9, .92)

def station(o, c, sc, R):
    o.append(BX(c, (3.0 * sc, .06 * sc, .06 * sc), R, (.7, .7, .72), mat=13))
    for x in (-2.4, -1.6, 1.6, 2.4):
        for z in (-1, 1): o.append(BX(part(c, R, (x * sc, 0, z * .9 * sc)), (.35 * sc, .01 * sc, .8 * sc), R, (.12, .18, .4), mat=13, emit=.05))
    for k, (x, ln) in enumerate(((-.6, .7), (.3, .6), (1.0, .5))): o.append(E(part(c, R, (x * sc, -.25 * sc, 0)), (.14 * sc, .14 * sc, ln * sc), R, WHT, mat=13))
    o.append(E(part(c, R, (.3 * sc, -.25 * sc, 0)), (.5 * sc, .13 * sc, .13 * sc), R, WHT, mat=13))
def module(o):
    o += [BX((0, -.05, 3), (2.0, .05, 4.5), None, WHT, mat=8), BX((0, 2.45, 3), (2.0, .05, 4.5), None, WHT, mat=8), BX((-2.05, 1.2, 3), (.05, 1.3, 4.5), None, WHT, mat=8), BX((2.05, 1.2, 3), (.05, 1.3, 4.5), None, WHT, mat=8)]
    o.append(BX((0, 1.2, 6.4), (1.6, 1.0, .05), None, (.8, .82, .86), mat=8))
    for k in range(5):
        o.append(BX((-1.95, 1.2, 1 + k * 1.1), (.02, .9, .45), None, (.75, .76, .78), mat=13)); o.append(BX((1.95, 1.2, 1 + k * 1.1), (.02, .9, .45), None, (.78, .78, .8), mat=13))
        o.append(BX((-1.93, 1.6, 1 + k * 1.1), (.01, .06, .2), None, (.2, .5, .9), emit=.6))
    o.append(BX((0, 2.38, 3), (1.2, .01, 2.8), None, (1.2, 1.2, 1.15), emit=.5))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .3, 5)
    if i in (0, 6):
        o.append(E((0, -9, 14), 8.5, rotm(.41, t * .02, 0), (1, 1, 1), mat=1))
        station(o, (.8, 1.0, 6), 1.0, rotm(.15, .4 + .02 * t, .1))
        bc = (-.7, .0 + .08 * math.sin(t * 1.3), 1.5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, .1 * math.sin(t)), astro=True)
        if i == 6: dp = (.15, -.3 + .06 * math.sin(t * 1.5 + 1), 1.2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
    elif i == 1:
        o.append(E((0, -.3, 8), 2.4, rotm(.41, t * .15, 0), (1, 1, 1), mat=1))
        a = t * .9; sp = (3.0 * math.cos(a), -.3 + .7 * math.sin(a) * .3, 8 + 3.0 * math.sin(a))
        station(o, sp, .12, rotm(0, -a, 0))
        for k in range(60):
            b = k / 60 * 2 * math.pi; o.append(E((3.0 * math.cos(b), -.3 + .21 * math.sin(b), 8 + 3.0 * math.sin(b)), .02, None, (.5, .8, 1.2), emit=1, fade=.5))
        light = ((300 * math.cos(t * .5), 100, -300), (2.3, 2.2, 2.0), (.03, .03, .04))
        bc = (-1.0, 1.4 + .06 * math.sin(t), 2.0); o += blob(bc, s * .8, face_cam(bc, cam, (0, 1, 0)), astro=True)
        cam = (0 + d[0], 1.2 + d[1], -4); tgt = (0, .2, 7)
    else:
        light = ((60, 60, -400), (1.3, 1.3, 1.3), (.6, .6, .63)); module(o)
        fl = .1 * math.sin(t * 1.3)
        cam = (.2 + d[0], 1.3 + d[1], -1.4); tgt = (0, 1.1, 3.2)
        if i == 2:
            rr = np.random.default_rng(5)
            for k in range(14): o.append(E((rr.uniform(-1, 1) + .1 * math.sin(t + k), 1.2 + rr.uniform(-.6, .6) + .08 * math.cos(t * .8 + k), rr.uniform(2.2, 3.6)), rr.uniform(.015, .04), None, (.85, .65, .35)))
            for k in range(3): o.append(E((.6 + .2 * math.sin(t + k), 1.5 + .1 * k, 2.6 + .2 * k), .06, None, (.6, .85, 1), mat=3, fade=.4))
            o.append(E((.55, 1.0 + fl, 2.5), (.22, .015, .22), rotm(t * .4, t * .3, .2), (.92, .8, .55), mat=4))
            bc = (-.35, 1.2 + fl, 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .3 * t)
        elif i == 3:
            o.append(BX((0, .12, 3.0), (.5, .1, .9), None, (.25, .25, .27), mat=13)); o.append(BX((0, .23, 3.0), (.42, .01, .8), None, (.08, .08, .08)))
            bc = (0, .24 + s * .93 + .05 * abs(math.sin(t * 7)), 3.0); R = face_cam(bc, cam, (0, 1, 0))
            for x in (-1, 1): o.append(BX((x * .38, .5, 3.0), (.015, .45, .015), rotm(0, 0, x * .3), (.2, .4, .8)))
            cam = (.2 + d[0], 1.5 + d[1], -.8); tgt = (0, .7, 3.0)
        elif i == 4:
            stc = 1 + .15 * ease(t, .8, 2)
            bc = (0, 1.1 + fl, 3.0); R = face_cam(bc, cam, (0, 1, 0)); o.append(BX((.62, 1.2, 3.2), (.03, .8, .01), None, (.95, .92, .8), mat=13))
            for k in range(9): o.append(BX((.6, .5 + k * .18, 3.19), (.05, .005, .005), None, (.1, .1, .1)))
            o += blob(bc, s, R, astro=False, stretch=stc); bc = None
        else:
            o.append(BX((.8, .7, 3.6), (.35, .55, .3), None, (.82, .82, .85), mat=13)); o.append(BX((.8, 1.0, 3.29), (.15, .1, .01), None, (.2, .8, .4), emit=.6))
            for k in range(3): o.append(E((.8 - .35 + k * .05, 1.3 + k * .2, 3.6), (.03, .25, .03), rotm(0, 0, 1.2), (.7, .7, .72), mat=13))
            o.append(E((.25, 1.0 + fl, 3.1), (.08, .1, .08), None, (.95, .95, .95), mat=13))
            bc = (-.35, 1.15 + fl, 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0)
        if bc is not None: o += blob(bc, s, R, astro=False, squint=.3 if i == 5 and t > st[1] else 0)
    B.FOCUS['d'] = 5; B.FOCUS['k'] = .2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "IN SPACE?")
        ttext(cr, "MOVING IN...", W / 2, 260, 110, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "1 ORBIT = 90 MIN", W / 2, 240, 100, Y, t, .4, st[1] - .1)
        n = int(lerp(0, 16, ease(t, st[1] + .2, 2))); ttext(cr, f"{n} SUNRISES A DAY", W / 2, 240, 96, CY, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "EVERYTHING FLOATS", W / 2, 240, 96, Y, t, .4, st[1] - .1)
        ttext(cr, "NO BREAD.", W / 2, 230, 110, RD, t, st[1] + .1); ttext(cr, "TORTILLAS ONLY", W / 2, 345, 96, Y, t, st[1] + .7)
    elif i == 3:
        ttext(cr, "MUSCLES + BONES", W / 2, 230, 96, WH, t, .4, st[1] - .1); ttext(cr, "GET WEAKER", W / 2, 345, 110, RD, t, 1.2, st[1] - .1)
        ttext(cr, "2 HRS EXERCISE", W / 2, 230, 104, Y, t, st[1] + .1); ttext(cr, "EVERY DAY", W / 2, 345, 100, WH, t, st[1] + .5)
    elif i == 4:
        cm = lerp(0, 5, ease(t, .8, 2)); ttext(cr, f"+{cm:.0f} CM TALLER", W / 2, 250, 120, Y, t, .5)
        ttext(cr, "(FOR A BIT)", W / 2, 375, 80, WH, t, st[1] + .2)
    elif i == 5:
        ttext(cr, "SWEAT + WEE", W / 2, 230, 110, Y, t, .4); ttext(cr, "= DRINKING WATER", W / 2, 345, 96, CY, t, 1.4)
        ttext(cr, "YESTERDAY'S COFFEE", W / 2, 460, 74, WH, t, st[1] + .2)
    else:
        ttext(cr, "MINT VIEW", W / 2, 240, 120, Y, t, .4, st[1] - .1); ttext(cr, "WEIRD TOILET", W / 2, 360, 104, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF SHARKS", "DISAPPEARED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
