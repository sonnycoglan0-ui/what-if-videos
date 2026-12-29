import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def egg_(o, c): o.append(E(c, (.12, .15, .12), None, (.95, .93, .88), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    PR = lambda p: face_cam(p, cam, (0, 1, 0)) @ rotm(0, math.pi, 0)
    if i in (0, 3, 4, 6):
        snowy(o); hills(o, (.92, .94, .98))
        if i == 3: snowfall(o, t, 70)
        if i in (0, 6):
            for k in range(3): pc = (.4 + .8 * k + .3 * math.sin(t * .5 + k), .55, 3.8 + .9 * k); o += penguin(pc, .55, PR(pc) @ rotm(0, .3 * math.sin(t + k), 0), t + k, 1)
            bc, R = hero(o, -.5, 2.3, cam, tilt=0); o.append(E(part(bc, R, (0, -.1 * s, -.6 * s)), (.55 * s, .7 * s, .45 * s), R, (.97, .97, .95)))
            if i == 6: duck7(o, .3, 2.0, cam)
        if i == 3:
            for k in range(16):
                a = k * 2.4; rr_ = .45 * math.sqrt(k); pc = (.6 + rr_ * math.cos(a + t * .1), .55, 5 + rr_ * math.sin(a + t * .1) * .7); o += penguin(pc, .5, PR(pc) @ rotm(0, .3 * math.sin(k), 0), t + k, .3)
            tgt = (0, .9, 5)
        if i == 4:
            pc = (.3, .6, 3.4); o += penguin(pc, .7, PR(pc), t); egg_(o, (.3, .23, 3.05)); hero(o, -.8, 2.4, cam, squint=-.3)
    elif i in (1, 2):
        sky = 5 if i == 1 else 7; light = SEAL if i == 1 else ((0, 300, 0), (.5, .7, 1.0), (.03, .08, .15))
        if i == 1: o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.6, .65, .7), mat=8))
        pc = (lerp(-1.2, 1.2, (t * .12) % 1) if i == 1 else .3, 1.2 + .3 * math.sin(t * 2) - (1.5 * t if i == 2 else 0), 3.2); o += penguin(pc, .6, rotm(0, 0, -1.4) @ rotm(0, 1.57, 0) if i == 1 else rotm(3.0, 0, 0), t * 2, 1)
        if i == 2: tgt = (0, pc[1], 4); cam = (.2 + d[0], pc[1] + .3, -3.0)
    else:
        sky = 3; light = WARM; sandy(o, (.4, .35, .32)); sea(o, (.06, .3, .35), .02); o.append(BX((0, -.4, 6), (3000, .5, 3), None, (.35, .3, .28), mat=4))
        pc = (.7, .55, 3.4); o += penguin(pc, .5, PR(pc), t, .5); hero(o, -.6, 2.3, cam, shades=True)
        o.append(E((-4, 4.5, 14), (.2, 4.5, .2), rotm(0, 0, .2), (.5, .35, .2))); [o.append(E((-3.2 + 1.2 * math.cos(a), 8.8, 14 + 1.2 * math.sin(a)), (1.2, .12, .4), rotm(0, -a, -.4), (.2, .5, .2))) for a in np.linspace(0, 6, 6)]
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("WADDLE MODE: ON", 96), ("FREEZING. FISHY.", "FAB SWIMMERS."))
    if i == 1: two(cr, t, "THEY FLY", "UNDERWATER", cb=CY)
    elif i == 2: two(cr, t, "DIVES OVER", "500 METRES", cb=CY); tt(cr, f"{int(max(0, t - .3) * 90)} M", W / 2, 470, 90, WH, t, .3)
    elif i == 3: two(cr, t, "THEY HUDDLE", "IN THOUSANDS")
    elif i == 4: two(cr, t, "DAD HOLDS THE EGG", "FOR ~2 MONTHS", sa=96)
    elif i == 5: two(cr, t, "PENGUINS NEAR", "THE EQUATOR", cb=(1, .7, .3))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
