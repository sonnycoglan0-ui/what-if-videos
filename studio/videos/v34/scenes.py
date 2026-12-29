import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.03, .03, .04))
GOLD = (1.0, .75, .25)

def park(o, seed=1):
    o.append(ground((.3, .5, .2))); rr = np.random.default_rng(seed)
    for k in range(6): o += tree_r((rr.uniform(-10, 10), 0, rr.uniform(8, 20)), 1.3, seed=k)
def hourglass(o, c, t, glow=1.):
    o.append(BX((c[0], c[1] - .42, c[2]), (.26, .03, .26), None, (.45, .3, .15), mat=4)); o.append(BX((c[0], c[1] + .42, c[2]), (.26, .03, .26), None, (.45, .3, .15), mat=4))
    for x in (-.22, .22): o.append(BX((c[0] + x, c[1], c[2] - .22), (.02, .42, .02), None, (.45, .3, .15), mat=4))
    o.append(E((c[0], c[1] + .2, c[2]), (.18, .22, .18), None, (.8, .9, 1), mat=3, fade=.3)); o.append(E((c[0], c[1] - .2, c[2]), (.18, .22, .18), None, (.8, .9, 1), mat=3, fade=.3))
    o.append(E((c[0], c[1] + .14, c[2]), (.13, .1, .13), None, (1, .85, .5), emit=.3 * glow)); o.append(E((c[0], c[1] - .3, c[2]), (.12, .06, .12), None, (1, .85, .5), emit=.3 * glow))
    o += sparkles((c[0], c[1] - .3, c[2]), t, n=10, r=.4, col=(1.2, 1.0, .5))
def books(o, c, n):
    cols = [(.7, .15, .15), (.15, .3, .6), (.2, .5, .25), (.8, .6, .15), (.45, .2, .5)]
    for k in range(n): o.append(BX((c[0] + .02 * math.sin(k), c[1] + .05 + k * .1, c[2]), (.22, .045, .16), rotm(0, .15 * math.sin(k * 2), 0), cols[k % 5], mat=4))
def trophy(o, c, sh=1.):
    o.append(E((c[0], c[1] + .45, c[2]), (.2, .22, .2), None, GOLD, mat=13)); o.append(BX((c[0], c[1] + .2, c[2]), (.04, .1, .04), None, GOLD, mat=13))
    o.append(BX((c[0], c[1] + .06, c[2]), (.14, .06, .14), None, (.1, .1, .1), mat=13))
    for x in (-1, 1): o.append(E((c[0] + x * .24, c[1] + .5, c[2]), (.06, .1, .03), None, GOLD, mat=13))
def jelly(o, c, t, k_):
    sc = .4 + .35 * k_
    o.append(E(c, (sc, sc * .7, sc), None, (1.0, .55, .7), mat=3, fade=.35)); o.append(E((c[0], c[1] - .05, c[2]), (sc * .5, sc * .4, sc * .5), None, (1.3, .4, .5), emit=.4))
    for j in range(10):
        a = j * .63; x, z = c[0] + sc * .7 * math.cos(a), c[2] + sc * .7 * math.sin(a)
        for q in range(5): o.append(E((x + .05 * math.sin(t * 2 + q + j), c[1] - sc * .5 - q * .16 * sc * 2, z), .02, None, (1.0, .7, .8), emit=.4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.0 + d[1], -3.0); tgt = (0, 1.0, 3)
    if i in (0, 6):
        park(o, 1 if i == 0 else 3)
        hourglass(o, (.8, .55, 1.8), t); o.append(BX((.8, .06, 1.8), (.32, .06, .32), None, (.6, .6, .62), mat=8))
        bc = stand(-.35, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .2, 0), astro=False)
        if i == 6: dp = (.8, 1.13, 1.8); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .4
    elif i == 1:
        light = ((150, 300, -300), (1.5, 1.35, 1.1), (.2, .19, .2)); sd = light[0]
        o += [BX((0, -.05, 3), (6, .05, 6), None, (.45, .32, .22), mat=4), BX((0, 1.6, 6), (6, 1.6, .1), None, (.3, .38, .55), mat=8)]
        o.append(BX((0, .45, 3.2), (1.3, .05, .5), None, (.55, .38, .25), mat=4)); o.append(BX((0, .22, 3.2), (1.2, .2, .45), None, (.45, .3, .2), mat=4))
        books(o, (-.55, .5, 3.0), int(lerp(1, 10, ease(t, .4, 3))))
        if t <= st[1]: o.append(E((.5, .78, 3.1), .2, rotm(.41, t * .4, 0), (1, 1, 1), mat=1)); o.append(BX((.5, .52, 3.1), (.02, .06, .02), None, (.5, .5, .5)))
        if t > st[1]: trophy(o, (.5, .5, 3.0))
        bc = stand(0, 3.55, .5); o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3 * (t > st[1]))
        cam = (.1 + d[0], 1.25 + d[1], .1); tgt = (0, .95, 3.4)
        B.FOCUS['d'] = 2.6; B.FOCUS['k'] = .4
    elif i == 2:
        park(o, 2); age = ease(t, .4, 6)
        bc = stand(-.2, 1.5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5 * age, smile=age < .4)
        for x, col in ((-1.15, (.45, .6, 1.0)), (.85, (.5, .85, .45))):
            fc = stand(x, 1.8, .12); Rf = face_cam(fc, cam, (0, 1, 0)) @ rotm(.25 * age, 0, 0)
            c2 = tuple(np.array(col) * (1 - .5 * age) + .5 * age * np.array((.72, .72, .74)))
            o += blob((fc[0], fc[1] - .08 * age, fc[2]), s * (1 - .1 * age), Rf, col=c2, astro=False, squint=.5 * age, stretch=1 - .15 * age)
            if age > .5: o.append(BX((fc[0] + .4, .45, fc[2] - .1), (.018, .45, .018), rotm(0, 0, -.1), (.4, .25, .12)))
        cam = (.2 + d[0], 1.1 + d[1], -3.2); tgt = (0, .8, 3)
        B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .4
    elif i == 3:
        o.append(ground((.28, .42, .18))); o += street(z_front=6.0)
        n = int(lerp(3, 18, ease(t, .3, 5))); rr = np.random.default_rng(7)
        cols = [(1, .42, .6), (.45, .6, 1.0), (.5, .85, .45), (1, .75, .3), (.75, .5, 1.0)]
        for k in range(40):
            if k >= n: break
            x, z = rr.uniform(-2.6, 2.6), rr.uniform(1.0, 4.8)
            c = (x, .12 + .2 * .93 + .05 * abs(math.sin(t * 4 + k)), z); o += blob(c, .2, face_cam(c, cam, (0, 1, 0)), col=cols[k % 5], astro=False)
        bc = stand(0, .5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5 * ease(t, 2, 2), smile=t < 3)
        cam = (.2 + d[0], 1.6 + d[1], -2.6); tgt = (0, .8, 2.6)
        B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .3
    elif i == 4:
        sky = 0; light = SPL; sd = light[0]; g = ease(t, .5, 6)
        o.append(E((2.5 + 1.0 * g, 1.8, 14), 1.0 + 3.0 * g, None, (1.6, lerp(1.1, .45, g), lerp(.45, .2, g)), emit=1.3))
        o.append(E((-.6, -.2, 8), .45, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        sp = (lerp(-.4, -2.0, ease(t, st[1] + .3, 3)), lerp(.2, 1.0, ease(t, st[1] + .3, 3)), 4.0)
        if t > st[1]: o += ship(sp, .5, rotm(0, 0, .3))
        bc = (-.6, .25 + .06 * math.sin(t), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.4 * g)
        cam = (0 + d[0], .6 + d[1], -4); tgt = (0, .5, 6)
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .15
    elif i == 5:
        sky = 5; light = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3)); sd = light[0]
        o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8))
        cyc = .5 + .5 * math.cos(t * .9)
        jelly(o, (.5, 1.5 + .1 * math.sin(t), 2.6), t, .4 + .6 * cyc)
        bc = (-.45, .55 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (.3 + d[0], .8 + d[1], -2.6); tgt = (0, .9, 3)
        B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "LIVE FOREVER?")
        ttext(cr, "NO GETTING OLD", W / 2, 240, 104, Y, t, st[1] + .1)
        ttext(cr, "EVER.", W / 2, 360, 120, CY, t, st[1] + .9)
    elif i == 1:
        ttext(cr, "EVERY BOOK", W / 2, 220, 92, WH, t, .4, st[1] - .1); ttext(cr, "EVERY LANGUAGE", W / 2, 320, 86, Y, t, 1.0, st[1] - .1)
        ttext(cr, "EVERY COUNTRY", W / 2, 420, 86, CY, t, 1.6, st[1] - .1)
        ttext(cr, "NEWCASTLE:", W / 2, 230, 104, WH, t, st[1] + .1)
        ttext(cr, "LEAGUE CHAMPIONS", W / 2, 345, 88, Y, t, st[1] + .8)
    elif i == 2:
        ttext(cr, "YOUR MATES AGE", W / 2, 240, 100, WH, t, .4)
        ttext(cr, "YOU DON'T", W / 2, 355, 110, CY, t, 1.4)
    elif i == 3:
        ttext(cr, "NOBODY LEAVES", W / 2, 240, 104, Y, t, .4, st[1] - .1)
        ttext(cr, "HOUSE HUNTING:", W / 2, 240, 96, WH, t, st[1] + .1)
        ttext(cr, "NIGHTMARE", W / 2, 355, 120, RD, t, st[1] + .5)
    elif i == 4:
        n = lerp(0, 1, ease(t, .5, 2))
        ttext(cr, f"IN ~{n:.1f} BILLION YEARS", W / 2, 230, 80, Y, t, .4, st[1] - .1)
        ttext(cr, "SUN: TOO HOT", W / 2, 345, 110, RD, t, 1.4, st[1] - .1)
        ttext(cr, "NEED A SPACESHIP", W / 2, 240, 96, CY, t, st[1] + .2)
    elif i == 5:
        ttext(cr, "THE IMMORTAL", W / 2, 230, 110, WH, t, .5)
        ttext(cr, "JELLYFISH", W / 2, 345, 120, (1, .6, .8), t, .9)
        ttext(cr, "GROWS UP... THEN BACK", W / 2, 460, 70, Y, t, 3.0)
    elif i == 6:
        ttext(cr, "MAYBE JUST", W / 2, 240, 104, WH, t, .4, st[1] - .1)
        ttext(cr, "+100 YEARS", W / 2, 355, 120, Y, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU WERE", "THE LAST PERSON?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
