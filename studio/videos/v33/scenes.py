import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
DUSK = ((-100, 25, 300), (1.8, 1.2, .8), (.3, .22, .28))

def mozzie(c, s_, R, t, col=(.25, .22, .2), bite=True):
    o = [E(c, (.5 * s_, .07 * s_, .07 * s_), R, col, mat=13), E(part(c, R, (.42 * s_, .05 * s_, 0)), (.1 * s_, .09 * s_, .09 * s_), R, col, mat=13)]
    o.append(E(part(c, R, (.25 * s_, .06 * s_, 0)), (.14 * s_, .1 * s_, .1 * s_), R, col, mat=13))
    if bite: o.append(BX(part(c, R, (.68 * s_, -.02 * s_, 0)), (.16 * s_, .008 * s_, .008 * s_), R @ rotm(0, 0, -.3), (.1, .1, .1)))
    for ez in (-1, 1):
        fl = .5 * math.sin(t * 60 + ez)
        o.append(E(part(c, R, (.25 * s_, .12 * s_, ez * .3 * s_)), (.12 * s_, .01 * s_, .3 * s_), R @ rotm(ez * fl, 0, 0), (.85, .9, 1), mat=3, fade=.35))
        for k in range(3):
            o.append(BX(part(c, R, ((.15 + .1 * k) * s_, -.18 * s_, ez * .18 * s_)), (.006 * s_, .2 * s_, .006 * s_), R @ rotm(ez * .6, 0, .3 * (k - 1)), col))
    return o
def swarm(o, t, n, ctr, rad, sc=.12, seed=2, col=(.25, .22, .2)):
    rr = np.random.default_rng(seed)
    for k in range(n):
        a = t * rr.uniform(1, 2) + rr.uniform(0, 6.28); r = rad * rr.uniform(.5, 1.1)
        c = (ctr[0] + r * math.cos(a), ctr[1] + .3 * math.sin(t * 3 + k) + rr.uniform(-.4, .5), ctr[2] + r * math.sin(a) * .6)
        o += mozzie(c, sc, rotm(0, -a - math.pi / 2, 0), t + k, col)
def pond(o, seed=1):
    o.append(ground((.22, .35, .16))); o.append(E((0, -.02, 5), (5, .05, 4), None, (.1, .25, .3), mat=16))
    rr = np.random.default_rng(seed)
    for k in range(40):
        a = rr.uniform(0, 6.28); r = rr.uniform(4.6, 5.6)
        o.append(E((r * math.cos(a), .45, 5 + r * .8 * math.sin(a)), (.02, .45, .02), rotm(0, 0, rr.uniform(-.2, .2)), (.35, .45, .2)))
    for k in range(4): o += tree_r((rr.uniform(-12, 12), 0, rr.uniform(14, 22)), 1.4, seed=k)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DUSK; sky = 3.3; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -3.0); tgt = (0, .8, 3)
    if i in (0, 6):
        pond(o)
        bc = stand(-.2, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.4 if i == 0 else 0)
        if i == 0: swarm(o, t, 9, (bc[0], bc[1] + .4, bc[2]), .9)
        else:
            dp = stand(.85, 1.3, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
            o += frog((-1.2, .15, 2.2), .45, rotm(0, math.pi - .4, 0))
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .4
    elif i == 1:
        light = LAB; sky = 3; lab_set(o); sd = light[0]
        mc = (.1, 1.3 + .05 * math.sin(t * 3), 2.0); o += mozzie(mc, 1.6, rotm(0, math.pi + .5, .1), t)
        bc = stand(-.9, 1.0); o += blob(bc, s * .8, face_cam(bc, mc, (0, 1, 0)), astro=False, squint=.5, smile=False)
        cam = (.2 + d[0], 1.4 + d[1], -1.6); tgt = (0, 1.0, 2.2)
        B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .35
    elif i == 2:
        sky = 3; light = DAY; sd = SUN; o.append(ground((.3, .5, .2)))
        o += flower((.5, 0, 3), .9, (1, .5, .7))
        mf = (-.35, 1.45 + .08 * math.sin(t * 2), 2.6); o += mozzie(mf, 1.0, rotm(0, math.pi, 0), t)
        mm = (.35, 1.0 + .03 * math.sin(t * 2), 2.9); o += mozzie(mm, .9, rotm(0, 0, .4), t, col=(.32, .3, .26), bite=False)
        
        cam = (.1 + d[0], 1.3 + d[1], -1.0); tgt = (0, 1.15, 2.8)
        B.PROJ["f"] = project(cam, tgt, fov, mf); B.PROJ["m"] = project(cam, tgt, fov, mm)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .3
    elif i == 3:
        pond(o, 2); jump = (t * .5) % 1
        fc = (.9, -.2 + 1.6 * math.sin(jump * math.pi), 4.0); o.append(E(fc, (.35, .14, .1), rotm(0, 0, 1.5 - 3 * jump), (1, .5, .15), mat=13))
        o.append(E(part(fc, rotm(0, 0, 1.5 - 3 * jump), (-.38, 0, 0)), (.12, .12, .02), rotm(0, 0, 1.5 - 3 * jump), (1, .5, .15)))
        o.append(E((-1.0, .02, 3.2), (.5, .02, .5), None, (.2, .55, .2))); o += frog((-1.0, .2, 3.2), .45, rotm(0, math.pi - .3, 0))
        tg = ease(t, st[1] + .5, .3) * (1 - ease(t, st[1] + .9, .3))
        o.append(BX((-.55 - .25 * tg, .35, 3.0), (.25 * tg + .01, .02, .02), None, (.9, .4, .5)))
        swarm(o, t, 4, (0, 1.0, 3.2), 1.0, sc=.1)
        bc = stand(.0, 1.6, .12); o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False)
        cam = (.3 + d[0], 1.3 + d[1], -2.6); tgt = (0, .6, 3.5)
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .35
    elif i == 4:
        light = LAB; sky = 3; lab_set(o); sd = light[0]
        n_show = int(lerp(1, 20, ease(t, .4, 2.5)))
        for k in range(20):
            if k >= n_show: break
            x, y = -1.4 + (k % 5) * .7, .6 + (k // 5) * .55
            bad = k in (6, 13)
            o += mozzie((x, y + .04 * math.sin(t * 3 + k), 3.0), .38, rotm(0, math.pi, 0), t + k, col=(.7, .12, .1) if (bad and t > st[1]) else (.25 + .02 * (k % 4), .22, .2))
        cam = (0 + d[0], 1.4 + d[1], -1.2); tgt = (0, 1.4, 3)
        B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .2
    elif i == 5:
        sky = 3; light = DAY; sd = SUN; o.append(ground((.3, .5, .2)))
        for k in range(4): o += tree_r((-6 + k * 4, 0, 12 + (k % 2) * 3), 1.3, seed=k)
        hold = ease(t, st[1] + .3, .5) * (1 - ease(t, st[1] + 2.4, .4))
        bc = stand(-.2, 1.6); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s * (1 + .08 * hold), R, astro=False, squint=.7 * hold, smile=hold < .3, red=.5 * hold)
        for k in range(5):
            ph = (t * .5 + k / 5) % 1 * (1 - hold)
            if ph > 0: o.append(E(part(bc, R, (.35 * s + ph * 1.2, -.1 * s + ph * .5, -.9 * s - ph * .3)), .06 + .14 * ph, None, (.75, .75, .78), mat=15, fade=.6 * (1 - ph)))
        swarm(o, t, 5, (bc[0] + 1.0, bc[1] + .4, bc[2]), .6, sc=.12)
        cam = (.3 + d[0], 1.0 + d[1], -2.6); tgt = (.2, .9, 3)
        B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF MOSQUITOES", "WENT EXTINCT?")
        ttext(cr, "WOULD ANYONE CARE?", W / 2, 260, 84, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "DEADLIEST ANIMAL", W / 2, 240, 96, RD, t, .4, st[1] - .1)
        ttext(cr, "ON EARTH", W / 2, 355, 100, WH, t, .9, st[1] - .1)
        ttext(cr, "MALARIA:", W / 2, 230, 104, WH, t, st[1] + .1)
        ttext(cr, "100,000s A YEAR", W / 2, 345, 96, Y, t, st[1] + .6)
    elif i == 2:
        fx, fy = B.PROJ.get("f", (250, 700)); mx, my = B.PROJ.get("m", (600, 800))
        ttext(cr, "FEMALE: BITES", clamp(fx, 230, W - 230), fy - 170, 64, RD, t, .4)
        ttext(cr, "MALE: NECTAR", clamp(mx, 230, W - 230), my - 170, 64, Y, t, st[1] + .1)
        ttext(cr, "PROPER GENTLEMEN", W / 2, 240, 84, CY, t, st[1] + 2.0)
    elif i == 3:
        ttext(cr, "SNACK FOR FISH,", W / 2, 230, 96, Y, t, .4)
        ttext(cr, "FROGS + BIRDS", W / 2, 345, 100, WH, t, 1.2)
    elif i == 4:
        n = int(lerp(0, 3000, ease(t, .4, 2.5)))
        ttext(cr, f"{n:,}+ KINDS", W / 2, 230, 120, Y, t, .4, st[1] - .1)
        ttext(cr, "A FEW HUNDRED", W / 2, 230, 104, RD, t, st[1] + .1)
        ttext(cr, "BITE PEOPLE", W / 2, 345, 100, WH, t, st[1] + .5)
    elif i == 5:
        ttext(cr, "THEY SMELL YOUR", W / 2, 230, 96, WH, t, .4, st[1] - .1)
        ttext(cr, "BREATH (CO2)", W / 2, 345, 104, Y, t, 1.0, st[1] - .1)
        ttext(cr, "STOP BREATHING?", W / 2, 240, 100, RD, t, st[1] + .1, st[1] + 2.5)
        ttext(cr, "JOKING, MAN", W / 2, 240, 110, CY, t, st[1] + 2.6)
    elif i == 6:
        ttext(cr, "MILLIONS SAVED", W / 2, 240, 104, Y, t, .4, st[1] - .1)
        ttext(cr, "+ A FEW HUNGRY FROGS", W / 2, 355, 76, WH, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "LIVE FOREVER?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
