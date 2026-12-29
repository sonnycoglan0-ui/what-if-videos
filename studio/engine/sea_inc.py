SEA = ((0, 400, 0), (.9, 1.2, 1.3), (.1, .22, .3))
GREY = (.5, .56, .62)

def shark(c, s_, R, t):
    sw = .15 * math.sin(t * 3); R2 = R @ rotm(0, sw, 0)
    o = [E(c, (1.0 * s_, .26 * s_, .26 * s_), R, (.38, .43, .5), mat=13), E(part(c, R, (.9 * s_, -.04 * s_, 0)), (.32 * s_, .13 * s_, .17 * s_), R, (.38, .43, .5), mat=13)]
    for k in range(4): o.append(BX(part(c, R, ((.62 - k * .05) * s_, -.02 * s_, .2 * s_)), (.005 * s_, .08 * s_, .03 * s_), R, (.15, .17, .2)))
    o.append(BX(part(c, R, (.95 * s_, -.13 * s_, 0)), (.14 * s_, .006 * s_, .12 * s_), R, (.95, .95, .95)))
    o.append(E(part(c, R, (0, -.12 * s_, 0)), (.85 * s_, .14 * s_, .22 * s_), R, (.92, .93, .95), mat=13))
    o.append(E(part(c, R, (.05 * s_, .38 * s_, 0)), (.22 * s_, .26 * s_, .03 * s_), R @ rotm(0, 0, -.5), GREY, mat=13))
    tc = part(c, R, (-1.05 * s_, 0, 0)); o.append(E(tc, (.12 * s_, .38 * s_, .03 * s_), R2 @ rotm(0, 0, .5), GREY, mat=13))
    for ez in (-1, 1):
        o.append(E(part(c, R, (.35 * s_, -.18 * s_, ez * .3 * s_)), (.25 * s_, .03 * s_, .14 * s_), R @ rotm(ez * .4, 0, .3), GREY, mat=13))
        o.append(E(part(c, R, (.95 * s_, .05 * s_, ez * .14 * s_)), .035 * s_, R, (.02, .02, .02)))
    return o
def fish(c, s_, R, col=(1, .55, .15)):
    return [E(c, (.3 * s_, .14 * s_, .08 * s_), R, col, mat=13), E(part(c, R, (-.33 * s_, 0, 0)), (.1 * s_, .12 * s_, .02 * s_), R, col)]
def school(o, t, n, ctr, rad, seed=2, sc=.5, col=(1, .55, .15)):
    rr = np.random.default_rng(seed)
    for k in range(n):
        a = t * rr.uniform(.4, .8) + rr.uniform(0, 6.28); r = rad * rr.uniform(.5, 1.1)
        c = (ctr[0] + r * math.cos(a), ctr[1] + rr.uniform(-.6, .6) + .1 * math.sin(t + k), ctr[2] + r * math.sin(a) * .5)
        o += fish(c, sc, rotm(0, -a - math.pi / 2, 0), col)
def seabed(o):
    o.append(BX((0, -2.5, 0), (3000, .5, 3000), None, (.75, .7, .55), mat=8))
def reef(o, t, health=1., seed=3):
    rr = np.random.default_rng(seed); cols = [(1, .4, .5), (.95, .6, .2), (.6, .4, 1), (.3, .85, .7), (1, .85, .3)]
    for k in range(22):
        x, z = rr.uniform(-3, 3), rr.uniform(2.5, 7); h = rr.uniform(.2, .6)
        c = tuple(np.array(cols[k % 5]) * health + (1 - health) * np.array((.8, .8, .78)))
        o.append(E((x, -2.0 + h, z), (rr.uniform(.15, .4), h, rr.uniform(.15, .4)), None, c, mat=13))
def seagrass(o, t, amt=1., seed=5):
    rr = np.random.default_rng(seed)
    for k in range(int(60 * amt)):
        x, z = rr.uniform(-3, 3), rr.uniform(1.5, 6); h = rr.uniform(.3, .6)
        o.append(E((x + .05 * math.sin(t * 2 + k), -2.0 + h, z), (.025, h, .025), rotm(0, 0, .15 * math.sin(t * 1.5 + k)), (.25, .6, .2)))

