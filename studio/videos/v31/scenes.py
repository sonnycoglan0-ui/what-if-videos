import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
RUST = (.5, .25, .12)

def angel(o, c, sc=1.):
    o.append(BX((c[0], c[1] + 2.5 * sc, c[2]), (.35 * sc, 2.5 * sc, .25 * sc), None, RUST, mat=4))
    o.append(E((c[0], c[1] + 5.3 * sc, c[2]), .35 * sc, None, RUST, mat=4))
    o.append(BX((c[0], c[1] + 4.0 * sc, c[2]), (6.0 * sc, .45 * sc, .12 * sc), rotm(0, 0, 0), RUST, mat=4))
def giant(o, x, z, k, t, R=None, **kw):
    gs = s * k; bc = (x, gs * .93, z)
    o += blob(bc, gs, R if R is not None else rotm(0, 0, 0), astro=False, **kw); return bc

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -5.0); tgt = (0, 1.0, 3)
    if i in (0, 6):
        o.append(ground((.3, .5, .2))); o += town(2, 34, n=34, seed=4, spread=26)
        angel(o, (-5, 0, 22), 1.2)
        cam = (.5 + d[0], 2 + d[1], -32); tgt = (0, 14, 40)
        G = s * 45; bc = (4, G * .93, 62); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3 if i == 0 else -.2, 0)
        o += blob(bc, G, R, astro=False, smile=True)
        if i == 6: dp = (bc[0] + .5, bc[1] + G * .98 + 3, bc[2] - 4); o += duck(dp, 4.0, face_cam(dp, cam, (0, 1, 0)))
        B.PROJ["angel"] = project(cam, tgt, fov, (-5, 7, 22))
        B.FOCUS['d'] = 50; B.FOCUS['k'] = .05
    elif i == 1:
        light = LAB; lab_set(o); sd = light[0]
        g = ease(t, 1.0, 1.5)
        o.append(BX((-.75, .25, 3), (.25, .25, .25), None, (.95, .7, .2), mat=13))
        sz = lerp(.25, .5, g); o.append(BX((.45, sz, 3.2), (sz, sz, sz), None, (.95, .7, .2), mat=13))
        bc = stand(-.15, 1.4); o += blob(bc, s * .7, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * g)
        cam = (.1 + d[0], 1.4 + d[1], -3.6); tgt = (0, .6, 2.8)
        B.PROJ["c1"] = project(cam, tgt, fov, (-.75, .6, 3)); B.PROJ["c2"] = project(cam, tgt, fov, (.45, 2 * sz + .1, 3.2))
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    elif i == 2:
        o.append(ground((.3, .5, .2))); o += town(4, 50, n=30, seed=5, spread=26)
        sq = ease(t, 1.5, 2.5)
        cam = (.5 + d[0], 3 + d[1], -22); tgt = (0, 7, 30)
        bc = (2, s * 18 * .93 * (1 - .3 * sq), 34); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s * 18, R, astro=False, stretch=1 - .3 * sq, squint=.7 * sq, smile=sq < .4)
        rr = np.random.default_rng(3)
        for k in range(12):
            a = rr.uniform(0, 6.28); ln = rr.uniform(3, 9) * sq
            o.append(BX((2 + (8 + ln / 2) * math.cos(a), .03, 34 + (8 + ln / 2) * math.sin(a) * .6), (ln / 2 + .01, .03, .12), rotm(0, -a, 0), (.08, .06, .05)))
        B.FOCUS['d'] = 50; B.FOCUS['k'] = .05
    elif i == 3:
        o.append(ground((.3, .5, .2))); o += town(4, 50, n=24, seed=6, spread=26)
        fall = ease(t, st[1] + 1.5, 1.2)
        cam = (.5 + d[0], 3 + d[1], -24); tgt = (2 * fall, 8 - 2 * fall, 30)
        sway = .12 * math.sin(t * 1.5) * (1 - fall)
        gs = s * 14; bc = (2 + 4 * fall, gs * .93 * 1.6 * (1 - fall) + gs * .93 * fall, 34)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -sway - 1.45 * fall)
        o += blob(bc, gs, R, astro=False, stretch=1.6 - .6 * fall, squint=.4 + .6 * ease(t, st[1], 1.5), smile=False)
        B.FOCUS['d'] = 50; B.FOCUS['k'] = .05
    elif i == 4:
        sky = 5; light = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3)); sd = light[0]
        o.append(BX((0, -4.5, 0), (3000, .5, 3000), None, (.7, .68, .55), mat=8))
        wc = (lerp(5, -2, ease(t, .5, 9)), 1.0 + .3 * math.sin(t * .7), 9)
        o += dolphin(wc, 4.0, rotm(0, math.pi, .05 * math.sin(t)))
        bc = (-.5, .55 + .1 * math.sin(t), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (.3 + d[0], .6 + d[1], -3.8); tgt = (0, .8, 5)
        B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .25
    elif i == 5:
        light = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2)); sd = light[0]
        o += [BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, (.82, .78, .66), mat=8)]
        o.append(BX((.45, 1.0, 5.88), (.08, 1.0, .01), None, (.95, .92, .8), mat=13))
        for k in range(11): o.append(BX((.45 - .05, .1 + k * .18, 5.86), (.04 if k % 5 else .07, .006, .005), None, (.1, .1, .1)))
        ev = ease(t, st[1] + .3, 1.5)
        bc = stand(-.1, 5.2, .12); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, stretch=1.08 - .08 * ev)
        o.append(BX((.25, bc[1] + s * .93 * (1.08 - .08 * ev) + .03, 5.8), (.22, .008, .02), None, (.9, .2, .2), emit=.4))
        cam = (.2 + d[0], 1.1 + d[1], 1.6); tgt = (0, .85, 5.8)
        B.FOCUS['d'] = 3.0; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU WERE", "100 M TALL?")
        ax, ay = B.PROJ.get("angel", (200, 900))
        label(cr, "ANGEL OF THE NORTH", clamp(ax + 120, 260, W - 260), ay - 160, ax, ay, t, st[1] + .3)
        ttext(cr, "5× TALLER", W / 2, 260, 120, Y, t, st[1] + .6)
    elif i == 1:
        x1, y1 = B.PROJ.get("c1", (300, 900)); x2, y2 = B.PROJ.get("c2", (700, 800))
        ttext(cr, "1×", x1, y1 - 60, 80, WH, t, .4); ttext(cr, "2× TALL", x2, y2 - 60, 64, Y, t, 1.6)
        ttext(cr, "8× HEAVIER", x2, y2 - 140, 72, RD, t, st[1] + .4)
        ttext(cr, "WEIGHT GROWS", W / 2, 240, 104, WH, t, .4, st[1] - .1)
        ttext(cr, "FASTER THAN STRENGTH", W / 2, 350, 76, Y, t, 1.2, st[1] - .1)
    elif i == 2:
        n = int(lerp(0, 13000, ease(t, .4, 2)))
        ttext(cr, f"{n:,} TONNES", W / 2, 250, 120, Y, t, .4)
        ttext(cr, "KNACKERED.", W / 2, 370, 110, RD, t, st[1] + 1.2)
    elif i == 3:
        ttext(cr, "HEART: STRUGGLING", W / 2, 240, 90, RD, t, .4, st[1] - .1)
        ttext(cr, "STOOD UP TOO QUICK", W / 2, 240, 84, Y, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "WATER HOLDS IT UP", W / 2, 240, 90, CY, t, .5, st[1] - .1)
        ttext(cr, "BLUE WHALE:", W / 2, 240, 104, WH, t, st[1] + .1)
        ttext(cr, "100+ TONNES", W / 2, 355, 110, Y, t, st[1] + .5)
    elif i == 5:
        ttext(cr, "MORNING YOU:", W / 2, 240, 104, Y, t, .4, st[1] + .2)
        ttext(cr, "+1 CM TALLER", W / 2, 355, 110, CY, t, .9, st[1] + .2)
        ttext(cr, "SPINE SQUASHES", W / 2, 240, 100, WH, t, st[1] + .4)
    elif i == 6:
        ttext(cr, "LOVELY VIEW", W / 2, 240, 110, Y, t, .4, st[1] - .1)
        ttext(cr, "TERRIBLE KNEES", W / 2, 355, 100, RD, t, 1.1, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF HUMANS", "HAD TAILS?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
