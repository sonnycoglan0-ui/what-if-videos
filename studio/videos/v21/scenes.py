import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def pod(c, R=None):
    R = np.eye(3) if R is None else R
    W_ = (.9, .9, .92)
    o = [BX(part(c, R, (0, 0, 1.05)), (1.1, .9, .05), R, (.75, .78, .82), mat=4), BX(part(c, R, (-1.05, 0, 0)), (.05, .9, 1.1), R, W_, mat=13), BX(part(c, R, (1.05, 0, 0)), (.05, .9, 1.1), R, W_, mat=13)]
    o.append(BX(part(c, R, (0, -.05, -1.08)), (1.0, .8, .01), R, (.6, .8, 1), mat=3, fade=.1))
    for ez in (-1, 1): o.append(BX(part(c, R, (0, ez * .95, 0)), (1.2, .06, 1.2), R, (.3, .3, .34), mat=13))
    return o
def cable(x=0, z=0, y0=0, y1=200, col=(.12, .12, .14)):
    return [BX((x, (y0 + y1) / 2, z), (.06, (y1 - y0) / 2, .06), None, col, mat=13)]
def rocket_cut(c):
    o = [E(c, (.6, 2.6, .6), None, (.95, .95, .97), mat=13, fade=.35), E((c[0], c[1] - .5, c[2]), (.5, 1.9, .5), None, (1.0, .55, .15), emit=.25),
         E((c[0], c[1] + 2.2, c[2]), (.3, .35, .3), None, (.3, .7, 1.0), emit=.4)]
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.4 + d[0], 1.7 + d[1], -6.5); tgt = (0, 2.0, 2)
    if i == 0:
        sky = 3.3
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.02, .1, .16), mat=16))
        o.append(BX((0, .25, 3), (3.5, .3, 3.5), None, (.6, .6, .62), mat=13))
        up = ease(t, st[2] + .2, 3) * 6
        o += cable(1.2, 4, .5, 300); o += pod((1.2, 1.45 + up, 4))
        bc = (-1.0, .55 + s * .93, 1.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False)
        o.append(BX((-.3, .95, 1.9), (.12, .4, .12), None, (.3, .3, .32))); o.append(E((-.3, 1.4, 1.8), .08, None, (1, .25, .2), emit=1.2))
        cam = (.2 + d[0], 2.6 + d[1], -8.5); tgt = (.2, 2.0 + up * .5, 3)
        B.FOCUS['d'] = 8.5; B.FOCUS['k'] = .3
    elif i in (1, 4, 6):
        sky = 0; light = ((300, 150, -250), (2.3, 2.2, 2.05), (.03, .03, .04)); sd = light[0]
        RE = 3.0; o.append(E((0, 0, 0), RE, rotm(.0, t * .05, 0), (1, 1, 1), mat=1))
        top = 13.0; o += [BX((RE + (top - RE) / 2, 0, 0), ((top - RE) / 2, .03, .03), None, (.75, .75, .8), emit=.3)]
        o.append(E((top + .3, 0, 0), .35, None, (.5, .5, .52), mat=4))
        for k in range(60):
            a = k * 2 * math.pi / 60; o.append(E((10.5 * math.cos(a), 0, 10.5 * math.sin(a)), .035, None, (.4, .9, 1.3), emit=1.2))
        if i == 1: px = lerp(RE + .3, 9.5, ease(t, 1.0, 8)); cam = (4 + d[0], 9 + d[1], -16); tgt = (5, 0, 0)
        elif i == 4: px = 6.5 + .2 * t; cam = (px + 1.1 + d[0], .7 + d[1], -3.0); tgt = (px - .1, .05, 0)
        else: px = 10.3; cam = (px + 1.1 + d[0], .7 + d[1], -3.0); tgt = (px - .1, .05, 0)
        o.append(BX((px, 0, 0), (.32, .26, .3), None, (.9, .9, .92), mat=13))
        bc = (px, .5 if i != 1 else .42, -.1); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, .22 if i == 1 else .3, R, astro=False)
        if i == 6:
            dp = (px + .55, .45, -.05); o += duck(dp, .22, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .4, 0))
        B.FOCUS['d'] = 3.0 if i != 1 else 17; B.FOCUS['k'] = .25
    elif i == 2:
        light = LAB; lab_set(o)
        gap = .35 * ease(t, 1.8, .3)
        o.append(BX((-1.3, 2.7, 2.5), (.05, .8, .05), None, (.6, .6, .62), mat=13)); o.append(BX((-1.3, 1.1 - gap, 2.5), (.05, .7, .05), None, (.6, .6, .62), mat=13))
        o.append(BX((1.3, 1.8, 2.5), (.08, 1.7, .01), None, (.05, .05, .06), mat=13))
        for x in (-1.3, 1.3): o.append(BX((x, 3.6, 2.5), (.4, .1, .3), None, (.3, .3, .32)))
        bc = stand(0, 2.4, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5 * (t > 1.8))
        cam = (.3 + d[0], 2.6 + d[1], -5.5); tgt = (0, 1.4, 2.5)
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .4
        B.PROJ["steel"] = project(cam, tgt, fov, (-1.3, .3, 2.5)); B.PROJ["cnt"] = project(cam, tgt, fov, (1.3, .2, 2.5))
    elif i == 3:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.02, .1, .16), mat=16))
        y = 4 + t * .4; o += cable(0, 0, -1, 400); o += pod((0, y, 0)); o.append(E((0, y + .6, -.3), .1, None, (1.4, 1.3, 1.1), emit=2))
        bc = (-.1, y - .1, -.4); o += blob(bc, .42, face_cam(bc, (0, y + .2, -4.5), (0, 1, 0)), astro=False)
        for k in range(3): o.append(BX((.55 + k * .15, y - .55, -.4), (.06, .16, .12), None, [(.8, .2, .2), (.2, .4, .8), (.9, .8, .2)][k]))
        o.append(E((-.6, y - .5, -.4), (.1, .2, .1), None, (.75, .2, .15), mat=13))
        rr = np.random.default_rng(3)
        for k in range(10): o.append(E((rr.uniform(-12, 12), y - 8 - rr.uniform(0, 6), rr.uniform(3, 20)), (rr.uniform(3, 6), 1.2, rr.uniform(2, 4)), None, (.95, .95, .97), mat=15))
        cam = (.2 + d[0], y + .3 + d[1], -4.5); tgt = (0, y - .2, 0)
        B.FOCUS['d'] = 4.5; B.FOCUS['k'] = .35
    elif i == 5:
        o.append(ground((.6, .6, .62))); o += rocket_cut((0, 2.7, 3))
        o.append(BX((-1.05, .7, 2.0), (.45, .7, .45), None, (.55, .4, .25), mat=4)); bc = stand(-1.05, 2.0, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False)
        cam = (.4 + d[0], .9 + d[1], -7.5); tgt = (0, 2.6, 3)
        B.FOCUS['d'] = 8.6; B.FOCUS['k'] = .3
        B.PROJ["fuel"] = project(cam, tgt, fov, (0, 2.2, 2.5)); B.PROJ["pay"] = project(cam, tgt, fov, (0, 4.9, 2.5))
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF WE BUILT", "A LIFT TO SPACE?")
        ttext(cr, "NO ROCKET NEEDED", W / 2, 260, 96, Y, t, st[1] + .3, st[2] - .1)
        ttext(cr, "GOING UP...", W / 2, 260, 110, CY, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "SPACE ELEVATOR", W / 2, 240, 110, Y, t, .5, st[1] - .1)
        km = int(lerp(0, 36000, ease(t, 1.0, 6)))
        ttext(cr, f"{km:,}+ KM", W / 2, 350, 100, WH, t, 1.0, st[1] - .1)
        ttext(cr, "TOP STAYS PUT", W / 2, 240, 106, CY, t, st[1] + .3)
        ttext(cr, "(orbits as fast as Earth spins)", W / 2, 340, 52, WH, t, st[1] + 1.2)
    elif i == 2:
        sx, sy = B.PROJ.get("steel", (300, 1000)); cx, cy = B.PROJ.get("cnt", (W - 300, 1000))
        ttext(cr, "STEEL", sx, sy + 70, 56, WH, t, .5); ttext(cr, "SNAP.", sx, sy - 260, 80, RD, t, 1.9, rot=-.1)
        ttext(cr, "CARBON", cx, cy + 70, 50, CY, t, st[1]); ttext(cr, "NANOTUBES?", cx, cy + 120, 44, CY, t, st[1] + .3)
        ttext(cr, "NOT STRONG ENOUGH", W / 2, 240, 90, Y, t, .5, st[1] - .1)
    elif i == 3:
        ttext(cr, "~200 KM/H", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "= ABOUT A WEEK", W / 2, 360, 96, WH, t, 2.0, st[1] - .1)
        ttext(cr, "PACKED: SARNIES, FLASK, BOOKS", W / 2, 240, 60, CY, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "HALFWAY UP", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "BEST LIFT VIEW EVER", W / 2, 240, 86, CY, t, st[1] + .2)
    elif i == 5:
        fx, fy = B.PROJ.get("fuel", (W / 2, 900)); px, py = B.PROJ.get("pay", (W / 2, 500))
        label(cr, "MOSTLY FUEL", W - 260, fy + 120, fx + 60, fy, t, 1.0); label(cr, "THE ACTUAL CARGO", W - 280, py - 120, px + 40, py, t, 2.2)
        ttext(cr, "LIFT = WAY CHEAPER", W / 2, 240, 90, Y, t, st[1] + .3)
    elif i == 6:
        ttext(cr, "NOT YET.", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "BUT ONE DAY, MAYBE", W / 2, 360, 76, WH, t, 1.8, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU FELL", "INTO JUPITER?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
