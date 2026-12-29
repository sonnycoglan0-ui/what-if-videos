import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
IO = (.92, .78, .3)
def io_ground(o, dy=0.): o.append(BX((0, -.5 + dy, 0), (3000, .5, 3000), None, IO, mat=8)); [o.append(E((x, dy + .01, z), (r, .02, r * .7), None, (.7, .3, .1) if k % 2 else (.3, .25, .2))) for k, (x, z, r) in enumerate(((-3, 9, 1.2), (2.5, 12, 1.6), (-5, 16, 2), (4, 6, .8)))]
def plume(o, c, h, t, n=50, seed=1):
    rr = np.random.default_rng(seed)
    for k in range(n):
        ph = (rr.random() + t * .25) % 1; a = rr.uniform(0, 6.3); v = rr.uniform(.2, 1)
        x = c[0] + math.cos(a) * v * h * .6 * ph; z = c[2] + math.sin(a) * v * h * .3 * ph; y = c[1] + h * (4 * ph * (1 - ph)) * (1 - .3 * v)
        o.append(E((x, y, z), .06 * h ** .5 * (1 + ph), None, (.95, .85, .6), emit=.6, fade=.6 * (1 - ph) + .05))
def io_ball(o, c, r, t, sq=0.):
    R = rotm(.2, t * .1, 0); o.append(E(c, (r * (1 + sq), r * (1 - sq), r * (1 + sq)), R, IO, mat=4)); spots(o, c, r * (1 - sq * .5), 14, (.55, .2, .08), seed=2, sz=.12); spots(o, c, r, 8, (.2, .15, .12), seed=7, sz=.09)
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPL; sky = 0
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.5, 4)
    if i in (0, 3, 5, 6):
        dy = .35 * math.sin(t * 1.2) if i == 5 else 0; io_ground(o, dy); o.append(E((3, 7, 45), 16, rotm(.2, 1, 0), (1, 1, 1), mat=18))
        if i != 5: plume(o, (-2.5, 0, 14), 6 if i == 3 else 4, t)
        if i == 3: o += satellite((1.8, 4.2, 10), .6, rotm(0, t * .2, 0)); tgt = (0, 2.4, 6)
        bc = (-.35, .54 + dy, 2.3); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=True, squint=.3 * (i == 5)); o.append(helmet(bc, s))
        if i == 6: duck7(o, .5, 2.2, cam, helm=True)
    elif i == 1:
        io_ball(o, (-1.3, 1.6, 9), 1.45, t); rocky(o, (1.6, 1.6, 9), 1.45, (.85, .85, .85), mat=17)
        bc = (-.4, .1, 2.2); floater(o, bc, cam, sc=.8)
    elif i == 2:
        o.append(E((5, 2, 30), 14, rotm(.2, 1, 0), (1, 1, 1), mat=18)); io_ball(o, (-.4, 1.8, 9), 1.6, t, .12 * math.sin(t * 2.5))
        bc = (-.5, .1, 2.2); floater(o, bc, cam, sc=.8, squint=.4)
    else:
        io_ball(o, (-1.2, 1.8, 8), 1.4, t); pz = pizza((1.5, 1.8, 7), 2.6); o += [E(tuple(x[0:3]), tuple(x[3:6]), rotm(-1.2, 0, 0), tuple(x[15:18])) for x in pz]
        bc = (-.2, .1, 2.2); floater(o, bc, cam, sc=.8, squint=.5)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("THE MOST VOLCANIC", 90), ("VOLCANIC. STINKY.", "CRACKING VIEW."))
    if i == 1: two(cr, t, "~ MOON SIZED", "100s OF VOLCANOES", sb=100, cb=(1, .6, .3), tb=st[1])
    elif i == 2: two(cr, t, "SQUEEZED BY", "JUPITER'S GRAVITY", sb=96)
    elif i == 3: two(cr, t, "PLUMES 100s", "OF KM HIGH")
    elif i == 4: two(cr, t, "LOOKS LIKE PIZZA", "SMELLS LIKE EGGS", ca=Y, cb=(.8, 1, .4))
    elif i == 5: two(cr, t, "THE GROUND MOVES", "UP TO 100 M", sa=96)
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
