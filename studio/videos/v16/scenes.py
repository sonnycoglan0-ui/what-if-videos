import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def pie(c, k=1.):
    return [E(c, (.28 * k, .12 * k, .28 * k), None, (.85, .6, .3), mat=4), E((c[0], c[1] + .08 * k, c[2]), (.24 * k, .06 * k, .24 * k), None, (.95, .75, .4), mat=4)]
def jelly(c, r, t, seed=0):
    o = [E(c, (r, r * .7, r), None, (.75, .85, 1), fade=.25, mat=3, emit=.1)]
    for k in range(6):
        a = k * 1.05 + seed
        for j in range(4): o.append(E((c[0] + r * .6 * math.cos(a) + .05 * math.sin(t * 2 + j), c[1] - r * .4 - j * r * .35, c[2] + r * .6 * math.sin(a)), r * .06, None, (.8, .9, 1), fade=.3, emit=.15))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.5 + d[0], 1.9 + d[1], -5.2); tgt = (0, .75, 2.0)
    if i == 0:
        street_set(o)
        f = 1 - .93 * ease(t, st[1] - .2, 1.5)
        bc = stand(-.2, 1.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, fade=f, smile=True)
        B.FOCUS['d'] = 6.8; B.FOCUS['k'] = .4
    elif i == 1:
        street_set(o)
        bc = stand(-.2, 1.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, fade=.045)
        B.FOCUS['d'] = 6.8; B.FOCUS['k'] = .4
    elif i == 2:
        street_set(o, snow=True)
        rr = np.random.default_rng(1)
        n = int(clamp(t / 6) * 10)
        for k in range(n): o.append(E((-3 + k * .45, .145, 1.9 + (.12 if k % 2 else -.12)), (.12, .012, .18), None, (.3, .32, .38), fade=.95))
        bx = -3 + n * .45; bc = stand(bx, 1.9, .14); o += blob(bc, s, np.eye(3), astro=False, fade=.045)
        bump = st[1] + 1.0; mx = lerp(3.5, bx + .95, ease(t, .5, bump - .5))
        mc = stand(mx, 1.9, .14); rot = .5 * eout(t, bump, .25) * (1 - ease(t, bump + .8, .6))
        o += blob(mc, s, face_cam(mc, cam, (0, 1, 0)) @ rotm(0, 0, rot), col=(.45, .9, .55), astro=False, squint=.7 * (t > bump))
        B.FOCUS['d'] = 6.8; B.FOCUS['k'] = .4
        B.PROJ["mate"] = project(cam, tgt, fov, mc)
    elif i == 3:
        street_set(o)
        u = clamp(t / META[3]["dur"]); px = lerp(-3.5, 3.0, u)
        pc = (px, .9 + .06 * math.sin(t * 6), 1.9); o += pie(pc, 1.0 * (1 - .3 * ease(t, st[1], 4)))
        o += blob(stand(px, 1.9), s, np.eye(3), astro=False, fade=.045)
        mc = stand(2.2, 2.4); o += blob(mc, s, face_cam(mc, cam, (0, 1, 0)), col=(.45, .9, .55), astro=False, squint=.8, smile=False)
        B.FOCUS['d'] = 6.8; B.FOCUS['k'] = .4
        B.PROJ["pie"] = project(cam, tgt, fov, pc)
    elif i == 4:
        light = LAB; lab_set(o)
        o.append(BX((0, 1.2, 1.2), (1.2, 1.0, .04), None, (.8, .9, 1), mat=3, fade=.25))
        f = 1 - .9 * ease(t, 2.0, 1.2)
        o.append(BX((0, .45, 2.0), (.3, .3, .3), rotm(0, t * .5, 0), (1, .3, .25), mat=13, fade=f))
        o.append(BX((0, .08, 2.0), (.6, .08, .6), None, (.3, .3, .32), mat=13))
        bc = stand(-1.1, .6, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.4, 0), astro=False)
        cam = (.4 + d[0], 1.8 + d[1], -4.5); tgt = (-.3, .9, 1.5)
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .5
    elif i == 5:
        sky = 5; light = ((5, 60, -10), (1.25, 1.3, 1.25), (.16, .22, .26)); sd = (0, 1, 0)
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.7, .64, .5), mat=8))
        for k, (x, y, z, r) in enumerate([(1.2, 2.3, 2.5, .6), (-1.6, 3.0, 4.5, .5), (.3, 3.6, 6, .7), (2.4, 1.4, 5.5, .4)]):
            o += jelly((x, y + .2 * math.sin(t + k), z), r, t, k)
        bc = (-.6, 1.4 + .1 * math.sin(t), 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        o.append(E(bc, s * 1.32, None, (.8, .9, 1), fade=.16, mat=3))
        cam = (.4 + d[0], 1.8 + d[1], -6); tgt = (0, 1.8, 3)
        B.FOCUS['d'] = 6; B.FOCUS['k'] = .4
    elif i == 6:
        street_set(o)
        o.append(BX((.9, .5, 1.9), (.35, .45, .3), rotm(0, 0, -1.4 * eout(t, 1.5, .4)), (.3, .3, .3), mat=4))
        f = .07 + .93 * ease(t, st[1] - 1.0, 1.0)
        bc = stand(.2, 1.9); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .3 * eout(t, 1.5, .3)), astro=False, fade=f, squint=.5)
        dp = (1.8, .32, 1.9); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        B.FOCUS['d'] = 6.8; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU WERE", "INVISIBLE?")
        ttext(cr, "NOBODY CAN SEE YOU", W / 2, 260, 86, Y, t, st[1] + .4, st[2] - .1)
        ttext(cr, "SOUNDS CANNY", W / 2, 260, 106, CY, t, st[2])
    elif i == 1:
        ttext(cr, "EYES MUST STOP LIGHT", W / 2, 240, 84, Y, t, .5, st[1] - .1)
        a = ease(t, st[1] + 2.5, 1.2)
        if a > 0: cr.set_source_rgba(0, 0, 0, .96 * a); cr.paint()
        ttext(cr, "INVISIBLE = BLIND", W / 2, 260, 106, RD, t, st[1] + .3)
    elif i == 2:
        ttext(cr, "STILL THERE", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        mx, my = B.PROJ.get("mate", (W / 2, 900))
        ttext(cr, "BONK.", clamp(mx, 200, W - 200), my - 250, 110, RD, t, st[1] + 1.0, st[1] + 3.0, rot=.12)
        ttext(cr, "FOOTPRINTS: VISIBLE", W / 2, 240, 86, CY, t, st[1] + 3.0)
    elif i == 3:
        ttext(cr, "LUNCH: VISIBLE", W / 2, 240, 110, Y, t, .5, st[1] - .1)
        px, py = B.PROJ.get("pie", (W / 2, 900))
        label(cr, "FLOATING PIE", clamp(px, 280, W - 280), max(py - 300, 560), px, py - 30, t, st[1] - .5)
        ttext(cr, "TERRIFYING.", W / 2, 260, 120, RD, t, st[1] + 3.0)
    elif i == 4:
        ttext(cr, "REAL CLOAKS EXIST", W / 2, 240, 90, Y, t, .5, st[1] - .1)
        ttext(cr, "(tiny things only)", W / 2, 260, 80, WH, t, st[1] + .3)
    elif i == 5:
        ttext(cr, "SEE-THROUGH", W / 2, 240, 120, CY, t, .5)
        ttext(cr, "SEA CREATURES", W / 2, 360, 96, Y, t, 1.1)
    elif i == 6:
        ttext(cr, "*crash*", W / 2 + 120, 640, 70, WH, t, 1.5, 3.0, rot=.1)
        ttext(cr, "WORTH IT? NAH.", W / 2, 240, 110, Y, t, 3.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF THE INTERNET", "WENT DOWN?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
