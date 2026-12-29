import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
MATE = (.45, .6, 1.0)

def hoop(o, c):
    o.append(BX((c[0], 1.5, c[2]), (.05, 1.5, .05), None, (.4, .4, .42), mat=13)); o.append(BX((c[0] - .25, 2.9, c[2]), (.02, .35, .5), None, (.95, .95, .97), mat=13))
    for k in range(16):
        a = k / 16 * 2 * math.pi; o.append(E((c[0] - .55 + .22 * math.cos(a), 2.7, c[2] + .22 * math.sin(a)), .02, None, (1, .35, .1)))
def jet(c, s_, R):
    G = (.5, .53, .56); o = [E(c, (1.1 * s_, .14 * s_, .14 * s_), R, G, mat=13), E(part(c, R, (.6 * s_, .08 * s_, 0)), (.25 * s_, .07 * s_, .09 * s_), R, (.2, .3, .4), mat=3, fade=.6)]
    o.append(BX(part(c, R, (-.1 * s_, 0, 0)), (.45 * s_, .02 * s_, .8 * s_), R, G, mat=13)); o.append(BX(part(c, R, (-.9 * s_, .22 * s_, 0)), (.2 * s_, .2 * s_, .02 * s_), R, G, mat=13))
    o.append(E(part(c, R, (-1.15 * s_, 0, 0)), (.1 * s_, .08 * s_, .08 * s_), R, (1.6, .7, .3), emit=1.5))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.2 + d[1], -3.4); tgt = (0, .9, 3)
    if i in (0, 6):
        street_set(o); sq = ease(t, st[1], .5) if i == 0 else 0
        bc = (-.1, .12 + s * .93 * (1 - .12 * sq), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, stretch=1 - .12 * sq, squint=.4 * sq)
        if i == 6: dp = stand(.85, 1.2, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
    elif i == 1:
        street_set(o)
        bc = (-.1, .12 + s * .93 * .85, 1.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 2))
        o += blob(bc, s, R, astro=False, stretch=.85, squint=.6, smile=False)
        mc = part(bc, R, (0, s * 1.45, .3 * s)); o += blob(mc, s * .8, R, col=MATE, astro=False)
        for k in range(3):
            ph = (t * .8 + k / 3) % 1; o.append(E(part(bc, R, ((-.6 + .6 * k) * s, (.5 - ph) * s, -.85 * s)), .035, None, (.6, .85, 1), mat=3, fade=.6 * (1 - ph)))
    elif i == 2:
        street_set(o); hoop(o, (1.3, 0, 2.2))
        jp = abs(math.sin(t * 1.6)); bc = (-.1, .12 + s * .93 + .35 * jp, 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        o.append(E((bc[0] + .4, bc[1] + .3, bc[2] - .2), .14, None, (1, .45, .1), mat=13))
        o.append(BX((-1.2, .12 + 2 * .35, 1.6), (.4, .006, .006), None, (.4, 1, .5), emit=.6)); o.append(BX((-1.2, .12 + .35, 1.6), (.4, .006, .006), None, (1, .4, .3), emit=.6))
        cam = (.2 + d[0], 1.5 + d[1], -4.8); tgt = (.3, 1.5, 2.5)
    elif i == 3:
        street_set(o); pulse = .04 * max(0, math.sin(t * 9)); fall = ease(t, st[1] + .6, .5)
        bc = (-.1 + .2 * fall, .12 + s * .93 - .1 * fall, 1.3 + .3 * fall); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-1.4 * fall, 0, 0)
        o += blob(bc, s * (1 + pulse), R, astro=False, red=.3, squint=.4 + .5 * fall, smile=False)
    elif i == 4:
        sky = 3.1; light = ((-100, 300, -100), (1.2, 1.2, 1.25), (.2, .2, .22))
        o.append(ground((.35, .45, .25))); o.append(BX((0, .01, 8), (2.5, .01, 30), None, (.3, .3, .32), mat=8))
        roll = (t * .6) % 6; o += airliner((.5 + .1 * math.sin(t * 8), 1.0, lerp(8, 4, roll / 6)), .9, rotm(0, .5, -.05 + .03 * math.sin(t * 9)))
        bc = stand(-.4, 1.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False, squint=.3)
        cam = (.3 + d[0], 1.0 + d[1], -3.4); tgt = (0, 1.0, 5)
    else:
        sky = 3.2; light = DAY
        a = t * .5; jc = (.4 + .8 * math.cos(a), 1.6 + .5 * math.sin(a), 6); o += jet(jc, 1.1, rotm(0, -a + 1.2, 1.1))
        for k in range(10): o.append(E((jc[0] - .25 * k * math.cos(a), jc[1] - .25 * k * math.sin(a), 6.2), .05 + .02 * k, None, (.9, .92, .95), mat=15, fade=.6 * (1 - k / 10)))
        bc = (-.4, .25 + .08 * math.sin(t), 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=False)
        o += goggles(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0))
        cam = (.2 + d[0], .6 + d[1], -2.8); tgt = (0, .8, 5)
    B.FOCUS['d'] = 4.6; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF GRAVITY", "DOUBLED?")
        ttext(cr, "2× HEAVIER", W / 2, 260, 130, RD, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "2× YOUR WEIGHT", W / 2, 240, 104, Y, t, .4, st[1] - .1)
        ttext(cr, "= CARRYING YOUR MATE", W / 2, 240, 80, CY, t, st[1] + .1)
    elif i == 2:
        ttext(cr, "JUMPS:", W / 2, 230, 110, WH, t, .4); ttext(cr, "HALF AS HIGH", W / 2, 345, 110, Y, t, 1.0)
        ttext(cr, "BASKETBALL: RUINED", W / 2, 460, 72, RD, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "HEART WORKS", W / 2, 230, 110, WH, t, .4, st[1] - .1); ttext(cr, "MUCH HARDER", W / 2, 345, 110, RD, t, 1.0, st[1] - .1)
        ttext(cr, "STOOD UP TOO FAST", W / 2, 240, 90, Y, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "TAKE-OFF:", W / 2, 230, 110, WH, t, .4, st[1] - .1); ttext(cr, "WAY MORE POWER", W / 2, 345, 100, Y, t, 1.2, st[1] - .1)
        ttext(cr, "PRICEY HOLIDAYS", W / 2, 240, 100, RD, t, st[1] + .1)
    elif i == 5:
        g = int(lerp(1, 9, ease(t, .5, 2.5))); ttext(cr, f"{g}G", W / 2, 260, 170, Y, t, .4)
        ttext(cr, "FIGHTER PILOTS", W / 2, 400, 86, WH, t, 1.0); ttext(cr, "+ SPECIAL SUITS", W / 2, 500, 76, CY, t, st[1] + .2)
    else:
        ttext(cr, "HEAVY LEGS", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "BAD BACK. NO THANKS", W / 2, 355, 80, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF HUMANS", "RAN ON SUNLIGHT?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
