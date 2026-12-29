import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def antenna(o, c, t):
    o.append(BX((c[0], c[1] + 1, c[2]), (.04, 1, .04), None, (.7, .7, .75), mat=13)); o.append(E((c[0], c[1] + 2.05, c[2]), .08, None, (1, .2, .2), emit=3 * (.5 + .5 * math.sin(t * 6))))
def fan(o, c, t):
    o.append(E(c, (.4, .4, .05), None, (.3, .3, .32), mat=13))
    for k in range(4): a = t * 12 + k * 1.57; o.append(E(part(c, rotm(0, 0, a), (.2, 0, -.06)), (.18, .06, .01), rotm(0, 0, a), (.75, .75, .8)))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    MR = rotm(0, 1.9, 0)
    if i in (0, 2, 6):
        earth(o, (2.5, -3.5, 14), 6.5, t)
        bc = (-.45, .8 + .06 * math.sin(t * 1.3), 2.2); R = floater(o, bc, cam, squint=.6 * (i != 6)); o += megaphone(part(bc, R, (.5, 0, -.3)), .5, R @ MR)
        if i == 2:
            k = ease(t, .4, .5); [o.append(ring(part(bc, R, (.9 + .3 * j * k, 0, -.3)), .15 + .15 * j * k, .9, R @ rotm(0, 0, 1.57), (1, .85, .4), fade=.5 * (1 - j / 3) * (1 - ease(t, 1.2, .5)) + .01)) for j in range(3)]
            b2 = (1.0, .75 + .06 * math.sin(t), 2.6); floater(o, b2, cam, sc=.85, shades=True)
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        sky = 3; light = DAY; grass(o); trees(o, 4, 12); bc, R = hero(o, -.3, 2.3, cam, squint=.5); o += megaphone(part(bc, R, (.45, 0, -.3)), .45, R @ MR)
        rr = np.random.default_rng(2)
        for k in range(60): p0 = np.array((rr.uniform(.4, 3), rr.uniform(.3, 2), rr.uniform(1.8, 3))); o.append(E(tuple(p0 + np.array((.05 * math.sin(t * 20 + k), 0, 0))), .025, None, (.6, .85, 1), emit=1.5))
        sound_rings(o, part(bc, R, (.9, 0, -.3)), t, 3, (1, .85, .4), 1.6, R @ rotm(0, 0, 1.57))
    elif i == 3:
        earth(o, (2.5, -3.5, 14), 6.5, t); antenna(o, (.9, -.5, 3.5), t); sound_rings(o, (.9, 1.55, 3.5), t, 4, (.6, 1, 1.3), 2.5)
        bc = (-.5, .8, 2.2); floater(o, bc, cam)
    elif i == 4:
        earth(o, (2.5, -3.5, 14), 6.5, t); b1 = (-.4, .8, 2.4); b2 = (.4, .8, 2.4); floater(o, b1, cam, squint=-.2); floater(o, b2, cam, squint=-.2)
        sound_rings(o, (0, .8, 2.4), t, 2, (1, .85, .4), .5, rotm(0, 0, 1.57))
    else:
        sky = 0; light = LAB; o.append(BX((0, -.05, 3), (8, .05, 8), None, (.75, .77, .8), mat=13)); o.append(BX((0, 2.5, 6), (8, 2.5, .1), None, (.85, .87, .9), mat=4))
        for k in range(3): fan(o, (-1.4 + 1.4 * k, 2.2, 5.85), t + k)
        bc = (-.3, 1.0 + .08 * math.sin(t), 2.4); floater(o, bc, cam, squint=.5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("GIVE IT SOME WELLY", 90), ("WASTE OF BREATH.", "USE THE RADIO."))
    if i == 1: two(cr, t, "SOUND NEEDS", "AIR OR WATER", cb=CY)
    elif i == 2: two(cr, t, "SPACE IS EMPTY", "NOBODY HEARS", cb=RD)
    elif i == 3: two(cr, t, "RADIO = LIGHT", "IT CROSSES SPACE", cb=CY)
    elif i == 4: two(cr, t, "TOUCH HELMETS", "HEAR EACH OTHER")
    elif i == 5: two(cr, t, "THE STATION", "IS NOISY!")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
