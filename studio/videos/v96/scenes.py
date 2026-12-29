import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def heart(o, c, sz, beat=1., col=(1, .15, .25)):
    for k in (-1, 1): o.append(E((c[0] + .28 * sz * k, c[1] + .25 * sz, c[2]), .38 * sz * beat, None, col, emit=.8, mat=13))
    o.append(BX((c[0], c[1] - .05 * sz, c[2]), (.4 * sz * beat, .4 * sz * beat, .25 * sz), rotm(0, 0, .785), col, emit=.8, mat=13))
def shirt(o, c, col=(.2, .5, .85)):
    o.append(BX(c, (.45, .5, .05), None, col, mat=4))
    for k in range(4):
        side = -1 if k % 2 == 0 else 1; row = k // 2; o.append(BX((c[0] + side * .65, c[1] + .3 - .45 * row, c[2]), (.25, .1, .05), rotm(0, 0, side * (.4 if row == 0 else -.2)), col, mat=4))
def hand_bones(o, c, sz):
    W_ = (.95, .93, .85)
    for f in range(5):
        a = -.6 + .3 * f; base = (c[0] + .3 * sz * math.sin(a), c[1] + .3 * sz * math.cos(a), c[2])
        for j in range(3 if f else 2): o.append(E((base[0] + (j + .5) * .22 * sz * math.sin(a), base[1] + (j + .5) * .22 * sz * math.cos(a), c[2]), (.05 * sz, .1 * sz, .05 * sz), rotm(0, 0, -a), W_, mat=13))
    for k in range(8): o.append(E((c[0] + (k % 4 - 1.5) * .1 * sz, c[1] + (k // 4) * .1 * sz, c[2]), .05 * sz, None, W_, mat=13))
    for k in range(5): o.append(E((c[0] + (k - 2) * .1 * sz, c[1] - .25 * sz, c[2]), (.04 * sz, .12 * sz, .04 * sz), None, W_, mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    grass(o); trees(o, 4, 12)
    if i in (0, 6):
        bc, R = hero(o, -.2, 2.3, cam); arms4(o, bc, R, t)
        if i == 0: chips(o, (.9, .9, 2.2), gravy=True)
        else: duck7(o, .5, 2.1, cam, y0=.4)
    elif i == 1:
        o += frog((-1.3, .2, 3.4), .45, rotm(0, 2.6, 0)); o += lizard((-.3, .25, 3.6), .5, rotm(0, 2.8, 0), t); o += dog((.9, .5, 3.6), .6, rotm(0, 2.8, 0), t)
        cam = (.2 + d[0], 1.1 + d[1], -1.6); tgt = (0, .5, 3.5)
    elif i == 2:
        bc, R = hero(o, -.3, 2.3, cam, squint=.3); arms4(o, bc, R, t, wave=.5); heart(o, part(bc, R, (0, .1, -.55)), .18, 1 + .15 * abs(math.sin(t * 5)))
        stream(o, t, part(bc, R, (0, .1, -.5)), part(bc, R, (-.7, .15, -.2)), n=10, col=(1, .2, .3), r=.025, sp=1, spread=.03)
        stream(o, t, part(bc, R, (0, .1, -.5)), part(bc, R, (.7, -.2, -.2)), n=10, col=(1, .2, .3), r=.025, sp=1, spread=.03, seed=5)
    elif i == 3:
        bc, R = hero(o, -.2, 2.3, cam, squint=.6, smile=False); arms4(o, bc, R, t * 2.5, wave=1.5)
        for k in range(8): a = t * 4 + k * .8; o.append(E(part(bc, R, (.4 * math.cos(a), .75 + .08 * math.sin(a * 2), .4 * math.sin(a))), .035, None, (1, .9, .3), emit=4))
    elif i == 4:
        o.append(BX((0, 2.2, 4), (2.5, .008, .008), None, (.9, .9, .9))); shirt(o, (-.2, 1.6, 4), (.2, .5, .85))
        for k in range(4): o.append(E((1.0 + .25 * k, 1.85, 4), (.1, .16, .04), None, (.9, .2, .25)))
        hero(o, -.9, 2.4, cam, squint=.3)
    else:
        sky = 0; light = LAB; lab_set(o); hand_bones(o, (.2, 1.3, 3.5), 2.0); hero(o, -.9, 2.4, cam, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("2 FOR CHIPS, 2 FOR GRAVY", 76), ("GREAT AT HUGS.", "RUBBISH AT JUMPERS."))
    if i == 1: two(cr, t, "LAND ANIMALS:", "4 LIMBS", tb=.9)
    elif i == 2: two(cr, t, "MORE ARMS =", "MORE PUMPING", cb=RD)
    elif i == 3: two(cr, t, "EXTRA BRAIN", "WIRING NEEDED", cb=CY)
    elif i == 4: two(cr, t, "4 SLEEVES.", "DOUBLE GLOVES.")
    elif i == 5: two(cr, t, "OVER 1/4 OF YOUR", "BONES: HANDS", sa=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
