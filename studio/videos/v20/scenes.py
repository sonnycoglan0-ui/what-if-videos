import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
VSUN = (-80, 120, 60)
VEN = (VSUN, (1.6, 1.05, .55), (.32, .2, .1))
ROCK = (.36, .3, .24)

def venus_ground(o, seed=2):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, ROCK, mat=8))
    rr = np.random.default_rng(seed)
    for k in range(18):
        x, z = rr.uniform(-9, 9), rr.uniform(2, 25); r = rr.uniform(.3, 1.3)
        if abs(x) < 2 and z < 5: continue
        o.append(E((x, r * .1, z), (r, r * .35, r * .8), rotm(rr.uniform(0, .3), rr.uniform(0, 3), 0), tuple(np.array(ROCK) * rr.uniform(.7, 1.1)), mat=4))
def heat_suit(bc, s, R, **kw):
    o = blob(bc, s, R, astro=False, **kw); o.append(E(bc, s * 1.32, None, (1, .85, .4), fade=.18, mat=3))
    o.append(E(part(bc, R, (0, -.15 * s, .95 * s)), (.55 * s, .6 * s, .3 * s), R, (.85, .85, .88), mat=13))
    return o
def lander(c, t):
    G = (.7, .7, .72)
    o = [E((c[0], c[1] + .9, c[2]), (.7, .7, .7), None, G, mat=13), E((c[0], c[1] + .35, c[2]), (1.1, .12, 1.1), None, (.6, .6, .62), mat=13),
         E((c[0], c[1] + 1.75, c[2]), (.35, .3, .35), None, (.55, .55, .58), mat=13)]
    for k in range(6):
        a = k * math.pi / 3; o.append(BX((c[0] + 1.25 * math.cos(a), c[1] + .22, c[2] + 1.25 * math.sin(a)), (.4, .02, .18), rotm(0, -a, -.2), (.7, .7, .72)))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = VEN; sky = 1.4; sd = VSUN
    d = drift(t, .06, .35, i * 3)
    cam = (.4 + d[0], 1.6 + d[1], -5.5); tgt = (0, .7, 3)
    if i in (0, 6):
        sky = 0; light = ((-300, 120, -250), (2.0, 1.9, 1.8), (.02, .02, .03)); sd = light[0]
        o.append(E((3.2, .5, 9), 3.0, rotm(0, t * .05, .05), (.78, .62, .32), mat=4))
        o.append(E((-4.5, 1.2, 12), 3.2, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        bc = (-.2, -1.3 + .1 * math.sin(t), -5.0); R = face_cam(bc, (0, .5, -13), (0, 1, 0))
        o += heat_suit(bc, s, R, smile=i == 0, squint=.5 * (i == 6))
        cam = (0 + d[0], .5 + d[1], -13); tgt = (0, 0, 5)
        B.PROJ["venus"] = project(cam, tgt, fov, (3.2, -2.9, 9)); B.PROJ["earth"] = project(cam, tgt, fov, (-4.5, -2.4, 12))
    elif i == 1:
        venus_ground(o)
        melt = ease(t, 1.5, 4)
        o.append(BX((1.0, .15 * (1 - melt) + .02, 1.5), (.35 + .3 * melt, .15 * (1 - melt) + .02, .2 + .25 * melt), None, (.55, .56, .6), mat=13))
        bc = stand(-.6, 1.0, 0); o += heat_suit(bc, s, face_cam(bc, cam, (0, 1, 0)), squint=.6 * ease(t, 2, 2), smile=False)
        for k in range(3):
            ph = (t * .8 + k * .33) % 1; o.append(E(part(bc, np.eye(3), ((k - 1) * .2, .1 - ph * .4, -.42)), .04, None, (.75, .9, 1), fade=.8 * (1 - ph)))
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .45
    elif i == 2:
        venus_ground(o, 3)
        sq = ease(t, 1.0, 1.5)
        bc = (0, .12 + s * .93 * (1 - .62 * sq), 1.0); R = face_cam(bc, cam, (0, 1, 0))
        o += heat_suit(bc, s, R, stretch=1 - .62 * sq, squint=.8 * sq, smile=False)
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .45
    elif i == 3:
        venus_ground(o, 4)
        bc = stand(0, 1.0, 0); R = face_cam(bc, cam, (0, 1, 0)); o += heat_suit(bc, s, R, squint=.4)
        eat = ease(t, 2.0, 5.0)
        o.append(BX(part(bc, R, (.25, .8, 0)), (.015, .55, .015), R, (.3, .3, .3)))
        uc = part(bc, R, (.25, 1.35, 0))
        for k in range(12):
            if k / 12 < 1 - eat * .85:
                a = k * math.pi / 6; o.append(E((uc[0] + .45 * math.cos(a), uc[1] - .05, uc[2] + .45 * math.sin(a)), (.28, .06, .28), rotm(0, -a, .25), (.15, .3, .7)))
        rr = np.random.default_rng(3)
        for k in range(50):
            x, z = rr.uniform(-3, 3), rr.uniform(-.5, 5); ph = (t * 1.5 + rr.random()) % 1
            o.append(E((x, 5 * (1 - ph), z), (.02, .14, .02), None, (.85, 1, .4), emit=.4, fade=.6))
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .45
    elif i == 4:
        venus_ground(o, 5)
        u = ease(t, .5, 8)
        sp = (lerp(-60, -40, u), lerp(-4, 14, u), 140); light = (sp, (1.7, 1.0, .5), (.28, .18, .1)); sd = sp
        o.append(E(sp, 5.5, None, (2.0, 1.3, .7), emit=2.0))
        bc = stand(.9, 1.0, 0); o += heat_suit(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.4, 0), squint=.3)
        cam = (1.0 + d[0], 1.6 + d[1], -5.5); tgt = (-2.0, 2.2, 20)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .4
        B.PROJ["sun"] = project(cam, tgt, fov, sp)
    elif i == 5:
        venus_ground(o, 6); o += lander((.6, 0, 3.0), t)
        bc = stand(-1.5, 1.6, 0); o += heat_suit(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        cam = (.4 + d[0], 2.0 + d[1], -6); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU", "LIVED ON VENUS?")
        vx, vy = B.PROJ.get("venus", (700, 1100)); ex, ey = B.PROJ.get("earth", (250, 900))
        ttext(cr, "VENUS", clamp(vx, 200, W - 200), vy + 40, 54, Y, t, st[1] + .3, st[2] - .1)
        ttext(cr, "EARTH", clamp(ex, 160, W - 160), ey + 40, 46, WH, t, st[1] + .6, st[2] - .1)
        ttext(cr, "SOUNDS FRIENDLY...", W / 2, 260, 86, Y, t, st[2])
    elif i == 1:
        tv = int(lerp(0, 465, ease(t, .6, 2.0)))
        ttext(cr, f"{tv}°C", W / 2, 260, 170, RD, t, .5, st[1] + 1.5)
        ttext(cr, "LEAD: MELTING", W / 2, 400, 86, Y, t, 3.5, st[1] + 1.5)
        ttext(cr, "HOTTER THAN MERCURY", W / 2, 260, 86, Y, t, st[1] + 1.6)
    elif i == 2:
        ttext(cr, "THE AIR", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "= ~900 M UNDERWATER", W / 2, 360, 76, WH, t, 1.6, st[1] - .1)
        ttext(cr, "FLATTER THAN A STOTTIE", W / 2, 260, 80, RD, t, st[1] + .3)
    elif i == 3:
        ttext(cr, "ACID RAIN", W / 2, 240, 140, Y, t, .5, st[1] - .1)
        ttext(cr, "(sulfuric acid clouds)", W / 2, 360, 60, WH, t, 1.6, st[1] - .1)
        ttext(cr, "BROLLY: DISSOLVED", W / 2, 260, 96, RD, t, st[1] + .4)
    elif i == 4:
        ttext(cr, "1 DAY > 1 YEAR", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "SUN RISES IN THE", W / 2, 240, 86, WH, t, st[1] + .2); ttext(cr, "WEST", W / 2, 360, 140, CY, t, st[1] + .8)
        sx, sy = B.PROJ.get("sun", (300, 800))
        ttext(cr, "W", 120, 1000, 70, WH, t, st[1] + 1.0); ttext(cr, "E", W - 120, 1000, 70, WH, t, st[1] + 1.0)
    elif i == 5:
        ttext(cr, "VENERA 13 (1982)", W / 2, 240, 96, Y, t, .5)
        m = int(lerp(0, 127, ease(t, 2.0, 3.0)))
        ttext(cr, f"SURVIVED: {m} MIN", W / 2, 360, 86, WH, t, 2.0)
        ttext(cr, "PROPER LEGEND", W / 2, 470, 80, CY, t, st[1] + 2.0)
    elif i == 6:
        ttext(cr, "LIVE THERE?", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        ttext(cr, "ABSOLUTELY NOT.", W / 2, 360, 110, RD, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF WE BUILT", "A LIFT TO SPACE?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
