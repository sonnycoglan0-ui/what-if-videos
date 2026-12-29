import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def wplant(o, c, t, s_=1., ph=0., walk=1., leaf=(.25, .6, .2), face=True):
    st_ = math.sin(t * 7 * walk + ph); lift = .05 * abs(st_) * s_
    for k in (-1, 1): o.append(E((c[0] + k * .1 * s_ + .06 * s_ * st_ * k, .05 * s_ + .04 * s_ * max(0, st_ * k), c[2]), (.05 * s_, .05 * s_, .08 * s_), None, (.55, .35, .2), mat=4))
    pc = (c[0], .25 * s_ + lift, c[2]); o.append(E(pc, (.18 * s_, .16 * s_, .18 * s_), None, (.78, .38, .22), mat=4))
    o.append(E((pc[0], pc[1] + .14 * s_, pc[2]), (.16 * s_, .02 * s_, .16 * s_), None, (.3, .2, .12)))
    o.append(BX((pc[0], pc[1] + .35 * s_, pc[2]), (.015 * s_, .22 * s_, .015 * s_), None, (.2, .45, .15)))
    for k in range(5): a = k * 1.25 + .2 * math.sin(t * 3 + ph); o.append(E((pc[0] + .14 * s_ * math.cos(a), pc[1] + (.4 + .06 * k) * s_, pc[2] + .14 * s_ * math.sin(a)), (.13 * s_, .025 * s_, .07 * s_), rotm(0, -a, .4), leaf))
    if face:
        for k in (-1, 1): o.append(E((pc[0] + .06 * k * s_, pc[1] + .03 * s_, pc[2] - .17 * s_), .025 * s_, None, (.05, .05, .05)))
def can(o, c):
    o.append(E((c[0], .2, c[2]), (.2, .2, .15), None, (.3, .55, .8), mat=13)); o.append(BX((c[0] + .3, .3, c[2]), (.15, .02, .02), rotm(0, 0, .6), (.3, .55, .8), mat=13))
def flytrap(o, c, t, snap):
    o.append(BX((c[0], .2, c[2]), (.012, .2, .012), None, (.2, .5, .15)))
    for k in (-1, 1): o.append(E((c[0], .42 + k * .05 * (1 - snap) + k * .01, c[2]), (.16, .05, .12), rotm(0, 0, k * .6 * (1 - snap)), (.35, .7, .2) if k > 0 else (.75, .2, .2), mat=13))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -2.6); tgt = (0, .7, 4)
    if i == 0:
        o.append(ground((.3, .5, .2))); o += tree_r((-3, 0, 9), 1.3, seed=1); o += tree_r((3, 0, 10), 1.4, seed=4)
        for k in range(3): wplant(o, (lerp(-.4, 2.0, ((t * .12 + k * .3) % 1)), 0, 3.2 + .5 * k), t, 1.0, k)
        bc = stand(-.4, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False, squint=-.4)
    elif i == 1:
        o.append(ground((.3, .5, .2))); o += tree_r((-2.2, 0, 4.5), 1.6, seed=2)
        for k in range(3): wplant(o, (lerp(-1.6 + .3 * k, .6 + .4 * k, ease(t, .3 + .4 * k, 4)), 0, 3.6 + .3 * (k % 2)), t, 1.0, k * 2)
        bc = stand(-.4, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, shades=True)
    elif i == 2:
        o.append(ground((.5, .45, .3))); can(o, (1.0, 0, 3.8)); o.append(E((.8, .01, 3.6), (.6, .01, .4), None, (.2, .35, .5), mat=13))
        wplant(o, (lerp(-.6, .55, ease(t, .4, 4)), 0, 3.4), t, 1.1, 0, leaf=(.45, .55, .2))
        bc = stand(-.7, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
    elif i == 3:
        o.append(ground((.3, .5, .2))); wplant(o, (lerp(-.3, -.15, t / 8), 0, 3.0), t * .15, 1.0, 0)
        o += snail((lerp(-1.4, 1.6, ease(t, .5, 6)), 0, 2.8), .35, rotm(0, 0, 0))
        bc = stand(-.7, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5)
        cam = (.2 + d[0], 1.0 + d[1], -2.2); tgt = (0, .5, 3.5)
    elif i == 4:
        o.append(ground((.3, .5, .2))); sun_x = math.sin(t * .4) * .6
        for k in range(3):
            x = -.2 + .5 * k; h = 1.2 + .1 * k; o.append(E((x, h / 2, 4.2), (.03, h / 2, .03), None, (.2, .5, .15)))
            hc = (x + .1 * sun_x, h, 4.1); R = rotm(0, sun_x, 0) @ rotm(-.3, 0, 0)
            for j in range(10): a = j * .628; o.append(E(part(hc, R, (.2 * math.cos(a), .2 * math.sin(a), 0)), (.09, .04, .02), R @ rotm(0, 0, a), (1, .8, .1)))
            o.append(E(hc, (.13, .13, .05), R, (.35, .2, .1), mat=4))
        flytrap(o, (1.1, 0, 3.0), t, 1 if (t % 2.5) > 1.8 else 0)
        bc = stand(-.75, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 1.2 + d[1], -2.6); tgt = (.1, .9, 4)
    elif i == 5:
        o.append(ground((.25, .38, .18))); pts = [(-1.6, 6), (.3, 5), (2.0, 6.5), (-.6, 8), (1.4, 9)]
        for k, (x, z) in enumerate(pts): o += tree_r((x, 0, z), 1.2, seed=k)
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                if abs(pts[a][0] - pts[b][0]) + abs(pts[a][1] - pts[b][1]) > 4: continue
                for k in range(10):
                    f = k / 9; ph = (t * .5 + f) % 1
                    o.append(E((pts[a][0] * (1 - f) + pts[b][0] * f, .02, pts[a][1] * (1 - f) + pts[b][1] * f), .045, None, (1, .85, .4), emit=2 + 3 * (ph < .2)))
        bc = stand(-.4, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 2.0 + d[1], -2.4); tgt = (0, .6, 6)
    else:
        o.append(ground((.3, .5, .2))); hz = 6.5 - 3.4 * ease(t, .5, st[1] + 2)
        o.append(BX((.9, .55, hz), (.7, .55, .35), None, (.15, .4, .12), mat=8))
        for k in (-1, 1): o.append(E((.9 + .2 * k, .7, hz - .37), .06, None, (1, 1, 1))); o.append(E((.9 + .2 * k, .7, hz - .41), .03, None, (0, 0, 0)))
        bc = stand(-.4, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        dp = stand(.2, 1.8, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF PLANTS", "COULD WALK?")
        ttext(cr, "THE GARDEN'S LEAVING", W / 2, 260, 84, (.5, 1, .5), t, st[1] + .2)
    elif i == 1:
        ttext(cr, "CHASING", W / 2, 230, 120, WH, t, .4); ttext(cr, "THE SUNSHINE", W / 2, 345, 110, Y, t, 1.0)
    elif i == 2:
        ttext(cr, "THIRSTY?", W / 2, 230, 120, CY, t, .4); ttext(cr, "WALK TO WATER", W / 2, 345, 104, WH, t, 1.0)
    elif i == 3:
        ttext(cr, "TOP SPEED:", W / 2, 230, 116, WH, t, .4); ttext(cr, "LOSES TO A SNAIL", W / 2, 345, 96, RD, t, 1.8)
    elif i == 4:
        ttext(cr, "PLANTS ALREADY", W / 2, 230, 110, WH, t, .4); ttext(cr, "MOVE A BIT", W / 2, 345, 116, (.5, 1, .5), t, 1.0)
    elif i == 5:
        ttext(cr, "UNDERGROUND", W / 2, 230, 116, Y, t, .4); ttext(cr, "FUNGI NETWORK", W / 2, 345, 104, WH, t, 1.0)
    else:
        ttext(cr, "DON'T TRUST", W / 2, 240, 116, WH, t, .4, st[1] - .1); ttext(cr, "THE HEDGE", W / 2, 355, 120, (.5, 1, .5), t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF IT SNOWED", "EVERY DAY?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
