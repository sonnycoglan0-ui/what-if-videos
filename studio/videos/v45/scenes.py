import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
WARM = ((150, 300, -300), (1.5, 1.35, 1.1), (.22, .2, .2))
GOLD = (1.0, .75, .25)
CATC = [(.9, .55, .2), (.25, .25, .27), (.92, .9, .86), (.6, .45, .3), (.7, .7, .72), (.95, .75, .45)]

def hall(o, wall=(.55, .12, .15)):
    o += [BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, wall, mat=8)]
def throne(o, c):
    o.append(BX((c[0], .4, c[2]), (.5, .4, .4), None, (.75, .1, .12), mat=4)); o.append(BX((c[0], 1.2, c[2] + .35), (.5, .8, .08), None, (.75, .1, .12), mat=4))
    for x in (-.5, .5): o.append(E((c[0] + x, 2.0, c[2] + .35), .09, None, GOLD, mat=13))
def crown(o, c, s_):
    o.append(E(c, (.18 * s_, .06 * s_, .18 * s_), None, GOLD, mat=13))
    for k in range(5):
        a = k * 2 * math.pi / 5; o.append(E((c[0] + .15 * s_ * math.cos(a), c[1] + .1 * s_, c[2] + .15 * s_ * math.sin(a)), (.03 * s_, .08 * s_, .03 * s_), None, GOLD, mat=13))
def bowtie(o, bc, R): o.append(BX(part(bc, R, (0, -.45 * s, -.85 * s)), (.12 * s, .06 * s, .02 * s), R, (.05, .05, .07)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.3 + d[1], -2.6); tgt = (0, 1.0, 3)
    if i in (0, 6):
        hall(o); throne(o, (.6, 0, 4.0)); kc = (.6, 1.43, 3.9)
        o += cat(kc, .9, rotm(0, math.pi / 2, 0)); crown(o, (kc[0], kc[1] + .6, kc[2] - .675), 1.6)
        bow = ease(t, st[1], .6) if i == 0 else 0
        bc = stand(-.4, 2.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(.5 * bow, .3, 0), astro=False, squint=.6 * bow)
        if i == 6: dp = stand(-.1, 2.2, .12); o += duck(dp, .28, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        hall(o, (.3, .35, .5)); o.append(BX((0, .4, 3.6), (1.6, .05, .6), None, (.45, .3, .2), mat=4))
        for k, x in enumerate((-1.1, -.35, .4, 1.15)):
            o += cat((x, .45 + .25 * .6, 3.6), .6, rotm(0, math.pi / 2, .3 * ((k % 2) * 2 - 1)) @ rotm(-1.3, 0, 0), CATC[k])
        bc = stand(-.6, 1.8); o += blob(bc, s * .8, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 1.5 + d[1], -2.2); tgt = (0, .6, 3.2)
    elif i == 2:
        hall(o, (.5, .6, .45))
        for k, (x, z, w) in enumerate(((-1.2, 4.0, .45), (-.6, 4.4, .35), (1.3, 4.2, .4))): o.append(BX((x, w, z), (w, w, w), rotm(0, .2 * k, 0), (.7, .52, .3), mat=4))
        o += cat((-1.2, 1.29, 4.0), .55, rotm(0, math.pi / 2, 0), CATC[1])
        o.append(BX((.55, .5, 3.4), (.4, .05, .3), None, (.35, .25, .2), mat=4)); o.append(BX((.55, .25, 3.4), (.35, .25, .25), None, (.3, .22, .18), mat=4))
        o.append(BX((.55, .57, 3.35), (.3, .015, .2), None, (.2, .2, .22), mat=13)); o.append(BX((.55, .75, 3.55), (.3, .18, .015), rotm(.25, 0, 0), (.2, .2, .22), mat=13))
        o += cat((.55, .92, 3.35), .5, rotm(0, math.pi / 2, 0), CATC[0])
        bc = stand(-.3, 2.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False); bowtie(o, bc, R)
        o.append(BX((bc[0] + .45, .55, bc[2] - .1), (.2, .01, .2), None, (.85, .85, .87), mat=13))
        cam = (.2 + d[0], 1.4 + d[1], -1.8); tgt = (0, .8, 3.4)
    elif i == 3:
        hall(o, (.35, .5, .6)); o.append(BX((0, .55, 3.4), (1.2, .04, .5), None, (.95, .95, .95), mat=8)); o.append(BX((0, .27, 3.4), (1.1, .27, .45), None, (.4, .28, .18), mat=4))
        for x in (-.6, .3):
            o.append(E((x, .6, 3.3), (.25, .02, .25), None, (.97, .97, .97), mat=13)); o.append(E((x, .67, 3.3), (.18, .06, .07), None, (.6, .65, .7), mat=13)); o.append(E((x - .2, .67, 3.3), (.05, .06, .02), None, (.6, .65, .7)))
        cake = 1 - ease(t, 1.5, .4)
        if cake > .01: o.append(E((.25, .7 + .1 * cake, 3.3), (.2 * cake, .12 * cake, .2 * cake), None, (1, .6, .75), mat=13))
        o += cat((-.2, .94, 3.9), .5, rotm(0, math.pi / 2, 0), CATC[2])
        bc = stand(-.95, 2.4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.3); bowtie(o, bc, R)
        cam = (-.5 + d[0], 1.5 + d[1], -1.0); tgt = (-.5, .6, 3.4)
    elif i == 4:
        hall(o, (.4, .45, .55)); o.append(BX((0, .55, 3.4), (1.2, .04, .5), None, (.45, .3, .2), mat=4)); o.append(BX((0, .27, 3.4), (1.1, .27, .45), None, (.35, .25, .15), mat=4))
        push = ease(t, 2.0, .4); fall = ease(t, 2.4, .5)
        cup = (.75 + .3 * push, .68 - .55 * fall, 3.2); o.append(E(cup, (.07, .09, .07), rotm(0, 0, 1.5 * fall), (.95, .95, .95), mat=13))
        o += cat((.4, .94, 3.5), .5, rotm(0, .6, 0), CATC[1])
        for k, x in enumerate((-.7, -.2)): bc = stand(x, 2.2, .12); o += blob(bc, s * .8, face_cam(bc, cam, (0, 1, 0)), col=[(1, .42, .6), (.45, .6, 1.0)][k], astro=False, squint=.5 * fall)
        cam = (0 + d[0], 1.4 + d[1], -1.6); tgt = (0, .7, 3.4)
    else:
        o.append(ground((.3, .5, .2)))
        for k in range(4): o += tree_r((-6 + k * 4, 0, 12 + (k % 2) * 3), 1.3, seed=k)
        rr = np.random.default_rng(3); n = int(lerp(1, 7, ease(t, .4, 2.5)))
        for k in range(n): o += cat((rr.uniform(-1.4, 1.6), .38 * .6 + .12 * 0 + .23, rr.uniform(2.2, 4.0)), .6, rotm(0, rr.uniform(0, 6.28), 0), CATC[k % 6])
        bc = stand(-.5, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False)
        cam = (.3 + d[0], 1.6 + d[1], -3.0); tgt = (0, .5, 3)
    B.FOCUS['d'] = 4.0; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF CATS", "RULED THE WORLD?")
        ttext(cr, "BOW DOWN", W / 2, 260, 130, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "12-16 HRS SLEEP", W / 2, 230, 104, Y, t, .4); ttext(cr, "GOVERNMENT: NAPPING", W / 2, 345, 80, CY, t, st[1] + .1)
    elif i == 2:
        ttext(cr, "BOX = PALACE", W / 2, 230, 110, Y, t, .4, st[1] - .1); ttext(cr, "LAPTOP = THRONE", W / 2, 345, 100, WH, t, 1.6, st[1] - .1)
        ttext(cr, "YOU: THE BUTLER", W / 2, 240, 100, CY, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "CAN'T TASTE SWEET", W / 2, 230, 92, WH, t, .4, st[1] - .1); ttext(cr, "NO CAKE.", W / 2, 345, 120, RD, t, 1.6, st[1] - .1)
        ttext(cr, "FISH. EVERY. MEAL.", W / 2, 240, 96, Y, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "MEETING OVER.", W / 2, 240, 120, RD, t, 2.6)
        ttext(cr, "...ON PURPOSE", W / 2, 360, 92, Y, t, st[1] + .3)
    elif i == 5:
        ttext(cr, "A GROUP OF CATS", W / 2, 230, 100, WH, t, .4); ttext(cr, "= A CLOWDER", W / 2, 345, 120, Y, t, 1.2)
    else:
        ttext(cr, "LOADS OF NAPS", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "ZERO SYMPATHY", W / 2, 355, 104, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "UNDERGROUND?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
