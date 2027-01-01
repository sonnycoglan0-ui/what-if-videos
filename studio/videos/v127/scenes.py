import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
FUR = (.36, .26, .16)
JUNGLE = ((-200, 300, -250), (2.0, 2.0, 1.8), (.16, .2, .16))
def sloth(o, c, sz, R, t, hang=True, algae=0., face_only=False):
    R = np.eye(3) if R is None else R
    # body hangs below c (the branch grip point) when hang=True, else sits/stands around c
    bc = part(c, R, (0, -.75 * sz, 0)) if hang else c
    if not face_only:
        o.append(E(bc, (.42 * sz, .6 * sz, .38 * sz), R, FUR, mat=4))
    hc = part(bc, R, (0, .2 * sz, -.42 * sz)) if hang else part(bc, R, (0, .62 * sz, -.1 * sz))
    o.append(E(hc, .26 * sz, R, FUR, mat=4)); o.append(E(part(hc, R, (0, -.02 * sz, -.14 * sz)), (.21 * sz, .17 * sz, .14 * sz), R, (.8, .7, .55), mat=4))
    for ex in (-1, 1):
        o.append(E(part(hc, R, (ex * .09 * sz, .02 * sz, -.25 * sz)), (.07 * sz, .035 * sz, .03 * sz), R @ rotm(0, 0, -ex * .35), (.22, .15, .1)))
        o.append(E(part(hc, R, (ex * .09 * sz, .025 * sz, -.275 * sz)), .018 * sz, R, (.02, .02, .02), mat=13))
    o.append(E(part(hc, R, (0, -.06 * sz, -.27 * sz)), (.04 * sz, .025 * sz, .02 * sz), R, (.15, .1, .08)))
    o.append(E(part(hc, R, (0, -.12 * sz, -.24 * sz)), (.06 * sz, .012 * sz, .01 * sz), R, (.3, .15, .12)))
    if face_only: return bc
    sw = .08 * math.sin(t * .8)
    for ex in (-1, 1):
        if hang:
            o.append(E(part(bc, R, (ex * .28 * sz, .45 * sz, 0)), (.09 * sz, .42 * sz, .09 * sz), R @ rotm(0, 0, ex * (.25 + sw)), FUR, mat=4))
            o.append(E(part(bc, R, (ex * .24 * sz, -.45 * sz, .05 * sz)), (.09 * sz, .4 * sz, .09 * sz), R @ rotm(.4, 0, -ex * .3), FUR, mat=4))
        else:
            o.append(E(part(bc, R, (ex * .4 * sz, .2 * sz, -.1 * sz)), (.1 * sz, .4 * sz, .1 * sz), R @ rotm(.3, 0, ex * .5), FUR, mat=4))
            o.append(E(part(bc, R, (ex * .25 * sz, -.5 * sz, -.15 * sz)), (.12 * sz, .2 * sz, .2 * sz), R, FUR, mat=4))
    if algae > 0: spots(o, bc, .4 * sz, int(60 * algae), (.2, .55, .1), seed=4, sz=.3)
    return bc
def branch(o, y, z, x0=-3, x1=3): o.append(E(((x0 + x1) / 2, y, z), ((x1 - x0) / 2, .07, .07), None, (.38, .26, .16), mat=4))
def jungle(o):
    grass(o, (.22, .4, .16)); trees(o, 5, 11, seed=3, col=(.12, .34, .12)); hills(o, (.2, .36, .16))
def leaf(o, c, a, sz=.12): o.append(E(c, (sz, .012, sz * .5), rotm(0, a, .3), (.2, .55, .18), mat=4))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = JUNGLE; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.3, 4)
    SR = rotm(0, math.pi, 0)
    if i in (0, 6):
        jungle(o); branch(o, 2.5, 4.2); sloth(o, (.7, 2.45, 4.2), 1.0, rotm(0, 0, .1 * math.sin(t * .5)), t)
        if i == 0: hero(o, -.5, 2.6, cam, squint=.5)
        else:
            k = ease(t, .3, 1.0) ** 2; bc = (-.6, lerp(2.2, .12 + s * .93, k), 3.0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, math.pi * k)
            o += blob(bc, s, R, astro=False, squint=.3); duck7(o, .3, 2.3, cam)
    elif i == 1:
        jungle(o); branch(o, 2.5, 4.2); sloth(o, (.4, 2.45, 4.2), 1.1, None, t, algae=ease(t, .3, 2.5))
        o.append(BX((-1.7, .6, 6), (.5, .6, .5), None, (.5, .35, .2), mat=4)); o.append(BX((-1.7, 1.35, 6), (.6, .15, .6), rotm(0, 0, 0), (.3, .22, .15), mat=4))
        hero(o, -.7, 2.4, cam, squint=-.3)
    elif i == 2:
        jungle(o); o.append(BX((.9, 2.5, 4.5), (.18, 2.5, .18), None, (.38, .26, .16), mat=4))
        y = 3.2 - 1.4 * (t / max(st[-1] + 3, 1)); sloth(o, (.9, y, 4.15), .9, rotm(0, 0, 0), t)
        clock(o, (-1.2, 2.6, 4.5), t * 20, .35, 4); hero(o, -.5, 2.3, cam, squint=.6, smile=False)
    elif i == 3:
        sea(o, (.1, .35, .32)); trees(o, 5, 14, seed=6, col=(.12, .34, .12))
        sloth(o, (.55, .05 + .03 * math.sin(t * 1.5), 3.2), 1.4, None, t, hang=False, face_only=True)
        for k in range(6): ph = (t * .5 + k / 6) % 1; o.append(E((.7 + .1 * math.sin(k), .1 + .6 * ph, 3.3), .03 + .02 * ph, None, (.8, .95, 1), mat=3, fade=.4))
        bc = (-.5, .45 + .04 * math.sin(t * 1.2), 2.5); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=-.2)
        o.append(ring((bc[0], bc[1] - .15, bc[2]), s * 1.35, .6, rotm(0, 0, 0), (1, .3, .25), fade=1)); cam = (.2 + d[0], 1.5 + d[1], -3.0); tgt = (0, .9, 4)
    elif i == 4:
        jungle(o); rr = np.random.default_rng(3)
        for k in range(40): leaf(o, (rr.uniform(-.2, 1.6), .05 + .03 * k / 4, rr.uniform(2.6, 3.6)), rr.uniform(0, 3))
        sloth(o, (1.1, .75, 4.0), .9, rotm(0, math.pi + .3, 0) @ SR, t, hang=False)
        k = ease(t, st[1] - .5, 1.0); bc = (-.5, .12 + s * .93 * (1 - .12 * k), 2.4); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s * (1 + .15 * k), R, astro=False, stretch=1 - .15 * k, squint=.5 * k)
    elif i == 5:
        sky = 3.1; grass(o, (.5, .45, .25)); hills(o, (.45, .4, .25))
        o += [BX((.9 + a[0], a[1], 11.0 + a[2]), a[3], None, (.55, .15, .18), mat=4) for a in ((0, .6, 0, (2.2, .6, .9)), (0, 1.6, .8, (2.2, .9, .2)), (-2.1, 1, 0, (.2, 1, .9)), (2.1, 1, 0, (.2, 1, .9)))]
        sloth(o, (.9, 2.6, 10.8), 3.0, SR @ rotm(0, math.pi, 0), t, hang=False)
        fallen(o, -.5, 2.7, cam, t, st[1] + .3); tgt = (0, 1.45, 5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("MEETINGS: 1 WEEK", 90), ("SLOW. SLEEPY.", "WEIRDLY CHILLED."))
    if i == 1: two(cr, t, "ALGAE GROWS", "IN THEIR FUR", cb=(.5, 1, .4))
    elif i == 2: two(cr, t, "TOILET TRIP:", "ONCE A WEEK")
    elif i == 3: two(cr, t, "HOLDS BREATH", "UP TO 40 MIN", cb=CY)
    elif i == 4: two(cr, t, "ONE MEAL =", "WEEKS TO DIGEST")
    elif i == 5: two(cr, t, "GROUND SLOTHS", "ELEPHANT SIZED", sb=110)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
