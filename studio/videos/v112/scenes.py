import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SEAB = (.08, .25, .55)
NOW = [(1, .6, -1), (-1, .4, -1), (0, -.5, -1), (.9, -.6, -.6), (-.8, -.5, -.8), (.2, .9, -.6), (-.5, .2, -1.2), (.6, 0, -1.1)]
PAN = [(.1, .1, -1), (.3, .2, -1), (-.1, .25, -1), (.2, -.1, -1), (0, -.2, -1), (-.2, .0, -1), (.35, -.05, -1), (.15, .35, -1)]
def globe(o, c, r, k, t):
    o.append(E(c, r, None, SEAB, mat=13)); dirs = [tuple(np.array(a) * (1 - k) + np.array(b) * k) for a, b in zip(NOW, PAN)]
    landmass(o, c, r, dirs, (.3, .55, .25), .3)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    gc = (.4, 1.5, 7.5)
    if i in (0, 6): globe(o, gc, 2.0, 0 if i == 0 else 1, t); bc = (-.6, .2 + .06 * math.sin(t), 2.2); floater(o, bc, cam, sc=.85)
    if i == 6: dp = (.3, .1 + .06 * math.sin(t + 1), 2.3); o += duck(dp, .22, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .22 * .9, .02))
    elif i == 1: globe(o, gc, 2.0, 1 - ease(t, st[1], 3), t); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        globe(o, gc, 2.0, .05 * math.sin(t * .5), t); clock(o, (-1.0, 2.8, 4), t * 8, .35, 4); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=.4)
    elif i == 3: globe(o, gc, 2.0, ease(t, .5, st[1] + 1.5), t); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    elif i == 4:
        sky = 3; light = ((-150, 300, -200), (2.6, 2.3, 1.9), (.18, .16, .14)); sandy(o, (.8, .6, .4)); sunball(o, (-5, 7, 40), 1.6, 8)
        hero(o, -.3, 2.3, cam, red=.3, squint=.5, smile=False)
    elif i == 5:
        sky = 0; light = SPL; o.append(BX((0, -.2, 6), (8, .1, 6), None, SEAB, mat=13)); k = ease(t, .5, 3)
        o.append(E((-1.7 + 1.0 * k, -.05, 6.5), (1.3, .15, 1.6), rotm(0, .3, 0), (.3, .55, .25), mat=4)); o.append(E((1.7 - 1.0 * k, -.05, 6.0), (1.2, .15, 1.8), rotm(0, -.2, 0), (.35, .6, .3), mat=4))
        cam = (.2 + d[0], 4.0 + d[1], 1.0); tgt = (0, 0, 6.2)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("IMAGINE THE QUEUES", 90), ("BIG. DRY.", "LONG DRIVE TO THE BEACH."))
    if i == 1: two(cr, t, "~300 MILLION YRS AGO", "PANGAEA", sa=86, sb=130)
    elif i == 2: two(cr, t, "AS FAST AS", "FINGERNAILS GROW", cb=CY)
    elif i == 3: two(cr, t, "IN ~250 MILLION YRS", "PANGAEA ULTIMA?", sa=86)
    elif i == 4: two(cr, t, "THE MIDDLE:", "HOT & DRY", cb=(1, .6, .3))
    elif i == 5:
        two(cr, t, "SCOTLAND + ENGLAND", "WERE APART", sa=96, tb=1.0)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
