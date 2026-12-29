import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.02, .02, .03))
GREEN = (.45, .9, .4)

def saucer(c, t, glow=1.):
    o = [E(c, (1.7, .28, 1.7), None, (.75, .77, .8), mat=13), E((c[0], c[1] - .15, c[2]), (1.0, .15, 1.0), None, (.4, .42, .46), mat=13),
         E((c[0], c[1] + .3, c[2]), (.75, .5, .75), None, (.6, .9, 1), mat=3, fade=.3)]
    for k in range(10):
        a = k * 2 * math.pi / 10 + t; on = .5 + .5 * math.sin(t * 6 + k)
        o.append(E((c[0] + 1.55 * math.cos(a), c[1], c[2] + 1.55 * math.sin(a)), .07, None, (1.4, 1.2, .4) if k % 2 else (.4, 1.3, 1.4), emit=1.2 * glow * on + .2))
    for k in range(3):
        a = k * 2 * math.pi / 3 + .5; o.append(BX((c[0] + .8 * math.cos(a), c[1] - .5, c[2] + .8 * math.sin(a)), (.03, .35, .03), rotm(0, -a, .3), (.5, .5, .52), mat=13))
    return o
def alien(c, s_, R, wave=0., t=0., **kw):
    o = blob(c, s_, R, col=GREEN, astro=False, **kw)
    o.append(E(part(c, R, (0, .55 * s_, -.78 * s_)), (.16 * s_, .16 * s_, .05 * s_), R, (1, 1, 1))); o.append(E(part(c, R, (0, .55 * s_, -.83 * s_)), (.08 * s_, .08 * s_, .03 * s_), R, (.03, .03, .03)))
    for ex in (-1, 1):
        o.append(BX(part(c, R, (ex * .3 * s_, 1.15 * s_, 0)), (.02 * s_, .3 * s_, .02 * s_), R @ rotm(0, 0, -ex * .3), (.3, .7, .3)))
        o.append(E(part(c, R, (ex * .42 * s_, 1.45 * s_, 0)), .08 * s_, R, (1.4, .5, 1.2), emit=1.0))
    o.append(E(part(c, R, (1.05 * s_, .1 * s_ + .25 * s_ * wave, 0)), (.12 * s_, .3 * s_, .12 * s_), R @ rotm(0, 0, -.6 - .9 * wave + .4 * wave * math.sin(t * 8)), GREEN))
    return o
def pigeon(c, s_, R, peck=0.):
    G = (.55, .57, .62)
    o = [E(c, (.5 * s_, .35 * s_, .3 * s_), R, G), E(part(c, R, (.4 * s_, .35 * s_ - .3 * s_ * peck, 0)), (.2 * s_, .2 * s_, .18 * s_), R, (.4, .5, .55))]
    o.append(E(part(c, R, (.58 * s_, .32 * s_ - .3 * s_ * peck, 0)), (.1 * s_, .04 * s_, .04 * s_), R, (.9, .7, .4)))
    for ez in (-1, 1): o.append(E(part(c, R, (.48 * s_, .4 * s_ - .3 * s_ * peck, ez * .14 * s_)), .035 * s_, R, (.9, .45, .1)))
    o.append(E(part(c, R, (-.55 * s_, .05 * s_, 0)), (.3 * s_, .06 * s_, .18 * s_), R, (.35, .36, .4)))
    for ez in (-1, 1): o.append(BX(part(c, R, (0, -.42 * s_, ez * .1 * s_)), (.02 * s_, .12 * s_, .02 * s_), R, (.85, .4, .4)))
    return o
def moor(o, seed=1):
    o.append(ground((.3, .5, .2))); rr = np.random.default_rng(seed)
    for k in range(5): o += tree_r((rr.uniform(-16, 16), 0, rr.uniform(16, 30)), 1.5, seed=k)
    for k in range(6): o.append(BX((rr.uniform(-22, 22), 1.5, rr.uniform(34, 42)), (1.5, 1.5, 1.2), None, (.55, .32, .25), mat=12))
def stottie(c):
    return [E(c, (.32, .08, .32), None, (.9, .75, .5), mat=4), E((c[0], c[1] + .06, c[2]), (.26, .04, .26), None, (.95, .88, .7), mat=4)]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.5 + d[1], -5.0); tgt = (0, 1.2, 3)
    if i == 0:
        moor(o)
        land = ease(t, .5, 5.0); sc = (.8, lerp(9, 1.0, land), 4.5)
        o += saucer(sc, t)
        if land < .98: o.append(E((sc[0], sc[1] / 2, sc[2]), (.9, sc[1] / 2, .9), None, (.6, 1.1, 1.0), emit=.25, fade=.15))
        bc = stand(-.55, 1.6, 0); R = face_cam(bc, (bc[0] + 2, bc[1] + 4, bc[2] + 4), (0, 1, 0)) if land < .9 else face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5, 0)
        o += blob(bc, s, R, astro=False)
        cam = (.3 + d[0], 1.5 + d[1], -5.5); tgt = (.2, 1.4 + 2.5 * (1 - land), 3)
        B.FOCUS['d'] = 6.6; B.FOCUS['k'] = .35
    elif i in (1, 5):
        sky = 0; light = SPL; sd = light[0]
        if i == 1:
            o.append(E((-2.6, 3.2, 14), 1.0, None, (1.6, 1.25, .6), emit=2.0)); o.append(E((4.5, 6.0, 30), .45, None, (1.6, .5, .3), emit=2.0))
            pr = (lerp(-1.2, -.2, ease(t, 1, 8)), 3.6, 13.5); o += satellite(pr, .25, rotm(0, .5, 0))
            bc = (-.6, .25 + .08 * math.sin(t * 1.3), 0); cam = (0 + d[0], .6 + d[1], -6); tgt = (0, .8, 10)
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t)), astro=True)
            B.PROJ["sun"] = project(cam, tgt, fov, (-2.6, 3.2, 14)); B.PROJ["star"] = project(cam, tgt, fov, (4.5, 6.0, 30))
        else:
            vc = (.6, .6 + .05 * math.sin(t), 2.5); Rv = rotm(.2, .4 + t * .05, .1)
            o += satellite(vc, .6, Rv)
            o.append(E(part(vc, Rv, (0, 0, -.45)), (.4, .4, .02), Rv, (1.0, .78, .3), mat=13))
            o.append(E(part(vc, Rv, (0, 0, -.47)), (.08, .08, .01), Rv, (.3, .2, .1)))
            o.append(BX(part(vc, Rv, (0, 0, -.5)), (.008, .38, .005), Rv @ rotm(0, 0, t * 2), (.75, .55, .2)))
            o.append(E((-8, 6, 30), 2.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
            bc = (-.45, -.05 + .08 * math.sin(t * 1.2), .5); cam = (0 + d[0], .6 + d[1], -4.5); tgt = (0, .3, 3)
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=True)
            B.PROJ["rec"] = project(cam, tgt, fov, part(vc, Rv, (0, 0, -.47)))
        B.FOCUS['d'] = 6.0; B.FOCUS['k'] = .15
    elif i == 2:
        light = LAB; lab_set(o); sd = light[0]
        ac = stand(-.9, 1.6, .12); o += alien(ac, s * 1.1, face_cam(ac, cam, (0, 1, 0)) @ rotm(0, -.4, 0), t=t)
        peck = max(0, math.sin(t * 5)) if (t % 3) > 1.8 else 0
        pc = (.9, .12 + .5 * .42, 1.0); o += pigeon(pc, .42, rotm(0, math.pi - .5, 0), peck)
        for k in range(3): o.append(E((1.25 + k * .08, .14, .7 + k * .05), .025, None, (.9, .8, .5)))
        bc = stand(.1, 3.0, .12); o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), squint=.3)
        cam = (.2 + d[0], 1.8 + d[1], -3.6); tgt = (0, .9, 2.0)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .4
        B.PROJ["alien"] = project(cam, tgt, fov, (ac[0], ac[1] + .9, ac[2])); B.PROJ["pig"] = project(cam, tgt, fov, pc)
    elif i == 3:
        moor(o, 2); o += saucer((2.5, 1.0, 6.0), t, .6)
        ac = stand(.65, 1.8, .12); o += alien(ac, s, face_cam(ac, cam, (0, 1, 0)) @ rotm(0, -.5, 0), wave=ease(t, .5, .6) * (1 - ease(t, st[1], .4)), t=t, smile=True)
        bc = stand(-.65, 1.6, .12); Rb = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5, 0); o += blob(bc, s, Rb)
        give = ease(t, st[1] + .2, 1.2)
        o += stottie((lerp(-.25, .25, give), .95 + .2 * math.sin(give * math.pi), lerp(1.2, 1.4, give)))
        cam = (.2 + d[0], 1.4 + d[1], -4.6); tgt = (0, .9, 2.0)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .4
    elif i == 4:
        sky = 4; light = ((-200, 400, -300), (.5, .55, .8), (.08, .09, .14)); sd = light[0]
        o.append(ground((.2, .3, .18)))
        dc = (.8, 2.4, 9); Rd = rotm(-.7, 0, 0); o.append(E(dc, (2.4, .45, 2.4), Rd, (.8, .82, .85), mat=13)); o.append(E(part(dc, Rd, (0, .2, 0)), (2.2, .3, 2.2), Rd, (.35, .37, .4), mat=13))
        o.append(BX((dc[0], 1.2, dc[2] + .6), (.25, 1.2, .25), None, (.6, .6, .62), mat=13))
        o.append(BX(part(dc, Rd, (0, 1.2, 0)), (.03, 1.2, .03), Rd, (.6, .6, .62), mat=13))
        beam = ease(t, .6, 1.0)
        for k in range(8):
            ph = (t * .8 + k / 8) % 1; o.append(E((dc[0], dc[1] + 1.5 + ph * 20, dc[2] - 1 + ph * 12), .3, None, (.4, 1.4, 1.0), emit=2 * beam * (1 - ph), fade=.8 * beam * (1 - ph)))
        bc = stand(-1.5, 1.6, .12); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        o.append(E((-1.0, .5, 1.5), (.25, .02, .25), None, (.9, .9, .95)))
        cam = (.2 + d[0], 1.4 + d[1], -4.2); tgt = (0, 3.0, 6)
        B.FOCUS['d'] = 5.8; B.FOCUS['k'] = .3
    elif i == 6:
        sky = 3.3; light = ((-100, 30, 300), (1.7, 1.1, .7), (.3, .22, .26)); sd = light[0]
        moor(o, 3); o += saucer((1.8, 1.0, 5.0), t, .8)
        ac = stand(.8, 1.7, .12); o += alien(ac, s, face_cam(ac, cam, (0, 1, 0)) @ rotm(0, -.4, 0), wave=1, t=t, smile=True)
        bc = stand(-.7, 1.6, .12); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0))
        dp = stand(.05, .9, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)))
        cam = (.2 + d[0], 1.4 + d[1], -3.8); tgt = (0, 1.0, 2.0)
        B.FOCUS['d'] = 5.2; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF ALIENS", "VISITED EARTH?")
        ttext(cr, "TOWN MOOR, NEWCASTLE", W / 2, 260, 76, Y, t, st[1] + .3, st[2] - .1)
        ttext(cr, "HOWAY IN?", W / 2, 260, 110, CY, t, st[2] + .2)
    elif i == 1:
        sx, sy = B.PROJ.get("sun", (200, 800)); px, py = B.PROJ.get("star", (600, 700))
        ttext(cr, "SUN", clamp(sx, 120, W - 120), sy + 150, 50, Y, t, .4); ttext(cr, "NEAREST STAR", clamp(px, 220, W - 220), py + 70, 46, WH, t, .9)
        ly = lerp(0, 4.2, ease(t, .8, 2.5))
        ttext(cr, f"{ly:.1f} LIGHT YEARS", W / 2, 250, 100, Y, t, .5, st[1] - .1)
        yr = int(lerp(0, 70000, ease(t, st[1] + .3, 3)))
        ttext(cr, f"BY PROBE: ~{yr:,} YRS", W / 2, 250, 86, RD, t, st[1] + .2)
    elif i == 2:
        ax, ay = B.PROJ.get("alien", (300, 600)); px, py = B.PROJ.get("pig", (500, 900))
        ttext(cr, "TECH WAY BEYOND OURS", W / 2, 240, 74, Y, t, .5, st[1] - .1)
        ttext(cr, "TO THEM, WE'RE...", W / 2, 240, 86, WH, t, st[1] + .1)
        label(cr, "THIS", clamp(px, 200, W - 200), py - 260, px, py - 60, t, st[1] + 1.2)
    elif i == 3:
        ttext(cr, "WHAT DO THEY WANT?", W / 2, 240, 90, WH, t, .4, st[1] - .1)
        ttext(cr, "DIRECTIONS?", W / 2, 350, 100, Y, t, 2.5, st[1] - .1)
        ttext(cr, "+ A STOTTIE", W / 2, 260, 120, Y, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "MESSAGE SENT: 1974", W / 2, 240, 86, Y, t, .5, st[1] - .1)
        ly = int(lerp(0, 25000, ease(t, 2.0, 3)))
        ttext(cr, f"{ly:,} LIGHT YEARS AWAY", W / 2, 350, 80, WH, t, 2.0, st[1] - .1)
        ttext(cr, "REPLY ETA:", W / 2, 240, 86, WH, t, st[1] + .1)
        ttext(cr, "~50,000 YEARS", W / 2, 350, 110, RD, t, st[1] + .6)
        ttext(cr, "DON'T WAIT UP", W / 2, 470, 70, CY, t, st[1] + 1.6)
    elif i == 5:
        rx, ry = B.PROJ.get("rec", (500, 800))
        ttext(cr, "THE GOLDEN RECORD", W / 2, 240, 96, Y, t, .5, st[1] - .1)
        ttext(cr, "55 LANGUAGES", W / 2, 240, 110, WH, t, st[1] + .1)
        ttext(cr, "GEORDIE: NOPE", W / 2, 360, 110, RD, t, st[1] + 1.6)
    elif i == 6:
        ttext(cr, "FRIENDLY?", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        ttext(cr, "WELCOME TO THE TOON", W / 2, 360, 82, Y, t, 2.6, st[1] - .1)
        end_cards(cr, t, st[1], "", "", last=True)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
