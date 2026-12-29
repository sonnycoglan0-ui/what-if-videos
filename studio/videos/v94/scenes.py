import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
ICE = (.86, .8, .7)
def icefield(o): o.append(BX((0, -.5, 0), (3000, .5, 3000), None, ICE, mat=4))
def jup(o, c=(3, 5, 40), r=14, t=0): o.append(E(c, r, rotm(.2, 1 + t * .02, 0), (1, 1, 1), mat=18))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.4, 4)
    if i in (0, 3, 4, 6):
        icefield(o); jup(o, t=t)
        if i == 0: bc, R = hero(o, -.3 + .3 * math.sin(t * .8), 2.3, cam, astro=True, tilt=.15 * math.sin(t * .8))
        if i == 3:
            bc, R = hero(o, -.3, 2.3, cam, astro=True, col=(.7, .75, 1), squint=.6, smile=False); thermo(o, (.8, .3, 2.6), .1)
            br = ease(t, st[1] + .3, .3)
            for k in range(2): o.append(E(part(bc, R, ((.3 + .6 * br) * (k * 2 - 1), -.5 * s - .3 * br, 0)), (.3 * s, .12 * s, .5 * s), R @ rotm(0, 0, br * (k * 2 - 1)), (.8, .1, .12)))
        if i == 4:
            field_lines(o, (3, 5, 40), 14, t, 4, (.9, .5, 1.3)); o.append(BX((0, .4, 2.8), (2, .35, .2), None, ICE, mat=4))
            bc = (-.2, .25 + .15 * (1 - ease(t, st[1], .5)), 3.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.4); o.append(helmet(bc, s))
        if i == 6: hero(o, -.4, 2.3, cam, astro=True); duck7(o, .5, 2.2, cam, helm=True)
    elif i == 1:
        rocky(o, (-1.3, 1.6, 9), 1.45, ICE); rocky(o, (1.6, 1.6, 9), 1.6, (.85, .85, .85), mat=17)
        B.PROJ = {"e": project(cam, tgt, fov, (-1.3, 3.3, 9)), "m": project(cam, tgt, fov, (1.6, 3.4, 9))}
        bc = (-.4, .2, 2.2); floater(o, bc, cam, sc=.8)
    else:
        sky = 7; light = ((0, 300, 0), (.7, .9, 1.2), (.06, .12, .22)); o.append(BX((0, 4.2, 6), (30, .4, 30), None, (.85, .92, 1), mat=4))
        if i == 5:
            for k in range(5): a = t * .4 + k * 1.3; fp = (1.5 * math.cos(a) + .3, 1.6 + .5 * math.sin(a * 1.7), 4.5 + 1.2 * math.sin(a)); fo = fish7(fp, .8, rotm(0, -a - 1.57, 0), (.4, 1, .9)); fo[0][-4] = 1.5; o += fo
        bc = (-.4 + .2 * math.sin(t * .6), .9 + .15 * math.sin(t * .9), 2.5); R = floater(o, bc, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BRING YOUR SKATES", 90), ("ICY. SALTY.", "WHAT A VIEW."))
    if i == 1:
        two(cr, t, "A BIT SMALLER", "THAN OUR MOON", tb=.9)
        if "e" in B.PROJ: x, y = B.PROJ["e"]; tt(cr, "EUROPA", x, y - 30, 48, WH, t, 1.2)
        if "m" in B.PROJ: x, y = B.PROJ["m"]; tt(cr, "MOON", x, y - 30, 48, WH, t, 1.4)
    elif i == 2: two(cr, t, "AN OCEAN UNDER", "THE ICE", cb=CY, tb=1.0); tt(cr, "MORE WATER THAN EARTH'S!", W / 2, 460, 70, WH, t, st[1])
    elif i == 3: two(cr, t, "SURFACE:", "-160°C", cb=CY, sb=140)
    elif i == 4: two(cr, t, "DEADLY RADIATION", "LIVE UNDER ICE", cb=RD)
    elif i == 5: two(cr, t, "BEST PLACE TO", "LOOK FOR LIFE", cb=(.5, 1, .8))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
