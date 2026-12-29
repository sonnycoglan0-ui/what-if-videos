import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SPL = ((-140, 90, -300), (2.2, 2.1, 1.95), (.03, .03, .04))

def disc(o, c, r, R, t, sea=False):
    o.append(E(c, (r, .12 * r, r), R, (1, 1, 1), mat=1))
    o.append(E(part(c, R, (0, -.12 * r, 0)), (r * 1.0, .25 * r, r * 1.0), R, (.42, .32, .24), mat=4))
    for k in range(44):
        a = k * 2 * math.pi / 44
        o.append(BX(part(c, R, (r * .98 * math.cos(a), .1 * r, r * .98 * math.sin(a))), (.04 * r, .05 * r, .08 * r), R @ rotm(0, -a, 0), (.95, .97, 1), mat=8, aux=1))
    if sea: o.append(E(part(c, R, (0, .1 * r, 0)), (.35 * r, .12 * r, .35 * r), R, (.15, .35, .6), mat=16))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0; sd = light[0]
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -5.0); tgt = (0, .9, 3)
    if i == 0:
        disc(o, (0, -1, 7), 3.2, rotm(.12, t * .08, 0), t)
        bc = (-.55, 1.7 + .08 * math.sin(t * 1.3), 1.0); cam = (0 + d[0], 3.4 + d[1], -3.2); tgt = (0, -.4, 6)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .12 * math.sin(t * .8)), astro=True, squint=.3)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .2
    elif i == 1:
        sky = 3; light = DAY; sd = SUN; slope = .22
        Rg = rotm(0, 0, slope)
        o.append(BX((0, -.1, 3), (30, .1, 30), Rg, (.3, .5, .2), mat=8))
        for k in range(8): o += tree_r((-6 + k * 2.2, 0, 7 + (k % 3) * 2), 1.0, seed=k)
        walk = t * .25
        bc = (-.2 + walk * math.cos(slope), .12 + s * .93 + (-.2 + walk) * math.sin(slope), 1.0)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -.25)
        o += blob(bc, s, R, astro=False, squint=.5 * ease(t, 3, 1), smile=t < 3)
        cam = (.6 + walk + d[0], 1.4 + d[1], -3.6); tgt = (walk, .9, 2)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    elif i == 2:
        disc(o, (0, -1.0, 7), 3.4, rotm(.12, .4 + t * .03, 0), t, sea=True)
        bc = (-.55, 1.7 + .06 * math.sin(t), 1.0); cam = (0 + d[0], 3.6 + d[1], -3.0); tgt = (0, -.5, 6)
        o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.4)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .2
    elif i == 3:
        sun_on = ease(t, .5, 1.5)
        disc(o, (0, -1.0, 7), 3.2, rotm(.12, .2, 0), t)
        o.append(E((1.5, 1.2, 8.5), .35, None, (2.0, 1.8, 1.2), emit=2.5 * sun_on + .1))
        light = ((60, 300, -120), (2.4 * sun_on + .2, 2.2 * sun_on + .2, 1.8 * sun_on + .2), (.03, .03, .04)); sd = light[0]
        bc = (-.55, 1.7 + .06 * math.sin(t), 1.0); cam = (0 + d[0], 3.6 + d[1], -3.0); tgt = (0, -.2, 6)
        o += blob(bc, s * .9, face_cam(bc, cam, (0, 1, 0)), astro=True, squint=.6 * ease(t, st[1], 1), smile=t < st[1])
        B.FOCUS['d'] = 6.6; B.FOCUS['k'] = .2
    elif i == 4:
        Rd = rotm(0, 0, 0)
        o.append(BX((-2.5, -.3, 2), (3, .3, 3), None, (.3, .5, .2), mat=8))
        o.append(BX((-2.5, -.9, 2), (3, .3, 3), None, (.42, .32, .24), mat=4))
        for k in range(6): o.append(E((.5, .0, -.4 + k * .9), (.25, .2, .25), None, (.95, .97, 1), mat=8, aux=1))
        f = ease(t, 1.0, 2.5); g = ease(t, st[1] + .5, 1.5)
        x = lerp(-.6, 1.3, f); y = lerp(.12 + s * .93, -.2, f) - 1.6 * g; ang = 3.14 * f * .5 + 3.14 * g * .5
        bc = (x - .4 * g, y, 1.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -ang)
        o += blob(bc, s, R, astro=True, squint=.5 * f, smile=g > .8)
        cam = (2.4 + d[0], .3 + d[1], -3.8); tgt = (.6, -.4, 1.5)
        B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .3
    elif i == 5:
        sky = 3; light = ((-60, 80, -40), (2.6, 2.3, 1.8), (.14, .14, .16)); sd = light[0]
        o.append(ground((.85, .74, .5)))
        for k in range(5): o.append(BX((-3.0 + k * 1.5, 1.6, 7), (.22, 1.6, .22), None, (.92, .9, .84), mat=13)); o.append(BX((-3.0 + k * 1.5, 3.25, 7), (.34, .08, .34), None, (.92, .9, .84), mat=13))
        o.append(BX((0, 3.4, 7), (4.2, .12, .5), None, (.92, .9, .84), mat=13))
        sc_ = (.9, .75, 2.2); o.append(BX(sc_, (.025, .75, .025), None, (.5, .35, .2)))
        sh = ease(t, .5, 2)
        o.append(BX((.9 + .45 * sh, .002, 2.2 - .45 * sh), (.03, .002, .64 * sh + .01), rotm(0, .8, 0), (.05, .05, .05)))
        bc = stand(-.4, 1.8, .12); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .35, 0)
        o += blob(bc, s, R, astro=False)
        o.append(E(part(bc, R, (0, -.35 * s, 0)), (1.03 * s, .55 * s, 1.03 * s), R, (.95, .95, .92), fade=.95))
        cam = (.3 + d[0], 1.5 + d[1], -3.8); tgt = (.1, 1.0, 2.5)
        B.FOCUS['d'] = 5.6; B.FOCUS['k'] = .35
    elif i == 6:
        o.append(E((2.0, -.3, 9), 3.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        bc = (-.8, .5 + .08 * math.sin(t * 1.2), .5); cam = (0 + d[0], .8 + d[1], -5); tgt = (0, .5, 5)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        dp = (.15, .2 + .06 * math.sin(t * 1.5 + 1), .2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
        B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THE", "EARTH WAS FLAT?")
        ttext(cr, "PLAYING ALONG...", W / 2, 260, 96, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "GRAVITY PULLS", W / 2, 230, 100, WH, t, .4, st[1] - .1)
        ttext(cr, "TO THE MIDDLE", W / 2, 345, 100, Y, t, 1.2, st[1] - .1)
        ttext(cr, "FEELS LIKE A HILL", W / 2, 260, 92, Y, t, st[1] + .4)
    elif i == 2:
        ttext(cr, "UPHILL. FOREVER.", W / 2, 240, 100, Y, t, .4, st[1] - .1)
        ttext(cr, "OCEANS SLIDE", W / 2, 240, 100, CY, t, st[1] + .1)
        ttext(cr, "TO THE MIDDLE", W / 2, 355, 100, CY, t, st[1] + .6)
    elif i == 3:
        ttext(cr, "SUN ON = DAY", W / 2, 240, 110, Y, t, .6, st[1] - .1)
        ttext(cr, "FOR EVERYONE", W / 2, 355, 100, WH, t, 1.4, st[1] - .1)
        ttext(cr, "NO TIME ZONES", W / 2, 260, 110, RD, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "FALL OFF?", W / 2, 240, 120, WH, t, .4, st[1] - .1)
        ttext(cr, "...ONTO THE", W / 2, 240, 100, WH, t, st[1] + .2)
        ttext(cr, "UNDERNEATH", W / 2, 355, 110, Y, t, st[1] + .8)
    elif i == 5:
        km = int(lerp(0, 40000, ease(t, st[1] + .3, 2.5)))
        ttext(cr, "ANCIENT GREECE", W / 2, 230, 100, Y, t, .4, st[1] - .1)
        ttext(cr, "STICKS + SHADOWS", W / 2, 345, 84, WH, t, 1.6, st[1] - .1)
        ttext(cr, "ERATOSTHENES", W / 2, 230, 100, Y, t, st[1] + .1, st[1] + 1.9)
        ttext(cr, f"EARTH: ~{km:,} KM ROUND", W / 2, 345, 70, CY, t, st[1] + 2.0)
    elif i == 6:
        ttext(cr, "ROUND IT IS.", W / 2, 260, 120, Y, t, .5, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU WENT", "LIGHT SPEED?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
