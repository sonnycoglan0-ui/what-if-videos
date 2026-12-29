import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
COLD = ((-100, 200, -200), (1.8, 1.9, 2.1), (.25, .3, .38))
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
ICE = (.85, .92, 1.0)

def snowfield(o): o.append(ground((.92, .94, .98), snow=1.0))
def snowfall(o, t, n=40, seed=3):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-4, 4), rr.uniform(0, 7); y = 4 - ((rr.random() + t * .1) % 1) * 4.2
        o.append(E((x + .2 * math.sin(t + k), y, z), .03, None, (.95, .95, 1)))
def icewall(o, z, h, w=40):
    o.append(BX((0, h / 2, z), (w, h / 2, 2), None, ICE, mat=8, aux=1))
    rr = np.random.default_rng(2)
    for k in range(14): o.append(BX((-w + k * w / 7, h * rr.uniform(.6, .95), z - 2.05), (.8, h * .3, .05), None, (.7, .85, 1.0), mat=3, fade=.5))
def mammoth(c, s_, R, t):
    BR = (.3, .18, .1)
    out = [E(c, (1.25 * s_, .95 * s_, .8 * s_), R, BR, mat=4)]
    h = part(c, R, (1.15 * s_, .45 * s_, 0)); out.append(E(h, (.5 * s_, .55 * s_, .45 * s_), R, BR, mat=4)); out.append(E(part(h, R, (0, .45 * s_, 0)), (.3 * s_, .25 * s_, .3 * s_), R, BR, mat=4))
    for ez in (-1, 1):
        for dx in (-.7, .7): out.append(E(part(c, R, (dx * s_, -.95 * s_, ez * .45 * s_)), (.24 * s_, .62 * s_, .24 * s_), R, BR, mat=4))
        for k in range(6):
            f = k / 5; out.append(E(part(h, R, ((.35 + .5 * f) * s_, (-.3 - .3 * math.sin(f * 2.2) + .5 * f * f) * s_, ez * (.2 + .15 * f) * s_)), .06 * s_, R, (.95, .92, .82)))
        out.append(E(part(h, R, (.32 * s_, .15 * s_, ez * .25 * s_)), .05 * s_, R, (.03, .03, .03)))
    for k in range(7): out.append(E(part(h, R, ((.45 + .05 * k) * s_, (-.15 - .14 * k) * s_, .03 * math.sin(t + k) * s_)), (.12 - .008 * k) * s_, R, BR, mat=4))
    return out

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = COLD; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.2 + d[1], -3.8); tgt = (0, 1.1, 4)
    if i in (0, 6):
        snowfield(o); icewall(o, 30, 7); snowfall(o, t)
        if i == 6:
            sl = ease(t, .3, 4); bc = (lerp(-2, .4, sl), .25 + s * .93, 1.6); o.append(BX((bc[0], .18, bc[2]), (.45, .04, .25), None, (.6, .15, .1), mat=4))
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
            dp = (bc[0] - .42, .22 + .3 * .93 * .6, bc[2]); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)))
        else:
            bc = stand(-.2, 1.4); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .04 * math.sin(t * 25)); o += blob(bc, s, R, astro=False, squint=.4)
    elif i == 1:
        sky = 0; light = SPL; cap = ease(t, .5, 2.5)
        o.append(E((.6, -.2, 8), 2.4, rotm(.6, -1.0, 0), (1, 1, 1), mat=1))
        o.append(E((.6, 1.85, 7.7), (1.2 * cap + .01, .6 * cap + .01, 1.2 * cap + .01), rotm(.45, 0, 0), ICE, mat=8, aux=1, fade=.85))
        bc = (-.5, -.2 + .08 * math.sin(t), 1.5); o += blob(bc, s, face_cam(bc, (0, .6, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .4, 7)
    elif i == 2:
        sky = 3.1; o.append(ground((.4, .45, .35)))
        o += town(0, 22, n=26, seed=6, spread=18)
        rise = ease(t, .3, 3); icewall(o, 30, 34 * rise + .1, 60)
        bc = stand(-.2, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5 * rise, smile=rise < .5)
        cam = (.3 + d[0], 1.3 + d[1], -4.4); tgt = (0, 1.8, 20)
    elif i == 3:
        sky = 3; light = DAY; o.append(ground((.6, .55, .4)))
        o.append(BX((0, -.3, 30), (60, .3, 4), None, (.1, .25, .32), mat=16))
        for k in range(8): o.append(E((-6 + k * 1.8, .05, 8 + (k % 3) * 2), (.3, .1, .2), None, (.9, .88, .8), mat=4))
        o.append(BX((-.9, .7, 4.5), (.03, .7, .03), None, (.45, .3, .15), mat=4)); o.append(BX((-.55, 1.25, 4.5), (.4, .12, .02), None, (.92, .9, .8), mat=4))
        walk = ease(t, .5, 8); bc = (lerp(-.8, .3, walk), .12 + s * .93 + .04 * abs(math.sin(t * 6)), lerp(1.4, 2.6, walk))
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5, 0), astro=False)
        B.PROJ = {"sign": project((.3 + d[0], 1.2 + d[1], -3.8), (0, 1.1, 4), fov, (-.55, 1.25, 4.5))}
    elif i == 4:
        snowfield(o); snowfall(o, t, 25)
        o += mammoth((lerp(2.5, 1.2, ease(t, .3, 6)), 1.45, 5.5), 1.1, rotm(0, math.pi + .3, 0), t)
        bc = stand(-.15, 1.7); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=False)
        cam = (.3 + d[0], 1.4 + d[1], -3.6); tgt = (.3, 1.3, 4)
    else:
        sky = 3; light = DAY; melt = ease(t, .5, 5)
        o.append(ground(tuple(np.array((.92, .94, .98)) * (1 - melt) + melt * np.array((.3, .5, .2))), snow=1 - melt))
        for k in range(6): o += tree_r((-8 + k * 3.2, 0, 10 + (k % 2) * 3), 1.2, seed=k)
        bc = stand(-.2, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, shades=melt > .6)
    B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF ANOTHER", "ICE AGE STARTED?")
        ttext(cr, "GET YOUR COAT", W / 2, 260, 110, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "LAST ICE AGE:", W / 2, 230, 104, WH, t, .4); ttext(cr, "ICE OVER BRITAIN", W / 2, 345, 96, CY, t, 1.4)
    elif i == 2:
        m = int(lerp(0, 1000, ease(t, .3, 3))); ttext(cr, f"~{m:,} M OF ICE", W / 2, 240, 110, CY, t, .4)
        ttext(cr, "NEWCASTLE: BURIED", W / 2, 355, 88, RD, t, st[1] + .1)
    elif i == 3:
        m = int(lerp(0, 120, ease(t, .4, 2.5))); ttext(cr, f"SEA LEVEL -{m} M", W / 2, 230, 100, CY, t, .4)
        ttext(cr, "WALK TO FRANCE", W / 2, 345, 104, Y, t, st[1] + .2)
        if "sign" in B.PROJ: x, y = B.PROJ["sign"]; ttext(cr, "FRANCE", x, y + 20, 40, (.2, .2, .25), t, .5)
    elif i == 4:
        ttext(cr, "WOOLLY", W / 2, 230, 120, Y, t, .4); ttext(cr, "MAMMOTHS", W / 2, 350, 120, WH, t, .9)
    elif i == 5:
        y = int(lerp(0, 12000, ease(t, .4, 2.5))); ttext(cr, f"ENDED ~{y:,}", W / 2, 230, 110, Y, t, .4); ttext(cr, "YEARS AGO", W / 2, 345, 104, WH, t, 1.0)
    else:
        ttext(cr, "GREAT SLEDGING", W / 2, 240, 104, Y, t, .4, st[1] - .1); ttext(cr, "RUBBISH EVERYTHING ELSE", W / 2, 355, 74, RD, t, 1.4, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF CATS", "RULED THE WORLD?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
