import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
NV = ((-100, 300, -200), (.55, .6, .8), (.1, .11, .16))

def garden(o, seed=1):
    o.append(ground((.15, .25, .12))); o += tree_r((-3, 0, 9), 1.3, seed=seed); o += tree_r((3, 0, 10), 1.4, seed=seed + 3)
    o.append(BX((0, .5, 7), (6, .5, .05), None, (.35, .25, .15), mat=4))
def cat_eyes(o, c, s_, R, e=4.):
    h = part(c, R, (.75 * s_, .35 * s_, 0))
    for ez in (-1, 1): o.append(E(part(h, R, (.3 * s_, .06 * s_, ez * .13 * s_)), (.04 * s_, .075 * s_, .075 * s_), R, (.6, 1, .4), emit=e))
def snake(o, c, t, n=16):
    for k in range(n):
        f = k / (n - 1); o.append(E((c[0] - 1.6 * f, c[1] + .08, c[2] + .25 * math.sin(t * 2 + f * 6)), .1 - .04 * f, None, (.35, .3, .6), mat=13))
    o.append(E((c[0] + .12, c[1] + .1, c[2]), (.14, .08, .1), None, (.35, .3, .6), mat=13))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = NV; sky = 4
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -2.8); tgt = (0, .9, 4)
    if i in (0, 6):
        garden(o); bc = stand(-.35, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, eyeglow=1.5)
        if i == 6: dp = stand(.55, 2.3, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        garden(o, 2); R = rotm(0, math.pi / 2 + .4, 0); cc = (.55, .42 * .7, 3.4); o += cat(cc, .7, R, (.3, .3, .32)); cat_eyes(o, cc, .7, R, 1.5)
        bc = stand(-.5, 2.2); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
    elif i == 2:
        garden(o, 3); R = rotm(0, math.pi / 2, 0); cc = (.2, .42 * .9, 3.4); o += cat(cc, .9, R, (.2, .2, .22))
        tor = ease(t, .6, .3); cat_eyes(o, cc, .9, R, .2 + 6 * tor)
        bc = stand(-.6, 2.0); R2 = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R2, astro=False, squint=-.3 * tor)
        o.append(BX(part(bc, R2, (.6 * s, -.1 * s, -.5 * s)), (.05, .05, .15), R2 @ rotm(0, .5, 0), (.2, .2, .22), mat=13)); o.append(E(part(bc, R2, (.75 * s, -.1 * s, -.75 * s)), .05, None, (1, 1, .8), emit=6 * tor + .1))
    elif i == 3:
        o.append(ground((.05, .03, .12))); snake(o, (.9, 0, 3.4), t)
        mc = (lerp(-.9, -.4, ease(t, .3, 3)), .12, 3.2); o.append(E(mc, (.16, .11, .1), None, (1, .55, .1), emit=2.5)); o.append(E((mc[0] - .2, .1, mc[2]), (.12, .015, .015), None, (1, .5, .1), emit=2))
        bc = stand(-.4, 1.8); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, col=(1, .6, .1), eyeglow=.5)
        o[-1] = o[-1]
        cam = (.2 + d[0], 1.5 + d[1], -2.4); tgt = (0, .5, 4)
    elif i == 4:
        o += [BX((0, -.05, 3), (5, .05, 5), None, (.35, .3, .28), mat=4), BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.45, .45, .55), mat=4), BX((-1.8, 1.6, 3), (.1, 1.6, 3), None, (.45, .45, .55), mat=4)]
        o += dog((.3, .3, 3.0), .7, rotm(0, math.pi / 2, 0) @ rotm(0, 0, 0), t * .1)
        ph = ease(t, .5, 3); bc = (lerp(-1.0, 1.2, ph), .12 + s * .93 + .5 * math.sin(math.pi * ease(t, 1.5, 1.0)), 2.7)
        o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, eyeglow=1.5); o += nightcap(bc, s, face_cam(bc, cam, (0, 1, 0)))
    else:
        o += [BX((0, -.05, 3), (5, .05, 5), None, (.3, .25, .22), mat=4), BX((0, 1.6, 5.2), (5, 1.6, .1), None, (.35, .35, .42), mat=4)]
        o.append(BX((-.3, .22, 3.2), (1.0, .22, .7), None, (.6, .6, .7), mat=4))
        bc = (-.4, .44 + s * .93 * .85, 3.0); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, stretch=.85, astro=False, squint=.5 * (1 - ease(t, 1, 4)))
        ph = part(bc, R, (.55 * s, -.05 * s, -.55 * s)); o.append(BX(ph, (.07, .13, .012), R, (.05, .05, .06), mat=13)); o.append(BX((ph[0], ph[1], ph[2] - .015), (.06, .11, .003), R, (.6, .8, 1), emit=4 * (1 - ease(t, 2, .5))))
        cam = (.2 + d[0], 1.4 + d[1], -1.8); tgt = (-.1, .9, 3.4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def tint(cr, col, a):
    cr.set_source_rgba(*col, a); cr.rectangle(0, 0, W, H); cr.fill()
def overlay(i, t, cr):
    st = LS(i)
    if i in (0, 6, 4): tint(cr, (.1, 1, .2), .18)
    if i == 3: tint(cr, (1, .3, .6), .15)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU COULD", "SEE IN THE DARK?")
        ttext(cr, "NO TORCH NEEDED", W / 2, 260, 100, (.5, 1, .5), t, st[1] + .2)
    elif i == 1:
        ttext(cr, "CATS SEE IN", W / 2, 230, 116, WH, t, .4); ttext(cr, "~6× DIMMER LIGHT", W / 2, 345, 96, Y, t, 1.0)
    elif i == 2:
        ttext(cr, "MIRROR LAYER", W / 2, 230, 116, CY, t, .4); ttext(cr, "= GLOWING EYES", W / 2, 345, 104, (.6, 1, .4), t, 1.0)
    elif i == 3:
        ttext(cr, "SNAKES SENSE", W / 2, 230, 116, WH, t, .4); ttext(cr, "BODY HEAT", W / 2, 345, 120, (1, .6, .1), t, 1.0)
    elif i == 4:
        ttext(cr, "NIGHT LOO TRIP:", W / 2, 230, 110, WH, t, .4); ttext(cr, "DOG DODGED", W / 2, 345, 116, Y, t, 1.4)
    elif i == 5:
        ttext(cr, "EYES ADJUST IN", W / 2, 230, 110, WH, t, .4); ttext(cr, "20-30 MINUTES", W / 2, 345, 110, CY, t, 1.0)
    else:
        ttext(cr, "HANDY", W / 2, 240, 120, (.5, 1, .5), t, .4, st[1] - .1); ttext(cr, "SLIGHTLY SPOOKY", W / 2, 355, 100, WH, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF A SOLAR", "FLARE HIT EARTH?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
