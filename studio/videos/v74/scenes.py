import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def cube(o, c, h, R, seas=0., air=0.):
    o.append(BX(c, (h, h, h), R, (.35, .55, .25), mat=4))
    for ax in range(3):
        for sg in (-1, 1):
            n = np.zeros(3); n[ax] = sg; p = np.array(c) + R @ (n * h)
            rad = np.full(3, h * .62); rad[ax] = .02 * h + .001
            if seas > 0: o.append(E(tuple(p), tuple(rad * seas + .001), R, (.1, .35, .7), mat=13))
            if air > 0: rr_ = np.full(3, h * .8); rr_[ax] = h * .35; o.append(E(tuple(p), tuple(rr_), R, (.6, .8, 1), fade=.18 * air + .001))
    for ax in range(3):
        for k in range(4):
            sx, sy = (1 if k & 1 else -1), (1 if k & 2 else -1); v = np.zeros(3); idx = [a for a in range(3) if a != ax]
            v[idx[0]] = sx * h; v[idx[1]] = sy * h; half = np.full(3, .015 * h); half[ax] = h
            o.append(BX(tuple(np.array(c) + R @ v), tuple(half), R, (.45, .4, .35), mat=4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    R = rotm(.5, .7 + t * .15, .3); C = (.4, 1.0, 9)
    if i in (0, 6):
        cube(o, C, 1.5, R, 1.0, .6)
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=-.3 * (i == 0)); o.append(helmet(bc, s))
        if i == 6: dp = (.4, -.75 + .07 * math.sin(t * 1.3), 1.4); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        m = ease(t, .8, 3.0)
        if m < .98: o.append(BX(C, (1.5 * (1 - .25 * m),) * 3, R, (.35, .55, .25), mat=4, fade=1 - m + .01))
        if m > .02: o.append(E(C, 1.85, R, (1, 1, 1), mat=1, fade=m))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
    elif i == 2:
        sky = 3; light = DAY; tl = .3 * ease(t, .5, 4)
        o.append(BX((0, -.5, 3), (12, .5, 12), rotm(0, 0, tl), (.3, .5, .2), mat=8))
        for k in range(5): x = -2 + 1.2 * k; o += tree_r((x, x * math.tan(tl), 8), .9, seed=k)
        bx = -.2 + .15 * math.sin(t * 2); bc = (bx, bx * math.tan(tl) + .12 + s * .93, 2.4); R2 = face_cam(bc, (.2, 1.3, -2.8), (0, 1, 0)) @ rotm(0, 0, tl * .7)
        o += blob(bc, s, R2, astro=False, squint=.6 * tl / .3, smile=tl < .15)
        cam = (.2 + d[0], 1.3 + d[1], -2.8); tgt = (0, .9, 4)
    elif i == 3:
        cube(o, C, 1.5, R, ease(t, .5, 2.5))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
    elif i == 4:
        cube(o, C, 1.5, R, 1.0, ease(t, .5, 2.5))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.5); o.append(helmet(bc, s))
    else:
        o.append(E(C, (2.15, 1.85, 2.15), rotm(.0, t * .15, 0), (1, 1, 1), mat=1))
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        B.PROJ = {"l": project(cam, tgt, fov, (C[0] - 2.4, C[1], C[2])), "r": project(cam, tgt, fov, (C[0] + 2.4, C[1], C[2]))}
    B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH", "WAS A CUBE?")
        ttext(cr, "POINTY PLANET", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "GRAVITY SQUASHES", W / 2, 230, 96, WH, t, .4); ttext(cr, "IT INTO A BALL", W / 2, 345, 104, CY, t, 1.0)
    elif i == 2:
        ttext(cr, "TOWARDS THE EDGE", W / 2, 230, 96, WH, t, .4); ttext(cr, "= UPHILL", W / 2, 345, 120, RD, t, 1.4)
    elif i == 3:
        ttext(cr, "SIX ROUND", W / 2, 230, 120, WH, t, .4); ttext(cr, "SEAS", W / 2, 345, 130, CY, t, 1.0)
    elif i == 4:
        ttext(cr, "CORNERS:", W / 2, 230, 120, WH, t, .4); ttext(cr, "NO AIR", W / 2, 345, 130, RD, t, 1.0)
    elif i == 5:
        ttext(cr, "REAL EARTH:", W / 2, 230, 116, WH, t, .4); ttext(cr, "SLIGHTLY SQUISHED", W / 2, 345, 90, Y, t, 1.0)
        for k in ("l", "r"):
            if k in B.PROJ: x, y = B.PROJ[k]; ttext(cr, "<" if k == "l" else ">", x, y + 30, 90, Y, t, 1.5)
    else:
        ttext(cr, "UPHILL EVERYWHERE", W / 2, 240, 90, RD, t, .4, st[1] - .1); ttext(cr, "STICK WITH THE BALL", W / 2, 355, 84, Y, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU", "LIVED ON PLUTO?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
