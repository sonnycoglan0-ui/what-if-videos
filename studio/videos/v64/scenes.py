import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
exec(open("../../engine/kit6.py").read())
POLAR = ((-200, 120, -250), (1.8, 1.8, 1.9), (.28, .32, .4))

def icefield(o, seed=1):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.05, .15, .22), mat=16))
    o.append(BX((0, .02, 4), (5, .12, 7), rotm(0, .05, 0), (.93, .95, 1), mat=8, aux=1))
    rr = np.random.default_rng(seed)
    for k in range(7): x, z = rr.uniform(-12, 12), rr.uniform(14, 40); o.append(BX((x, .02, z), (rr.uniform(1, 4), .12, rr.uniform(1, 3)), rotm(0, rr.uniform(0, 3), 0), (.9, .93, 1), mat=8, aux=1))
def bear(c, s_, R, t):
    W_ = (.95, .93, .86); o = [E(c, (.9 * s_, .5 * s_, .45 * s_), R, W_, mat=4)]
    h = part(c, R, (.9 * s_, .25 * s_, 0)); o.append(E(h, (.32 * s_, .26 * s_, .25 * s_), R, W_, mat=4)); o.append(E(part(h, R, (.28 * s_, -.05 * s_, 0)), (.14 * s_, .1 * s_, .12 * s_), R, W_, mat=4))
    o.append(E(part(h, R, (.4 * s_, -.02 * s_, 0)), .04 * s_, R, (.05, .05, .05)))
    for ez in (-1, 1):
        o.append(E(part(h, R, (-.02 * s_, .25 * s_, ez * .16 * s_)), .07 * s_, R, W_)); o.append(E(part(h, R, (.18 * s_, .1 * s_, ez * .11 * s_)), .035 * s_, R, (.05, .05, .05)))
        for dx in (-.55, .55): o.append(E(part(c, R, (dx * s_, -.45 * s_, ez * .25 * s_)), (.16 * s_, .35 * s_, .16 * s_), R, W_, mat=4))
    return o
def penguin(c, s_, R):
    o = [E(c, (.3 * s_, .5 * s_, .28 * s_), R, (.08, .08, .1), mat=13), E(part(c, R, (0, -.05 * s_, -.12 * s_)), (.22 * s_, .4 * s_, .2 * s_), R, (.95, .95, .95), mat=13)]
    o.append(E(part(c, R, (0, .42 * s_, -.2 * s_)), (.05 * s_, .04 * s_, .1 * s_), R, (1, .6, .1)))
    for k in (-1, 1): o.append(E(part(c, R, (k * .12 * s_, .5 * s_, -.18 * s_)), .04 * s_, R, (0, 0, 0)))
    return o
def signpost(o, c):
    o.append(BX((c[0], .9, c[2]), (.04, .9, .04), None, (.45, .3, .18), mat=4))
    for k, (ry, y) in enumerate(((0, 1.5), (math.pi / 2, 1.3), (.8, 1.1), (-.8, .9))):
        o.append(BX((c[0], y, c[2]), (.45, .07, .015), rotm(0, ry, 0), (.92, .9, .8), mat=4))

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = POLAR; sky = 3.1
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.3 + d[1], -2.8); tgt = (0, .9, 4)
    if i in (0, 6):
        icefield(o); snowfall(o, t, 25)
        bc = stand(-.3, 2.2, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        if i == 6: dp = stand(.55, 2.3, .26); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 1:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.05, .15, .22), mat=16)); bob = .03 * math.sin(t * 1.5)
        o.append(BX((0, .02 + bob, 4.5), (2.4, .15, 2.0), rotm(0, .1, 0), (.93, .95, 1), mat=8, aux=1))
        o.append(BX((.7, .55 + bob, 5.2), (.5, .4, .4), None, (.6, .25, .2), mat=4)); o.append(BX((.7, 1.05 + bob, 5.2), (.6, .1, .5), rotm(0, 0, .15), (.3, .3, .32), mat=4))
        bc = stand(-.5, 3.4, .17 + bob); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False)
        cam = (.2 + d[0], 2.2 + d[1], -2.0); tgt = (0, .4, 5)
    elif i == 2:
        sky = 4; light = NIGHT; icefield(o, 2); clock(o, (.75, 1.8, 3.2), t * 2, .42)
        bc = stand(-.35, 2.2, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.6); o += nightcap(bc, s, face_cam(bc, cam, (0, 1, 0)))
    elif i == 3:
        icefield(o, 3); signpost(o, (.6, 0, 3.2))
        bc = stand(-.5, 2.2, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .5 * math.sin(t * 1.5), 0), astro=False)
        for k, (ry, y) in enumerate(((0, 1.5), (math.pi / 2, 1.3), (.8, 1.1), (-.8, .9))): B.PROJ[f"s{k}"] = project(cam, tgt, fov, (.6 + .3 * math.cos(ry), y, 3.2 - .3 * math.sin(ry)))
    elif i == 4:
        icefield(o, 4); sw = ease(t, .4, 3)
        o += bear((lerp(3.0, 1.0, sw), lerp(-.25, .55, ease(t, 2.4, 1.0)), 4.5), 1.0, rotm(0, math.pi + .3, 0), t)
        bc = stand(-.5, 2.2, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=-.4 * ease(t, 2.5, .3))
    else:
        icefield(o, 5)
        for k, x in enumerate((.1, .6, 1.1)): pc = (x, .14 + .5 * .7, 3.6 + .2 * (k % 2)); o += penguin(pc, .7, face_cam(pc, cam, (0, 1, 0)))
        bc = stand(-.55, 2.2, .14); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.3)
        B.PROJ = {"p": project(cam, tgt, fov, (.6, .6, 3.6))}
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF YOU LIVED", "AT THE NORTH POLE?")
        ttext(cr, "TOP OF THE WORLD", W / 2, 260, 96, CY, t, st[1] + .2)
    elif i == 1:
        ttext(cr, "NO LAND", W / 2, 230, 120, WH, t, .4); ttext(cr, "JUST FLOATING ICE", W / 2, 345, 92, CY, t, 1.0)
    elif i == 2:
        ttext(cr, "WINTER: NO SUNRISE", W / 2, 230, 88, CY, t, .4); ttext(cr, "SUMMER: NO SUNSET", W / 2, 345, 88, Y, t, st[1] + .1)
    elif i == 3:
        ttext(cr, "EVERY WAY", W / 2, 230, 120, WH, t, .4); ttext(cr, "IS SOUTH", W / 2, 345, 120, Y, t, 1.0)
        for k in range(4):
            if f"s{k}" in B.PROJ: x, y = B.PROJ[f"s{k}"]; ttext(cr, "SOUTH", x, y + 12, 34, (.15, .1, .05), t, .8 + .2 * k)
    elif i == 4:
        ttext(cr, "POLAR BEARS:", W / 2, 230, 110, WH, t, .4); ttext(cr, "SHUT THE DOOR", W / 2, 345, 104, RD, t, 2.6)
    elif i == 5:
        ttext(cr, "PENGUINS?", W / 2, 230, 120, WH, t, .4); ttext(cr, "WRONG POLE", W / 2, 345, 116, RD, t, 1.4)
        if "p" in B.PROJ and t > 1.6:
            x, y = B.PROJ["p"]; cr.set_source_rgba(1, .2, .2, .9); cr.set_line_width(22)
            cr.move_to(x - 230, y - 160); cr.line_to(x + 230, y + 160); cr.move_to(x + 230, y - 160); cr.line_to(x - 230, y + 160); cr.stroke()
    else:
        ttext(cr, "FREEZING", W / 2, 240, 116, CY, t, .4, st[1] - .1); ttext(cr, "AND FLOATY", W / 2, 355, 116, WH, t, 1.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF THE MOON", "WAS CLOSER?")
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
