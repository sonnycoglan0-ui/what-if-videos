import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def plaster(o, bc, R): o.append(BX(part(bc, R, (.2 * s, .6 * s, -.75 * s)), (.25 * s, .08 * s, .05 * s), R @ rotm(0, 0, .5), (.95, .8, .65)))
def liver(o, c, k): o.append(E(c, (.6 * k + .2, .3 * k + .1, .3 * k + .1), rotm(0, 0, .2), (.5, .15, .12), mat=13)); o.append(E((c[0] - .35 * k, c[1] + .05, c[2]), (.3 * k + .1, .25 * k + .1, .28 * k + .1), None, (.55, .17, .13), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 4, 5, 6):
        grass(o); trees(o, 4, 12)
        if i == 0: bc, R = hero(o, -.3, 2.3, cam, squint=.3); plaster(o, bc, R)
        if i == 4:
            lc = (.6 + .5 * ease(t, .5, 1.0), .2, 3.0); o += lizard(lc, .8, rotm(0, 2.9, 0), t, run=ease(t, .5, .3) * (1 - ease(t, 1.5, .3)))
            if t < .6: pass
            o.append(E((.1, .06, 3.1), (.25, .05, .05), rotm(0, .3, .3 * math.sin(t * 9)), (.35, .6, .25)))
            hero(o, -.8, 2.3, cam, squint=-.3)
        if i == 5:
            bc, R = hero(o, -.2, 2.3, cam, squint=-.2)
            for k in range(14): a = t * 2 + k * .45; o.append(E(part(bc, R, (.55 * math.cos(a), .4 * math.sin(a * 1.3), .55 * math.sin(a))), .03, None, (1, .9, .6), emit=3))
        if i == 6: o += axolotl((.8, .25, 2.8), .6, rotm(0, 2.8, 0), t); hero(o, -.5, 2.3, cam); duck7(o, .3, 2.0, cam)
    elif i in (1, 2):
        sky = 5; light = SEAL; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.6, .55, .45), mat=8)); g = ease(t, .8, 3)
        if i == 1:
            ac = (.2, .5, 3.0); o += axolotl(ac, .9, rotm(0, 2.8, 0), t)
            o.append(E(part(ac, rotm(0, 2.8, 0), (.3 * .9, -.17 * .9, -.25 * .9)), (.07 * g + .005, .05 * g + .005, .12 * g + .005), rotm(0, 2.8, 0), (1, .75, .8), emit=.6 * (1 - g)))
        else:
            sc = (.2, .1, 3.0); o += starfish(sc, .9, rotm(0, t * .1, 0), (1, .5, .25), 4)
            a = 4 * 2 * math.pi / 5 + t * .1; o.append(E((sc[0] + .45 * .9 * math.cos(a) * (.4 + .6 * g), .1, sc[2] + .45 * .9 * math.sin(a) * (.4 + .6 * g)), (.32 * .9 * g + .02, .08 * .9, .11 * .9), rotm(0, -a, 0), (1, .6, .35), emit=.6 * (1 - g)))
            cam = (.2 + d[0], 1.4 + d[1], 1.0); tgt = (.2, 0, 3)
        bc = (-.8, .9, 2.2); floater(o, bc, cam, sc=.8)
    else:
        sky = 0; light = LAB; lab_set(o); liver(o, (.4, 1.2, 3.5), ease(t, .5, 3)); hero(o, -1.0, 2.4, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("GIVE IT A WEEK", 100), ("HANDY. GROSS.", "GREAT FOR CLUMSY FOLK."))
    if i == 1: two(cr, t, "AXOLOTLS REGROW", "WHOLE LEGS", cb=(1, .6, .7))
    elif i == 2: two(cr, t, "STARFISH", "REGROW ARMS", cb=(1, .6, .3))
    elif i == 3: two(cr, t, "YOUR LIVER", "CAN GROW BACK")
    elif i == 4: two(cr, t, "LIZARDS DROP", "& REGROW TAILS", cb=(.5, 1, .5))
    elif i == 5: two(cr, t, "OUTER SKIN:", "NEW ~EVERY MONTH", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
