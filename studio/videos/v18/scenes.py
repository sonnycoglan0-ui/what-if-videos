import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
HOME = ((-200, 300, -250), (1.5, 1.42, 1.3), (.15, .15, .18))

def garden(o, seed=1):
    o.append(ground((.28, .48, .2)))
    rr = np.random.default_rng(seed)
    for k in range(6): o += tree_r((rr.uniform(-9, 9), 0, rr.uniform(7, 14)), rr.uniform(.9, 1.2), seed=k)
    o.append(BX((0, .6, 5.5), (12, .6, .05), None, (.55, .4, .25), mat=4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.4 + d[0], 1.7 + d[1], -5.5); tgt = (0, .6, 2)
    if i in (0, 6):
        garden(o)
        bc = stand(0, 1.0, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False)
        o += dog((-1.05, .4, 1.2), .6, face_cam((-1.05, .4, 1.2), cam, (0, 1, 0)) @ rotm(0, -.45, 0), t)
        o += cat((1.1, .32, 1.4), .55, face_cam((1.1, .32, 1.4), cam, (0, 1, 0)) @ rotm(0, math.pi + .45, 0))
        if i == 6: tray_of_chips(o, part(bc, R, (.75 * s, -.3 * s, -.4 * s)))
        gp = (.4 + .3 * math.sin(t), 2.4 + .1 * math.sin(t * 3), 2.0); o += gull(gp, .55, rotm(0, math.pi * .9, 0), .6 * math.sin(t * 12))
        B.PROJ.update(dog=project(cam, tgt, fov, (-1.05, .7, 1.2)), cat=project(cam, tgt, fov, (1.1, .6, 1.4)), gull=project(cam, tgt, fov, gp), blob=project(cam, tgt, fov, bc))
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .45
    elif i == 1:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.02, .1, .16), mat=16))
        for k in range(2):
            ph = (t * .45 + k * .5) % 1; x = -3 + 6 * ph + k * .5; y = -.4 + 2.2 * math.sin(math.pi * ph)
            ang = math.atan2(2.2 * math.pi * math.cos(math.pi * ph), 6)
            o += dolphin((x, y, 3 + k * 1.5), .9, rotm(0, 0, ang))
        bc = (-.6, .15 + .06 * math.sin(t * 2), .4); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False)
        for k, a in enumerate(np.linspace(0, 2 * math.pi, 12, endpoint=False)): o.append(E((bc[0] + .55 * math.cos(a), .02, bc[2] + .55 * math.sin(a)), .17, None, (1, .45, .1) if k % 2 else (1, 1, 1)))
        cam = (.4 + d[0], 1.6 + d[1], -5.5); tgt = (0, .9, 3)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .35
    elif i == 2:
        o.append(ground((.6, .5, .32)))
        rr = np.random.default_rng(2)
        for k in range(5):
            mx, mz = -2.4 + k * 1.2, 1.5 + (k % 2) * 1.2
            o.append(E((mx, 0, mz), (.45, .18, .45), None, (.5, .4, .25), mat=8))
            pc = (mx, .38, mz); stand_up = ease(t, .8 + .2 * k, .3)
            o.append(E((pc[0], .18 + .25 * stand_up, pc[2]), (.16, .28, .15), None, (.72, .55, .35), mat=4))
            hc = (pc[0], .5 + .27 * stand_up, pc[2] - .03); o.append(E(hc, .12, None, (.72, .55, .35), mat=4))
            for ez in (-1, 1): o.append(E((hc[0] + ez * .05, hc[1] + .03, hc[2] - .1), .025, None, (.02, .02, .02)))
        hp = (lerp(-4, 3, clamp(t / 9)), 3.2, 3); o += gull(hp, 1.0, rotm(0, 0, 0), .5 * math.sin(t * 6))
        o[-6:] = o[-6:]
        bc = stand(.9, -.2, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .4
    elif i == 3:
        garden(o, 3)
        cols = [(1, .4, .5), (.7, .45, 1), (1, .95, .4), (1, .6, .25), (.95, .95, .95)]
        rr = np.random.default_rng(5)
        for k in range(16): o += flower((rr.uniform(-2.5, 2.5), 0, rr.uniform(.5, 4)), rr.uniform(.4, .8), cols[k % 5])
        wag = math.sin(t * 22) * .08
        wb = (.2 + .5 * math.sin(t * .8), 1.2 + wag * .5, .8); o += bee(wb, .6, rotm(0, 0, wag * 3) @ rotm(0, .5 * math.sin(t * .8), 0), t)
        for k in range(3):
            a = t * .9 + k * 2; o += bee((1.5 * math.cos(a), 1.5 + .3 * math.sin(a * 1.3), 2.5 + math.sin(a)), .4, rotm(0, -a, 0), t)
        bc = stand(-1.2, .2, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False)
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .5
        B.PROJ["bee"] = project(cam, tgt, fov, wb)
    elif i == 4:
        o.append(ground((.7, .58, .35))); o += tree_r((5, 0, 9), 1.4, (.2, .35, .12), 3)
        o += elephant((1.4, 1.65, 4.0), 1.3, rotm(0, math.pi + .4, 0), t)
        bc = stand(-.9, 1.6, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.4 + d[0], 1.9 + d[1], -6.5); tgt = (.3, 1.3, 3)
        B.FOCUS['d'] = 7.0; B.FOCUS['k'] = .4
    elif i == 5:
        light = HOME; sd = HOME[0]; o += room()[:2]; o += sofa((0, 0, 4.5))
        o += cat((.4, .78, 4.2), .7, face_cam((.4, .78, 4.2), (1.8, 2, -1.6), (0, 1, 0)) @ rotm(0, math.pi + .3, 0))
        bc = stand(-.6, 3.0, 0); o += blob(bc, s, face_cam(bc, (1.8, 2, -1.6), (0, 1, 0)), astro=False, squint=.4 * (t > st[1]))
        cam = (1.8 + d[0], 1.9 + d[1], -1.6); tgt = (0, .8, 3.8)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .45
        B.PROJ["cat"] = project(cam, tgt, fov, (.6, 1.2, 4.3))
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "TALK TO ANIMALS?")
        dx, dy = B.PROJ.get("dog", (200, 900)); cx, cy = B.PROJ.get("cat", (W - 200, 900))
        bubble(cr, "WOOF? HIYA!", clamp(dx, 260, W - 260), dy - 330, t, st[1] + .5, st[2] - .1)
        bubble(cr, "...whatever.", clamp(cx, 260, W - 260), cy - 300, t, st[1] + 1.8, st[2] - .1)
    elif i == 1:
        ttext(cr, "DOLPHINS HAVE NAMES", W / 2, 240, 86, Y, t, .5, st[1] - .1)
        ttext(cr, "(signature whistles)", W / 2, 340, 60, WH, t, 1.8, st[1] - .1)
        bubble(cr, "OI! BLOB!", W / 2 + 120, 560, t, st[1] + 1.0)
    elif i == 2:
        ttext(cr, "PRAIRIE DOGS", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        a = eout(t, st[1] + .3, .4)
        if a > 0:
            cr.set_source_rgba(.05, .05, .1, .85 * a); cr.rectangle(120, 220, W - 240, 330); cr.fill()
            ttext(cr, "SUSPECT DESCRIPTION", W / 2, 280, 56, Y, t, st[1] + .3)
            for k, l in enumerate(["SIZE: TALL", "SHAPE: SKINNY", "COLOUR: RED JACKET"]): ttext(cr, l, W / 2, 360 + k * 60, 46, WH, t, st[1] + .8 + k * .5)
    elif i == 3:
        ttext(cr, "THE WAGGLE DANCE", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, "ANGLE = DIRECTION", W / 2, 340, 66, WH, t, 2.4, st[1] - .1)
        ttext(cr, "WAGGLE = DISTANCE", W / 2, 420, 66, WH, t, 3.8, st[1] - .1)
        ttext(cr, "BUM SATNAV", W / 2, 260, 130, CY, t, st[1] + .3)
    elif i == 4:
        ttext(cr, "ELEPHANT RUMBLES", W / 2, 240, 100, Y, t, .5)
        ttext(cr, "TRAVEL FOR KMs", W / 2, 350, 80, WH, t, 2.4)
        a = ease(t, 1.0, .5)
        for k in range(4):
            r = ((t * 220 + k * 110) % 440); cr.set_source_rgba(1, 1, 1, .35 * a * (1 - r / 440)); cr.set_line_width(5)
            cr.save(); cr.translate(W / 2 + 120, 1180); cr.scale(1, .25); cr.arc(0, 0, r, 0, 7); cr.restore(); cr.stroke()
    elif i == 5:
        ttext(cr, "CATS MEOW AT HUMANS", W / 2, 240, 86, Y, t, .5, st[1] - .1)
        ttext(cr, "(not each other)", W / 2, 340, 60, WH, t, 2.0, st[1] - .1)
        cx, cy = B.PROJ.get("cat", (W / 2, 800))
        bubble(cr, "MEOW (= FEED ME)", clamp(cx, 330, W - 330), cy - 330, t, st[1] + .4)
        ttext(cr, "CHEEKY SOD.", W / 2, 260, 110, RD, t, st[1] + 3.0)
    elif i == 6:
        dx, dy = B.PROJ.get("dog", (200, 900)); cx, cy = B.PROJ.get("cat", (W - 200, 900))
        bubble(cr, "FEED ME", clamp(dx, 220, W - 220), dy - 330, t, .8, st[1] - .1)
        bubble(cr, "CHIP?", clamp(cx, 220, W - 220), cy - 300, t, 1.6, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH WAS", "TWICE AS BIG?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
