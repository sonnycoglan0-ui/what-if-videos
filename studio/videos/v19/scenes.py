import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def stairs(o, x0=-.4, n=7):
    for k in range(n): o.append(BX((x0 + k * .45, .12 + k * .2, 2.0), (.23, .12 + k * .2, 1.0), None, (.65, .63, .6), mat=4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 1.9 + d[1], -6.5); tgt = (0, .8, 2)
    if i == 0:
        sky = 0; light = SPACEL; sd = light[0]
        g = ease(t, st[1] - .3, 1.6); r = lerp(2.0, 4.0, g)
        o.append(E((-4.2, 0, 0), 2.0, rotm(.41, t * .2, 0), (1, 1, 1), mat=1, fade=.35 + .65 * (1 - g)))
        o.append(E((1.0 + 2 * g, 0, 0), r, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        cam = (0 + d[0], 2 + d[1], -33); tgt = (1.0, 0, 0)
        B.PROJ["old"] = project(cam, tgt, fov, (-4.2, -2.4, 0)); B.PROJ["new"] = project(cam, tgt, fov, (1.0 + 2 * g, -r - .4, 0))
    elif i == 1:
        o.append(ground((.28, .42, .18))); stairs(o)
        u = clamp((t - 1) / 8); k = u * 6
        bc = (-.4 + k * .45, .24 + .4 * k * (.45 / .45) * .5 + s * .93 * .85, 1.6)
        bc = (-.4 + k * .45, .24 + k * .2 * 2 + s * .93 * .85, 1.6)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -.15)
        o += blob(bc, s, R, astro=False, stretch=.85, squint=.7, smile=False)
        mc = (bc[0] - .05, bc[1] + .72, bc[2] + .1); o += blob(mc, .36, face_cam(mc, cam, (0, 1, 0)), col=(.45, .9, .55), astro=False, smile=True)
        cam = (1.2 + d[0], 2.4 + d[1], -6.0); tgt = (1.0, 1.4, 2)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .4
    elif i == 2:
        o.append(ground((.3, .44, .2)))
        sq = ease(t, 1.5, 2.5)
        for k, x in enumerate((-9, -2, 6)):
            h = lerp(9, 4.5, sq) * (1 - .15 * k)
            o.append(E((x, 0, 30), (6, h, 5), None, (.42, .38, .34), mat=4)); o.append(E((x, h * .82, 30), (2.2 * (h / 9), h * .2, 1.9 * (h / 9)), None, (.95, .95, .97)))
        for k in range(5): o += tree_r((-5 + k * 2.5, 0, 13 + k % 2 * 2), lerp(1.0, .5, ease(t, st[1], 2)), seed=k)
        bc = stand(0, 4.0, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.4 + d[0], 2.0 + d[1], -6.5); tgt = (0, 2.6, 15)
        B.FOCUS['d'] = 7.5; B.FOCUS['k'] = .3
    elif i == 3:
        o.append(ground((.3, .44, .2)))
        lt = .8; u = max(0, t - lt)
        y = 3.2 * u - .6 * u * u if t > lt else 0; y = max(0, y)
        rc = (0, 1.2 + y, 4); o += [E(rc, (.35, 1.2, .35), None, (.95, .95, .97), mat=13), E((rc[0], rc[1] + 1.1, rc[2]), (.3, .45, .3), None, (.9, .15, .12), mat=13)] + [BX((rc[0] + .35 * math.cos(a), rc[1] - .9, rc[2] + .35 * math.sin(a)), (.18, .3, .02), rotm(0, -a, 0), (.9, .15, .12)) for a in (0, 2.09, 4.19)]
        if 0 < y:
            for k in range(8): o.append(E((0 + .1 * math.sin(k + t * 20), 1.2 + y - .9 - k * .25, 4), .3 - k * .03, None, (1.6, .8, .3), emit=1.8, fade=.7 if u < 3 else .25))
        bc = stand(-1.8, 3.5, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6 * (u > 3), smile=u < 3)
        cam = (.4 + d[0], 2.5 + d[1], -8); tgt = (0, 2.8, 4)
        B.FOCUS['d'] = 9; B.FOCUS['k'] = .3
    elif i == 4:
        o.append(E((0, -60, 30), 60, None, (.3, .46, .2), mat=8)); o.append(ground((.28, .44, .18), 2.0))
        bc = (0, .12 + s * .93, 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, math.pi, 0), astro=False)
        o.append(BX((-.9, .7, 1.2), (.06, .7, .06), None, (.55, .45, .35))); o.append(BX((-.6, 1.35, 1.2), (.35, .14, .03), None, (.95, .92, .8)))
        cam = (.4 + d[0], 1.6 + d[1], -4.5); tgt = (0, 1.3, 40)
        B.FOCUS['d'] = 5.2; B.FOCUS['k'] = .3
    elif i == 5:
        sky = 0; light = ((0, 0, 0), (1.9, 1.5, 1.2), (.02, .02, .03)); sd = (0, 1, 0)
        o.append(E((0, 0, 0), 1.3, None, (1.4, .6, .3), emit=1.3, mat=2))
        for k, (r, rad, col) in enumerate([(4, .7, (.5, .6, .8)), (6.5, 1.0, (.6, .45, .35)), (9, .8, (.35, .55, .5))]):
            a = t * (.3 / (k + 1)) + k * 2; o.append(E((r * math.cos(a), .3 * math.sin(a), r * math.sin(a)), rad, rotm(0, t, 0), col, mat=4))
        cam = (0 + d[0], 6 + d[1], -16); tgt = (0, 0, 0)
    elif i == 6:
        o.append(ground((.28, .42, .18)))
        o.append(BX((0, .45, 1.6), (1.1, .05, .35), None, (.55, .4, .25), mat=4)); o.append(BX((0, .22, 1.6), (.05, .22, .3), None, (.3, .3, .3)))
        bc = (-.3, .5 + s * .93, 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6, smile=t > st[1])
        for ez in (-1, 1): o.append(BX(part(bc, np.eye(3), (ez * .2, -.4, -.35)), (.1, .06, .06), None, (.95, .95, .92)))
        dp = (.6, .7, 1.6); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        B.FOCUS['d'] = 6.6; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH WAS", "TWICE AS BIG?")
        ox, oy = B.PROJ.get("old", (300, 1100)); nx, ny = B.PROJ.get("new", (700, 1100))
        ttext(cr, "NOW", ox, oy + 40, 50, WH, t, st[1]); ttext(cr, "x2", nx, ny + 40, 70, Y, t, st[1] + .6)
    elif i == 1:
        ttext(cr, "GRAVITY x2", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "WEIGHT x2", W / 2, 360, 100, WH, t, 1.5, st[1] - .1)
        ttext(cr, "STAIRS: NIGHTMARE", W / 2, 240, 96, RD, t, st[1] + .2)
    elif i == 2:
        ttext(cr, "MOUNTAINS: SQUASHED", W / 2, 240, 86, Y, t, .5, st[1] - .1)
        ttext(cr, "TREES: STUNTED", W / 2, 240, 100, CY, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "ESCAPE SPEED x2", W / 2, 240, 106, Y, t, .5, st[1] - .1)
        ttext(cr, "STUCK HERE.", W / 2, 260, 130, RD, t, st[1] + 1.0)
    elif i == 4:
        ttext(cr, "HORIZON:", W / 2, 240, 100, WH, t, .5); ttext(cr, "FURTHER AWAY", W / 2, 350, 100, Y, t, 1.3)
        ttext(cr, "~1.4x", W / 2, 470, 120, CY, t, 2.4)
    elif i == 5:
        ttext(cr, "SUPER-EARTHS", W / 2, 240, 120, Y, t, .5)
        ttext(cr, "(they're real)", W / 2, 350, 64, WH, t, 1.5)
    elif i == 6:
        ttext(cr, "BIGGER? AYE.", W / 2, 240, 110, Y, t, 1.0, st[1] - .1)
        ttext(cr, "KNEES: RUINED", W / 2, 360, 96, RD, t, 2.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU", "LIVED ON VENUS?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
