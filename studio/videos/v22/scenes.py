import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.02, .02, .03))
JUP_IN = ((-50, 200, -80), (1.5, 1.2, .85), (.35, .26, .17))

def clouds(o, t, sp, seed, cols=((.85, .72, .55), (.7, .5, .35), (.95, .9, .8)), n=16, dark=1.0):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-9, 9), rr.uniform(1, 18); ph = (rr.random() + t * sp / 30) % 1
        y = -14 + ph * 30
        if abs(x) < 1.6 and z < 4: x += 3.2 * np.sign(x + .01)
        c = np.array(cols[k % len(cols)]) * dark
        o.append(E((x, y, z), (rr.uniform(2, 4), rr.uniform(.6, 1.2), rr.uniform(1.5, 3)), None, tuple(c), mat=15))
def streaks(o, t, n=30, sp=40, col=(1, .95, .85), seed=1):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-3, 3), rr.uniform(-1, 4)
        if abs(x) < .7 and abs(z) < .7: continue
        y = -6 + ((rr.random() + t * sp / 12) % 1) * 12
        o.append(E((x, y, z), (.012, .5, .012), None, col, emit=.8, fade=.5))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = JUP_IN; sky = 1.2; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -5.5); tgt = (0, 0, 3)
    if i in (0, 3, 5, 6):
        sky = 0; light = SPL; sd = light[0]
        if i == 0:
            o.append(E((3.4, -1.0, 12), 5.5, rotm(.05, t * .06, 0), (1, 1, 1), mat=18))
            o.append(E((-1.6, 3.2, 8), .5, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
            bc = (-.9, -.35 + .08 * math.sin(t * 1.3), -1.0); cam = (0 + d[0], .3 + d[1], -9); tgt = (0, .2, 5)
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .15 * math.sin(t * .7)), astro=True)
            B.PROJ["jup"] = project(cam, tgt, fov, (3.4, -1.0, 12)); B.PROJ["earth"] = project(cam, tgt, fov, (-1.6, 2.4, 8))
        elif i == 3:
            o.append(E((0, 0, 10), 6.0, rotm(.0, -.1 + t * .015, 0), (1, 1, 1), mat=18))
            e_in = ease(t, st[0] + .3 if False else 1.0, 1.5)
            o.append(E((lerp(-9, -1.2, e_in), -1.3, 3.6), .55, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
            bc = (-2.2, 2.8, -2.0); cam = (0 + d[0], 0 + d[1], -11); tgt = (0, -.3, 5)
            o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.3)
            B.PROJ["grs"] = project(cam, tgt, fov, (2.0, -2.2, 4.6)); B.PROJ["earth"] = project(cam, tgt, fov, (-1.2, -2.0, 3.6))
        elif i == 5:
            o.append(E((0, 0, 12), (6.0, 5.4, 6.0), rotm(.05, t * .45, 0), (1, 1, 1), mat=18))
            rk = (-.6, -1.6, 1.0); o.append(E(rk, (.9, .5, .8), rotm(.2, .5, 0), (.75, .66, .35), mat=4))
            fall = ease(t, 3.2, .5)
            bc = (rk[0] + .1 + .25 * fall, rk[1] + .45 + s * .93 * (1 - .3 * fall), rk[2]); cam = (.2 + d[0], -.6 + d[1], -9); tgt = (0, -.6, 5)
            Rb = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -1.4 * fall + .25 * math.sin(t * 5) * (1 - fall))
            o += blob(bc, s, Rb, astro=True, squint=.7)
            B.PROJ["jup"] = project(cam, tgt, fov, (0, 5.8, 12)); B.PROJ["blob"] = project(cam, tgt, fov, bc)
        else:
            o.append(E((3.0, -.5, 16), 5.5, rotm(.05, t * .06, 0), (1, 1, 1), mat=18))
            bc = (-.7, -.05 + .08 * math.sin(t * 1.2), -.8); cam = (0 + d[0], .3 + d[1], -8); tgt = (0, 0, 5)
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.4)
            dp = (.05, -.4 + .06 * math.sin(t * 1.5 + 1), -1.2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
        B.FOCUS['d'] = 9; B.FOCUS['k'] = .15
    elif i == 1:
        clouds(o, t, 4, 11)
        bc = (0, .1 * math.sin(t * 2), 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.25, 0, .2 * math.sin(t))
        o += blob(bc, s, R, astro=True, squint=.4 * ease(t, 4.5, 1))
        cam = (.3 + d[0], 1.4 + d[1], -4.5); tgt = (0, -.3, 2)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .3
    elif i == 2:
        clouds(o, t, 9, 12, cols=((.8, .74, .55), (.72, .62, .4), (.9, .86, .7)))
        streaks(o, t)
        stink = ease(t, LS(2)[1] - .5 if False else 4.8, 1.0)
        bc = (0, 0, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=True, squint=.3 + .6 * stink, smile=stink < .5, stretch=1.08)
        for k in range(6):
            ph = (t * .5 + k / 6) % 1
            o.append(E((-.9 + .36 * k, -.5 + ph * 1.8, -.5), (.06, .18, .06), rotm(0, 0, .5 * math.sin(t * 3 + k)), (.45, .9, .2), emit=.25, fade=.55 * stink * (1 - ph)))
        cam = (0 + d[0], .6 + d[1], -4.2); tgt = (0, 0, 2)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .3
    elif i == 4:
        heat = ease(t, .5, 7)
        light = ((-50, 200, -80), (1.6, .8 + .1 * (1 - heat), .35), (.4, .12, .05)); sd = light[0]
        sky = 1.4
        clouds(o, t, 3, 13, cols=((.7, .35, .15), (.5, .2, .1), (.85, .45, .2)), dark=1 - .4 * heat)
        sq = ease(t, 1.5, 6)
        bc = (0, -.15 * sq, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=True, stretch=1 - .45 * sq, squint=.4 + .5 * sq, smile=False, red=heat)
        cam = (0 + d[0], .8 + d[1], -4.5); tgt = (0, -.1, 2)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU FELL", "INTO JUPITER?")
        jx, jy = B.PROJ.get("jup", (800, 1100)); ex, ey = B.PROJ.get("earth", (300, 600))
        ttext(cr, "JUPITER", clamp(jx, 220, W - 220), clamp(jy, 600, 1300), 64, Y, t, st[1] + .3, st[2] - .1)
        ttext(cr, "EARTH", clamp(ex, 160, W - 160), ey + 50, 46, WH, t, st[1] + .6, st[2] - .1)
        ttext(cr, "11× WIDER", W / 2, 260, 120, Y, t, st[1] + 1.6, st[2] - .1)
        ttext(cr, "HERE WE GO...", W / 2, 260, 96, CY, t, st[2])
    elif i == 1:
        ttext(cr, "NO GROUND", W / 2, 250, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "JUST MORE GAS", W / 2, 370, 80, WH, t, 1.8, st[1] - .1)
        ttext(cr, "SINKING...", W / 2, 260, 110, CY, t, st[1] + .3)
    elif i == 2:
        g = lerp(1, 2.5, ease(t, .5, 2))
        ttext(cr, f"GRAVITY ×{g:.1f}", W / 2, 250, 120, Y, t, .4, st[1] - .1)
        ttext(cr, "AMMONIA CLOUDS", W / 2, 250, 100, Y, t, st[1] + .2)
        ttext(cr, "PHWOAR.", W / 2, 370, 110, (.55, 1, .3), t, st[1] + 2.2)
    elif i == 3:
        gx, gy = B.PROJ.get("grs", (800, 1100)); ex, ey = B.PROJ.get("earth", (400, 1100))
        ttext(cr, "THE GREAT RED SPOT", W / 2, 250, 86, Y, t, .5, st[1] - .1)
        label(cr, "EARTH FOR SCALE", clamp(ex, 260, W - 260), ey - 220, ex, ey - 40, t, 2.2, st[1] - .1)
        y = int(lerp(0, 350, ease(t, st[1] + .2, 2.0)))
        ttext(cr, f"RAGING {y}+ YEARS", W / 2, 250, 96, Y, t, st[1] + .2)
    elif i == 4:
        p = int(lerp(1, 1000, ease(t, .5, 6)) ** 1.0)
        ttext(cr, f"PRESSURE ×{p:,}", W / 2, 250, 96, RD, t, .5, st[1] - .1)
        ttext(cr, "TEMP: RISING", W / 2, 360, 76, Y, t, 2.0, st[1] - .1)
        ttext(cr, "CRUSHED + COOKED", W / 2, 260, 100, RD, t, st[1] + .2)
        ttext(cr, "(long before the core)", W / 2, 370, 60, WH, t, st[1] + 1.0)
    elif i == 5:
        h = int(lerp(0, 10, ease(t, .4, 1.6)))
        ttext(cr, f"1 DAY ≈ {h} HOURS", W / 2, 250, 110, Y, t, .4, st[1] - .1)
        ttext(cr, "FASTEST SPINNER", W / 2, 250, 100, Y, t, st[1] + .2)
        ttext(cr, "SO IT BULGES", W / 2, 370, 80, CY, t, st[1] + 1.2)
        bx, by = B.PROJ.get("blob", (400, 1000))
        if t > 3.3: ttext(cr, "*dizzy*", clamp(bx + 40, 200, W - 200), by - 190, 56, WH, t, 3.4, 5.5)
    elif i == 6:
        ttext(cr, "FALL IN?", W / 2, 240, 120, WH, t, .5, st[1] - .1)
        ttext(cr, "NOT A CHANCE.", W / 2, 370, 110, RD, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF", "BEES DISAPPEARED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
