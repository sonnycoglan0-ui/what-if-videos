import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def phone(c, R): return [BX(c, (.09, .16, .015), R, (.1, .1, .12), mat=13), BX(part(c, R, (0, 0, -.017)), (.08, .14, .005), R, (.4, .7, 1), emit=1.2)]
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    earth(o, (2.5, -3.5, 14), 6.5, t)
    bc = (-.35, .8 + .06 * math.sin(t * 1.3), 2.2)
    if i == 0:
        R = floater(o, bc, cam, astro=False, squint=-.5 * ease(t, st[1], .3), smile=t < st[1])
    elif i == 1:
        puff_ = 1 + .06 * math.sin(t * 4) * ease(t, .5, .5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, stretch=puff_, squint=.2)
    elif i == 2:
        R = floater(o, bc, cam, astro=False, squint=-.2); o += phone(part(bc, R, (.45, .1, -.55)), R @ rotm(0, .4, .2))
    elif i == 3:
        R = floater(o, bc, cam, astro=False, smile=False)
        for k in range(14):
            ph = (t * .9 + k / 14) % 1; o.append(E(part(bc, R, (.05 * math.sin(k * 3), -.12 + .1 * math.sin(k), -.5 - 1.6 * ph)), .03 + .07 * ph, None, (1, 1, 1), fade=.5 * (1 - ph) + .02))
    elif i == 4:
        R = floater(o, bc, cam, astro=False, smile=False, squint=.5)
        for k in range(12):
            ph = (t * 1.5 + k / 12) % 1; o.append(E(part(bc, R, (.12 * math.sin(k * 2.1), -.1 + .25 * ph, -.42)), .02 + .015 * math.sin(k), None, (.8, .9, 1), mat=3, fade=.6 * (1 - ph) + .02))
    elif i == 5:
        k = ease(t, .3, 2.5); sc = (lerp(4, 1.1, k), lerp(2.5, 1.4, k), lerp(8, 4, k))
        o += ship(sc, .7, rotm(0, math.pi, 0)); R = floater(o, bc, cam, astro=t > st[1], squint=-.3 * (t > st[1]))
    else:
        R = floater(o, bc, cam); dp = (.55, .75 + .08 * math.sin(t * 1.1 + 1), 2.3); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0))); o.append(helmet(dp, .26 * .9, .02))
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("BAD IDEA. LET'S SEE.", 80), ("SHORT. COLD.", "VERY RUDE."))
    if i == 1: two(cr, t, "YOU WOULDN'T", "EXPLODE", cb=CY, sb=130)
    elif i == 2:
        tt(cr, "ABOUT", W / 2, 230, 90, WH, t, .3); n = max(0, 15 - int(max(0, t - .6) * 2.2)); tt(cr, f"{n} SECONDS", W / 2, 345, 120, RD if n < 6 else Y, t, .6)
    elif i == 3: two(cr, t, "DON'T HOLD", "YOUR BREATH", cb=RD)
    elif i == 4: two(cr, t, "YOUR SPIT", "WOULD BOIL", cb=CY)
    elif i == 5: two(cr, t, "RESCUED IN ~90s?", "LIKELY OK", sa=100)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
