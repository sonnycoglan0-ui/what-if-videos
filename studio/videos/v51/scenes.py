import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
NITE = ((-200, 250, -250), (.9, .85, 1.0), (.12, .1, .18))
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))

def portal(o, c, t, r=1.1, power=1.):
    n = 26
    for k in range(n):
        a = k / n * 2 * math.pi + t * 1.5; col = (.4 + .6 * (k % 2), .5, 1.0)
        o.append(E((c[0] + r * math.cos(a), c[1] + r * math.sin(a), c[2]), .09, None, col, emit=4 * power + .01, fade=.3 + .7 * power))
    o.append(E(c, (r * .9, r * .9, .02), None, (.5, .35, 1), emit=1.5 * power, fade=.5 * power + .01))
def balloon(o, c, col):
    o.append(E(c, (.22, .27, .22), None, col, mat=13)); o.append(BX((c[0], c[1] - .7, c[2]), (.004, .45, .004), None, (.9, .9, .9)))
def party_hat(o, bc, R):
    for k in range(5): o.append(E(part(bc, R, (0, (.95 + .12 * k) * s, 0)), (.3 - .055 * k) * s, R, (.3, .8, 1) if k % 2 else (1, .4, .6)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = NITE; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.2, 4)
    if i in (0, 4, 6):
        o.append(ground((.25, .25, .3))); pw = 1 - (ease(t, 1.5, 2) if i == 4 else 0) + (.25 * math.sin(t * 9) * ease(t, 1.5, 2) if i == 4 else 0)
        portal(o, (.35, 1.35, 4.6), t, r=.95, power=max(pw, 0))
        bc = stand(-.45, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.5 if i == 4 and t > 3 else 0, smile=not (i == 4 and t > 3))
        if i == 6: dp = stand(.1, 1.8, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        sky = 0; light = SPL
        for k in range(30):
            rr = np.random.default_rng(k); x, y = rr.uniform(-4, 4), rr.uniform(-3, 4); z = 20 - ((rr.random() + t * .6) % 1) * 22
            o.append(BX((x, y, z), (.01, .01, .6), None, (.8, .9, 1), emit=2))
        bc = (-.1, .6 + .05 * math.sin(t * 3), 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True, stretch=1.15); o.append(helmet(bc, s))
        for k in range(8): o.append(E((bc[0] - .15 + .3 * math.sin(k), bc[1] - .7 - .15 * k, bc[2] + .3 + .2 * k), .1 + .03 * k, None, (1, .6 - .05 * k, .2), emit=3, fade=1 - .1 * k))
        cam = (.2 + d[0], 1.0 + d[1], -3.0); tgt = (0, .6, 4)
    elif i == 2:
        sky = 0; light = SPL; o.append(E((0, -3.4, 9), 4, rotm(.5, -1 + t * .03, 0), (1, 1, 1), mat=1))
        a = t * .25; sc = (.9 * math.cos(a) + .3, 1.6 + .2 * math.sin(a), 4.5); o += satellite(sc, .5, rotm(0, a, .2))
        bc = (-.35, .6 + .08 * math.sin(t), 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
    elif i == 3:
        sky = 3; light = DAY; o.append(ground((.3, .5, .2))); o += tree_r((-3, 0, 9), 1.3, seed=2); o += tree_r((3, 0, 10), 1.4, seed=5)
        o.append(BX((.4, .4, 3.4), (.9, .04, .25), None, (.5, .32, .18), mat=4)); o.append(BX((.4, .75, 3.62), (.9, .22, .03), None, (.5, .32, .18), mat=4))
        sep = ease(t, 2.0, .8)
        for k, x in enumerate((-.1, .9)):
            gc = (x + (-.3 if k == 0 else .3) * sep, .44 + s * .8 * .93, 3.35); R = face_cam(gc, cam, (0, 1, 0)) @ rotm(0, (.5 if k == 0 else -.5) * (1 - sep), 0)
            o += blob(gc, s * .8, R, col=[(.55, .6, 1), (1, .6, .75)][k], astro=False, squint=.3 + .3 * sep, smile=sep < .5)
            o.append(E(part(gc, R, (0, .78 * s * .8, 0)), (.32 * s, .06 * s, .32 * s), R, (.35, .3, .3) if k == 0 else (.85, .85, .9), mat=4))
        if sep < .9:
            hy = 1.55 + .05 * math.sin(t * 3); sp = .25 * sep
            for k in (-1, 1): o.append(E((.4 + k * (.09 + sp), hy, 3.3), .11, None, (1, .2, .3), emit=1.2)); o.append(BX((.4 + k * (.045 + sp), hy - .1, 3.3), (.1, .1, .03), rotm(0, 0, .785), (1, .2, .3), emit=1.2))
        bc = stand(lerp(-.75, .4, sep), 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.2)
    else:
        sky = 3.3; light = ((-200, 120, -250), (1.5, 1.1, .8), (.25, .2, .2)); o.append(BX((0, -.05, 3), (6, .05, 6), None, (.4, .3, .22), mat=4))
        o.append(BX((.3, .45, 3.6), (1.2, .04, .45), None, (.95, .95, .97), mat=8)); o.append(BX((.3, .22, 3.6), (1.1, .22, .4), None, (.4, .28, .18), mat=4))
        o.append(E((.3, .6, 3.6), (.25, .12, .25), None, (1, .6, .75), mat=13)); o.append(E((.3, .78, 3.6), .03, None, (1, .8, .3), emit=4))
        for k, (x, z) in enumerate(((-.9, 4.2), (-.4, 4.4), (1.2, 4.3), (1.6, 4.0), (.8, 4.5))): balloon(o, (x, 1.6 + .2 * (k % 2) + .05 * math.sin(t + k), z), [(1, .3, .4), (.3, .7, 1), (1, .85, .2), (.5, 1, .5), (.8, .4, 1)][k])
        tw = ease(t, 1.5, 4); tc = (lerp(2.5, -2.5, tw), .25 + .12 * abs(math.sin(t * 5)), 2.6)
        o.append(E(tc, .22, rotm(t * 4, 0, t * 3), (.55, .45, .3), fade=.7))
        bc = stand(-.6, 2.4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.4, smile=False); party_hat(o, bc, R)
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.0, 3.6)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "TIME TRAVEL?")
        y = int(lerp(2026, 3026, ease(t, st[1] + .2, 2))); ttext(cr, f"YEAR: {y}", W / 2, 260, 110, (.7, .6, 1), t, st[1] + .2)
    elif i == 1:
        ttext(cr, "GO FAST =", W / 2, 230, 116, WH, t, .4); ttext(cr, "TIME SLOWS DOWN", W / 2, 345, 96, CY, t, 1.2)
    elif i == 2:
        ttext(cr, "ASTRONAUTS AGE", W / 2, 230, 100, WH, t, .4); ttext(cr, "A TINY BIT SLOWER", W / 2, 345, 90, Y, t, 1.2)
    elif i == 3:
        ttext(cr, "GRANDFATHER", W / 2, 230, 116, Y, t, .4); ttext(cr, "PARADOX", W / 2, 345, 120, RD, t, 1.0)
    elif i == 4:
        ttext(cr, "GOING BACK?", W / 2, 230, 116, WH, t, .4); ttext(cr, "PROBABLY NOT", W / 2, 345, 110, RD, t, 1.4)
    elif i == 5:
        ttext(cr, "PARTY, 2009", W / 2, 230, 116, Y, t, .4); ttext(cr, "GUESTS: 0", W / 2, 345, 116, RD, t, st[1] + .1)
    else:
        ttext(cr, "FORWARDS: A BIT", W / 2, 240, 100, CY, t, .4, st[1] - .1); ttext(cr, "BACKWARDS: NO", W / 2, 355, 100, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EVERYONE", "JUMPED AT ONCE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
