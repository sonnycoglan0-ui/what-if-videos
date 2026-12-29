import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
ROG = (.12, .13, .18)
def torch(o, bc, R, t):
    o.append(E(part(bc, R, (.5, -.1, -.45)), (.06, .06, .18), R, (.3, .3, .32), mat=13)); o.append(E(part(bc, R, (.5, -.1, -.65)), .05, R, (1, .95, .7), emit=5))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DARKSP; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 3, 6):
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.2, .22, .3), mat=8, aux=1)); light = ((-.3, 1.5, 0), (1.2, 1.1, .9), (.03, .03, .05))
        bc, R = hero(o, -.3, 2.3, cam, astro=True, squint=.5 * (i == 3), col=(.75, .65, 1) if i == 3 else (1, .42, .6), smile=i != 3); torch(o, bc, R, t)
        if i == 6: duck7(o, .5, 2.2, cam, helm=True)
    elif i == 1:
        pc = (.5 + .2 * t, 1.4, 9); rocky(o, pc, 2.2, ROG, rotm(.3, t * .1, 0)); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        rr = np.random.default_rng(5)
        for k in range(60): o.append(E((rr.uniform(-6, 6), rr.uniform(-3, 6), rr.uniform(8, 30)), rr.uniform(.08, .3), None, (.35, .38, .5), mat=4))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    elif i == 4:
        pc = (.4, 1.4, 8); o.append(E(pc, 2.2, rotm(.3, t * .05, 0), (.6, .7, .85), mat=4, fade=.3)); o.append(E(pc, 1.8, None, (.15, .4, .9), emit=.4, fade=.55)); o.append(E(pc, 1.1, None, (1, .5, .2), emit=1.5))
        bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    else:
        sc = (.3, 1.6, 12); k = math.exp(-((t - 2.2) / .8) ** 2); o.append(E(sc, .4 + .3 * k, None, (1, .95, .8), emit=4 + 10 * k)); o.append(ring(sc, .9, .8, rotm(1.57, 0, 0), (1, .9, .7), fade=.6 * k + .01, emit=3 * k))
        rocky(o, (lerp(-3, 3, ease(t, .3, 4)), 1.6, 8), .5, ROG); bc = (-.7, .2, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("JUST DRIFTING...", 100), ("DARK. FREEZING.", "NOBODY TO WAVE AT."))
    if i == 1: two(cr, t, "NO STAR", "TO ORBIT", cb=CY)
    elif i == 2: two(cr, t, "BILLIONS", "IN OUR GALAXY?", ca=Y, cb=WH, sa=130)
    elif i == 3: two(cr, t, "BELOW -200°C", "FOREVER NIGHT", ca=CY)
    elif i == 4: two(cr, t, "WATER UNDER", "THE ICE?", cb=CY)
    elif i == 5: two(cr, t, "FOUND BY", "BENDING STARLIGHT", cb=Y)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
