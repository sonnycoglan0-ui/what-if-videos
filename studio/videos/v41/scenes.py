import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
GRN = (.45, .85, .35)
SUNNY = ((-60, 120, -80), (2.6, 2.3, 1.9), (.15, .17, .22))

def park(o, seed=1):
    o.append(ground((.3, .5, .2))); rr = np.random.default_rng(seed)
    for k in range(6): o += tree_r((rr.uniform(-10, 10), 0, rr.uniform(8, 20)), 1.3, seed=k)
def towel(o, c): o.append(BX(c, (.5, .01, .8), None, (.9, .3, .3), mat=4)); o.append(BX((c[0], c[1] + .012, c[2]), (.5, .002, .1), None, (.95, .95, .95)))
def leaf(o, c, sc, R):
    o.append(E(c, (1.0 * sc, .04 * sc, .55 * sc), R, (.25, .65, .2), mat=13))
    o.append(BX(part(c, R, (0, .04 * sc, 0)), (.95 * sc, .01 * sc, .015 * sc), R, (.55, .8, .35)))
    for k in range(4):
        for ez in (-1, 1): o.append(BX(part(c, R, ((-.5 + k * .3) * sc, .04 * sc, ez * .2 * sc)), (.22 * sc, .008 * sc, .01 * sc), R @ rotm(0, ez * .6, 0), (.55, .8, .35)))
def slug(o, c, t):
    o.append(E(c, (.5, .1, .25), rotm(0, .2, 0), (.3, .7, .25), mat=13))
    for ez in (-1, 1): o.append(E((c[0] + .05, c[1] + .1, c[2] + ez * .15), (.4, .06, .14), rotm(ez * .5, .2, 0), (.35, .8, .3), mat=13))
    for ez in (-1, 1): o.append(E((c[0] + .5, c[1] + .1, c[2] + ez * .06), (.03, .12, .03), rotm(0, 0, -.5), (.3, .7, .25)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SUNNY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], 1.4 + d[1], -3.4); tgt = (0, .7, 3)
    if i in (0, 2):
        park(o, 1); towel(o, (0, .01, 2.2))
        bc = (0, .12 + s * .8, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.35, 0, 0)
        o += blob(bc, s, R, col=GRN if (i == 2 or t > st[1] - .2) else (1, .42, .6), astro=False, stretch=.85, squint=.8, shades=True)
        o.append(E((2.5, 5, 9), .7, None, (2.0, 1.7, .9), emit=2.0))
    elif i == 1:
        light = LAB; lab_set(o); leaf(o, (.3, 1.2, 3.0), 1.2, rotm(-.9, .3, .1))
        for k in range(5):
            ph = (t * .6 + k / 5) % 1; o.append(E((lerp(1.6, .4, ph), lerp(2.4, 1.3, ph), 2.8 + .1 * k), .04, None, (1.8, 1.6, .7), emit=2, fade=1 - ph))
        bc = stand(-1.0, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False)
        cam = (.2 + d[0], 1.4 + d[1], -1.6); tgt = (0, 1.1, 3)
    elif i == 3:
        sky = 3.1; light = ((-100, 300, -100), (.55, .55, .6), (.12, .12, .14)); street_set(o, snow=True)
        rr = np.random.default_rng(3)
        for k in range(30):
            x, z = rr.uniform(-4, 4), rr.uniform(0, 6); y = 4 - ((rr.random() + t * .1) % 1) * 4.2
            o.append(E((x + .2 * math.sin(t + k), y, z), .03, None, (.95, .95, 1)))
        bc = stand(-.1, 1.3); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 25))
        o += blob(bc, s * (1 - .15 * ease(t, 1, 4)), R, col=(.55, .75, .45), astro=False, squint=.6, smile=False); o += scarf(bc, s, R, t)
        cam = (.3 + d[0], 1.2 + d[1], -3.4); tgt = (0, .9, 3)
    elif i == 4:
        park(o, 4); o += tree_r((1.2, 0, 3.5), 1.1, seed=3)
        run = abs(math.sin(t * 6)) * .15
        bc = (-.25, .12 + s * .93 + run, 2.0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, .15 * math.sin(t * 6)), col=GRN, astro=False, squint=.5 * ease(t, 2, 1))
        cam = (.3 + d[0], 1.3 + d[1], -2.6); tgt = (.2, 1.2, 3)
    elif i == 5:
        sky = 5; light = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3))
        o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8)); o.append(E((.4, -1.6, 3.2), (.9, .6, .7), None, (.45, .4, .38), mat=4))
        slug(o, (.3, -.92, 3.0), t)
        bc = (-.4, -.1 + .1 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        cam = (.3 + d[0], .3 + d[1], -1.6); tgt = (0, -.5, 3)
    else:
        park(o, 2); bc = stand(-.3, 1.4); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        o.append(E((.25, .75, 1.1), (.22, .07, .22), None, (.9, .75, .5), mat=4)); o.append(E((.25, .8, 1.1), (.18, .03, .18), None, (.95, .88, .7), mat=4))
        dp = stand(.85, 1.3, .12); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
        cam = (.3 + d[0], 1.3 + d[1], -3.2); tgt = (0, .9, 3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .35
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def bar(cr, t, x, y, w, h, frac, tin):
    a = eout(t, tin, .4)
    if a <= .01: return
    cr.set_source_rgba(1, 1, 1, .9 * a); cr.set_line_width(6); cr.rectangle(x, y, w, h); cr.stroke()
    cr.set_source_rgba(.4, 1, .4, .95 * a); cr.rectangle(x + 8, y + 8, max(2, (w - 16) * frac), h - 16); cr.fill()

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF HUMANS", "RAN ON SUNLIGHT?")
        ttext(cr, "SUNBATHING = DINNER", W / 2, 260, 84, (.5, 1, .4), t, st[1] + .2)
    elif i == 1:
        ttext(cr, "CHLOROPHYLL", W / 2, 230, 110, (.5, 1, .4), t, .4); ttext(cr, "SUN + WATER + AIR", W / 2, 345, 84, WH, t, 1.6)
        ttext(cr, "= SUGAR", W / 2, 455, 100, Y, t, 2.6)
    elif i == 2:
        ttext(cr, "ENERGY MADE:", W / 2, 230, 100, WH, t, .4)
        bar(cr, t, 160, 300, W - 320, 90, .03 * ease(t, .8, 3), .6)
        ttext(cr, "A SNACK. NOT A MEAL.", W / 2, 470, 80, Y, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "NORTH EAST WINTER", W / 2, 240, 90, CY, t, .4); ttext(cr, "STARVING BY TUESDAY", W / 2, 355, 80, RD, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "NOT ENOUGH ENERGY", W / 2, 230, 90, WH, t, .4, st[1] - .1); ttext(cr, "TO RUN ABOUT", W / 2, 345, 96, Y, t, 1.2, st[1] - .1)
        ttext(cr, "TREES: ON A BUDGET", W / 2, 240, 88, (.5, 1, .4), t, st[1] + .1)
    elif i == 5:
        ttext(cr, "SOLAR-POWERED", W / 2, 230, 110, Y, t, .5); ttext(cr, "SEA SLUG", W / 2, 345, 120, (.5, 1, .4), t, 1.2)
        ttext(cr, "MINT.", W / 2, 460, 100, CY, t, st[1] + .3)
    else:
        ttext(cr, "NICE TAN,", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "STILL HUNGRY", W / 2, 355, 104, RD, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU HAD", "A CLONE?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
