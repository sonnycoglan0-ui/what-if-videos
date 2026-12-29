import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
HOT = ((-300, 120, -200), (2.8, 2.5, 2.1), (.06, .05, .05))
DARK = ((-100, 300, -200), (.25, .28, .4), (.06, .07, .12))

def merc(o, seed=1):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.55, .53, .5), mat=17))
    rr = np.random.default_rng(seed)
    for k in range(8):
        x, z = rr.uniform(-6, 6), rr.uniform(4, 18); r = rr.uniform(.4, 1.2)
        if abs(x) < 1.5 and z < 5: continue
        o.append(E((x, .02, z), (r, .06, r), None, (.4, .39, .37), mat=17))
def umbrella(o, bc, R):
    top = part(bc, R, (.35 * s, 1.5 * s, 0)); o.append(E(top, (.55, .18, .55), None, (.9, .2, .25), mat=13))
    o.append(BX((top[0], top[1] - .4, top[2]), (.012, .4, .012), None, (.3, .3, .3)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = HOT; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i in (0, 6):
        merc(o); sunball(o, (-12, 6, 60), 7, 5)
        bc = stand(-.3, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, shades=True); o.append(helmet(bc, s))
        if i == 6: umbrella(o, bc, R); dp = stand(.6, 2.4, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        merc(o, 2); sunball(o, (-10, 8, 60), 7, 5); m = ease(t, .8, 3)
        o.append(BX((.45, .15 * (1 - m) + .02, 2.6), (.25 + .2 * m, .15 * (1 - m) + .02, .15 + .15 * m), None, (.55, .58, .62), mat=13))
        bc = stand(-.35, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, red=1, col=(1, .35, .25), squint=.5); o.append(helmet(bc, s))
        o.append(E((bc[0] + .25, bc[1] + .3, bc[2] - .4), (.04, .07, .04), None, (.6, .85, 1), mat=3))
    elif i == 2:
        light = DARK; merc(o, 3)
        for k in range(12): o.append(E((-1.5 + .3 * k, .03, 1.6 + .25 * (k % 3)), (.12, .02, .12), None, (.85, .9, 1), mat=3, fade=.8))
        bc = stand(-.3, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 30)); o += blob(bc, s, R, astro=True, col=(.55, .7, 1), squint=.6, smile=False); o.append(helmet(bc, s))
    elif i == 3:
        merc(o, 4); sunball(o, (lerp(-14, -10, t / 10), 3 + .2 * t, 60), 7, 5)
        clock(o, (.75, 1.7, 3.0), t * .08, .42, 1)
        bc = stand(-.4, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=.6); o.append(helmet(bc, s))
    elif i == 4:
        light = SPL; o.append(E((0, .3, 9), 1.8, None, (1, .9, .6), emit=5))
        a = t * .9; mc = (2.8 * math.cos(a), .3 + .4 * math.sin(a) * .3, 9 + 2.8 * math.sin(a) * .5); o.append(E(mc, .3, rotm(0, a, 0), (.6, .58, .55), mat=17))
        for k in range(40): b = k / 40 * 2 * math.pi; o.append(E((2.8 * math.cos(b), .3 + .4 * math.sin(b) * .3, 9 + 2.8 * math.sin(b) * .5), .02, None, (.8, .8, .9), emit=1.5))
        bc = (-.7, -.4 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 8)
    else:
        light = DARK; merc(o, 5)
        o.append(E((.5, -.1, 4.5), (1.8, .25, 1.4), None, (.2, .2, .22), mat=17)); o.append(E((.5, .0, 4.5), (1.5, .15, 1.15), None, (.08, .08, .1), mat=17))
        for k in range(9): o.append(E((.5 + .9 * math.cos(k * .7), .12, 4.5 + .6 * math.sin(k * .7)), (.14, .14, .14), rotm(k, k * 2, 0), (.8, .9, 1), mat=3, emit=.3, fade=.85))
        bc = stand(-.4, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True, squint=-.3); o.append(helmet(bc, s))
        cam = (.2 + d[0], 1.6 + d[1], -2.4); tgt = (0, .6, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "ON MERCURY?")
        ttext(cr, "BRING SUN CREAM", W / 2, 260, 100, Y, t, st[1] + .2)
    elif i == 1:
        c = int(lerp(0, 430, ease(t, .4, 2))); ttext(cr, f"DAY: ~{c}°C", W / 2, 240, 120, RD, t, .4); ttext(cr, "LEAD MELTS", W / 2, 360, 100, WH, t, st[1] + .1)
    elif i == 2:
        c = int(lerp(0, -180, ease(t, .4, 2))); ttext(cr, f"NIGHT: {c}°C", W / 2, 240, 116, CY, t, .4)
    elif i == 3:
        ttext(cr, "1 DAY =", W / 2, 230, 120, WH, t, .4); ttext(cr, "176 EARTH DAYS", W / 2, 345, 104, Y, t, 1.0)
    elif i == 4:
        ttext(cr, "1 YEAR =", W / 2, 230, 120, WH, t, .4); ttext(cr, "88 EARTH DAYS", W / 2, 345, 104, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "ICE IN CRATERS", W / 2, 230, 110, CY, t, .4); ttext(cr, "THAT NEVER SEE SUN", W / 2, 345, 86, WH, t, 1.2)
    else:
        ttext(cr, "GRILLED BY DAY", W / 2, 240, 104, RD, t, .4, st[1] - .1); ttext(cr, "FROZEN BY NIGHT", W / 2, 355, 100, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF THERE WAS", "NO ELECTRICITY?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
