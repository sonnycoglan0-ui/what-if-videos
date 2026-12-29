import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
HARD = ((-300, 180, -250), (2.4, 2.3, 2.1), (.04, .04, .05))
NIGHT = ((-100, 300, -200), (.45, .5, .65), (.08, .09, .14))

def sunball(o, c=(-6, 7, 40)): o.append(E(c, 1.6, None, (1, .95, .8), emit=6))
def streak(o, a, b, n=14, col=(1, .85, .5)):
    for k in range(n):
        f = k / (n - 1); o.append(E(tuple(np.array(a) * (1 - f) + np.array(b) * f), .03 + .1 * f, None, col, emit=2 + 4 * f, fade=.2 + .8 * f))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = HARD; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        o.append(ground((.3, .45, .2) if i == 0 else (.45, .43, .4))); sunball(o)
        for k in range(4): o += tree_r((-6 + 4 * k, 0, 12 + (k % 2) * 3), 1.2, col=(.16, .3, .12) if i == 0 else (.35, .3, .25), seed=k)
        bc = stand(-.2, 1.6); R = face_cam(bc, cam, (0, 1, 0))
        if i == 0:
            hold = ease(t, st[1] - .5, .5); o += blob(bc, s, R, astro=False, red=hold, stretch=1 + .08 * hold, squint=.5 * hold, smile=hold < .5)
        else:
            o += blob(bc, s, R, astro=True); o.append(helmet(bc, s)); dp = stand(.6, 1.5, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        o.append(ground((.3, .45, .2))); sunball(o)
        r = ease(t, .4, 2.5); bc = stand(-.2, 1.6); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .04 * math.sin(t * 20) * r)
        o += blob(bc, s, R, astro=False, red=r, col=tuple(np.array((1, .42, .6)) * (1 - .5 * r) + .5 * r * np.array((.5, .4, .9))), stretch=1 + .1 * r, squint=.6 * r, smile=False)
    elif i == 2:
        o.append(ground((.3, .45, .2))); o += town(0, 22, n=16, seed=5, spread=12); sunball(o, (3, 9, 40))
        bc = stand(-.25, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, 0, 0), astro=True); o.append(helmet(bc, s))
        cam = (.2 + d[0], 1.1 + d[1], -2.8); tgt = (0, 1.25, 6)
    elif i == 3:
        o.append(ground((.45, .43, .4))); o.append(BX((0, -.02, 3), (4, .05, 3), None, (.45, .32, .22), mat=4)); o.append(BX((0, 1.6, 5.5), (4, 1.6, .1), None, (.78, .72, .62), mat=4))
        o += tv((1.5, 0, .5)); o += sofa((-.4, 0, 2.6), (.3, .4, .7))
        sh = .5 + .5 * math.sin(t * 7); bc = (-.4, .6 + s * .93, 2.5); R = face_cam(bc, (1.5, 1.1, .5), (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=-.3, stretch=1 + .06 * sh)
        cam = (-.3 + d[0], 1.5 + d[1], -1.6); tgt = (-.1, 1.0, 2.4)
    elif i == 4:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.55, .55, .55), mat=17)); sunball(o, (-8, 6, 40))
        hot = stand(-.45, 1.8); o += blob(hot, s * .85, face_cam(hot, cam, (0, 1, 0)), col=(1, .35, .25), astro=False, red=1, squint=.5)
        o.append(E((hot[0] + .25, hot[1] + .3, hot[2] - .35), (.04, .07, .04), None, (.6, .85, 1), mat=3))
        cold = stand(.55, 1.8); o += blob(cold, s * .85, face_cam(cold, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 30)), col=(.55, .75, 1), astro=False, squint=.6, smile=False)
    elif i == 5:
        sky = 4; light = NIGHT; o.append(ground((.2, .3, .15)))
        for k in range(4): o += tree_r((-6 + 4 * k, 0, 12 + (k % 2) * 3), 1.2, seed=k)
        for k in range(3):
            ph = (t * .7 + k * .37) % 1; a = np.array((-2.2 + 1.6 * k, 5 - .6 * k, 12)); dv = np.array((2.2, -1.6, 0))
            streak(o, tuple(a + dv * ph), tuple(a + dv * (ph + .25)))
        bc = stand(-.3, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.35, 0, 0), astro=False)
        dp = stand(.45, 2.0, .12); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(-.4, 0, 0))
        cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, 1.45, 6)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF EARTH HAD", "NO ATMOSPHERE?")
        ttext(cr, "HOLD YOUR BREATH", W / 2, 260, 96, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "NOTHING", W / 2, 230, 120, RD, t, .4); ttext(cr, "TO BREATHE", W / 2, 345, 110, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "BLACK SKY", W / 2, 230, 120, WH, t, .4); ttext(cr, "AT MIDDAY", W / 2, 345, 110, Y, t, 1.0)
    elif i == 3:
        ttext(cr, "NO AIR", W / 2, 230, 120, WH, t, .4); ttext(cr, "= NO SOUND", W / 2, 345, 110, CY, t, 1.0)
        ttext(cr, "MUTED", W / 2, 560, 70, (.85, .85, .85), t, st[1] + .3)
    elif i == 4:
        ttext(cr, "DAY: SCORCHING", W / 2, 230, 100, RD, t, .4); ttext(cr, "NIGHT: FREEZING", W / 2, 345, 100, CY, t, 1.4)
    elif i == 5:
        ttext(cr, "AIR BURNS UP", W / 2, 230, 110, Y, t, .4); ttext(cr, "SPACE ROCKS", W / 2, 345, 110, WH, t, 1.0)
    else:
        ttext(cr, "SILENT, DARK", W / 2, 240, 110, WH, t, .4, st[1] - .1); ttext(cr, "AND DEADLY", W / 2, 355, 110, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "TIME TRAVEL?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
