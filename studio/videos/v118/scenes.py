import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    ec = (.4, 1.4, 8)
    if i in (0, 6):
        earth(o, ec, 2.0, t) if i == 0 else o.append(E(ec, 2.0, rotm(.4, t * .05, 0), (.55, .52, .5), mat=4))
        bc = (-.5, .25 + .02 * math.sin(t * 30), 2.2); floater(o, bc, cam, sc=.85, col=(.75, .65, 1), squint=.5, smile=False)
        if i == 6: dp = (.3, .15 + .06 * math.sin(t), 2.3); o += duck(dp, .22, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .22 * .9, .02))
    elif i == 1: core_cut(o, ec, 2.0, t); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        k = ease(t, .5, st[1] + 1); core_cut(o, ec, 2.0, t, cold=k); field_lines(o, ec, 2.0, t, 4, fade=1 - k)
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=.4 * k)
    elif i == 3:
        sky = 3.1; light = COLD; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.4, .4, .42), mat=8)); hills(o, (.38, .36, .38))
        o.append(E((3, 0, 26), (7, 5, 7), None, (.25, .23, .24), mat=4)); hero(o, -.3, 2.3, cam, squint=.3)
    elif i == 4: o.append(E(ec, 2.0, rotm(.3, t * .05, 0), (1, 1, 1), mat=5)); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, smile=False)
    else:
        core_cut(o, ec, 2.0, t)
        for k in range(10): a = t * 2 + k * .63; o.append(E((ec[0] + .45 * math.cos(a), ec[1] + .45 * math.sin(a), ec[2] - .5), .03, None, (1, 1, .8), emit=4))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("PLANET FREEZER MODE", 88, CY), ("NO VOLCANOES.", "NO SHIELD. DULL."))
    if i == 1: two(cr, t, "IRON + NICKEL", "OUTER CORE: LIQUID", sb=96, cb=(1, .6, .3), tb=st[1])
    elif i == 2: two(cr, t, "COOL THE CORE", "= NO SHIELD", cb=RD)
    elif i == 3: two(cr, t, "NO INNER HEAT", "NO NEW MOUNTAINS", sb=96)
    elif i == 4: two(cr, t, "LIKE MARS:", "COOLED & QUIET", cb=(1, .5, .3))
    elif i == 5: two(cr, t, "INNER CORE:", "SOLID! SQUEEZED", cb=Y)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
