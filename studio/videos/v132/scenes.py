import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
SUNNY = ((-200, 300, -250), (2.3, 2.2, 2.0), (.18, .2, .25))
def beach(o):
    sea(o, (.08, .28, .36), y=-.03); o.append(BX((0, -.5, 0), (60, .5, 5.5), None, (.86, .76, .55), mat=8))
def legs(o, c, sz, R, t, stamp=0.):
    for k, ez in enumerate((-1, 1)):
        up = stamp * max(0, math.sin(t * 9 + k * math.pi)) * .08 * sz
        top = part(c, R, (0, -.15 * sz, ez * .09 * sz)); ft = (top[0], c[1] - .52 * sz + up, top[2])
        o.append(E(((top[0] + ft[0]) / 2, (top[1] + ft[1]) / 2, top[2]), (.025 * sz, (top[1] - ft[1]) / 2, .025 * sz), None, (1, .6, .3)))
        o.append(E((ft[0] + .05 * sz, ft[1], ft[2]), (.09 * sz, .02 * sz, .06 * sz), None, (1, .6, .3)))
def gull_st(o, c, sz, R, t, flap=0., stamp=0.):   # standing gull, c = body centre
    o += gull(c, sz, R, flap); legs(o, c, sz, R, t, stamp)
def worm(o, c, h, t):
    for k in range(6): o.append(E((c[0] + .02 * math.sin(t * 5 + k), c[1] + h * k / 5, c[2]), .035, None, (.9, .5, .55), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SUNNY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.2, 4)
    FL = rotm(0, math.pi, 0)
    if i in (0, 6):
        beach(o)
        if i == 0:
            k = ease(t, st[1] - .5, 1.5); gc = (lerp(6, 1.2, k), lerp(5, 1.35, k), 7.0); gull_st(o, gc, 2.4, FL @ rotm(0, .4, .1 - .1 * k), t, flap=.6 * math.sin(t * 6) * (1 - k))
            tray_of_chips(o, (.55, .6, 2.3)); o.append(BX((.55, .3, 2.3), (.04, .3, .04), None, (.5, .35, .2)))
            hero(o, -.45, 2.3, cam, squint=.3 * k, smile=k < .5)
        else:
            k = ease(t, .4, 2.0); gc = (lerp(1.5, -2, k), lerp(1.4, 4.5, k), lerp(4, 7, k)); gull_st(o, gc, 2.4, FL @ rotm(0, -.5, -.3), t, flap=.7 * math.sin(t * 7))
            for j in range(8): o.append(BX((gc[0] + .9 + (j % 4 - 1.5) * .1, gc[1] - .1, gc[2] + (j // 4 - .5) * .1), (.025, .025, .09), rotm(0, j, 0), (1, .82, .35)))
            fallen(o, -.35, 2.4, cam, t, .6); duck7(o, .6, 2.3, cam)
    elif i == 1:
        beach(o); gc = (.55, 1.55, 3.2); o += gull(gc, 1.0, rotm(-.2, math.pi / 2, 0) @ rotm(0, 0, 0), .0)
        o.append(BX((.5, .72, 3.2), (1.0 * ease(t, .6, 1), .03, .03), None, (1, .85, .2), mat=13))
        for k in range(7): o.append(BX((-.5 + k / 3, .78, 3.18), (.008, .05, .01), None, (.1, .1, .1), fade=ease(t, .6, 1)))
        hero(o, -.7, 2.3, cam, squint=-.3, sc=.8)
    elif i == 2:
        beach(o); gc = (.85, .7, 3.2); gull_st(o, gc, 1.4, FL @ rotm(0, .6, .15 * math.sin(t * 2)), t)
        bk = part(gc, FL @ rotm(0, .6, 0), (.75 * 1.4, .13 * 1.4, 0))
        for j in range(3): ph = (t * .9 + j / 3) % 1; o.append(E((bk[0], bk[1] - .5 * ph, bk[2]), .025, None, (1, 1, 1), mat=3, fade=.8 * (1 - ph) + .05))
        hero(o, -.75, 2.5, cam, squint=-.3)
    elif i == 3:
        beach(o); k = ease(t, .4, 1.2)
        o.append(BX((-1.2, 1.7, 4.5), (.15, .15, .15), None, (.3, .6, 1), mat=13))
        for j in range(8): o.append(BX((.4 + .32 * (j % 2), 1.55 + .32 * ((j // 2) % 2), 4.5 + .32 * (j // 4)), (.15 * k, .15 * k, .15 * k), None, (1, .5, .3), mat=13))
        tired = ease(t, st[1], 1); gc = (.8, 2.2 - .8 * tired + .1 * math.sin(t * 12), 8.0); o += gull(gc, 1.8, FL @ rotm(0, .3, 0), .8 * math.sin(t * 14))
        hero(o, -.5, 2.3, cam, squint=.3)
    elif i == 4:
        sky = 3.3; light = ((-300, 80, -100), (2.0, 1.5, 1.1), (.15, .12, .16)); sea(o, (.1, .25, .35))
        gc = (lerp(4, -1, ease(t, 0, st[-1] + 3)), 4.2 + .2 * math.sin(t), 20); o += gull(gc, 4.0, rotm(-.3, math.pi / 2 - .5, 0), .05 * math.sin(t))
        bc = (-.5, .7 + .04 * math.sin(t * 1.5), 2.5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=-.5)
        o.append(ring((bc[0], bc[1] - .15, bc[2]), s * 1.35, .6, rotm(0, 0, 0), (1, .3, .25), fade=1)); cam = (.2 + d[0], 1.4 + d[1], -3.0); tgt = (0, 1.3, 5)
    else:
        grass(o, (.3, .5, .2)); hills(o); gc = (.5, .75, 3.2); gull_st(o, gc, 1.4, FL @ rotm(0, .5, 0), t, stamp=1.0)
        for j, x in enumerate((-.1, .3, 1.2)): worm(o, (x, 0, 2.7 + .2 * j), .25 * ease(t, st[1] - .6 + .4 * j, .6), t)
        bc = (-.6, .12 + s * .93 + .06 * abs(math.sin(t * 4.5)), 2.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .15 * math.sin(t * 4.5)); o += blob(bc, s, R, astro=False, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("MIND YOUR CHIPS", 96), ("HOLD ON TO", "YOUR CHIPS!"))
    if i == 1: two(cr, t, "WINGS UP TO", "~1.5 METRES")
    elif i == 2: two(cr, t, "THEY CAN DRINK", "SEAWATER", cb=CY)
    elif i == 3: two(cr, t, "2× THE SIZE", "= 8× THE WEIGHT", cb=RD)
    elif i == 4: two(cr, t, "ANCIENT SEABIRDS:", "~6 M WINGS", sa=100)
    elif i == 5: two(cr, t, "THE WORM", "DANCE", cb=(1, .6, .7), sb=140)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
