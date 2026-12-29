import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
CM = ((-300, 150, -250), (2.0, 1.95, 1.85), (.05, .05, .06))

def comet_ground(o, seed=1):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.13, .12, .11), mat=4))
    rr = np.random.default_rng(seed)
    for k in range(16):
        x, z = rr.uniform(-7, 7), rr.uniform(2.5, 20); r = rr.uniform(.2, 1.0)
        if abs(x) < 1.5 and z < 5: continue
        o.append(E((x, r * .2, z), (r, r * .5, r * .8), rotm(0, rr.uniform(0, 3), 0), (.14, .13, .12) if k % 3 else (.85, .9, .95), mat=4 if k % 3 else 8, aux=0 if k % 3 else 1))
def jet(o, c, t, n=12):
    for k in range(n): ph = (t * .5 + k / n) % 1; o.append(E((c[0] + .2 * math.sin(k), c[1] + 3.5 * ph, c[2] + .1 * math.cos(k)), .08 + .3 * ph, None, (.85, .9, 1), emit=.6, fade=.35 * (1 - ph) + .01))
def nucleus(o, c, r, R=None):
    o.append(E(c, (r, r * .7, r * .8), R, (.15, .14, .13), mat=4)); o.append(E((c[0] + r * .4, c[1] + r * .2, c[2] - r * .3), (r * .5, r * .4, r * .45), R, (.17, .16, .15), mat=4))
    o.append(E((c[0] - r * .3, c[1] + r * .45, c[2] - r * .4), (r * .3, r * .15, r * .25), R, (.9, .93, 1), mat=8, aux=1))
def tail(o, c, dirv, L_, t, n=40):
    dirv = np.array(dirv) / np.linalg.norm(dirv)
    for k in range(n):
        f = k / n; p = np.array(c) + dirv * L_ * f + np.array((0, .15 * math.sin(f * 6 + t), 0))
        o.append(E(tuple(p), .2 + 1.2 * f, None, (.75, .85, 1), emit=1.4 * (1 - f), fade=.3 * (1 - f) + .01))
def lander(o, c):
    o.append(BX((c[0], c[1] + .25, c[2]), (.22, .15, .22), None, (.85, .8, .5), mat=13))
    for k in range(3): a = k * 2.09; o.append(BX((c[0] + .25 * math.cos(a), c[1] + .08, c[2] + .25 * math.sin(a)), (.015, .12, .015), rotm(0, -a, .5), (.8, .8, .8)))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = CM; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6):
        comet_ground(o); jet(o, (1.2, 0, 6), t); jet(o, (-2.0, 0, 9), t + .5); sunball(o, (-14, 7, 70), 2.2, 6)
        bc = stand(-.3, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
        if i == 6: dp = (.55, .4 + .15 * math.sin(t * 1.2), 2.4); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        nucleus(o, (.3, 1.2, 5), 1.4, rotm(t * .1, t * .2, 0))
        bc = (-.7, -.2 + .08 * math.sin(t), 1.8); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .8 + d[1], -3.4); tgt = (0, .8, 5)
    elif i == 2:
        comet_ground(o, 2); ph = ease(t, .8, 4)
        bc = (-.2 + .4 * ph, .12 + s * .93 + 5.5 * ph * ph, 2.4 + 2 * ph); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, 2 * ph); o += blob(bc, s, R, astro=True, squint=-.4 * ph); o.append(helmet(bc, s))
        cam = (.2 + d[0], 1.6 + d[1], -3.4); tgt = (0, 1.0 + 2.5 * ph * ph, 4)
    elif i in (3, 4):
        Sc = (-3.5, 2.5, 18); o.append(E(Sc, 1.2, None, (1, .9, .6), emit=6))
        a = t * .15 + (0 if i == 3 else 1.2); nc = (.8 + 1.5 * math.cos(a), .2 + .8 * math.sin(a), 10)
        nucleus(o, nc, .25); o.append(E(nc, .5, None, (.8, .9, 1), emit=1.2, fade=.3))
        tail(o, nc, np.array(nc) - np.array(Sc), 9, t)
        bc = (-.7, -.6 + .08 * math.sin(t), 1.6); R = face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .6, 8)
    else:
        comet_ground(o, 5); dn = ease(t, .3, st[1] - .5)
        lander(o, (.5, lerp(3.5, 0, dn), 3.6)); o += satellite((-1.5, 3.4, 8), .7, rotm(0, t * .1, 0))
        bc = stand(-.5, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, .3, 0); o += blob(bc, s, R, astro=True); o.append(helmet(bc, s))
        cam = (.2 + d[0], 1.3 + d[1], -3.0); tgt = (0, 1.4, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "ON A COMET?")
        ttext(cr, "GIANT DIRTY SNOWBALL", W / 2, 260, 84, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "ICE + DUST", W / 2, 230, 120, CY, t, .4); ttext(cr, "+ ROCK", W / 2, 345, 120, WH, t, 1.0)
    elif i == 2:
        ttext(cr, "GRAVITY: TINY", W / 2, 230, 116, WH, t, .4); ttext(cr, "MIND THE STEP", W / 2, 345, 104, RD, t, 1.8)
    elif i == 3:
        ttext(cr, "GLOWING TAIL", W / 2, 230, 116, CY, t, .4); ttext(cr, "MILLIONS OF KM", W / 2, 345, 104, WH, t, 1.0)
    elif i == 4:
        ttext(cr, "TAIL POINTS", W / 2, 230, 116, WH, t, .4); ttext(cr, "AWAY FROM THE SUN", W / 2, 345, 90, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "2014: ROSETTA", W / 2, 230, 110, Y, t, .4); ttext(cr, "+ PHILAE LANDER", W / 2, 345, 100, WH, t, 1.2)
    else:
        ttext(cr, "LOW GRAVITY", W / 2, 240, 116, CY, t, .4, st[1] - .1); ttext(cr, "GREAT TAIL", W / 2, 355, 116, Y, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH HAD", "TWO MOONS?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
