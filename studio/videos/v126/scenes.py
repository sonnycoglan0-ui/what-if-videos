import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
URA = (.5, .85, .88)
UR_R = rotm(0, 0, 1.7)
def uranus(o, c, r, t, rings=True):
    gas(o, c, r, URA, UR_R @ rotm(0, t * .05, 0))
    if rings: o.append(ring(c, r * 1.9, .96, rotm(1.25, 0, .25), (.75, .85, .9), fade=.5, emit=.2))
def shiver(t, a=.03): return a * math.sin(t * 40), a * .5 * math.sin(t * 33 + 1)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        uranus(o, (1.3, 2.3, 16), 4.5, t); sun7(o, (-40, 14, 300), 1.0)
        sx, sy = shiver(t, .02 if i == 0 else 0)
        bc = (-.35 + sx, .75 + .06 * math.sin(t * 1.3) + sy, 2.2); floater(o, bc, cam, squint=.2 if i == 0 else -.3, col=(.9, .5, .75))
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t)), shades=True); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        sp = (-2.6, 2.6, 14); sun7(o, sp, .8)
        a = t * .12; uc = (1.6 + .6 * math.cos(a), 1.0, 12 + .6 * math.sin(a)); uranus(o, uc, 1.1, t * 6)
        stream(o, t, sp, uc, n=30, col=(1, .9, .6), r=.03, sp=.25, spread=.05)
        bc = (-.55, .35 + .06 * math.sin(t), 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -1.2 * ease(t, .6, 1.5))
        o += blob(bc, s, R, astro=True, squint=.3 * ease(t, st[1], .5)); o.append(helmet(bc, s))
    elif i == 2:
        sky = 7; light = ((-100, 300, -200), (1.0, 1.2, 1.4), (.1, .16, .24))
        for k in range(14):
            ph = (k * .37 + t * .06) % 1; o.append(E(((k % 5 - 2) * 1.5, 4 - 7 * ph, 5 + (k % 3) * 2.5), .5 + .3 * (k % 2), None, (.55, .85, .9), mat=4, fade=.35))
        thermo(o, (.9, .4, 3.0), .05); snowfall(o, t, 60)
        sx, sy = shiver(t, .035); bc = (-.4 + sx, .85 + sy, 2.3); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=True, col=(.55, .65, 1), squint=.6, smile=False); o.append(helmet(bc, s))
        o.append(E(part(bc, R, (0, -.16 * s, -.95 * s)), (.03, .1, .03), R, (.85, .95, 1), mat=3))
    elif i == 3:
        sp = (-3.5, 3.2, 14); sun7(o, sp, .7); uc = (1.2, 1.6, 9); uranus(o, uc, 1.6, t, rings=False)
        stream(o, t, sp, uc, n=26, col=(1.1, 1.1, 1.0), r=.035, sp=.3, spread=.05)
        stream(o, t, (-2.4, 2.9, 12.5), uc, n=14, col=(1.3, .2, .15), r=.045, sp=.3, spread=.05, seed=5)
        stream(o, t, uc, (.1, 1.2, 2.6), n=22, col=(.3, 1.1, 1.0), r=.03, sp=.3, spread=.08, seed=7)
        bc = (-.5, .6, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    elif i == 4:
        uranus(o, (2.4, 2.6, 14), 1.8, t); clock(o, (-1.3, 2.5, 4.5), t * 3, .4, 6)
        bc = (-.45, .35, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.3); party_hat(o, bc, R)
        cake(o, (.6, -.1, 2.4), 1, 1.0)
        if t > st[1]: o.append(BX((-.05, .05, 2.0), (.025, .45, .025), rotm(0, 0, -.2), (.45, .3, .15))); o.append(E((.03, .52, 2.0), (.12, .03, .03), None, (.45, .3, .15)))
        cam = (.2 + d[0], 1.0 + d[1], -3.0); tgt = (0, .9, 4)
    else:
        sky = 7; light = ((-100, 300, -200), (1.0, 1.2, 1.4), (.1, .16, .24))
        for k in range(10):
            ph = (k * .23 + t * .12) % 1; puff(o, (-2 + .45 * k, -.5 + 4 * ph, 3.5 + (k % 3)), .35, seed=k, col=(.55, .75, .2), n=4, fade=.3 * (1 - ph) + .05)
        kf = ease(t, st[1] - .3, .7); bc = (-.35, .8 - .25 * kf, 2.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, 1.4 * kf)
        o += blob(bc, s, R, astro=True, col=lerp((1, .42, .6), (.7, .8, .3), .4 * kf), squint=.2 + .7 * kf, smile=False); o.append(helmet(bc, s))
        o += egg((.75, .7, 2.6), .6, (.95, .92, .8), rotm(0, 0, t))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("GET THE JOKES OUT", 90), ("FREEZING. SIDEWAYS.", "A BIT WHIFFY."))
    if i == 1: two(cr, t, "TIPPED ON ITS SIDE", "42 YEARS OF SUN", tb=st[1])
    elif i == 2: two(cr, t, "ABOUT", "-224°C", ca=CY, cb=CY, sb=150)
    elif i == 3: two(cr, t, "METHANE SOAKS", "UP RED LIGHT", cb=CY)
    elif i == 4: two(cr, t, "1 DAY ≈ 17 HOURS", "1 YEAR = 84 YEARS", sa=100, sb=100, tb=st[1])
    elif i == 5: two(cr, t, "ROTTEN EGG", "CLOUDS", cb=(.7, 1, .3), sb=130)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
