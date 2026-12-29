import math, numpy as np
from base2 import E, BX, rotm, part, lerp
def chain(o, R, c, pts, rads, col):
    for p, r in zip(pts, rads): o.append(E(part(c, R, p), r, R, col))

def trex(c, s, R, t=0., bite=0., step=0.):
    G, D = (.38, .58, .26), (.28, .42, .18); o = [E(c, (1.0 * s, .62 * s, .52 * s), R @ rotm(0, 0, .15), G)]
    hc = part(c, R, (1.05 * s, .75 * s, 0))
    o.append(E(hc, (.55 * s, .3 * s, .32 * s), R @ rotm(0, 0, -.05), G))                                   # skull
    o.append(E(part(hc, R, (.12 * s, -.3 * s, 0)), (.45 * s, .1 * s, .26 * s), R @ rotm(0, 0, -.5 * bite), D))  # jaw
    for k in range(5): o.append(E(part(hc, R, ((.05 + k * .1) * s, -.2 * s, 0)), .035 * s, R, (.95, .93, .85)))
    for ez in (-1, 1):
        o.append(E(part(hc, R, (.05 * s, .15 * s, ez * .26 * s)), .08 * s, R, (1, .9, .3)))
        o.append(E(part(hc, R, (.08 * s, .15 * s, ez * .3 * s)), .04 * s, R, (.02, .02, .02)))
        o.append(E(part(c, R, (.55 * s, -.15 * s, ez * .3 * s)), (.18 * s, .06 * s, .06 * s), R @ rotm(0, 0, -.6), G))  # tiny arms
        sw = .35 * math.sin(step + (0 if ez > 0 else math.pi))
        o.append(E(part(c, R, (-.1 * s + sw * .3 * s, -.55 * s, ez * .3 * s)), (.25 * s, .55 * s, .2 * s), R @ rotm(0, 0, sw), D))
    chain(o, R, c, [(-(.9 + k * .35) * s, (.1 - k * .06) * s + .05 * s * math.sin(t * 2 + k), 0) for k in range(6)], [(.42 - k * .06) * s for k in range(6)], G)
    return o

def sauropod(c, s, R, t=0.):
    Bc = (.58, .52, .42); o = [E(c, (1.5 * s, .8 * s, .75 * s), R, Bc)]
    for dx in (-.9, .9):
        for ez in (-.45, .45): o.append(E(part(c, R, (dx * s, -.9 * s, ez * s)), (.22 * s, .6 * s, .22 * s), R, (.5, .45, .37)))
    sway = .15 * math.sin(t * .8)
    chain(o, R, c, [((1.2 + k * .3) * s, (.3 + k * .38) * s, sway * k * .1 * s) for k in range(10)], [(.38 - k * .022) * s for k in range(10)], Bc)
    head = part(c, R, ((1.2 + 10 * .3) * s, (.3 + 10 * .38) * s, sway * s))
    o.append(E(head, (.32 * s, .18 * s, .18 * s), R, Bc))
    for ez in (-1, 1): o.append(E(part(head, R, (.08 * s, .05 * s, ez * .16 * s)), .04 * s, R, (.02, .02, .02)))
    chain(o, R, c, [(-(1.4 + k * .35) * s, (-.05 - k * .07) * s, sway * k * .1 * s) for k in range(9)], [(.42 - k * .04) * s for k in range(9)], Bc)
    return o, head

def ant(c, s, R, t=0., walk=0.):
    K = (.09, .05, .035); o = []
    o.append(E(part(c, R, (.9 * s, .15 * s, 0)), (.42 * s, .36 * s, .34 * s), R, K, mat=13))           # head
    o.append(E(part(c, R, (.2 * s, .12 * s, 0)), (.42 * s, .2 * s, .2 * s), R, K, mat=13))              # thorax
    o.append(E(part(c, R, (-.25 * s, .1 * s, 0)), (.1 * s, .14 * s, .1 * s), R, K, mat=13))             # waist
    o.append(E(part(c, R, (-.85 * s, .2 * s, 0)), (.6 * s, .42 * s, .42 * s), R @ rotm(0, 0, -.15), K, mat=13))  # abdomen
    for ez in (-1, 1):
        o.append(E(part(c, R, (1.18 * s, .25 * s, ez * .2 * s)), .07 * s, R, (.02, .02, .02)))
        o.append(E(part(c, R, (1.25 * s, .65 * s, ez * .35 * s)), (.04 * s, .4 * s, .04 * s), R @ rotm(ez * .5, 0, -.5 + .1 * math.sin(t * 6 + ez)), K))
        for k in range(3):
            sw = .35 * math.sin(walk + k * 2.1 + (0 if ez > 0 else math.pi))
            o.append(E(part(c, R, ((.45 - k * .28) * s + sw * .15 * s, -.15 * s, ez * .45 * s)), (.04 * s, .45 * s, .04 * s), R @ rotm(ez * .9, 0, sw), K))
    return o

def cat_head(c, r, t, blink=0.):
    F = (.85, .5, .2); o = [E(c, (r, r * .85, r * .9), None, F, mat=4)]
    for ex in (-1, 1):
        o.append(E((c[0] + ex * .6 * r, c[1] + .85 * r, c[2]), (.3 * r, .45 * r, .15 * r), rotm(0, 0, ex * -.3), F, mat=4))
        o.append(E((c[0] + ex * .38 * r, c[1] + .15 * r, c[2] - .78 * r), (.18 * r, .2 * r * (1 - blink) + .01, .08 * r), None, (.55, .8, .25), emit=.15))
        o.append(E((c[0] + ex * .38 * r, c[1] + .15 * r, c[2] - .84 * r), (.05 * r, .17 * r * (1 - blink) + .01, .04 * r), None, (.02, .02, .02)))
    o.append(E((c[0], c[1] - .15 * r, c[2] - .88 * r), (.09 * r, .06 * r, .05 * r), None, (.9, .5, .55)))
    return o

def raindrop(c, r): return E(c, (r, r * 1.05, r), None, (.6, .8, 1), fade=.35, mat=3)


def frog(c, s, R):
    G = (.3, .62, .2); o = [E(c, (.6 * s, .38 * s, .5 * s), R, G, mat=13)]
    for ez in (-1, 1):
        o.append(E(part(c, R, (.35 * s, .38 * s, ez * .25 * s)), .17 * s, R, G)); o.append(E(part(c, R, (.45 * s, .45 * s, ez * .3 * s)), .07 * s, R, (.02, .02, .02)))
        o.append(E(part(c, R, (-.3 * s, -.15 * s, ez * .45 * s)), (.35 * s, .15 * s, .15 * s), R, G))
        o.append(E(part(c, R, (.35 * s, -.25 * s, ez * .3 * s)), (.1 * s, .2 * s, .1 * s), R, G))
    o.append(E(part(c, R, (.55 * s, .08 * s, 0)), (.08 * s, .03 * s, .3 * s), R, (.2, .05, .05)))
    return o
def snail(c, s, R):
    o = [E(part(c, R, (0, .45 * s, 0)), (.5 * s, .5 * s, .3 * s), R, (.6, .4, .22), mat=13), E(part(c, R, (0, .45 * s, 0)), (.3 * s, .3 * s, .32 * s), R, (.45, .28, .15))]
    o.append(E(part(c, R, (.2 * s, 0, 0)), (.75 * s, .15 * s, .2 * s), R, (.7, .65, .55)))
    for ez in (-1, 1): o.append(E(part(c, R, (.8 * s, .3 * s, ez * .08 * s)), (.03 * s, .2 * s, .03 * s), R @ rotm(ez * .2, 0, -.4), (.7, .65, .55)))
    return o
def satellite(c, s, R):
    o = [BX(c, (.35 * s, .35 * s, .5 * s), R, (.85, .7, .3), mat=13)]
    for ez in (-1, 1): o.append(BX(part(c, R, (0, 0, ez * 1.4 * s)), (.45 * s, .02 * s, .9 * s), R, (.1, .15, .35), mat=13))
    return o
def tele_booth(c, glow=1., t=0.):
    o = [E((c[0], c[1] + .05, c[2]), (.75, .05, .75), None, (.3, .3, .34), mat=13), E((c[0], c[1] + 2.6, c[2]), (.75, .05, .75), None, (.3, .3, .34), mat=13)]
    for k in range(5):
        y = .4 + k * .5 + .12 * math.sin(t * 3 + k)
        o.append(E((c[0], c[1] + y, c[2]), (.66, .02, .66), None, (.3, .8, 1.0), emit=1.2 * glow, fade=.9))
    return o
def sparkles(c, t, n=24, r=1.0, seed=3, col=(.5, .9, 1.2)):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        a = rr.uniform(0, 6.28) + t * 2; y = rr.uniform(0, 1.6) + (t * .8 + k * .1) % 1.0
        o.append(E((c[0] + r * math.cos(a) * rr.uniform(.3, 1), c[1] + y, c[2] + r * math.sin(a) * rr.uniform(.3, 1)), .035, None, col, emit=1.5))
    return o
def room(w=6, d=6, h=3.2, wall=(.78, .72, .62), floor=(.45, .32, .22)):
    return [BX((0, -.05, d / 2), (w, .05, d), None, floor, mat=4), BX((0, h / 2, d), (w, h / 2, .1), None, wall, mat=4),
            BX((-w, h / 2, d / 2), (.1, h / 2, d), None, wall, mat=4), BX((w, h / 2, d / 2), (.1, h / 2, d), None, wall, mat=4), BX((0, h, d / 2), (w, .05, d), None, (.9, .9, .9))]
def sofa(c, col=(.55, .15, .18)):
    return [BX((c[0], .3, c[2]), (1.3, .3, .5), None, col, mat=4), BX((c[0], .75, c[2] + .45), (1.3, .45, .12), None, col, mat=4),
            BX((c[0] - 1.25, .5, c[2]), (.12, .5, .5), None, col, mat=4), BX((c[0] + 1.25, .5, c[2]), (.12, .5, .5), None, col, mat=4)]
def tv(c, on=1.):
    return [BX((c[0], .35, c[2]), (.9, .35, .3), None, (.3, .22, .15), mat=4), BX((c[0], 1.15, c[2]), (.85, .48, .04), None, (.05, .05, .06), mat=13),
            BX((c[0], 1.15, c[2] + .045), (.78, .42, .01), None, (.3, .55, 1.0) if on else (.02, .02, .03), emit=1.3 * on)]
def pint_glass(c, tea=False):
    if tea: return [E(c, (.09, .09, .09), None, (.95, .95, .95), mat=13), E((c[0], c[1] + .07, c[2]), (.075, .01, .075), None, (.55, .35, .18))]
    return [E(c, (.08, .16, .08), None, (.85, .5, .12), fade=.85, mat=3), E((c[0], c[1] + .16, c[2]), (.08, .04, .08), None, (1, .97, .9))]

def dog(c, s, R, t=0., col=(.62, .42, .22)):
    o = [E(c, (.8 * s, .45 * s, .4 * s), R, col, mat=4)]
    h = part(c, R, (.8 * s, .45 * s, 0)); o.append(E(h, (.38 * s, .35 * s, .33 * s), R, col, mat=4))
    o.append(E(part(h, R, (.35 * s, -.08 * s, 0)), (.25 * s, .17 * s, .19 * s), R, tuple(np.array(col) * 1.2), mat=4))
    o.append(E(part(h, R, (.58 * s, -.02 * s, 0)), .07 * s, R, (.05, .04, .04)))
    for ez in (-1, 1):
        o.append(E(part(h, R, (.18 * s, .12 * s, ez * .2 * s)), .06 * s, R, (.03, .03, .03)))
        o.append(E(part(h, R, (-.05 * s, .1 * s, ez * .33 * s)), (.12 * s, .3 * s, .06 * s), R @ rotm(ez * .3, 0, -.3), tuple(np.array(col) * .7)))
        for dx in (-.5, .5): o.append(E(part(c, R, (dx * s, -.5 * s, ez * .22 * s)), (.1 * s, .35 * s, .1 * s), R, col))
    o.append(E(part(c, R, (-.85 * s, .25 * s, 0)), (.08 * s, .3 * s, .08 * s), R @ rotm(.6 * math.sin(t * 12), 0, .7), col))
    return o
def cat(c, s, R, col=(.9, .55, .2)):
    o = [E(c, (.75 * s, .38 * s, .35 * s), R, col, mat=4)]
    h = part(c, R, (.75 * s, .35 * s, 0)); o.append(E(h, (.33 * s, .3 * s, .32 * s), R, col, mat=4))
    for ez in (-1, 1):
        o.append(E(part(h, R, (0, .3 * s, ez * .18 * s)), (.1 * s, .16 * s, .06 * s), R @ rotm(ez * .3, 0, 0), col))
        o.append(E(part(h, R, (.27 * s, .06 * s, ez * .13 * s)), (.04 * s, .07 * s, .07 * s), R, (.45, .8, .25)))
        for dx in (-.45, .45): o.append(E(part(c, R, (dx * s, -.4 * s, ez * .2 * s)), (.08 * s, .3 * s, .08 * s), R, col))
    o.append(E(part(c, R, (-.9 * s, .4 * s, 0)), (.07 * s, .45 * s, .07 * s), R @ rotm(0, 0, .5), col))
    return o
def dolphin(c, s, R):
    G = (.55, .6, .66); o = [E(c, (1.0 * s, .3 * s, .3 * s), R, G, mat=13), E(part(c, R, (1.1 * s, -.05 * s, 0)), (.3 * s, .08 * s, .08 * s), R, G, mat=13),
                            E(part(c, R, (0, .32 * s, 0)), (.2 * s, .22 * s, .04 * s), R @ rotm(0, 0, -.4), G), E(part(c, R, (-1.05 * s, 0, 0)), (.08 * s, .06 * s, .35 * s), R, G)]
    for ez in (-1, 1): o.append(E(part(c, R, (.75 * s, .05 * s, ez * .25 * s)), .04 * s, R, (.02, .02, .02)))
    return o
def bee(c, s, R, t=0.):
    o = []
    for k in range(4): o.append(E(part(c, R, ((.3 - k * .2) * s, 0, 0)), (.13 * s, .2 * s, .2 * s), R, (1, .8, .1) if k % 2 == 0 else (.08, .06, .04)))
    o.append(E(part(c, R, (.48 * s, .02 * s, 0)), .15 * s, R, (.08, .06, .04)))
    for ez in (-1, 1): o.append(E(part(c, R, (.15 * s, .25 * s, ez * .22 * s)), (.22 * s, .02 * s, .12 * s), R @ rotm(ez * (.4 + .6 * math.sin(t * 40)), 0, 0), (.9, .95, 1), fade=.45))
    return o
def flower(c, h, col):
    o = [E((c[0], h / 2, c[2]), (.025, h / 2, .025), None, (.2, .5, .15))]
    for k in range(6):
        a = k * math.pi / 3; o.append(E((c[0] + .1 * math.cos(a), h, c[2] + .1 * math.sin(a)), (.09, .03, .09), None, col))
    o.append(E((c[0], h + .02, c[2]), .06, None, (1, .85, .2)))
    return o
def elephant(c, s, R, t=0.):
    G = (.48, .46, .45); o = [E(c, (1.2 * s, .85 * s, .75 * s), R, G, mat=4)]
    h = part(c, R, (1.15 * s, .35 * s, 0)); o.append(E(h, (.5 * s, .5 * s, .45 * s), R, G, mat=4))
    for ez in (-1, 1):
        o.append(E(part(h, R, (-.15 * s, .05 * s, ez * .55 * s)), (.15 * s, .55 * s, .45 * s), R @ rotm(ez * .2, 0, 0), (.52, .48, .47), mat=4))
        o.append(E(part(h, R, (.32 * s, .12 * s, ez * .25 * s)), .05 * s, R, (.03, .03, .03)))
        for dx in (-.7, .7): o.append(E(part(c, R, (dx * s, -.95 * s, ez * .45 * s)), (.22 * s, .6 * s, .22 * s), R, G))
    for k in range(7): o.append(E(part(h, R, ((.45 + .05 * k) * s, (-.15 - .14 * k) * s, .03 * math.sin(t + k) * s)), (.12 - .008 * k) * s, R, G))
    return o

def cow(c, s, R, chew=0.):
    W_ = (.95, .95, .93); K = (.1, .1, .1)
    o = [E(part(c, R, (0, 0, 0)), (.9 * s, .5 * s, .45 * s), R, W_)]
    for p_ in ((.2, .25, .3), (-.4, .1, -.38), (-.1, .3, -.2)): o.append(E(part(c, R, (p_[0] * s, p_[1] * s, p_[2] * s)), (.28 * s, .22 * s, .2 * s), R, K))
    hc = part(c, R, (1.0 * s, .2 * s - .05 * chew * s, 0)); o.append(E(hc, (.32 * s, .28 * s, .26 * s), R, W_))
    o.append(E(part(c, R, (1.25 * s, .1 * s, 0)), (.14 * s, .15 * s, .2 * s), R, (1, .7, .7)))
    for ez in (-1, 1):
        o.append(E(part(c, R, (1.12 * s, .32 * s, ez * .14 * s)), .05 * s, R, K))
        o.append(E(part(c, R, (.95 * s, .48 * s, ez * .22 * s)), (.04 * s, .12 * s, .04 * s), R, (.9, .85, .7)))
    for lx in (-.6, .6):
        for lz in (-.25, .25): o.append(BX(part(c, R, (lx * s, -.65 * s, lz * s)), (.08 * s, .3 * s, .08 * s), R, W_))
    return o

def deer(c, s_, R, t):
    BR = (.55, .38, .22); o = [E(c, (.6 * s_, .3 * s_, .25 * s_), R, BR)]
    nk = part(c, R, (.55 * s_, .4 * s_, 0)); o.append(E(nk, (.1 * s_, .3 * s_, .1 * s_), R @ rotm(0, 0, -.4), BR))
    hd = part(c, R, (.72 * s_, .7 * s_, 0)); o.append(E(hd, (.2 * s_, .12 * s_, .11 * s_), R, BR)); o.append(E(part(hd, R, (.2 * s_, -.02 * s_, 0)), .04 * s_, R, (.05, .05, .05)))
    for ez in (-1, 1):
        o.append(BX(part(hd, R, (-.05 * s_, .25 * s_, ez * .08 * s_)), (.015 * s_, .18 * s_, .015 * s_), R @ rotm(ez * .3, 0, -.2), (.4, .3, .2)))
        o.append(BX(part(hd, R, (.02 * s_, .35 * s_, ez * .15 * s_)), (.1 * s_, .015 * s_, .015 * s_), R @ rotm(ez * .3, 0, .4), (.4, .3, .2)))
        for x in (-.4, .4): o.append(BX(part(c, R, (x * s_, -.45 * s_, ez * .14 * s_)), (.03 * s_, .3 * s_, .03 * s_), R, BR))
    o.append(E(part(c, R, (-.62 * s_, .12 * s_, 0)), (.08 * s_, .1 * s_, .06 * s_), R, (.95, .95, .92)))
    return o
