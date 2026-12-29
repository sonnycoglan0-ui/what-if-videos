import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def moth(c, sz, t): return [E(c, (.05 * sz, .05 * sz, .12 * sz), None, (.75, .65, .5))] + [E((c[0] + k * .14 * sz, c[1], c[2]), (.14 * sz, .02 * sz, .1 * sz), rotm(0, 0, k * .5 * math.sin(t * 30)), (.8, .7, .55)) for k in (-1, 1)]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = NIGHT; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.4, 4)
    if i == 0:
        kitchen(o, wall=(.35, .38, .45)); o.append(BX((1.4, 1.0, 3.6), (.45, 1.0, .4), None, (.85, .87, .9), mat=13)); o.append(BX((1.0, 1.3, 3.19), (.02, .25, .02), None, (.5, .5, .5)))
        cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6); bc, R = hero(o, -.35, 2.3, cam, y0=.95, squint=.5); sound_rings(o, part(bc, R, (0, 0, -.5)), t, 3, (.5, .9, 1.2), 1.4)
    elif i in (1, 2, 3, 5, 6):
        grass(o, (.15, .22, .12)); trees(o, 4, 11, col=(.08, .15, .08)); o.append(E((3, 7, 40), 1.5, None, (1, 1, .95), emit=1.5))
        bt = (.3 + .4 * math.sin(t * .7), 2.0 + .2 * math.sin(t * 1.3), 4); o += bat(bt, .8, face_cam(bt, cam, (0, 1, 0)) @ rotm(0, math.pi, 0), t)
        if i == 1:
            sound_rings(o, bt, t, 3, (.5, .9, 1.2), 2.5); mc = (-1.2, 2.5, 5); o += moth(mc, 1.5, t); sound_rings(o, mc, t + .5, 2, (1, .7, .3), 1.0)
        if i == 2: sound_rings(o, bt, t * 1.5, 4, (.7, .5, 1.2), 2.0); hero(o, -.6, 2.3, cam, squint=.3)
        if i == 3:
            mc = (lerp(-1.5, bt[0], ease(t, .3, 2.5)), lerp(3, bt[1], ease(t, .3, 2.5)), 4.5 - .5 * ease(t, .3, 2.5))
            if t < 2.8: o += moth(mc, 1.5, t)
            light = ((-100, 300, -200), (.2, .22, .3), (.03, .03, .05))
        if i == 5:
            for k in range(24): a = t * 2 + k * .8; o += moth((bt[0] + 1.2 * math.cos(a) * (1 + .3 * math.sin(k)), bt[1] + .6 * math.sin(a * 1.7 + k), bt[2] + .8 * math.sin(a)), .8, t + k)
        if i == 6: hero(o, -.5, 2.3, cam); duck7(o, .5, 2.2, cam)
    else:
        sky = 5; light = SEAL; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8)); dc = (.5, 1.4, 4.5); o += dolphin(dc, .9, rotm(0, 2.8, 0))
        sound_rings(o, part(dc, rotm(0, 2.8, 0), (1.1 * .9, 0, 0)), t, 3, (.6, 1, 1.2), 2.0, rotm(0, 1.3, 1.57)); bc = (-.7, .9, 2.4); floater(o, bc, cam, sc=.85)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("FOUND THE FRIDGE", 92), ("GREAT IN THE DARK.", "TICK TOCK."))
    if i == 1: two(cr, t, "CALL OUT,", "LISTEN FOR ECHOES", sb=96, cb=CY)
    elif i == 2: two(cr, t, "TOO HIGH", "FOR US TO HEAR", cb=(.8, .6, 1))
    elif i == 3: two(cr, t, "HUNTS IN", "TOTAL DARKNESS")
    elif i == 4: two(cr, t, "DOLPHINS TOO", "+ SOME PEOPLE", cb=CY, tb=st[1])
    elif i == 5: two(cr, t, "HUNDREDS OF", "BUGS AN HOUR")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
