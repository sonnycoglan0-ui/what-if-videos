import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
BLUE = ((-60, 60, 30), (1.5, 1.85, 2.7), (.1, .14, .25))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.4, 4)
    if i in (0, 3, 6):
        grass(o); trees(o, 4, 12)
        if i == 6: sunball(o, (-6, 7, 40), 1.6, 6)
        else: light = BLUE; sun7(o, (-6, 7, 40), 1.6, (.55, .75, 1.6), 4)
        if i == 0: hero(o, -.3, 2.3, cam, squint=-.4, col=(.75, .55, .9))
        if i == 3:
            burn = ease(t, .5, 2.5); bc, R = hero(o, -.3, 2.3, cam, red=.8 * burn, squint=.6 * burn, smile=False); o += bottle((.7, 0, 2.4), .6, (1, .85, .3), .9)
        if i == 6: hero(o, -.4, 2.3, cam, shades=True); duck7(o, .5, 2.2, cam, shades=True)
    elif i == 1:
        sky = 0; light = SPL; sun7(o, (-1.7, 1.6, 9), .5, (1, .4, .2), 3); sun7(o, (0, 1.6, 9), .7, (1, .9, .6), 3); sun7(o, (1.8, 1.6, 9), .95, (.5, .7, 1.6), 3.5)
        bc = (-.3, .05, 2.2); floater(o, bc, cam, sc=.8); tgt = (0, 1.0, 5)
    elif i == 2:
        sky = 0; light = BLUE; sun7(o, (.5, 2.0, 12), 4.2, (.5, .7, 1.6), 3.5); bc = (-.4, .3, 2.2); floater(o, bc, cam, squint=.6, red=.3)
    elif i == 4:
        sky = 0; light = BLUE; k = 1 - .6 * ease(t, .5, st[1] + 1.5); sun7(o, (.5, 2.0, 12), 3.0 * k, (.5, .7, 1.6), 3.5 * k + .3)
        clock(o, (-1.2, 1.3, 3), t * 6, .35, 3); bc = (-.2, .2, 2.2); floater(o, bc, cam, squint=.3, smile=False)
    else:
        sky = 0; light = SPL; sun7(o, (.8, 2.0, 12), 3.0, (1.15, 1.12, 1.08), 3.2); bc = (-.4, .3, 2.2); floater(o, bc, cam, shades=True)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BLUE EVERYTHING", 96), ("GORGEOUS. DEADLY.", "SHORT LIVED."))
    if i == 1: two(cr, t, "COLOUR = HEAT", "OUR SUN: ~5,500°C", ca=CY, sb=96, tb=st[1])
    elif i == 2: two(cr, t, "BLUE STARS:", "20,000°C+", cb=CY, sb=130)
    elif i == 3: two(cr, t, "WAY MORE", "ULTRAVIOLET", cb=(.8, .6, 1))
    elif i == 4: two(cr, t, "BURNS OUT IN", "A FEW MILLION YEARS", sb=96)
    elif i == 5: two(cr, t, "THE SUN IS", "ACTUALLY WHITE", cb=WH)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
