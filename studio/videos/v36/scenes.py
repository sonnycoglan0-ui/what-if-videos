import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())

def sun(o, c, r, on=1.):
    o.append(E(c, r, None, (1.5 * on + .02, 1.1 * on + .02, .45 * on + .02), emit=1.4 * on + .01))
    if on > .05: o.append(E(c, r * 1.3, None, (1.4, .9, .3), emit=.6 * on, fade=.25 * on))
def vents(o, t):
    rr = np.random.default_rng(4)
    for k, (x, z, h) in enumerate(((-.6, 3.2, 1.4), (.7, 4.0, 1.9), (1.9, 5.5, 1.2))):
        for j in range(6): o.append(E((x, -1.6 + j * h / 6, z), (.32 - .03 * j, h / 10, .32 - .03 * j), None, (.18, .15, .13), mat=4))
        for j in range(5):
            ph = (t * .3 + j / 5 + k * .3) % 1
            o.append(E((x + .1 * math.sin(t + j), -1.6 + h + ph * 2.2, z), .15 + .35 * ph, None, (.12, .11, .1), mat=15, fade=.6 * (1 - ph)))
        o.append(E((x, -1.6 + h, z), .12, None, (1.8, .6, .1), emit=1.5))
    for k in range(16):
        x, z = rr.uniform(-1.5, 2.5), rr.uniform(2.6, 5.5); hh = rr.uniform(.3, .6)
        o.append(E((x, -1.6 + hh / 2, z), (.025, hh / 2, .025), rotm(0, 0, .1 * math.sin(t + k)), (.92, .92, .88))); o.append(E((x, -1.6 + hh, z), .05, None, (.9, .1, .12)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; on = 1.; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (0 + d[0], .6 + d[1], -5); tgt = (0, .4, 6)
    if i == 0:
        sun(o, (-4.5, 1.5, 14), 2.2); o.append(E((2.0, -.5, 8), 1.4, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        bc = (-.4, .1 + .08 * math.sin(t * 1.3), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        light = ((-300, 150, -250), (2.3, 2.1, 1.8), (.02, .02, .03))
    elif i == 1:
        off = ease(t, 1.2, .3); dark = ease(t, st[1] + .2, .6)
        sun(o, (-4.5, 1.5, 14), 2.2, 1 - off); o.append(E((2.0, -.5, 8), 1.4, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        bc = (-.4, .1 + .08 * math.sin(t * 1.3), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.5 * dark, smile=dark < .5)
        k_ = 1 - .9 * dark; light = ((-300, 150, -250), (2.3 * k_, 2.1 * k_, 1.8 * k_), (.02, .02, .03))
    elif i == 2:
        mo = 1 - ease(t, .6, 1.2)
        o.append(E((1.2, .8, 8), .7, rotm(0, t * .05, 0), (.75 * mo + .05, .74 * mo + .05, .72 * mo + .05), mat=17))
        bc = (-.5, .0 + .08 * math.sin(t * 1.3), 1.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, eyeglow=.0)
        o.append(E((bc[0] + .45, bc[1] - .1, bc[2] - .3), .06, None, (1.6, 1.5, 1.2), emit=2))
        light = ((-200, 100, -300), (.25, .27, .35), (.03, .03, .05))
    elif i == 3:
        light = ((-200, 100, -300), (.4, .42, .5), (.03, .03, .05))
        for k in range(40):
            a = k / 40 * 2 * math.pi; o.append(E((3 * math.cos(a) - 3.5, -.6, 9 + 3 * math.sin(a)), .04, None, (.5, .7, 1), emit=1.2, fade=.6))
        x = lerp(-.5, 2.8, ease(t, .5, 8)); o.append(E((x, -.6, 6.0), .7, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        for k in range(12): o.append(E((-.5 + k * .3, -.6, 6.0), .03, None, (1.4, .5, .4), emit=1.4, fade=.7))
        bc = (-.9, .6 + .08 * math.sin(t * 1.3), 1.5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.3)
        cam = (0 + d[0], 1.6 + d[1], -4); tgt = (0, -.2, 7)
    elif i == 4:
        sky = 4; light = ((-200, 400, -300), (.3, .35, .55), (.06, .07, .12)); street_set(o, snow=True)
        rr = np.random.default_rng(3)
        for k in range(40):
            x, z = rr.uniform(-4, 4), rr.uniform(0, 6); y = 4 - ((rr.random() + t * .1) % 1) * 4.2
            o.append(E((x + .2 * math.sin(t + k), y, z), .03, None, (.95, .95, 1)))
        bc = stand(-.2, 1.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 25))
        o += blob(bc, s, R, astro=False, squint=.6, smile=False, col=(.8, .55, .8)); o += scarf(bc, s, R, t)
        cam = (.3 + d[0], 1.3 + d[1], -3.6); tgt = (0, 1.0, 3)
    elif i == 5:
        sky = 7; light = ((0, 400, 0), (.25, .3, .4), (.05, .08, .12)); o.append(BX((0, -2.1, 0), (3000, .5, 3000), None, (.25, .22, .2), mat=4))
        vents(o, t)
        bc = (-.55, .25 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (.3 + d[0], .4 + d[1], -2.6); tgt = (.3, .0, 4)
    else:
        sun(o, (-4.5, 2.5, 16), 2.0); o.append(E((2.2, -.6, 9), 1.6, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        light = ((-300, 150, -250), (2.3, 2.1, 1.8), (.02, .02, .03))
        bc = (-.6, .3 + .08 * math.sin(t * 1.2), .5); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        dp = (.3, .0 + .06 * math.sin(t * 1.5 + 1), .2); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(.3 * math.sin(t), -.5, 0))
    B.FOCUS['d'] = 5.5; B.FOCUS['k'] = .2
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THE SUN", "WENT OUT?")
        ttext(cr, "LIGHTS OFF...", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        m = int(lerp(0, 500, ease(t, 1.3, 3.2))); ttext(cr, f"{m // 60}:{m % 60:02d}", W / 2, 260, 140, Y, t, 1.3, st[1] - .1)
        ttext(cr, "UNTIL WE NOTICE", W / 2, 390, 80, WH, t, 2.0, st[1] - .1)
        ttext(cr, "DARKNESS.", W / 2, 260, 130, CY, t, st[1] + .3)
    elif i == 2:
        ttext(cr, "MOON: GONE", W / 2, 240, 120, WH, t, .6, st[1] - .1)
        ttext(cr, "STARS: STILL HERE", W / 2, 240, 96, Y, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "NO ORBIT", W / 2, 240, 130, RD, t, .4)
        ttext(cr, "JUST DRIFTING", W / 2, 370, 96, CY, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "1 WEEK:", W / 2, 230, 104, WH, t, .4, st[1] - .1); ttext(cr, "WORST WINTER EVER", W / 2, 345, 84, CY, t, .9, st[1] - .1)
        ttext(cr, "1 YEAR:", W / 2, 230, 104, WH, t, st[1] + .1); ttext(cr, "OCEANS ICE OVER", W / 2, 345, 92, CY, t, st[1] + .6)
    elif i == 5:
        ttext(cr, "DEEP SEA VENTS", W / 2, 230, 110, Y, t, .4); ttext(cr, "HEAT FROM INSIDE EARTH", W / 2, 345, 74, WH, t, 1.4)
        ttext(cr, "LUCKY SO-AND-SOS", W / 2, 460, 74, CY, t, st[1] + .2)
    else:
        ttext(cr, "BILLIONS OF YEARS LEFT", W / 2, 260, 80, Y, t, .5, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU LIVED", "IN SPACE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
