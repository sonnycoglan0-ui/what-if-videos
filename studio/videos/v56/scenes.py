import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = MARS; sky = 1.2
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.0, 4)
    if i == 0:
        mars_ground(o); rover(o, (1.1, 0, 3.6), t)
        bc = stand(-.25, 2.0); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True); ast(o, bc, R)
    elif i == 1:
        mars_ground(o, 3); thermo(o, (.75, .2, 2.4), .2 + .05 * math.sin(t * 2))
        bc = stand(-.3, 2.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .05 * math.sin(t * 30)); o += blob(bc, s, R, astro=True, squint=.6, col=(.8, .6, .9)); ast(o, bc, R)
    elif i == 2:
        mars_ground(o, 4); rover(o, (lerp(2.5, .9, ease(t, .2, 4)), 0, 3.4), t)
        bc = stand(-.45, 2.2); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True); ast(o, bc, R)
    elif i == 3:
        mars_ground(o, 5); ph = (t * .45) % 1; h = 2.4 * math.sin(ph * math.pi)
        bc = (-.2 + .3 * math.sin(t * .4), .12 + s * .93 + h, 2.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=-.3 * (h > 1)); ast(o, bc, R)
        cam = (.2 + d[0], 1.6 + d[1], -3.4); tgt = (0, 1.8, 4)
    elif i == 4:
        mars_ground(o, 6); o.append(BX((-.2, .2, 2.6), (.9, .2, .5), None, (.6, .6, .7), mat=4)); o.append(BX((-.2, .45, 2.65), (.85, .06, .45), None, (.9, .9, .95), mat=8))
        bc = (-.4, .5 + s * .93 * .85, 2.5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, stretch=.85, astro=False, squint=.9, smile=True); o += nightcap(bc, s, R)
        clock(o, (.85, 1.6, 3.2), t, .4, 1)
    elif i == 5:
        mars_ground(o, 7, 6); o.append(E((1.2, -.4, 11), (6, 2.2, 5), None, (.66, .34, .2), mat=4)); o.append(E((1.2, 1.75, 11), (1.2, .12, 1.0), None, (.4, .2, .12), mat=4))
        o.append(E((-.75, -.1, 6), (.35, .85, .35), None, (.5, .45, .45), mat=4)); o.append(E((-.75, .6, 6), (.14, .16, .14), None, (.95, .95, 1), mat=8, aux=1))
        bc = stand(.45, 2.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.25, -.3, 0); o += blob(bc, s, R, astro=True); ast(o, bc, R)
        cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, .85, 8)
        B.PROJ = {"ev": project(cam, tgt, fov, (-.75, .9, 6)), "om": project(cam, tgt, fov, (1.2, 2.2, 11))}
    else:
        mars_ground(o, 2); ph = (t * .45) % 1; h = 1.6 * math.sin(ph * math.pi)
        bc = (-.4, .12 + s * .93 + h, 2.4); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True); ast(o, bc, R)
        dp = (.5, .12 + .14 + h * .8, 2.2); Rd = face_cam(dp, cam, (0, 1, 0)); o += duck(dp, .26, Rd); o.append(helmet(dp, .26 * .9, .02))
        cam = (.2 + d[0], 1.4 + d[1], -3.2); tgt = (0, 1.3, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU", "LIVED ON MARS?")
        ttext(cr, "PACK A COAT", W / 2, 260, 110, Y, t, st[1] + .2)
    elif i == 1:
        c = int(lerp(0, -60, ease(t, .4, 2))); ttext(cr, f"AVERAGE: {c}°C", W / 2, 240, 110, CY, t, .4)
    elif i == 2:
        ttext(cr, "THIN AIR", W / 2, 230, 120, WH, t, .4); ttext(cr, "MOSTLY CO2", W / 2, 345, 110, RD, t, 1.2)
    elif i == 3:
        ttext(cr, "GRAVITY: ~1/3", W / 2, 230, 116, WH, t, .4); ttext(cr, "JUMP 3× HIGHER", W / 2, 345, 104, Y, t, 1.2)
    elif i == 4:
        ttext(cr, "1 SOL =", W / 2, 230, 120, WH, t, .4); ttext(cr, "24 HRS 40 MIN", W / 2, 345, 110, Y, t, 1.0)
    elif i == 5:
        ttext(cr, "OLYMPUS MONS", W / 2, 230, 116, Y, t, .4); ttext(cr, "~2.5× EVEREST", W / 2, 345, 110, WH, t, 1.2)
        if "ev" in B.PROJ: x, y = B.PROJ["ev"]; ttext(cr, "EVEREST", x, y - 40, 40, WH, t, 1.5)
    else:
        ttext(cr, "BIG JUMPS", W / 2, 240, 116, Y, t, .4, st[1] - .1); ttext(cr, "FREEZING NIGHTS", W / 2, 355, 100, CY, t, 1.2, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF EARTH", "STOPPED SPINNING?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
