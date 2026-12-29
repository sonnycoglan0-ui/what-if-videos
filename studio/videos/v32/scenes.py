import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
PINK = (1, .42, .6)

def tail(o, bc, R, s_, wag=0., up=1., n=10, ln=1.4, col=PINK, tip_out=None):
    p = np.array(part(bc, R, (0, -.35 * s_, .85 * s_))); pts = []
    for k in range(n):
        f = k / (n - 1)
        a = wag * f * 1.6; b = (up * 1.3 - .3) * f
        dloc = np.array([math.sin(a) * .9, math.sin(b) * .9 + (.15 if up > 0 else -.6), math.cos(a) * .9]); dloc /= np.linalg.norm(dloc)
        p = p + R @ dloc * (ln * s_ / n); pts.append(tuple(p))
        o.append(E(tuple(p), (.15 - .07 * f) * s_, None, col))
    if tip_out is not None: tip_out.append(pts[-1])
def chair(o, c):
    o.append(BX((c[0], .45, c[2]), (.3, .04, .3), None, (.55, .35, .2), mat=4))
    o.append(BX((c[0], .9, c[2] + .28), (.3, .45, .03), None, (.55, .35, .2), mat=4)); o.append(BX((c[0], .6, c[2] + .26), (.07, .07, .04), None, (.05, .05, .05)))
    for x in (-.26, .26):
        for z in (-.26, .26): o.append(BX((c[0] + x, .22, c[2] + z), (.03, .22, .03), None, (.45, .28, .15), mat=4))
def monkey(o, c, t):
    BR = (.45, .3, .18)
    o.append(E(c, (.25, .32, .22), None, BR)); hc = (c[0], c[1] + .4, c[2] - .02); o.append(E(hc, .18, None, BR)); o.append(E((hc[0], hc[1] - .04, hc[2] - .15), (.11, .08, .04), None, (.85, .7, .55)))
    for ex in (-1, 1): o.append(E((hc[0] + ex * .07, hc[1] + .03, hc[2] - .17), .025, None, (.05, .05, .05))); o.append(E((hc[0] + ex * .19, hc[1] + .02, hc[2]), (.06, .07, .03), None, (.85, .7, .55)))
    for ex in (-1, 1): o.append(E((c[0] + ex * .2, c[1] - .1, c[2] - .1), (.05, .25, .05), rotm(0, 0, ex * (.4 + .2 * math.sin(t * 2))), BR))
    pts = [(c[0], c[1] - .3, c[2] + .1)]
    for k in range(10):
        f = (k + 1) / 10; pts.append((c[0] + .15 * math.sin(f * 3), c[1] - .3 + 1.2 * f, c[2] + .1 + .05 * math.cos(f * 4)))
    for p in pts: o.append(E(p, .045, None, BR))
    return pts[-1]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -3.4); tgt = (0, .9, 3)
    if i in (0, 6):
        street_set(o)
        bc = stand(.35, 1.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -1.0, 0)
        o += blob(bc, s, R, astro=False); tail(o, bc, R, s, wag=.7 * math.sin(t * 7), up=1, ln=1.8)
        if i == 6: dp = stand(.85, 1.3, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .4
    elif i == 1:
        light = LAB; lab_set(o); sd = light[0]
        stub = ease(t, st[1], 1.2)
        bc = stand(0, 2.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -1.3, 0)
        o += blob(bc, s, R, astro=False); tail(o, bc, R, s, wag=0, up=.2, ln=1.4 - 1.2 * stub)
        cam = (.2 + d[0], 1.0 + d[1], -2.8); tgt = (0, .8, 2.5)
        B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .35
    elif i == 2:
        street_set(o); o.append(BX((0, .7, 2.2), (4, .06, .1), None, (.55, .35, .2), mat=4))
        for x in (-3, 0, 3): o.append(BX((x, .35, 2.2), (.06, .35, .06), None, (.45, .28, .15), mat=4))
        tilt = .35 * math.sin(t * 1.7)
        bc = (lerp(-1.0, .2, ease(t, .5, 7)), .76 + s * .93, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -1.0, 0) @ rotm(0, 0, tilt)
        o += blob(bc, s, R, astro=False, squint=.3); tail(o, bc, R, s, wag=-2.2 * tilt, up=.6, ln=1.8)
        o += cat((1.3, .76 + .22, 2.2), .55, rotm(0, math.pi, 0))
        cam = (.1 + d[0], 1.4 + d[1], -2.8); tgt = (0, .9, 2.4)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    elif i == 3:
        o += [BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, (.82, .78, .66), mat=8)]
        light = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2)); sd = light[0]
        chair(o, (.3, 0, 3)); fall = ease(t, st[1] + 1.4, .5)
        sit = ease(t, .8, 1.0)
        bc = (lerp(-.6, .3, sit) - .5 * fall, lerp(.12 + s * .93, .5 + s * .93, sit) - .35 * fall, 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, 1.4 * fall)
        o += blob(bc, s, R, astro=False, squint=.6 * fall, smile=fall < .5); tail(o, bc, R, s, wag=.3 * math.sin(t * 3), up=.5, ln=1.6)
        cam = (-1.0 + d[0], 1.2 + d[1], -.6); tgt = (0, .7, 3)
        B.FOCUS['d'] = 2.9; B.FOCUS['k'] = .4
    elif i == 4:
        light = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2)); sd = light[0]
        o += [BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, (.3, .45, .35), mat=8)]
        o.append(E((0, .55, 3.2), (.9, .04, .6), None, (.1, .45, .2))); o.append(BX((0, .27, 3.2), (.06, .27, .06), None, (.3, .2, .1)))
        for k in range(5): o.append(BX((-.35 + k * .17, .6, 3.0), (.06, .004, .09), rotm(0, .1 * k, 0), (.97, .97, .97)))
        nerv = ease(t, 3.4, .5)
        bc = stand(0, 3.9, .12); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.9, 0)
        o += blob(bc, s, R, astro=False, squint=.4 * nerv, smile=nerv < .5); tail(o, bc, R, s, wag=.7 * math.sin(t * 9) * (1 - nerv), up=1 - 1.6 * nerv, ln=1.8)
        cam = (-1.9 + d[0], 1.5 + d[1], .6); tgt = (0, .8, 3.7)
        B.FOCUS['d'] = 2.6; B.FOCUS['k'] = .4
    elif i == 5:
        o.append(ground((.25, .45, .18))); o += tree_r((2.0, 0, 6), 1.6, seed=2)
        o.append(BX((1.0, 2.6, 5.5), (1.2, .06, .06), rotm(0, .3, .1), (.35, .22, .12), mat=4))
        tip = (.4 + .1 * math.sin(t), 2.55, 5.4); mc = (tip[0], tip[1] - 1.3 + .05 * math.sin(t * 2), tip[2])
        monkey(o, mc, t)
        bc = stand(.25, 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -1.1, 0); tp = []
        o += blob(bc, s, R, astro=False); tail(o, bc, R, s, wag=-.4, up=1.3, ln=2.0, tip_out=tp)
        if tp and t > st[1]: tray_of_chips(o, (tp[0][0], tp[0][1] + .05, tp[0][2]))
        cam = (.2 + d[0], 1.4 + d[1], -2.6); tgt = (0, 1.3, 4)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF HUMANS", "HAD TAILS?")
        ttext(cr, "*WAG WAG*", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "WE GROW ONE", W / 2, 230, 104, Y, t, .4, st[1] - .1)
        ttext(cr, "BEFORE BIRTH", W / 2, 345, 100, WH, t, 1.0, st[1] - .1)
        ttext(cr, "LEFTOVER:", W / 2, 230, 100, WH, t, st[1] + .1)
        ttext(cr, "YOUR TAILBONE", W / 2, 345, 104, CY, t, st[1] + .6)
    elif i == 2:
        ttext(cr, "BETTER BALANCE", W / 2, 240, 104, Y, t, .4, st[1] - .1)
        ttext(cr, "PARKOUR: EASY", W / 2, 240, 110, CY, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "CHAIRS NEED", W / 2, 230, 104, WH, t, .4, st[1] - .1)
        ttext(cr, "A TAIL HOLE", W / 2, 345, 110, Y, t, .9, st[1] - .1)
        ttext(cr, "SKINNY JEANS:", W / 2, 230, 100, WH, t, st[1] + .1)
        ttext(cr, "NOPE", W / 2, 350, 130, RD, t, st[1] + .6)
    elif i == 4:
        ttext(cr, "HAPPY = WAG", W / 2, 230, 110, Y, t, .4, st[1] - .1)
        ttext(cr, "NERVOUS = TUCKED", W / 2, 345, 90, CY, t, 3.2, st[1] - .1)
        ttext(cr, "POKER:", W / 2, 230, 110, WH, t, st[1] + .1)
        ttext(cr, "IMPOSSIBLE", W / 2, 350, 120, RD, t, st[1] + .4)
    elif i == 5:
        ttext(cr, "TAIL = FIFTH HAND", W / 2, 240, 96, Y, t, .5)
        ttext(cr, "CHIPS: SECURED", W / 2, 355, 96, CY, t, st[1] + .8)
    elif i == 6:
        ttext(cr, "TAILS? YES PLEASE", W / 2, 260, 96, Y, t, .5, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF MOSQUITOES", "WENT EXTINCT?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
