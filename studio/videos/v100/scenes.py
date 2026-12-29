import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def compass(o, c, a):
    o.append(E(c, (.5, .5, .05), None, (.95, .95, .92), mat=13)); o.append(ring(c, .52, .9, rotm(1.57, 0, 0), (.7, .55, .25), fade=1))
    for k in (0, 1): o.append(E(part(c, rotm(0, 0, a + k * math.pi), (0, .2, -.06)), (.04, .2, .02), rotm(0, 0, a + k * math.pi), (.9, .15, .15) if k == 0 else (.2, .2, .25), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    ec = (.4, 1.4, 8)
    if i == 0:
        earth(o, ec, 1.8, t); field_lines(o, ec, 1.8, t); bc = (-.5, .3 + .06 * math.sin(t), 2.2); floater(o, bc, cam, squint=-.4 * (t > st[1]))
        if t > st[1]: party_hat(o, bc, face_cam(bc, cam, (0, 1, 0)))
    elif i == 1:
        core_cut(o, ec, 1.8, t); field_lines(o, ec, 1.8, t, 4); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        earth(o, ec, 1.6, t); field_lines(o, ec, 1.6, t, 5)
        rr = np.random.default_rng(3)
        for k in range(40):
            ph = (rr.random() + t * .35) % 1; y = rr.uniform(-2.5, 2.5); x = -7 + 9 * ph; dy = 0
            if x > ec[0] - 4.3: dy = (1 if y >= 0 else -1) * min(3, (x - ec[0] + 4.3)) * .8
            o.append(E((x, ec[1] + y + dy, ec[2] - 1), .04, None, (1, .75, .3), emit=3))
        bc = (-.7, -.1, 2.2); floater(o, bc, cam, sc=.75)
    elif i == 3:
        mc = (.4, 1.3, 8); o.append(E(mc, 1.6, rotm(.3, t * .05, 0), (1, 1, 1), mat=5)); o.append(E(mc, 1.75, None, (.9, .6, .4), fade=.15 * (1 - ease(t, .5, 3))))
        stream(o, t, (-6, 1.3, 8), (mc[0] + 5, 1.6, 8), n=40, col=(1, .75, .3), r=.04, sp=.5, spread=.8)
        bc = (-.6, -.05, 2.2); floater(o, bc, cam, sc=.8, smile=False)
    elif i == 4:
        sky = 3; light = DAY; grass(o); hills(o); compass(o, (.5, 1.3, 2.8), t * 4)
        for k in range(4): a = t * 1.2 + k * 1.57; o += gull((math.cos(a) * 2.5, 3 + .3 * math.sin(a * 2), 7 + math.sin(a) * 2), .5, rotm(0, -a, 0), math.sin(t * 8 + k) * .5)
        hero(o, -.7, 2.4, cam, squint=.4); cam = (.2 + d[0], 1.3 + d[1], -2.6)
    elif i == 5:
        earth(o, ec, 1.8, t); f = ease(t, .8, 2.5); field_lines(o, ec, 1.8, t, 4, lerp((.4, .8, 1.3), (1, .5, .8), f), R=rotm(0, 0, math.pi * f))
        bc = (-.6, .25, 2.2); floater(o, bc, cam, sc=.8, squint=.3)
    else:
        sky = 4; light = NIGHT; snowy(o); aurora(o, t, 1 - .6 * ease(t, .5, st[1] - .5)); trees(o, 4, 12, col=(.1, .2, .12))
        hero(o, -.4, 2.3, cam); duck7(o, .5, 2.2, cam); tgt = (0, 1.2, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("HOLD ON TO YOUR COMPASS", 80), ("NO NORTHERN LIGHTS.", "LOST BIRDS."))
    if i == 1: two(cr, t, "SWIRLING IRON", "MAKES THE FIELD", cb=(1, .6, .3))
    elif i == 2: two(cr, t, "A FORCE FIELD", "VS THE SOLAR WIND", sb=96, cb=CY)
    elif i == 3: two(cr, t, "MARS LOST ITS FIELD", "+ MOST OF ITS AIR", sa=90, sb=96, cb=RD)
    elif i == 4: two(cr, t, "COMPASSES FAIL", "BIRDS GET LOST")
    elif i == 5: two(cr, t, "THE POLES HAVE", "FLIPPED BEFORE", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
