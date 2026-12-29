import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
CER = (.42, .4, .38)
def cground(o, spots_=True):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, CER, mat=17))
    if spots_: [o.append(E((x, .01, z), (r, .02, r * .6), None, (1, 1, 1), emit=.8)) for x, z, r in ((2.5, 12, 1.4), (3.4, 13, .6), (-4, 18, .9))]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.3, 4)
    if i in (0, 2, 4, 6):
        cground(o); sunball(o, (-8, 5, 60), .5, 8)
        if i == 0: hero(o, -.35, 2.3, cam, astro=True, squint=-.2)
        if i == 2:
            o += house_t(.8, 8.5); ph = (t * .35) % 1; bc = (lerp(-1.8, 3.2, ph), .54 + 5.5 * 4 * ph * (1 - ph), 7.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -2 * ph)
            o += blob(bc, s, R, astro=True, squint=-.4); o.append(helmet(bc, s)); cam = (.2 + d[0], 2.0 + d[1], -4.0); tgt = (.5, 2.4, 7)
        if i == 4:
            o.append(E((.6, .02, 4.0), (1.2, .03, .8), None, (1, 1, 1), emit=1.5)); chips(o, (-.1, .03, 2.9)); hero(o, -.7, 2.4, cam, astro=True, squint=-.3)
        if i == 6: ph = abs(math.sin(t * 1.5)); bc, R = hero(o, -.4, 2.3, cam, astro=True, y0=.12 + .6 * ph); duck7(o, .5, 2.2, cam, helm=True, y0=.12 + .6 * abs(math.sin(t * 1.5 + 1)))
    elif i == 1:
        rr = np.random.default_rng(2)
        for k in range(45): a = rr.uniform(0, 6.3) + t * .05; r = rr.uniform(4, 9); o.append(E((r * math.cos(a), rr.uniform(-.4, .4) + 1, 9 + r * math.sin(a) * .4), rr.uniform(.05, .2), rotm(k, k, 0), (.5, .48, .45), mat=4))
        rocky(o, (.3, 1.3, 7), 1.3, CER, mat=4); spots(o, (.3, 1.3, 7), 1.3, 3, (1, 1, 1), seed=4, sz=.1, emit=1.2)
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 3:
        cground(o, False); a = t * .8; sunball(o, (-25 * math.cos(a), 25 * math.sin(a) - 4, 60), .5, 8)
        if math.sin(a) < 0: light = ((-1, 100, 30), (.3, .3, .35), (.03, .03, .04))
        clock(o, (.8, 1.4, 3), t * 6, .35, 2); hero(o, -.5, 2.3, cam, astro=True, squint=.4)
    else:
        rc = (.3, 1.3, 7); o.append(E(rc, 1.6, rotm(.3, t * .1, 0), CER, mat=4, fade=.3)); o.append(E(rc, 1.25, None, (.3, .45, .6), fade=.6)); o.append(E(rc, .9, None, (.45, .38, .3), mat=4))
        bc = (-.6, .1, 2.2); floater(o, bc, cam, sc=.8, squint=-.3)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BIGGEST IN THE BELT", 90), ("TINY. SALTY.", "VERY BOUNCY."))
    if i == 1: two(cr, t, "A DWARF PLANET", "~940 KM ACROSS", tb=st[1])
    elif i == 2: two(cr, t, "GRAVITY: ~3%", "JUMP A HOUSE!", cb=CY)
    elif i == 3: two(cr, t, "A DAY:", "~9 HOURS")
    elif i == 4: two(cr, t, "BRIGHT SPOTS", "= SALT", cb=WH)
    elif i == 5: two(cr, t, "HIDDEN SALTY", "MUDDY WATER?", cb=CY)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
