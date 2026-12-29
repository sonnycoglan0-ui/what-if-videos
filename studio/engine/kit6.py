SPL = ((-300, 150, -250), (2.3, 2.2, 2.0), (.03, .03, .04))
MARS = ((-200, 160, -250), (1.6, 1.25, 1.0), (.3, .2, .15))
COLD = ((-100, 200, -200), (1.7, 1.8, 2.0), (.25, .3, .38))
NIGHT = ((-100, 300, -200), (.45, .5, .65), (.08, .09, .14))

def mars_ground(o, seed=2, n=14):
    o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.72, .38, .22), mat=6))
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-8, 8), rr.uniform(3, 24); r = rr.uniform(.15, .7)
        if abs(x) < 1.6 and z < 5: continue
        o.append(E((x, r * .15, z), (r, r * .45, r * .8), rotm(0, rr.uniform(0, 3), 0), (.55, .3, .2), mat=4))
def thermo(o, c, f):
    o.append(BX((c[0], c[1] + .6, c[2]), (.07, .6, .03), None, (.95, .95, .97), mat=13))
    o.append(E((c[0], c[1], c[2] - .02), .1, None, (.3, .5, 1), mat=13)); o.append(BX((c[0], c[1] + .1 + .5 * f / 2, c[2] - .03), (.03, .5 * f / 2 + .02, .01), None, (.3, .5, 1)))
def rover(o, c, t, s_=1.):
    o.append(BX((c[0], c[1] + .35 * s_, c[2]), (.5 * s_, .12 * s_, .35 * s_), None, (.9, .9, .92), mat=13))
    for i in (-1, 0, 1):
        for k in (-1, 1): o.append(E((c[0] + .4 * i * s_, c[1] + .13 * s_, c[2] + .4 * k * s_), (.13 * s_, .13 * s_, .07 * s_), rotm(0, 0, t * 3), (.2, .2, .22), mat=13))
    o.append(BX((c[0] + .3 * s_, c[1] + .65 * s_, c[2]), (.03 * s_, .2 * s_, .03 * s_), None, (.8, .8, .8)))
    o.append(BX((c[0] + .3 * s_, c[1] + .88 * s_, c[2] - .02), (.1 * s_, .06 * s_, .05 * s_), None, (.3, .3, .35), mat=13))
    o.append(E((c[0] - .2 * s_, c[1] + .62 * s_, c[2]), (.22 * s_, .02 * s_, .22 * s_), None, (.85, .85, .9), mat=13))
def ast(o, bc, R, sc=1.):
    o.append(helmet(bc, s * sc))
def clock(o, c, t, r=.45, spin=1.):
    o.append(E(c, (r, r, .04), None, (.97, .97, .95), mat=13)); o.append(E((c[0], c[1], c[2] + .02), (r * 1.08, r * 1.08, .03), None, (.85, .2, .25), mat=13))
    for k in range(12): a = k / 12 * 2 * math.pi; o.append(E((c[0] + .82 * r * math.sin(a), c[1] + .82 * r * math.cos(a), c[2] - .045), .025, None, (.1, .1, .1)))
    for L_, w, sp in ((.55, .025, 1), (.8, .015, 12)):
        a = t * sp * spin; o.append(BX((c[0] + .5 * L_ * r * math.sin(a), c[1] + .5 * L_ * r * math.cos(a), c[2] - .05), (w, .5 * L_ * r, .01), rotm(0, 0, -a), (.1, .1, .1)))
def stars_bg(o, n=0): pass
def sunball(o, c=(-6, 7, 40), r=1.6, e=6): o.append(E(c, r, None, (1, .95, .8), emit=e))
def snowfall(o, t, n=40, seed=3):
    rr = np.random.default_rng(seed)
    for k in range(n):
        x, z = rr.uniform(-4, 4), rr.uniform(0, 7); y = 4 - ((rr.random() + t * .1) % 1) * 4.2
        o.append(E((x + .2 * math.sin(t + k), y, z), .03, None, (.95, .95, 1)))
def earth(o, c=(.3, .1, 7), r=2.3, t=0, R=None):
    o.append(E(c, r, R if R is not None else rotm(.5, -1.0 + t * .05, 0), (1, 1, 1), mat=1))
