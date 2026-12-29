import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def helix(o, c, t, h=2.2, n=22):
    for k in range(n):
        f = k / (n - 1); a = f * 4 * math.pi + t * .8; y = c[1] + (f - .5) * h
        p1 = (c[0] + .35 * math.cos(a), y, c[2] + .35 * math.sin(a)); p2 = (c[0] - .35 * math.cos(a), y, c[2] - .35 * math.sin(a))
        o.append(E(p1, .07, None, (.3, .6, 1.0), mat=13, emit=.2)); o.append(E(p2, .07, None, (1.0, .4, .6), mat=13, emit=.2))
        if k % 2 == 0: o.append(BX((c[0], y, c[2]), (.33, .012, .012), rotm(0, -a, 0), (.9, .9, .6)))
def pram(o, c):
    o.append(E((c[0], c[1] + .45, c[2]), (.42, .25, .3), None, (.2, .3, .7), mat=13)); o.append(E((c[0] + .2, c[1] + .62, c[2]), (.25, .22, .3), rotm(0, 0, -.6), (.15, .22, .55), mat=13))
    for x in (-.28, .28):
        for z in (-.25, .25): o.append(E((c[0] + x, c[1] + .12, c[2] + z), (.12, .12, .03), None, (.08, .08, .08)))
    o.append(BX((c[0] - .5, c[1] + .75, c[2]), (.02, .25, .02), rotm(0, 0, .5), (.6, .6, .62), mat=13))
def sheep(c, s_, R, t):
    W_ = (.96, .95, .9); K = (.12, .1, .1); o = []
    rr = np.random.default_rng(7)
    for k in range(9): o.append(E(part(c, R, (rr.uniform(-.45, .45) * s_, rr.uniform(-.1, .2) * s_, rr.uniform(-.25, .25) * s_)), .28 * s_, R, W_, mat=4))
    hd = part(c, R, (.6 * s_, .1 * s_ + .03 * s_ * math.sin(t * 3), 0)); o.append(E(hd, (.2 * s_, .15 * s_, .13 * s_), R, K))
    for ez in (-1, 1):
        o.append(E(part(hd, R, (.05 * s_, .06 * s_, ez * .14 * s_)), (.08 * s_, .03 * s_, .05 * s_), R, K))
        for x in (-.3, .3): o.append(BX(part(c, R, (x * s_, -.45 * s_, ez * .14 * s_)), (.035 * s_, .2 * s_, .035 * s_), R, K))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.2 + d[1], -4.2); tgt = (0, .9, 3)
    if i in (0, 6):
        street_set(o); app = ease(t, st[1] - .3, .6) if i == 0 else 1
        bc = stand(-.55, 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False)
        if app > 0: cc = stand(.55, 1.3); o += blob(cc, s * app + .001, face_cam(cc, cam, (0, 1, 0)) @ rotm(0, -.3, 0), astro=False)
        if app > 0 and i == 0: o += sparkles((.55, .6, 1.3), t, n=12, r=.6)
        if i == 6: dp = stand(0, .8, .12); o += duck(dp, .28, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        light = LAB; lab_set(o); helix(o, (0, 1.4, 3.2), t)
        for x in (-1.1, 1.1): bc = stand(x, 2.4); o += blob(bc, s * .8, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 1.4 + d[1], -1.6); tgt = (0, 1.3, 3)
    elif i == 2:
        street_set(o); pram(o, (.5, 0, 1.6))
        o += blob((.45, .9, 1.55), s * .4, face_cam((.45, .9, 1.55), cam, (0, 1, 0)), astro=False)
        bc = stand(-.65, 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.3 * (t > st[1]))
    elif i == 3:
        street_set(o)
        bc = stand(-.6, 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.6 * (t > st[1]), smile=t < st[1])
        cc = stand(.6, 1.3); Rc = face_cam(cc, cam, (0, 1, 0)) @ rotm(0, -.3, 0); o += blob(cc, s, Rc, astro=False)
        if t > st[1] - .3:
            o.append(E(part(cc, Rc, (0, -.5 * s, 0)), (1.0 * s, .16 * s, 1.0 * s), Rc, (.85, .1, .12)))
            for k in range(4): o.append(BX(part(cc, Rc, ((-.6 + .4 * k) * s, -.5 * s, -.95 * s)), (.06 * s, .15 * s, .01), Rc, (.97, .97, .97)))
    elif i == 4:
        street_set(o)
        bc = stand(-.6, 1.3); Rb = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, Rb, astro=False)
        cc = stand(.6, 1.3); Rc = face_cam(cc, cam, (0, 1, 0)) @ rotm(0, -.3, 0); o += blob(cc, s, Rc, astro=False, shades=True)
        o.append(E(part(cc, Rc, (0, .85 * s, 0)), (.75 * s, .1 * s, .75 * s), Rc, (.2, .2, .25))); o.append(E(part(cc, Rc, (0, 1.05 * s, 0)), (.45 * s, .25 * s, .45 * s), Rc, (.2, .2, .25)))
        o += nightcap(bc, s, Rb, (.2, .5, .9))
    else:
        o.append(ground((.3, .5, .2)))
        for k in range(4): o += tree_r((-6 + k * 4, 0, 12 + (k % 2) * 3), 1.3, seed=k)
        o += sheep((.8, .62, 2.6), 1.0, rotm(0, math.pi + .4, 0), t)
        bc = stand(-.45, 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False)
        cam = (.3 + d[0], 1.1 + d[1], -2.6); tgt = (0, .8, 2.6)
    B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU HAD", "A CLONE?")
        ttext(cr, "ANOTHER YOU", W / 2, 260, 120, Y, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "SAME DNA", W / 2, 230, 130, Y, t, .4); ttext(cr, "= IDENTICAL TWIN", W / 2, 360, 92, CY, t, st[1] + .1)
    elif i == 2:
        ttext(cr, "STARTS AS A BABY", W / 2, 240, 100, Y, t, .4)
        ttext(cr, "NO WORK FOR YOU", W / 2, 355, 92, RD, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "OWN MEMORIES", W / 2, 230, 104, WH, t, .4, st[1] - .1); ttext(cr, "OWN OPINIONS", W / 2, 345, 104, Y, t, 1.2, st[1] - .1)
        ttext(cr, "...RED AND WHITE?!", W / 2, 240, 92, RD, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "SAME DNA,", W / 2, 230, 120, WH, t, .4); ttext(cr, "DIFFERENT PEOPLE", W / 2, 350, 96, Y, t, st[1] + .1)
    elif i == 5:
        ttext(cr, "DOLLY THE SHEEP", W / 2, 230, 104, Y, t, .4); ttext(cr, "CLONED IN 1996", W / 2, 345, 96, WH, t, 1.2)
    else:
        ttext(cr, "LESS A COPY,", W / 2, 240, 104, WH, t, .4, st[1] - .1); ttext(cr, "MORE A BROTHER", W / 2, 355, 104, Y, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH HAD", "TWO SUNS?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
