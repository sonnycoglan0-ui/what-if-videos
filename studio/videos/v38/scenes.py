import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
SEA = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3))
GREY = (.5, .56, .62)

def shark(c, s_, R, t):
    sw = .15 * math.sin(t * 3); R2 = R @ rotm(0, sw, 0)
    o = [E(c, (1.0 * s_, .26 * s_, .26 * s_), R, (.38, .43, .5), mat=13), E(part(c, R, (.9 * s_, -.04 * s_, 0)), (.32 * s_, .13 * s_, .17 * s_), R, (.38, .43, .5), mat=13)]
    for k in range(4): o.append(BX(part(c, R, ((.62 - k * .05) * s_, -.02 * s_, .2 * s_)), (.005 * s_, .08 * s_, .03 * s_), R, (.15, .17, .2)))
    o.append(BX(part(c, R, (.95 * s_, -.13 * s_, 0)), (.14 * s_, .006 * s_, .12 * s_), R, (.95, .95, .95)))
    o.append(E(part(c, R, (0, -.12 * s_, 0)), (.85 * s_, .14 * s_, .22 * s_), R, (.92, .93, .95), mat=13))
    o.append(E(part(c, R, (.05 * s_, .38 * s_, 0)), (.22 * s_, .26 * s_, .03 * s_), R @ rotm(0, 0, -.5), GREY, mat=13))
    tc = part(c, R, (-1.05 * s_, 0, 0)); o.append(E(tc, (.12 * s_, .38 * s_, .03 * s_), R2 @ rotm(0, 0, .5), GREY, mat=13))
    for ez in (-1, 1):
        o.append(E(part(c, R, (.35 * s_, -.18 * s_, ez * .3 * s_)), (.25 * s_, .03 * s_, .14 * s_), R @ rotm(ez * .4, 0, .3), GREY, mat=13))
        o.append(E(part(c, R, (.95 * s_, .05 * s_, ez * .14 * s_)), .035 * s_, R, (.02, .02, .02)))
    return o
def fish(c, s_, R, col=(1, .55, .15)):
    return [E(c, (.3 * s_, .14 * s_, .08 * s_), R, col, mat=13), E(part(c, R, (-.33 * s_, 0, 0)), (.1 * s_, .12 * s_, .02 * s_), R, col)]
def school(o, t, n, ctr, rad, seed=2, sc=.5, col=(1, .55, .15)):
    rr = np.random.default_rng(seed)
    for k in range(n):
        a = t * rr.uniform(.4, .8) + rr.uniform(0, 6.28); r = rad * rr.uniform(.5, 1.1)
        c = (ctr[0] + r * math.cos(a), ctr[1] + rr.uniform(-.6, .6) + .1 * math.sin(t + k), ctr[2] + r * math.sin(a) * .5)
        o += fish(c, sc, rotm(0, -a - math.pi / 2, 0), col)
def seabed(o):
    o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8))
def reef(o, t, health=1., seed=3):
    rr = np.random.default_rng(seed); cols = [(1, .4, .5), (.95, .6, .2), (.6, .4, 1), (.3, .85, .7), (1, .85, .3)]
    for k in range(22):
        x, z = rr.uniform(-3, 3), rr.uniform(2.5, 7); h = rr.uniform(.2, .6)
        c = tuple(np.array(cols[k % 5]) * health + (1 - health) * np.array((.8, .8, .78)))
        o.append(E((x, -2.0 + h, z), (rr.uniform(.15, .4), h, rr.uniform(.15, .4)), None, c, mat=13))
def seagrass(o, t, amt=1., seed=5):
    rr = np.random.default_rng(seed)
    for k in range(int(60 * amt)):
        x, z = rr.uniform(-3, 3), rr.uniform(1.5, 6); h = rr.uniform(.3, .6)
        o.append(E((x + .05 * math.sin(t * 2 + k), -2.0 + h, z), (.025, h, .025), rotm(0, 0, .15 * math.sin(t * 1.5 + k)), (.25, .6, .2)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SEA; sky = 5
    d = drift(t, .06, .35, i * 3)
    cam = (.3 + d[0], .2 + d[1], -3.8); tgt = (0, -.2, 4)
    if i in (0, 6):
        seabed(o); reef(o, t); gone = ease(t, st[1] + .8, .6) if i == 0 else 0
        sc = (lerp(3, -1.5, (t * .1) % 1), .6, 5.0)
        if gone < .99: o += shark(sc, 1.2 * (1 - gone) + .01, rotm(0, math.pi, 0), t)
        bc = (-.35, -.2 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
        if i == 6: dp = (.3, -.7 + .06 * math.sin(t * 1.5), 1.0); o += duck(dp, .25, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, -.5, 0))
    elif i == 1:
        seabed(o); o += shark((lerp(2.5, -1, ease(t, .3, 9)), .5, 4.5), 1.3, rotm(0, math.pi, 0), t)
        o.append(E((1.8, -1.5, 6), .6, None, (.4, .3, .2), mat=4)); o += tree_r((1.8, -1.2, 6.2), .5, seed=2)
        bc = (-.4, -.3 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
    elif i == 2:
        seabed(o); reef(o, t)
        sc = (lerp(3, -.4, ease(t, .3, 7)), .3, 4.0); o += shark(sc, 1.1, rotm(0, math.pi, .1), t)
        school(o, t, 9, (sc[0] - 1.6, .3, 4.2), 1.0)
        bc = (-.5, -.4 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True)
    elif i == 3:
        seabed(o); boom = ease(t, .4, 5)
        seagrass(o, t, 1 - .85 * boom); school(o, t, int(8 + 20 * boom), (0, -.6, 3.8), 2.0, sc=.45)
        bc = (-.45, .2 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.4 * boom)
    elif i == 4:
        seabed(o); reef(o, t, 1 - .85 * ease(t, .5, 5)); seagrass(o, t, .3)
        bc = (-.3, -.2 + .1 * math.sin(t), 1.3); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0), astro=True, squint=.5, smile=False)
    else:
        sky = 3; light = DAY; o.append(ground((.3, .5, .2)))
        for k in range(4): o += tree_r((-6 + k * 4, 0, 12 + (k % 2) * 3), 1.3, seed=k)
        o += cow((1.0, .95, 2.6), .9, rotm(0, math.pi + .5, 0), math.sin(t * 6))
        bc = stand(-.6, 1.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .4, 0), astro=False, squint=.4)
        cam = (.3 + d[0], 1.2 + d[1], -4.0); tgt = (.1, .8, 2.6)
    B.FOCUS['d'] = 4.8; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF SHARKS", "DISAPPEARED?")
        ttext(cr, "GONE.", W / 2, 260, 150, RD, t, st[1] + .8)
    elif i == 1:
        n = int(lerp(0, 400, ease(t, .4, 2))); ttext(cr, f"{n}+ MILLION YEARS", W / 2, 240, 92, Y, t, .4)
        ttext(cr, "OLDER THAN TREES", W / 2, 355, 92, CY, t, st[1] + .1)
    elif i == 2:
        ttext(cr, "EATS THE WEAK", W / 2, 230, 110, WH, t, .4, st[1] - .1); ttext(cr, "+ THE SICK", W / 2, 345, 100, Y, t, 1.0, st[1] - .1)
        ttext(cr, "OCEAN CLEANUP CREW", W / 2, 240, 84, CY, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "FISH: BOOM", W / 2, 230, 120, Y, t, .4); ttext(cr, "SEAGRASS: EATEN", W / 2, 350, 96, RD, t, st[1] + .1)
    elif i == 4:
        ttext(cr, "REEFS SUFFER", W / 2, 240, 120, RD, t, .4, st[1] - .1); ttext(cr, "FOOD CHAIN WOBBLES", W / 2, 240, 86, Y, t, st[1] + .1)
    elif i == 5:
        ttext(cr, "COWS KILL MORE", W / 2, 230, 104, WH, t, .4); ttext(cr, "PEOPLE THAN SHARKS", W / 2, 345, 86, Y, t, 1.0)
        ttext(cr, "WATCH OUT, MAN", W / 2, 460, 80, RD, t, st[1] + .2)
    else:
        ttext(cr, "CALMER SWIMS", W / 2, 240, 110, Y, t, .4, st[1] - .1); ttext(cr, "MESSIER OCEANS", W / 2, 355, 100, RD, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "READ MINDS?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
