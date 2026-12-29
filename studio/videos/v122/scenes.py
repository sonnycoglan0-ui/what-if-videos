import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def mini(o, c, r, t): o.append(E(c, r, rotm(.3, t * .15, 0), (1, 1, 1), mat=1))
def hoop(o, c):
    o.append(BX((c[0], c[1] + 1.5, c[2] + .4), (.04, 1.5, .04), None, (.5, .5, .55))); o.append(BX((c[0], c[1] + 3.0, c[2] + .35), (.45, .3, .02), None, (.95, .95, .95)))
    o.append(ring((c[0], c[1] + 2.8, c[2] + .05), .25, .85, None, (1, .4, .1), fade=1))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    pc = (0, -1.3, 4.0); pr = 1.8
    if i in (0, 1, 2, 6):
        mini(o, pc, pr, t); jump = (4 * ((t * .5) % 1) * (1 - (t * .5) % 1) * 1.6) if i == 1 else 0
        bc = (-.2, pc[1] + pr + s * .9 + jump, pc[2] - .3); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=-.3 * (i == 1))
        if i == 2:
            rr = np.random.default_rng(3)
            for k in range(40): v = rr.normal(size=3); v /= np.linalg.norm(v); ph = (rr.random() + t * .25) % 1; o.append(E(tuple(np.array(pc) + v * (pr * 1.05 + 2.5 * ph)), .04, None, (.6, .85, 1.2), emit=1.5, fade=.7 * (1 - ph) + .02))
        if i == 6: dp = (.4, pc[1] + pr + .15, pc[2] - .5); o += duck(dp, .26, face_cam(dp, cam, (0, 1, 0)))
    elif i == 3:
        rocky(o, (.4, 1.4, 8), 2.0, (.85, .85, .85), mat=17); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 4:
        core_cut(o, (.4, 1.4, 7), 1.6, t, cold=ease(t, .5, 3)); bc = (-.6, .2, 2.2); floater(o, bc, cam, sc=.8)
    else:
        sky = 3; light = DAY; o.append(BX((0, -.05, 4), (8, .05, 8), None, (.6, .4, .25), mat=8)); hoop(o, (.6, 0, 4.2))
        ph = (t * .45) % 1; bc = (lerp(-1.2, .6, ph), .54 + 2.6 * math.sin(math.pi * min(1, ph * 1.2)), lerp(2.6, 4.0, ph)); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=-.4)
        o.append(E((bc[0] + .35, bc[1] + .4, bc[2] - .1), .15, None, (1, .5, .1), mat=4)); tgt = (0, 1.8, 4)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("MOON SIZED!", 110), ("BOUNCY. AIRLESS.", "SHORT WALK ROUND."))
    if i == 1: two(cr, t, "WEAKER GRAVITY", "JUMP HIGHER", cb=CY)
    elif i == 2: two(cr, t, "THE AIR LEAKS", "INTO SPACE", cb=RD)
    elif i == 3: two(cr, t, "WHY THE MOON", "HAS NO AIR")
    elif i == 4: two(cr, t, "COOLS FASTER", "NO SHIELD", cb=CY)
    elif i == 5: two(cr, t, "YOU'D WEIGH ~1/6", "SLAM DUNKS!", sa=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
