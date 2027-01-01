import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
BONE = (.93, .9, .8)
def bone(o, c, ln, R, col=BONE, th=.05):
    o.append(E(c, (th, ln / 2, th), R, col, mat=13))
    for ey in (-1, 1):
        for ex in (-1, 1): o.append(E(part(c, R, (ex * th * .9, ey * ln / 2, 0)), th * 1.25, R, col, mat=13))
def room(o):
    o.append(BX((0, -.05, 4), (8, .05, 8), None, (.45, .33, .25), mat=8)); o.append(BX((0, 2.5, 7.2), (8, 2.5, .1), None, (.62, .72, .78), mat=4))
    o += [BX((.3 + a[0], a[1], 5.4 + a[2]), a[3], None, (.3, .45, .6), mat=4) for a in ((0, .3, 0, (1.4, .3, .6)), (0, .8, .5, (1.4, .5, .12)), (-1.35, .5, 0, (.12, .5, .6)), (1.35, .5, 0, (.12, .5, .6)))]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.25 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i == 0:
        room(o); hero(o, -.3, 2.4, cam, squint=.5 * (ease(t, st[1], .3) - ease(t, st[1] + .6, .3)))
        rr = np.random.default_rng(1)
        for k in range(5): bone(o, (.9 + .15 * k, .06, 2.8 + .1 * k), .5, rotm(1.57, 0, rr.uniform(0, 3)))
    elif i == 1:
        lab_set(o); n = int(4 + 30 * ease(t, .3, st[1])); o.append(BX((0, 2.0, 5.35), (2.0, 1.0, .05), None, (.12, .16, .25), mat=4))
        for k in range(n): bone(o, (-1.6 + .32 * (k % 11), 2.6 - .45 * (k // 11), 5.2), .32, rotm(0, 0, .3 * math.sin(k * 1.7)))
        hero(o, -.5, 2.3, cam, squint=-.3)
        if t > st[1] - .3: bc, R = hero(o, .55, 2.3, cam, sc=.5, squint=-.3, col=(1, .6, .7))
    elif i == 2:
        room(o); k = ease(t, .4, 1.2); wob = .06 * math.sin(t * 9) * (1 - ease(t, st[1], 1.5)) if k > .9 else 0
        sq = 1 - .55 * k + wob; bc = (-.3, .12 + s * .93 * sq, 2.4); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, stretch=sq, squint=.5 * k, smile=False)
        jw = .04 * math.sin(t * 11); o.append(BX((.75, .02, 2.6), (.3, .02, .3), None, (.95, .95, .95), mat=13))
        o.append(E((.75, .22, 2.6), (.2 - jw, .2 + jw, .2 - jw), None, (.9, .15, .2), mat=3, fade=.7))
    elif i == 3:
        lab_set(o); bcn = (.6, 1.4, 4.2); R = rotm(0, 0, .5)
        o.append(E(bcn, (.32, 1.3, .32), R, BONE, mat=13)); o.append(E(part(bcn, R, (0, 0, -.05)), (.2, 1.1, .3), R, (.75, .12, .15)))
        for k in range(24):
            ph = (t * .4 + k / 24) % 1; a = k * 2.3
            p = (bcn[0] - 2.2 * ph + .4 * math.sin(a), bcn[1] + .9 * math.sin(a) * ph, bcn[2] - 1.8 * ph)
            o.append(E(p, (.09, .035, .09), rotm(a, t + k, 0), (.85, .1, .12), mat=13))
        hero(o, -.6, 2.3, cam, squint=-.3)
    elif i == 4:
        room(o); gc = (.7, 0, 2.7); o += glass_water(gc, 1.2, fill=.75 * (1 - .5 * ease(t, st[1], 1)))
        o[-1] = E((gc[0], .3 * 1.2 * .75 * (1 - .5 * ease(t, st[1], 1)), gc[2]), (.18 * 1.2, .3 * 1.2 * .75 * (1 - .5 * ease(t, st[1], 1)), .18 * 1.2), None, (.97, .97, .95), mat=13)
        bc, R = hero(o, -.35, 2.4, cam, squint=-.2)
        if t > st[1] + .6: o.append(E(part(bc, R, (0, -.1 * s, -.93 * s)), (.35 * s, .07 * s, .1 * s), R, (1, 1, 1)))
        pl = 1 + .12 * max(0, math.sin(t * 7)) ** 8; o.append(E((-.9, 2.0, 4.5), (.22 * pl, .2 * pl, .15), None, (.9, .1, .15), emit=.8))
    elif i == 5:
        lab_set(o); mg = (.45, 1.4, 3.2)
        o.append(ring(mg, .7, .85, rotm(1.57, 0, 0), (.15, .15, .17), fade=1)); o.append(E(mg, (.62, .62, .04), None, (.85, .95, 1), mat=3, fade=.2))
        o.append(BX((mg[0] + .55, mg[1] - .85, mg[2]), (.05, .45, .05), rotm(0, 0, .5), (.15, .15, .17)))
        sc = 3.4; cc = (mg[0] - .15, mg[1], mg[2] + .2)
        o.append(E((cc[0] - .12 * sc, cc[1], cc[2]), (.018 * sc, .09 * sc, .018 * sc), rotm(0, 0, -.35), BONE, mat=13)); o.append(E((cc[0] + .12 * sc, cc[1], cc[2]), (.018 * sc, .09 * sc, .018 * sc), rotm(0, 0, .35), BONE, mat=13))
        o.append(E((cc[0], cc[1] + .085 * sc, cc[2]), .04 * sc, None, BONE, mat=13)); o.append(E((cc[0], cc[1] - .085 * sc, cc[2]), (.16 * sc, .02 * sc, .06 * sc), None, BONE, mat=13))
        o.append(E((mg[0] + .28, mg[1] - .05, mg[2] + .2), (.16, .065, .065), rotm(0, 0, .2), (.97, .97, .92), mat=13))
        hero(o, -.65, 2.4, cam, squint=-.5)
    else:
        room(o); bc = (.1, .6 + s * .93 * .5, 5.1); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s * 1.35, R, astro=False, stretch=.5, squint=.4); duck7(o, .9, 4.9, cam, y0=.6)
        cam = (.2 + d[0], 1.3 + d[1], -1.0); tgt = (0, 1.1, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("A BIT LIKE ME", 96), ("FLOPPY. WOBBLY.", "STUCK ON THE SETTEE."))
    if i == 1: two(cr, t, "ADULTS: 206 BONES", "BABIES: ~300", sa=100, tb=st[1])
    elif i == 2: two(cr, t, "NO SKELETON?", "TOTAL FLOP", cb=RD)
    elif i == 3: two(cr, t, "~2 MILLION", "BLOOD CELLS / SEC", cb=RD, sb=100)
    elif i == 4: two(cr, t, "BONES STORE", "CALCIUM")
    elif i == 5: two(cr, t, "SMALLEST BONE:", "THE STIRRUP", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
