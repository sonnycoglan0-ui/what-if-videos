import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
TSUN = (-200, 150, -250)
TIT = (TSUN, (1.25, .9, .5), (.32, .22, .12))
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
ROCK = (.42, .3, .18)

def tground(o, seed=2, n=14):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, ROCK, mat=8))
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-9, 9), rr.uniform(2, 25); r = rr.uniform(.2, .8)
        if abs(x) < 2 and z < 5: continue
        o.append(E((x, r * .1, z), (r, r * .5, r * .8), None, (.85, .85, .8), mat=3, fade=.9))
def saturn(o, c, r):
    o.append(E(c, r, rotm(.3, 0, .2), (.95, .82, .55), mat=4)); o.append(ring(c, r * 2.2, .6, rotm(.3, 0, .2) @ rotm(1.3, 0, 0), fade=.6))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = TIT; sky = 1.4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i == 0:
        tground(o); saturn(o, (5, 13, 80), 3.5)
        land = ease(t, .2, 1.5); bc = (-.2, lerp(3, .12 + s * .93, land) + .3 * math.sin(math.pi * land) * 0, 1.6)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True)
    elif i == 1:
        sky = 0; light = SPL; o.append(E((.4, .2, 7), 2.2, rotm(.4, t * .1, 0), (.72, .38, .1), mat=4)); o.append(E((.4, .2, 7), 2.4, None, (1, .6, .25), fade=.22))
        saturn(o, (-6, 5, 45), 3)
        bc = (-.6, -.5 + .08 * math.sin(t), 1.4); o += blob(bc, s, face_cam(bc, (0, .4, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (0 + d[0], .4 + d[1], -5); tgt = (0, .4, 7)
    elif i in (2, 6):
        tground(o, 4, 20); saturn(o, (-7, 14, 80), 3.5)
        fl = 2 * math.sin(t * 9); up = ease(t, .4, 2)
        bc = (-.1 + .2 * math.sin(t * .7), .12 + s * .93 + 1.0 * up + .12 * math.sin(t * 4.5), 2.5)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t * 1.3)); o += blob(bc, s, R, astro=True); o += wings(bc, s, R, flap=fl)
        if i == 6:
            dp = (bc[0] + .6, bc[1] - .1, bc[2] + .3); Rd = face_cam(dp, cam, (0, 1, 0)); o += duck(dp, .25, Rd); o += wings(dp, .25 * .6, Rd, flap=fl, col=(1, .9, .3))
        cam = (.2 + d[0], 1.6 + d[1], -2.6); tgt = (0, 1.9, 4)
    elif i == 3:
        tground(o, 6, 22); fr = ease(t, .4, 2)
        for k in range(6): o.append(E((-1.2 + .5 * k, .05, 1.3 + .2 * (k % 2)), (.2, .05, .2), None, (.85, .9, 1), mat=3, fade=.9))
        bc = stand(-.2, 1.6); col = tuple(np.array((1, .42, .6)) * (1 - .5 * fr) + .5 * fr * np.array((.6, .8, 1.0)))
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 30) * fr); o += blob(bc, s, R, col=col, astro=True, squint=.6 * fr, smile=fr < .5)
        o.append(E((bc[0] + .05, bc[1] - .2, bc[2] - .4), (.04, .12, .04), None, (.8, .9, 1), mat=3, fade=fr + .01))
    elif i == 4:
        tground(o, 8, 10)
        o.append(E((.3, .0, 4.6), (4, .06, 1.9), None, (.07, .045, .02), mat=13))
        o.append(BX((.75, .7, 2.3), (.03, .7, .03), None, (.3, .2, .12), mat=4)); o.append(BX((.75, 1.3, 2.3), (.5, .22, .02), None, (.9, .85, .2), mat=4))
        dp = (.3 + .3 * math.sin(t * .5), .1 + .03 * math.sin(t * 3), 4.2); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)))
        bc = stand(-.35, 1.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.3, 0), astro=True)
        cam = (.2 + d[0], 2.0 + d[1], -3.0); tgt = (0, .5, 5)
        B.PROJ = {"sign": project(cam, tgt, fov, (.75, 1.3, 2.3))}
    else:
        tground(o, 9); dsc = ease(t, .2, st[1] - .5)
        pc = (.6, lerp(5.5, .55, dsc), 4.0)
        o.append(E(pc, (.45, .22, .45), None, (.85, .85, .9), mat=13)); o.append(E((pc[0], pc[1] - .12, pc[2]), (.5, .06, .5), None, (.6, .45, .2), mat=4))
        if dsc < .98:
            ch = (pc[0], pc[1] + 1.2, pc[2]); o.append(E(ch, (.8, .4, .8), None, (.95, .5, .2), mat=4))
            for a in (-1, 1): o.append(BX((pc[0] + .4 * a, pc[1] + .6, pc[2]), (.008, .6, .008), rotm(0, 0, -.55 * a), (.9, .9, .9)))
        bc = stand(-.3, 3.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=True)
        cam = (.1 + d[0], 1.1 + d[1], -2.6); tgt = (.2, 1.1, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "ON TITAN?")
        ttext(cr, "SATURN'S BIGGEST MOON", W / 2, 260, 80, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "AIR THICKER", W / 2, 230, 116, Y, t, .4); ttext(cr, "THAN EARTH'S", W / 2, 345, 104, WH, t, 1.2)
    elif i == 2:
        ttext(cr, "LOW GRAVITY", W / 2, 230, 116, WH, t, .4); ttext(cr, "+ THICK AIR = FLY", W / 2, 345, 96, Y, t, 1.4)
    elif i == 3:
        c = int(lerp(0, -180, ease(t, .4, 2))); ttext(cr, f"{c}°C", W / 2, 250, 150, CY, t, .4)
    elif i == 4:
        ttext(cr, "METHANE LAKES", W / 2, 230, 110, Y, t, .4); ttext(cr, "NOT WATER", W / 2, 345, 104, RD, t, 1.2)
        if "sign" in B.PROJ: x, y = B.PROJ["sign"]; ttext(cr, "NO SWIMMING", x, y + 12, 30, (.15, .1, .05), t, .5)
    elif i == 5:
        ttext(cr, "HUYGENS, 2005", W / 2, 230, 110, Y, t, .4); ttext(cr, "FURTHEST LANDING", W / 2, 345, 90, WH, t, 1.2)
    else:
        ttext(cr, "FLYING: MINT", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "WEATHER: NOT", W / 2, 355, 104, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF THE OCEAN", "WAS FRESH WATER?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
