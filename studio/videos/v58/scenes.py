import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
HOLE = ((-300, 150, -250), (1.8, 1.6, 1.5), (.05, .04, .06))

def bhole(o, c, r, t, tilt=.22, glow=1.):
    o.append(E(c, r, None, (0, 0, 0), mat=7))
    Rr = rotm(tilt, t * .2, 0)
    o.append(ring(c, r * 3.0, .45, Rr, col=(1, .5, .12), fade=.8, emit=1.3 * glow))
    o.append(ring(c, r * 1.9, .62, Rr, col=(1, .85, .5), fade=.85, emit=2.0 * glow))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = HOLE; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
    H = (.4, .9, 9)
    if i in (0, 6):
        bhole(o, H, 1.1, t)
        bc = (-.6, -.3 + .08 * math.sin(t), 1.5); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
        if i == 6: dp = (.3, -.75 + .07 * math.sin(t * 1.3), 1.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        bhole(o, H, 1.1, t)
        for k in range(22):
            f = k / 21; ph = (t * .35) % 1; a = f * 3.5 + ph * 2; rr = 5.5 * (1 - .8 * f) * (1 - .3 * ph)
            o.append(E((H[0] + rr * math.cos(a) * .9, H[1] + .3 * math.sin(a), H[2] - rr * math.sin(a) * .6), .07, None, (1, 1, .85), emit=4, fade=.3 + .7 * (1 - f)))
        bc = (-.7, -.3 + .08 * math.sin(t), 1.5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
    elif i == 2:
        bhole(o, H, 1.1, t)
        Rr = rotm(0, 0, 0)
        for k in range(36): a = k / 36 * 2 * math.pi + t * .3; o.append(E((H[0] + 1.45 * math.cos(a), H[1] + 1.45 * math.sin(a), H[2] - .9), .035, None, (.4, .9, 1), emit=3))
        bc = (lerp(-.7, -.4, ease(t, .5, 3)), -.3 + .08 * math.sin(t), 1.5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=-.3); o.append(helmet(bc, s))
    elif i == 3:
        bhole(o, (.4, 3.5, 9), 1.1, t)
        sp = ease(t, .6, 3.0); bc = (0, .2 + .5 * sp, 1.8)
        R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, stretch=1 + 1.6 * sp, squint=.6 * sp)
        cam = (0 + d[0], .5 + d[1], -4); tgt = (0, .9, 6)
    elif i == 4:
        bhole(o, H, 1.1, t, glow=.8); fr = ease(t, .8, 2.0)
        bc = (.4 + .7 * (1 - fr), .9 - 1.0 * (1 - fr), 7.0 - 3 * (1 - fr)); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s * .6, R, astro=True, squint=-.5 * fr, col=tuple(np.array((1, .42, .6)) * (1 - .5 * fr) + .5 * fr * np.array((1, .4, .2))))
        clock(o, (-.9, 1.4, 3.0), t * (1 - fr) + 1.0 * fr, .45, 1)
    elif i == 5:
        rr = np.random.default_rng(4); bhole(o, H, 1.0, t, glow=1.2)
        for k in range(70):
            r_ = rr.uniform(2.6, 7.5); a = rr.uniform(0, 6.28) + t * .5 / r_; y = rr.normal(0, .25)
            o.append(E((H[0] + r_ * math.cos(a), H[1] + y + .25 * r_ * math.sin(a) * .2, H[2] + r_ * math.sin(a) * .5), .05, None, (1, .9, .7) if k % 3 else (.7, .8, 1), emit=3))
        bc = (-.7, -.3 + .08 * math.sin(t), 1.5); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
    B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU FELL", "INTO A BLACK HOLE?")
        ttext(cr, "ONE WAY TRIP", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "NOT EVEN LIGHT", W / 2, 230, 110, WH, t, .4); ttext(cr, "CAN ESCAPE", W / 2, 345, 120, Y, t, 1.0)
    elif i == 2:
        ttext(cr, "EVENT HORIZON", W / 2, 230, 110, CY, t, .4); ttext(cr, "NO COMING BACK", W / 2, 345, 104, RD, t, 1.4)
    elif i == 3:
        ttext(cr, "SPAGHETTI-", W / 2, 230, 116, Y, t, .4); ttext(cr, "FICATION", W / 2, 345, 120, Y, t, .8)
    elif i == 4:
        ttext(cr, "FROM OUTSIDE:", W / 2, 230, 110, WH, t, .4); ttext(cr, "YOU FREEZE", W / 2, 345, 116, CY, t, 1.2)
    elif i == 5:
        ttext(cr, "SAGITTARIUS A*", W / 2, 230, 106, Y, t, .4); ttext(cr, "~4 MILLION SUNS", W / 2, 345, 100, WH, t, 1.2)
    else:
        ttext(cr, "SPAGHETTI", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "NO WAY OUT", W / 2, 355, 116, RD, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF SPIDERS", "WERE DOG-SIZED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
