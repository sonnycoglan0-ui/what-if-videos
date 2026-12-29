import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def tank(o, c, t, mode=0, k=0.):
    w, h, dd = 1.6, 1.1, .5; o.append(BX((c[0], c[1] + h, c[2] + dd), (w + .05, h + .05, .03), None, (.25, .3, .35), mat=4))
    o.append(BX((c[0], c[1] + h * .95, c[2]), (w - .03, h * .93, dd - .03), None, (.1, .35, .7), fade=.5))
    o.append(BX((c[0], c[1] + .05, c[2]), (w - .03, .05, dd - .03), None, (.5, .42, .3), mat=8))
    if mode == 0: o.append(BX((c[0], c[1] + 1.95, c[2]), (w - .04, .1, dd - .04), None, (.95, .98, 1), mat=4, fade=.95))
    else:
        hh = .1 + 1.6 * k; o.append(BX((c[0], c[1] + .1 + hh / 2, c[2]), (w - .04, hh / 2, dd - .04), None, (.95, .98, 1), mat=4, fade=.95))
    for j in range(3):
        fy = c[1] + .5 + .35 * j; fx = c[0] + math.sin(t * .8 + j * 2) * 1.0
        if mode == 1 and fy < c[1] + .1 + 1.6 * k: o += fish7((fx, fy, c[2] - .1), .5, rotm(0, 0, 0), (.6, .6, .7))
        else: o += fish7((fx, fy, c[2] - .1), .5, rotm(0, math.pi * (math.cos(t * .8 + j * 2) < 0), 0))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = WARM; sky = 3
    d = drift(t, .05, .35, i * 3)
    cam = (.1 + d[0], 1.95 + d[1], -1.9); tgt = (0, 1.15, 2.6)
    if i in (0, 1, 6):
        kitchen(o, wall=(.75, .82, .9)); sunk = i == 6
        gc = (.45, .95, 2.4); o.append(E((gc[0], gc[1] + .36, gc[2]), (.27, .36, .27), None, (1, .55, .1), mat=13)); o.append(E((gc[0], gc[1] + .4, gc[2]), (.3, .42, .3), None, (.9, .95, 1), fade=.12))
        for k in range(2): o.append(BX((gc[0] + (k - .5) * .16, gc[1] + (.12 if sunk else .68) + .02 * math.sin(t * 2 + k), gc[2] - .05), (.09,) * 3, rotm(k, k * .7, .2), (.92, .97, 1), mat=3, fade=.95))
        hero(o, -.4, 2.3, cam, y0=.95, squint=.4 * sunk)
        if i == 6: duck7(o, 1.1, 2.2, cam, y0=.95)
    else:
        sky = 3.1; light = COLD; o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.45, .5, .55), mat=8)); trees(o, 4, 12, col=(.2, .3, .25))
        if i == 2: tank(o, (0, 0, 4), t, 0)
        elif i == 3: tank(o, (0, 0, 4), t, 1, ease(t, .5, st[1] + 1) * .45)
        elif i == 4: tank(o, (0, 0, 4), t, 1, .45 + .5 * ease(t, .3, 3))
        else:
            tank(o, (0, 0, 4), t, 0); thermo(o, (1.2, .3, 3.3), .5)
        bc, R = hero(o, -1.4 if i != 5 else -1.3, 2.5, cam, squint=.4 * (i == 4), smile=i != 4)
        sky = 3.1; cam = (.2 + d[0], 1.5 + d[1], -3.6); tgt = (-.2, 1.0, 4)
    B.FOCUS['d'] = 3.6; B.FOCUS['k'] = .25
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("WEIRD DRINKS", 100), ("FROZEN LAKES.", "VERY SAD FISH."))
    if i == 1: two(cr, t, "ICE IS LIGHTER", "SO IT FLOATS", cb=CY)
    elif i == 2: two(cr, t, "ICE = A LID", "WATER STAYS LIQUID", sb=96)
    elif i == 3: two(cr, t, "SINKING ICE:", "FREEZES FROM BELOW", sb=96, cb=CY)
    elif i == 4: two(cr, t, "LAKES COULD", "FREEZE SOLID", cb=RD)
    elif i == 5: two(cr, t, "WATER IS HEAVIEST", "AT ~4°C", sa=96, sb=130)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
