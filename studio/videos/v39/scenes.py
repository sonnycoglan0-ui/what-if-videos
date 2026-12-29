import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
COLS = [(.45, .6, 1.0), (.5, .85, .45), (1, .75, .3), (.75, .5, 1.0), (.95, .55, .4), (.4, .8, .85)]

def carriage(o):
    o.append(BX((0, -.05, 3), (1.4, .05, 6), None, (.3, .3, .32), mat=8))
    for x in (-1.4, 1.4): o.append(BX((x, 1.2, 3), (.05, 1.2, 6), None, (.85, .87, .9), mat=13))
    for x in (-1.36, 1.36):
        for z in range(4): o.append(BX((x, 1.4, 1 + z * 1.6), (.02, .35, .6), None, (.15, .2, .3), emit=.15))
    o.append(BX((0, 2.4, 3), (1.4, .05, 6), None, (.9, .9, .9), mat=13)); o.append(BX((0, 2.33, 3), (.15, .02, 5.5), None, (1.2, 1.2, 1.1), emit=1))
    for x in (-1.1, 1.1): o.append(BX((x, .45, 3), (.28, .05, 5), None, (.85, .65, .15), mat=4))
    for z in range(5): o.append(BX((0, 1.9, 1 + z * 1.2), (.015, .5, .015), None, (.85, .85, .2), mat=13))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.2 + d[1], -4.6); tgt = (.2, .9, 3)
    B.PROJ = {}
    if i in (0, 6):
        street_set(o)
        bc = stand(-.2, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, eyeglow=.4 if i == 0 else 0)
        if i == 0: o += sparkles((bc[0], bc[1] + .4, bc[2]), t, n=12, r=.6, col=(1.0, .5, 1.4))
        for k, x in enumerate((1.0, 1.9)):
            c = stand(x, 2.0 + k * .8); o += blob(c, s * .85, face_cam(c, cam, (0, 1, 0)), col=COLS[k], astro=False); B.PROJ[f"p{k}"] = project(cam, tgt, fov, (c[0], c[1] + .4, c[2]))
        if i == 6: dp = stand(.55, .9, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
    elif i == 1:
        light = ((0, 300, -100), (1.3, 1.3, 1.2), (.35, .35, .38)); carriage(o)
        for k, (x, z) in enumerate(((-1.0, 2.0), (1.0, 2.3), (-1.0, 3.6), (1.0, 4.0), (-1.0, 5.2), (1.0, 5.6))):
            c = (x, .5 + .2 * .93, z); o += blob(c, .2, face_cam(c, cam, (0, 1, 0)), col=COLS[k], astro=False); B.PROJ[f"p{k}"] = project(cam, tgt, fov, (c[0], c[1] + .3, c[2]))
        bc = (0, .12 + s * .93, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .12 * math.sin(t * 3)), astro=False, squint=.5 * ease(t, 1.5, 1), smile=False)
        cam = (0 + d[0], 1.35 + d[1], -.9); tgt = (0, 1.0, 3.5)
    elif i == 2:
        light = LAB; lab_set(o)
        bc = stand(0, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        shapes = [((1, .3, .5), .14, 13), ((.3, .9, 1), .12, 13), ((1, .85, .2), .1, 13), ((.6, 1, .4), .13, 13)]
        for k, (col, r, m) in enumerate(shapes):
            a = t * .7 + k * 1.57; c = (bc[0] + .7 * math.cos(a), bc[1] + .8 + .15 * math.sin(t * 2 + k), bc[2] + .4 * math.sin(a))
            o.append(E(c, r, rotm(t, t * 1.3, 0), col, mat=m, emit=.3) if k % 2 else BX(c, (r, r, r), rotm(t, t * 1.3, 0), col, mat=m, emit=.3))
        o += duck((bc[0] + .1, bc[1] + 1.15 + .1 * math.sin(t), bc[2]), .18, rotm(0, t, 0))
        cam = (.2 + d[0], 1.4 + d[1], -2.2); tgt = (0, 1.2, 2.4)
    elif i == 3:
        light = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2))
        o += [BX((0, -.05, 3), (6, .05, 6), None, (.85, .85, .87), mat=8), BX((0, 1.6, 6), (6, 1.6, .1), None, (.8, .6, .7), mat=8)]
        o.append(BX((0, 1.4, 5.9), (.8, .9, .02), None, (.7, .85, 1), mat=3, fade=.6))
        bc = stand(-.4, 3.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False)
        for k in range(7):
            a = -1.2 + k * .4; o.append(E(part(bc, R, (math.sin(a) * .7 * s, .95 * s + .12 * math.cos(a), 0)), (.05, .2, .05), R @ rotm(0, 0, -a * .6), (.95, .7, .15)))
        fc = stand(.75, 3.4); o += blob(fc, s * .9, face_cam(fc, cam, (0, 1, 0)), col=COLS[3], astro=False, squint=.4)
        B.PROJ["p0"] = project(cam, tgt, fov, (fc[0], fc[1] + .45, fc[2]))
        cam = (.2 + d[0], 1.2 + d[1], -.8); tgt = (.1, 1.0, 3.3)
    elif i == 4:
        light = LAB; lab_set(o)
        for k in range(28):
            a = k / 28 * 2 * math.pi; o.append(E((1.2 * math.cos(a) + .4, 1.0 + 1.2 * math.sin(a), 3.6), .32, None, (.92, .92, .95), mat=13))
        o.append(BX((.4, .55, 2.6), (.35, .08, 1.3), None, (.75, .75, .78), mat=13))
        slide = ease(t, .4, 2.5); bc = (.4, .63 + s * .7, lerp(1.6, 3.4, slide)); o += blob(bc, s * .75, face_cam(bc, cam, (0, 1, 0)) @ rotm(-.4, 0, 0), astro=False)
        o.append(BX((-1.4, 1.4, 3.2), (.45, .32, .03), None, (.05, .05, .08), mat=13)); o.append(BX((-1.4, 1.4, 3.17), (.4, .27, .01), None, (.3, .5, 1.0), emit=.6))
        if t > st[1]: o += duck((-1.4, 1.35, 3.1), .2, rotm(0, math.pi, 0))
        cam = (-.2 + d[0], 1.6 + d[1], -1.6); tgt = (-.2, 1.1, 3.2)
    else:
        light = ((0, 300, -100), (1.2, 1.1, 1.2), (.25, .2, .3)); sky = 4
        o.append(E((.3, 1.3, 3.2), (.8, .6, .7), rotm(0, t * .2, 0), (.95, .6, .7), mat=4))
        o += sparkles((.3, .7, 3.2), t, n=40, r=1.1, col=(1.0, .7, 1.6))
        bc = stand(-.8, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False)
        o.append(BX((0, -.05, 3), (8, .05, 8), None, (.25, .22, .3), mat=8))
        cam = (.2 + d[0], 1.3 + d[1], -1.8); tgt = (0, 1.0, 3)
    B.FOCUS['d'] = 4.2; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "READ MINDS?")
        for k, txt in enumerate(("TEA?", "CHIPS...")):
            if f"p{k}" in B.PROJ: x, y = B.PROJ[f"p{k}"]; bubble(cr, txt, clamp(x, 140, W - 140), y - 120, t, st[1] + .3 + .5 * k)
    elif i == 1:
        for k, txt in enumerate(("WORK...", "CHIPS", "HOWAY", "TEA", "NAP?", "WHY?!")):
            if f"p{k}" in B.PROJ: x, y = B.PROJ[f"p{k}"]; bubble(cr, txt, clamp(x, 130, W - 130), y - 90, t, .6 + .35 * k)
        ttext(cr, "CHAOS.", W / 2, 240, 140, RD, t, st[1] + .3)
    elif i == 2:
        ttext(cr, "PICTURES", W / 2, 230, 110, Y, t, .4); ttext(cr, "+ FEELINGS", W / 2, 345, 100, CY, t, 1.0)
        ttext(cr, "...JUST WEIRD", W / 2, 460, 80, WH, t, st[1] + .2)
    elif i == 3:
        if "p0" in B.PROJ: x, y = B.PROJ["p0"]; bubble(cr, "THAT HAIR...", clamp(x, 200, W - 200), y - 140, t, 1.2)
        ttext(cr, "BETTER NOT KNOWING", W / 2, 240, 84, Y, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "BRAIN SCANS CAN", W / 2, 230, 96, WH, t, .4, st[1] - .1); ttext(cr, "GUESS PICTURES", W / 2, 345, 100, Y, t, 1.0, st[1] - .1)
        ttext(cr, "NOT MIND READING", W / 2, 240, 96, RD, t, st[1] + .1)
    elif i == 5:
        n = int(lerp(0, 86, ease(t, .5, 2))); ttext(cr, f"{n} BILLION", W / 2, 230, 130, Y, t, .4); ttext(cr, "NERVE CELLS", W / 2, 360, 100, (1, .6, 1), t, 1.0)
    else:
        ttext(cr, "GREAT FOR POKER", W / 2, 240, 96, Y, t, .4, st[1] - .1); ttext(cr, "BAD FOR MATES", W / 2, 355, 100, RD, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF GRAVITY", "DOUBLED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
