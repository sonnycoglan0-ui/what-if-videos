import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SAT = (.92, .8, .55)
def saturn(o, c, r, t, tilt=.35):
    R = rotm(tilt, t * .02, .12); gas(o, c, r, SAT, R); o.append(ring(c, r * 2.2, .62, R, (.9, .84, .7), fade=.8)); o.append(ring(c, r * 1.55, .9, R, (.8, .72, .6), fade=.5))
def bathtub(o, c):
    o.append(BX((c[0], c[1] + .35, c[2]), (1.0, .35, .5), None, (.97, .97, .98), mat=13)); o.append(BX((c[0], c[1] + .62, c[2]), (.9, .05, .4), None, (.35, .6, .85), mat=16))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        saturn(o, (1.2, 2.2, 16), 4.0, t)
        bc = (-.35, .75 + .06 * math.sin(t * 1.3), 2.2); floater(o, bc, cam, squint=-.3 * (i == 0))
        if i == 6: dp = (.55, .7 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        gas(o, (0, -9, 14), 10, SAT, rotm(.3, t * .05, 0)); stream(o, t, (0, -2, 4), (0, 5, 4), n=50, col=(1, .9, .7), r=.02, sp=1.2, spread=1.5)
        bc = (-.2, 1.0 + .04 * math.sin(t * 9), 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .15 * math.sin(t * 3)); o += blob(bc, s, R, astro=True, squint=-.5, smile=False); o.append(helmet(bc, s))
    elif i == 2:
        sky = 3; light = WARM; o.append(BX((0, -.05, 4), (8, .05, 8), None, (.85, .85, .9), mat=13)); o.append(BX((0, 2.4, 6), (8, 2.4, .1), None, (.6, .8, .9), mat=4))
        bathtub(o, (.5, 0, 3.6)); sc_ = (.5, .9 + .03 * math.sin(t * 2), 3.5); gas(o, sc_, .32, SAT, rotm(.4, t * .3, .2)); o.append(ring(sc_, .7, .62, rotm(.4, t * .3, .2), (.9, .84, .7), fade=.8))
        cam = (.2 + d[0], 1.5 + d[1], -1.2); tgt = (.2, .8, 3.6); hero(o, -.75, 2.2, cam, squint=-.3)
    elif i == 3:
        sky = 0; light = ((-100, 300, -200), (1.4, 1.0, .6), (.15, .1, .06))
        for k in range(14): ph = (k * .23 + t * .12) % 1; o.append(E(((k % 4 - 1.5) * 1.6, 5 - 7 * ph, 4 + (k % 3) * 2), .8, None, (.75, .55, .3), mat=4, fade=.3))
        sq = ease(t, .5, 2.5); bc = (-.2, .75, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, stretch=1 - .35 * sq, squint=.6 * sq, smile=False); o.append(helmet(bc, s * (1 - .1 * sq)))
    elif i == 4:
        sky = 0; light = ((-100, 300, -200), (.9, .9, 1.1), (.06, .06, .08)); sea(o, (.3, .31, .35))
        bc = (-.3, .8 + .1 * math.sin(t), 2.2); floater(o, bc, cam, squint=.3)
    else:
        saturn(o, (4, 1.5, 30), 4.0, t, .04); cam = (.2 + d[0], 1.55 + d[1], -3.0); tgt = (1, 1.4, 20)
        bc = (-.5, .9, 2.2); floater(o, bc, cam)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("NO PARACHUTE", 96), ("A LONG WAY DOWN", "AND NO BOTTOM"))
    if i == 1: two(cr, t, "NO SOLID", "SURFACE", cb=CY, sb=130)
    elif i == 2: two(cr, t, "IT WOULD FLOAT", "IN A BATH")
    elif i == 3: two(cr, t, "THE PRESSURE", "SQUEEZES HARDER", cb=RD)
    elif i == 4: two(cr, t, "HYDROGEN BECOMES", "LIQUID METAL", sa=100, cb=CY)
    elif i == 5: two(cr, t, "RINGS: HUGE, BUT", "~10 M THICK", sa=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
