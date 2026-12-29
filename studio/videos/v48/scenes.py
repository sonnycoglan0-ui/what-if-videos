import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/sea_inc.py").read())
SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
COLD = ((-100, 200, -200), (1.6, 1.7, 1.9), (.25, .3, .38))

def beach(z0=3.):
    return [BX((0, -.5, z0 - 30), (3000, .5, 30), None, (.82, .72, .52), mat=8), BX((0, -.47, z0 + 30), (3000, .5, 30), None, (.03, .16, .22), mat=16),
            BX((0, -.5, 0), (3000, .45, 3000), None, (.62, .56, .42), mat=8)]
def straw(o, bc, R, s_):
    a = part(bc, R, (.2 * s_, -.3 * s_, -.85 * s_)); o.append(BX(a, (.02, .5, .02), rotm(.5, 0, 0), (1, .3, .35)))
def paper(o, c):
    o.append(BX(c, (.3, .22, .01), rotm(.3, 0, 0), (.92, .9, .85)))
    for k in range(5): o.append(BX((c[0] - .15 + .07 * (k % 2), c[1] + .15 - .06 * k, c[2] - .02 + .02 * k), (.12, .008, .002), rotm(.3, 0, 0), (.2, .2, .2)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.1 + d[1], -3.2); tgt = (0, .9, 5)
    if i in (0, 6):
        o += beach(3.2); bc = (-.2, s * .93 + .02, 2.9 + .05 * math.sin(t))
        R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=.3 * (math.sin(t * 3) > .5)); straw(o, bc, R, s)
        if i == 6: dp = (.6, .05 + .03 * math.sin(t * 3), 3.6); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        o += beach(4.0)
        bc = stand(-.3, 1.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False)
        o += pint_glass(part(bc, R, (.62 * s, -.25 * s, -.3 * s)))
    elif i == 2:
        sky = 5; light = SEA; seabed(o); reef(o, t, 1 - ease(t, .8, 3))
        n = int(lerp(14, 2, ease(t, .8, 3))); school(o, t, n, (0, -.4, 4.5), 1.6)
        bc = (-.4, -.6 + .1 * math.sin(t), 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.5, smile=False)
        cam = (.3 + d[0], .2 + d[1], -2.4); tgt = (0, -.6, 4)
    elif i == 3:
        sky = 0; light = SPL; o.append(E((.3, .1, 7), 2.3, rotm(.5, -1.1 + t * .05, 0), (1, 1, 1), mat=1))
        bc = (-.65, -.1 + .08 * math.sin(t), 1.5); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .3, 7)
        B.PROJ = {"e": project(cam, tgt, fov, (.3, .1, 7))}
    elif i == 4:
        sky = 3.1; light = COLD; o.append(ground((.92, .94, .98), snow=1.0)); o += town(0, 12, n=16, seed=8, spread=9)
        rr = np.random.default_rng(3)
        for k in range(40):
            x, z = rr.uniform(-3, 3), rr.uniform(0, 6); y = 3.5 - ((rr.random() + t * .12) % 1) * 3.7; o.append(E((x, y, z), .03, None, (.95, .95, 1)))
        bc = stand(-.2, 1.7); col = (.8, .55, .8)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 28)); o += blob(bc, s, R, col=col, astro=False, squint=.6, smile=False)
    elif i == 5:
        sky = 3; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.1, .32, .36), mat=16))
        o.append(E((0, -.1, 30), (40, 1.5, 6), None, (.85, .7, .5), mat=4))
        bob = .04 * math.sin(t * 1.5); bc = (-.2, .18 + bob, 2.4); R = face_cam(bc, (.2, 1.2, -1.6), (0, 1, 0)) @ rotm(0, 0, .1 * math.sin(t))
        o += blob(bc, s, R, astro=False, shades=True); paper(o, (bc[0] + .5, bc[1] + .25, bc[2] - .3))
        cam = (.2 + d[0], 1.2 + d[1], -1.6); tgt = (0, .5, 3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THE OCEAN", "WAS FRESH WATER?")
        ttext(cr, "DRINK THE SEA?", W / 2, 260, 110, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "GOOD NEWS:", W / 2, 230, 110, (.4, 1, .5), t, .4); ttext(cr, "FREE DRINKS", W / 2, 345, 116, Y, t, 1.2)
    elif i == 2:
        ttext(cr, "BAD NEWS:", W / 2, 230, 110, RD, t, .4); ttext(cr, "SEA LIFE NEEDS SALT", W / 2, 345, 86, WH, t, 1.2)
    elif i == 3:
        if "e" in B.PROJ:
            ex, ey = B.PROJ["e"]
            for k in range(26):
                a = k / 26 * 2 * math.pi + t * .9; x = ex + 380 * math.cos(a); y = ey + 120 * math.sin(a)
                if math.sin(a) < -.2 and abs(x - ex) < 330: continue
                cr.set_source_rgba(*((1, .55, .2) if math.cos(a) > 0 else (.35, .7, 1)), min(1, t * 2)); cr.arc(x, y, 11, 0, 2 * math.pi); cr.fill()
        ttext(cr, "SALT HELPS DRIVE", W / 2, 230, 100, WH, t, .4); ttext(cr, "OCEAN CURRENTS", W / 2, 345, 104, CY, t, 1.2)
    elif i == 4:
        ttext(cr, "UK WINTERS:", W / 2, 230, 110, WH, t, .4); ttext(cr, "WAY COLDER", W / 2, 345, 116, CY, t, 1.2)
    elif i == 5:
        ttext(cr, "THE DEAD SEA", W / 2, 230, 116, Y, t, .4); ttext(cr, "YOU JUST FLOAT", W / 2, 345, 100, WH, t, 1.2)
    else:
        ttext(cr, "LOVELY DRINK", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "FREEZING WINTERS", W / 2, 355, 96, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU WENT", "TO THE OCEAN FLOOR?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
