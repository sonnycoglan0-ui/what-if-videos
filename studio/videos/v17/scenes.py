import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read())
HOME = ((-200, 300, -250), (1.5, 1.42, 1.3), (.15, .15, .18))

def phone(c, R, on=1.):
    return [BX(c, (.16, .3, .02), R, (.08, .08, .09), mat=13), BX(part(c, R, (0, 0, -.025)), (.14, .27, .005), R, (.3, .6, 1.0) if on else (.02, .02, .03), emit=1.2 * on)]
def living(o):
    o += room()[:2]; o += sofa((0, 0, 4.5))
def nana(c, R):
    o = blob(c, s, R, col=(.85, .6, .95), astro=False, smile=True)
    o.append(E(part(c, R, (0, .55 * s, .15 * s)), (.9 * s, .55 * s, .85 * s), R, (.88, .88, .92), mat=4))
    for ex in (-.37, .37): o.append(E(part(c, R, (ex * s, .22 * s, -.95 * s)), (.22 * s, .2 * s, .02 * s), R, (.8, .9, 1), fade=.3, mat=3))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = HOME; sky = 3; sd = HOME[0]
    d = drift(t, .06, .35, i * 3)
    cam = (1.8 + d[0], 1.9 + d[1], -1.6); tgt = (0, .9, 3.8)
    if i in (0, 6):
        living(o)
        bc = (-.4, .62 + s * .93, 4.3); R = face_cam(bc, (1.8, 2, -1.6), (0, 1, 0))
        on = 1.0 if (i == 0 and t < st[1] + .3) or (i == 6 and t > 1.5) else 0
        o += blob(bc, s, R, astro=False, smile=on > 0, squint=.6 * (on == 0))
        pc = part(bc, R, (.55 * s, -.1 * s, -.85 * s)); o += phone(pc, R @ rotm(-.3, 0, 0), on)
        if i == 6:
            dp = (.7, .62 + .3, 4.2); o += duck(dp, .38, face_cam(dp, (1.8, 2, -1.6), (0, 1, 0)) @ rotm(0, .4, 0))
            o += phone(part(dp, np.eye(3), (.1, .1, -.35)), rotm(-.3, -.5, 0), 1.0)
        B.FOCUS['d'] = 5.4; B.FOCUS['k'] = .45
        B.PROJ["phone"] = project(cam, tgt, fov, pc)
    elif i == 1:
        sky = 5; light = ((5, 60, -10), (1.0, 1.1, 1.1), (.12, .18, .22)); sd = (0, 1, 0)
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.6, .55, .45), mat=8))
        o.append(BX((0, .22, 4), (60, .22, .22), rotm(0, .25, 0), (.08, .08, .09), mat=13))
        for k in range(10):
            u = ((t * .6 + k / 10) % 1) * 30 - 15
            o.append(E((u * math.cos(.25), .46, 4 - u * math.sin(.25)), .16, None, (.4, 1.0, 1.4), emit=2.5))
        bc = (-.4, 1.3 + .1 * math.sin(t), .5); o += blob(bc, s, face_cam(bc, (0, 2, -6), (0, 1, 0)), astro=False)
        o.append(E(bc, s * 1.32, None, (.8, .9, 1), fade=.16, mat=3))
        cam = (.4 + d[0], 1.8 + d[1], -5.5); tgt = (0, .9, 3)
        B.FOCUS['d'] = 6; B.FOCUS['k'] = .4
    elif i == 2:
        living(o)
        bc = (.6, .12 + s * .93, 3.3); R = face_cam(bc, (1.8, 2, -1.6), (0, 1, 0)) @ rotm(.5 * ease(t, st[1], .6), 0, 0)
        o += blob(bc, s, R, astro=False, squint=.4)
        rr = np.random.default_rng(3)
        for k in range(9):
            u = t - st[1] - .4 - k * .25
            if u > 0: o.append(E((rr.uniform(-.8, .8), .7 + 1.6 * u - 2.5 * u * u if u < .9 else .05, rr.uniform(3.9, 4.4) - .6 * min(u, .9)), (.08, .015, .08), rotm(u * 5, 0, u * 3), (1, .8, .2), mat=13))
        o.append(BX((-1.6, .45, 2.4), (.18, .08, .28), None, (.15, .15, .17), mat=13)); o.append(BX((-1.6, .55, 2.34), (.12, .005, .1), None, (1, .3, .25), emit=1.2))   # card machine
        B.FOCUS['d'] = 5.0; B.FOCUS['k'] = .45
        B.PROJ["card"] = project(cam, tgt, fov, (-1.6, .6, 2.4))
    elif i == 3:
        street_set(o)
        bc = stand(-.2, 1.9); R = face_cam(bc, (.5, 1.9, -5.2), (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.5)
        wob = .3 * math.sin(t * 3)
        o.append(BX(part(bc, R, (0, -.1 * s, -1.25 * s)), (.8, .55, .01), R @ rotm(.2 * wob, wob * .5, .15 * wob), (.92, .9, .8)))
        for k in range(5): o.append(BX(part(bc, R, (-.6 + k * .3, -.1 * s, -1.27 * s)), (.005, .53, .005), R @ rotm(.2 * wob, wob * .5, .15 * wob), (.55, .45, .3)))
        cam = (.5 + d[0], 1.9 + d[1], -5.2); tgt = (0, .75, 2.0)
        B.FOCUS['d'] = 6.9; B.FOCUS['k'] = .4
    elif i == 4:
        living(o)
        o.append(BX((0, .4, 3.0), (.9, .04, .6), None, (.5, .35, .22), mat=4)); o.append(BX((0, .2, 3.0), (.06, .2, .06), None, (.45, .3, .2)))
        o.append(BX((0, .45, 3.0), (.45, .01, .45), None, (.85, .8, .65)))
        rr = np.random.default_rng(4)
        for k in range(12): o.append(BX((rr.uniform(-.35, .35), .47, 3.0 + rr.uniform(-.35, .35)), (.04, .01, .04), None, (.95, .9, .75)))
        nc = (-.7, .12 + s * .93, 3.2); o += nana(nc, face_cam(nc, (1.8, 2, -1.6), (0, 1, 0)))
        bc = (.7, .12 + s * .93, 3.0); o += blob(bc, s, face_cam(bc, (1.8, 2, -1.6), (0, 1, 0)), astro=False, squint=.5 * (t > st[1] + 1.5), smile=t < st[1] + 1.5)
        cam = (1.0 + d[0], 2.5 + d[1], -2.4); tgt = (0, .6, 3)
        B.FOCUS['d'] = 5.8; B.FOCUS['k'] = .45
        B.PROJ["nana"] = project(cam, tgt, fov, nc)
    elif i == 5:
        light = LAB; lab_set(o)
        for k, x in enumerate((-1.4, 1.4)):
            o.append(BX((x, 1.0, 3.5), (.55, 1.0, .4), None, (.75, .72, .65), mat=4))
            for j in range(12):
                on = (math.sin(t * 7 + j * 1.7 + k) > 0) and t < st[1] + 1.8
                o.append(BX((x - .4 + (j % 4) * .27, 1.4 + (j // 4) * .2, 3.09), (.04, .04, .01), None, (1.3, .4, .2) if j % 3 else (.3, 1.3, .4), emit=1.5 if on else 0))
            for j in range(2): o.append(E((x + (-.2 + .4 * j), .65, 3.08), (.16, .16, .02), rotm(0, 0, t * 3 * (t < st[1] + 1.8)), (.3, .3, .32)))
        bc = stand(0, 2.2, 0); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, squint=.7 * (t > st[1] + 1.8), smile=t < st[1] + 1.8)
        cam = (.4 + d[0], 1.8 + d[1], -4.0); tgt = (0, 1.0, 3)
        B.FOCUS['d'] = 6; B.FOCUS['k'] = .4
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        title(cr, t, st, "WHAT IF THE INTERNET", "WENT DOWN?")
        ttext(cr, "NO SIGNAL", W / 2, 260, 130, RD, t, st[1] + .4, st[2] - .1)
        ttext(cr, "FOR A WEEK", W / 2, 260, 120, Y, t, st[2])
    elif i == 1:
        ttext(cr, "~2/3 OF PEOPLE ONLINE", W / 2, 240, 80, Y, t, .5, st[1] - .1)
        ttext(cr, "UNDERSEA CABLES", W / 2, 240, 106, CY, t, st[1] + .2)
        ttext(cr, "CARRY ALMOST ALL OF IT", W / 2, 350, 68, WH, t, st[1] + 1.0)
    elif i == 2:
        cx, cy = B.PROJ.get("card", (300, 900))
        ttext(cr, "DECLINED", clamp(cx, 220, W - 220), cy - 160, 70, RD, t, .8, st[1] - .1)
        ttext(cr, "CASH ONLY", W / 2, 240, 130, Y, t, 1.8, st[1] - .1)
        ttext(cr, "SOFA HEIST", W / 2, 240, 120, Y, t, st[1] + .2)
    elif i == 3:
        ttext(cr, "PAPER MAPS", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "FOLDED BACK: 0 PEOPLE EVER", W / 2, 240, 66, Y, t, st[1] + .2)
    elif i == 4:
        ttext(cr, "PEOPLE... TALKING?", W / 2, 240, 96, Y, t, .5, st[1] - .1)
        nx, ny = B.PROJ.get("nana", (300, 900))
        bubble(cr, "TRIPLE WORD, PET", clamp(nx + 80, 300, W - 300), ny - 380, t, st[1] + 1.2)
    elif i == 5:
        ttext(cr, "1969", W / 2, 230, 150, Y, t, .4, st[1] - .1)
        ttext(cr, "TRYING TO SEND: LOGIN", W / 2, 360, 70, WH, t, 2.0, st[1] - .1)
        ttext(cr, "L", W / 2 - 60, 300, 160, CY, t, st[1] + .4); ttext(cr, "O", W / 2 + 60, 300, 160, CY, t, st[1] + 1.0)
        ttext(cr, "*CRASH*", W / 2, 470, 100, RD, t, st[1] + 1.8)
    elif i == 6:
        a = eout(t, 1.5, .3) * (1 - ease(t, st[1] - .3, .4))
        if a > 0:
            px, py = B.PROJ.get("phone", (W / 2, 900)); rr = np.random.default_rng(int(t * 6))
            for k in range(int(clamp((t - 1.5) / 2) * 14)):
                x, y = px + rr.uniform(-300, 300), py - 120 - rr.uniform(0, 600)
                cr.set_source_rgba(1, .25, .25, .9 * a); cr.arc(x, y, 28, 0, 7); cr.fill()
                ttext(cr, str(rr.integers(1, 99)), x, y + 2, 30, WH, t, 0)
        ttext(cr, "999+ MESSAGES", W / 2, 240, 100, RD, t, 2.4, st[1] - .1)
        ttext(cr, "CARNAGE.", W / 2, 360, 120, Y, t, 4.0, st[1] - .1)
        end_cards(cr, t, st[1], "WHAT IF YOU COULD", "TALK TO ANIMALS?")
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
