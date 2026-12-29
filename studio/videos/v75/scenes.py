import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
DIM = ((-300, 120, -250), (1.0, .95, .9), (.08, .08, .1))
TAN = (.85, .72, .58)

def pluto_ground(o, seed=1):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.82, .74, .64), mat=8, aux=1))
    rr = np.random.default_rng(seed)
    for k in range(10):
        x, z = rr.uniform(-8, 8), rr.uniform(5, 26); r = rr.uniform(.6, 2.2)
        if abs(x) < 1.6 and z < 6: continue
        o.append(E((x, -.2, z), (r, r * .6, r), None, (.7, .55, .45), mat=4))
def pluto_ball(o, c, r, t, heart=True):
    o.append(E(c, r, rotm(0, t * .05, 0), TAN, mat=4))
    if heart:
        f = (c[0], c[1] - .05 * r, c[2] - r * 1.0)
        for k in (-1, 1): o.append(E((f[0] + .2 * r * k, f[1] + .12 * r, f[2]), (.24 * r, .24 * r, .06 * r), None, (.97, .95, .92), mat=8, aux=1))
        o.append(BX((f[0], f[1] - .1 * r, f[2]), (.2 * r, .2 * r, .05 * r), rotm(0, 0, .785), (.97, .95, .92), mat=8, aux=1))
def star_sun(o, c=(-6, 5, 60)): o.append(E(c, .25, None, (1, .97, .9), emit=12)); o.append(E(c, .6, None, (1, .95, .8), emit=2, fade=.2))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DIM; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    if i in (0, 6, 3):
        pluto_ground(o); star_sun(o); o.append(E((4, 7, 50), 3.2, None, (.6, .6, .62), mat=17))
        bc = stand(-.3, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=.4 * (i == 3)); o.append(helmet(bc, s))
        if i == 6: dp = stand(.55, 2.3, .12); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    elif i == 1:
        o.append(E((-.9, 1.2, 9), 1.35, rotm(.2, 2.6, 0), (1.1, 1.1, 1.05), mat=17)); pluto_ball(o, (1.6, 1.0, 9), .9, t)
        bc = (-.6, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .6, 8)
        B.PROJ = {"m": project(cam, tgt, fov, (-.9, 2.8, 9)), "p": project(cam, tgt, fov, (1.6, 2.1, 9))}
    elif i == 2:
        pluto_ground(o, 2); star_sun(o); fr = ease(t, .6, 1.5)
        bc = stand(-.2, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, col=tuple(np.array((1, .42, .6)) * (1 - .4 * fr) + .4 * fr * np.array((.6, .8, 1))), squint=.7 * fr, smile=fr < .5)
        if fr > .01: o.append(BX((bc[0], bc[1], bc[2]), (.6 * fr + .01, .58 * fr + .01, .55 * fr + .01), rotm(0, .2, 0), (.8, .92, 1), mat=3, fade=.55))
    elif i == 4:
        pluto_ground(o, 4); star_sun(o)
        o.append(BX((.6, .3, 3.0), (.45, .3, .35), None, (.6, .45, .3), mat=4)); o.append(E((.6, .72, 3.0), (.35, .12, .35), None, (1, .7, .8), mat=13))
        o.append(BX((.6, .95, 3.0), (.02, .12, .02), None, (.9, .9, .3))); o.append(E((.6, 1.1, 3.0), (.03, .05, .03), None, (1, .7, .3), emit=6))
        bc = stand(-.5, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=.4, smile=False); o.append(helmet(bc, s))
        for k in range(5): part_hat = part(bc, R, (0, (1.0 + .1 * k) * s, 0)); o.append(E(part_hat, (.25 - .045 * k) * s, R, (.3, .8, 1) if k % 2 else (1, .4, .6)))
    else:
        pluto_ball(o, (.4, .9, 8), 2.3, t)
        bc = (-.65, -.5 + .08 * math.sin(t), 1.6); o += blob(bc, s, face_cam(bc, (0, .5, -5), (0, 1, 0)) @ rotm(0, .3, 0), astro=True); o.append(helmet(bc, s))
        cam = (0 + d[0], .5 + d[1], -5); tgt = (0, .5, 8)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU", "LIVED ON PLUTO?")
        ttext(cr, "WAY OUT AT THE EDGE", W / 2, 260, 86, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "SMALLER THAN", W / 2, 230, 116, WH, t, .4); ttext(cr, "OUR MOON", W / 2, 345, 120, Y, t, 1.0)
        if "m" in B.PROJ: x, y = B.PROJ["m"]; ttext(cr, "MOON", x, y - 20, 44, WH, t, 1.4)
        if "p" in B.PROJ: x, y = B.PROJ["p"]; ttext(cr, "PLUTO", x, y - 20, 44, WH, t, 1.6)
    elif i == 2:
        c = int(lerp(0, -230, ease(t, .4, 2))); ttext(cr, f"{c}°C", W / 2, 250, 150, CY, t, .4)
    elif i == 3:
        ttext(cr, "THE SUN:", W / 2, 230, 120, WH, t, .4); ttext(cr, "A BRIGHT STAR", W / 2, 345, 110, Y, t, 1.0)
    elif i == 4:
        ttext(cr, "1 YEAR =", W / 2, 230, 120, WH, t, .4); ttext(cr, "248 EARTH YEARS", W / 2, 345, 100, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "A GIANT HEART", W / 2, 230, 110, (1, .6, .7), t, .4); ttext(cr, "MADE OF ICE", W / 2, 345, 116, WH, t, 1.0)
    else:
        ttext(cr, "TINY. FREEZING.", W / 2, 240, 104, CY, t, .4, st[1] - .1); ttext(cr, "MILES FROM CHIPS", W / 2, 355, 96, Y, t, 1.2, st[1] - .1)
        ttext(cr, "THAT'S ANOTHER TWENTY", W / 2, 230, 80, Y, t, st[1] + .1); ttext(cr, "STAY CURIOUS, PET", W / 2, 345, 90, CY, t, st[1] + 1.0)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
