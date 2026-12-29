import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def radio(o, c): o.append(BX(c, (.45, .3, .2), None, (.35, .18, .08), mat=13)); o.append(E((c[0] - .15, c[1], c[2] - .21), (.18, .18, .02), None, (.8, .7, .5))); [o.append(E((c[0] + .25, c[1] + .1 - .15 * k, c[2] - .21), .04, None, (.85, .75, .5), mat=13)) for k in range(2)]
def syringe(o, c): o.append(BX(c, (.5, .05, .05), rotm(0, 0, .3), (.9, .95, 1), mat=3, fade=.6)); o.append(BX(part(c, rotm(0, 0, .3), (.65, 0, 0)), (.2, .008, .008), rotm(0, 0, .3), (.8, .8, .8)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    if i in (0, 1, 2, 3, 6):
        kitchen(o, wall=(.82, .86, .9))
        if i == 0:
            f = 1 - ease(t, st[1], 1.2) * .99
            if f > .05: o += bottle((.5, .95, 2.4), .7, (.3, .7, 1), .55 * f + .02) + toothbrush((1.0, 1.0, 2.2), .8, rotm(0, .4, 0)) + toothbrush((1.2, 1.0, 2.5), .7, rotm(0, -.3, 0), (1, .4, .6))
            hero(o, -.35, 2.3, cam, y0=.95, squint=-.4 * ease(t, st[1], .5))
        if i == 1: radio(o, (.5, 1.25, 2.5)); hero(o, -.4, 2.3, cam, y0=.95, squint=-.3)
        if i == 2:
            o += toothbrush((.3, 1.0, 2.3), .9, rotm(0, .2, 0)); o += [BX((.9, 1.0, 2.5), (.5, .025, .04), rotm(0, -.2, 0), (.95, .93, .85)), BX(part((.9, 1.0, 2.5), rotm(0, -.2, 0), (.42, .07, 0)), (.08, .06, .035), rotm(0, -.2, 0), (.25, .2, .15))]
            hero(o, -.45, 2.3, cam, y0=.95, squint=.3)
        if i == 3: syringe(o, (.5, 1.2, 2.4)); o.append(BX((1.1, 1.3, 2.6), (.2, .3, .03), None, (.85, .9, 1), mat=3, fade=.6)); hero(o, -.4, 2.3, cam, y0=.95)
        if i == 6:
            o.append(E((.7, 1.2, 2.5), (.45, .25, .3), None, (.6, .45, .25), mat=4)); o += bottle((.55, 1.2, 2.5), .55, (.3, .6, .3), .8); o += bottle((.85, 1.2, 2.5), .55, (.5, .35, .2), .8)
            hero(o, -.4, 2.3, cam, y0=.95, squint=.3); duck7(o, 1.4, 2.2, cam, y0=.95)
    elif i == 4:
        sky = 3; light = DAY; sea(o, (.06, .22, .3)); rr = np.random.default_rng(4)
        for k in range(10): o += bottle((rr.uniform(-3, 3), -.15 + .05 * math.sin(t + k), rr.uniform(3, 10)), .5, [(.3, .7, 1), (.9, .3, .3), (.3, .8, .4)][k % 3], .8)
        bc = (-.4, .25 + .05 * math.sin(t), 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, smile=False, squint=.3)
    else:
        sky = 3; light = WARM; o.append(BX((0, -.05, 4), (8, .05, 8), None, (.4, .3, .22), mat=8)); o.append(BX((0, 2.4, 7), (8, 2.4, .1), None, (.6, .5, .4), mat=4))
        o.append(BX((0, .4, 3.5), (1.6, .4, .9), None, (.3, .2, .12), mat=4)); snooker(o, (0, .82, 3.4)); o += elephant((2.5, 1.0, 5.5), .6, rotm(0, 2.8, 0), t)
        hero(o, -1.5, 2.6, cam, squint=-.2); cam = (.2 + d[0], 1.9 + d[1], -2.2); tgt = (0, .8, 3.8)
    B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("LOOK AROUND...", 100), ("CLEANER SEAS.", "HEAVY SHOPPING."))
    if i == 1: two(cr, t, "BAKELITE, 1907", "FIRST FULLY MAN-MADE", sb=90)
    elif i == 2: two(cr, t, "OLD TOOTHBRUSHES:", "BONE + PIG HAIR", sa=96)
    elif i == 3: two(cr, t, "PLASTIC SAVES", "LIVES TOO", cb=CY)
    elif i == 4: two(cr, t, "LASTS HUNDREDS", "OF YEARS", cb=RD)
    elif i == 5: two(cr, t, "SNOOKER BALLS", "WERE IVORY")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
