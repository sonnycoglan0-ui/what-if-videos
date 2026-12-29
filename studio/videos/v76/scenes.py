import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
NEP = (.05, .15, .6)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        gas(o, (1.2, 2.2, 16), 5.5, NEP, rotm(.2, t * .03, .1)); sun7(o, (-30, 12, 300), 1.2)
        bc = (-.35, .75 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam)
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        sp = (-2.2, 2.4, 14); sun7(o, sp, .7); gas(o, (2.6, .2, 14), .55, NEP)
        stream(o, t, sp, (2.6, .2, 14), n=36, col=(1, .9, .6), r=.035, sp=.25, spread=.05)
        bc = (-.55, .35 + .06 * math.sin(t), 2.2); floater(o, bc, cam, squint=.3 * ease(t, st[1], .5))
    elif i == 2:
        gas(o, (0, -6.2, 12), 7, NEP, rotm(.1, t * .2, 0)); stream(o, t, (-6, 1.4, 6), (6, 1.0, 6), n=60, col=(.85, .95, 1.2), r=.025, sp=1.6, spread=1.2)
        blow = ease(t, .5, 1.2); bc = (-.4 + .35 * blow + .05 * math.sin(t * 9), .7 + .05 * math.sin(t * 7), 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -.35 * blow)
        o += blob(bc, s, R, astro=True, squint=.6 * blow, stretch=1 - .08 * blow); o.append(helmet(bc, s))
        uc = (lerp(-.2, 5, ease(t, st[1] - .2, 2.2)), 1.4 + .6 * ease(t, st[1] - .2, 2.2), 3.2); o += umbrella(uc, .5, rotm(0, 0, -.6 - 3 * ease(t, st[1] - .2, 2.2)))
    elif i == 3:
        sky = 7; light = ((-100, 300, -200), (.9, 1.1, 1.4), (.08, .12, .22)); sink = t * .25
        for k in range(16):
            ph = (k * .37 + t * .08) % 1; o.append(E(((k % 5 - 2) * 1.4, 4 - 7 * ph, 4 + (k % 3) * 2.5), .5 + .3 * (k % 2), None, (.35, .55, .9), mat=4, fade=.35))
        bc = (-.3, .9 - .15 * math.sin(t * .6), 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .2 * math.sin(t))
        o += blob(bc, s, R, astro=True, squint=-.3, smile=t < st[1]); o.append(helmet(bc, s))
    elif i == 4:
        sp = (0, 1.4, 9); sun7(o, sp, .35); o.append(ring(sp, 2.8, .985, rotm(.25, 0, 0), (.4, .6, 1), fade=.6, emit=1))
        a = t * .06 + 1; gas(o, (sp[0] + 2.8 * math.cos(a), sp[1] + .7 * math.sin(a), sp[2] + 2.8 * math.sin(a) * .97), .25, NEP)
        bc = (-.5, .35, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.3); party_hat(o, bc, R)
        cake(o, (.55, -.1, 2.4), 1, 1.0); cam = (.2 + d[0], 1.0 + d[1], -3.0); tgt = (0, .9, 4)
    else:
        sky = 7; light = ((-100, 300, -200), (1.0, 1.1, 1.5), (.08, .12, .22))
        rr = np.random.default_rng(3)
        for k in range(22):
            ph = (rr.random() + t * .18) % 1; o.append(diamond((rr.uniform(-2.5, 2.5), 4.5 - 6 * ph, rr.uniform(2.5, 8)), .09 + .05 * rr.random(), rotm(t * 2 + k, t + k, 0)))
        bc = (-.3, .7, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0); o += blob(bc, s, R, astro=True, shades=t > st[1]); o.append(helmet(bc, s))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("PACK TEN SCARVES", 86), ("WINDY. FREEZING.", "NOWHERE TO SIT"))
    if i == 1: two(cr, t, "30× FURTHER", "LIGHT: 4 HOURS", tb=st[1])
    elif i == 2: two(cr, t, "WINDS OVER", "2,000 KM/H", tb=.9)
    elif i == 3: two(cr, t, "NO GROUND", "JUST GAS & SLUSH", ca=CY, tb=1.0)
    elif i == 4: two(cr, t, "1 YEAR =", "165 EARTH YEARS")
    elif i == 5: two(cr, t, "IT MIGHT", "RAIN DIAMONDS", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
