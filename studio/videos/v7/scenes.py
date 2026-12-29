import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

DAY = ((-60, 40, -45), (1.35, 1.25, 1.12), (.14, .15, .2))
SPACEL = ((-40, 18, -30), (1.45, 1.35, 1.2), (.04, .04, .06))
GRASS = (.3, .5, .2)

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

def stego(c, s, R):
    Bc = (.5, .55, .38); o = [E(c, (1.1 * s, .6 * s, .5 * s), R, Bc), E(part(c, R, (1.15 * s, -.15 * s, 0)), (.3 * s, .18 * s, .18 * s), R, Bc)]
    for k in range(7):
        x = (-.7 + k * .23) * s; h = (.35 - abs(k - 3) * .05) * s
        o.append(E(part(c, R, (x, .55 * s + h * .5, 0)), (.12 * s, h, .03 * s), R, (.85, .45, .25)))
    for dx in (-.6, .6):
        for ez in (-.3, .3): o.append(E(part(c, R, (dx * s, -.65 * s, ez * s)), (.16 * s, .35 * s, .16 * s), R, Bc))
    chain(o, R, c, [(-(1.1 + k * .3) * s, (-.05 - k * .05) * s, 0) for k in range(4)], [(.3 - k * .05) * s for k in range(4)], Bc)
    for sp in (-.12, .12): o.append(E(part(c, R, (-2.15 * s, .05 * s, sp * s)), (.03 * s, .18 * s, .03 * s), R @ rotm(sp * 4, 0, .5), (.9, .85, .7)))
    return o

def gull(c, s, R, flap=0.):
    o = [E(c, (.45 * s, .25 * s, .22 * s), R, (.97, .97, .97)), E(part(c, R, (.42 * s, .18 * s, 0)), .17 * s, R, (.97, .97, .97)),
         E(part(c, R, (.62 * s, .16 * s, 0)), (.13 * s, .04 * s, .04 * s), R, (1, .8, .1))]
    for ez in (-1, 1):
        o.append(E(part(c, R, (.48 * s, .24 * s, ez * .13 * s)), .03 * s, R, (.02, .02, .02)))
        o.append(E(part(c, R, (0, .1 * s, ez * .45 * s)), (.3 * s, .03 * s, .4 * s), R @ rotm(ez * flap, 0, 0), (.65, .68, .72)))
        o.append(E(part(c, R, (0, -.3 * s, ez * .08 * s)), (.03 * s, .18 * s, .03 * s), R, (1, .75, .3)))
    return o

def shrew(c, s, R):
    o = [E(c, (.5 * s, .28 * s, .28 * s), R, (.45, .4, .38)), E(part(c, R, (.45 * s, .02 * s, 0)), (.2 * s, .14 * s, .14 * s), R, (.45, .4, .38))]
    o.append(E(part(c, R, (.64 * s, 0, 0)), .04 * s, R, (.9, .5, .55)))
    for ez in (-1, 1):
        o.append(E(part(c, R, (.38 * s, .2 * s, ez * .12 * s)), .07 * s, R, (.6, .5, .5)))
        o.append(E(part(c, R, (.5 * s, .08 * s, ez * .1 * s)), .03 * s, R, (.02, .02, .02)))
    o.append(E(part(c, R, (-.65 * s, -.05 * s, 0)), (.3 * s, .02 * s, .02 * s), R, (.7, .55, .55)))
    return o

def jungle(seed=1):
    o = [ground(GRASS)]; rr = np.random.default_rng(seed)
    for k in range(10):
        x, z = rr.uniform(-12, 12), rr.uniform(6, 22)
        if abs(x) < 2.5: x += 5 * np.sign(x or 1)
        h = rr.uniform(2.5, 4)
        o.append(E((x, h / 2, z), (.18, h / 2, .18), None, (.45, .32, .2)))
        for j in range(5):
            a = j * 2 * math.pi / 5; o.append(E((x + math.cos(a) * .8, h, z + math.sin(a) * .8), (.9, .12, .3), rotm(0, -a, -.35), (.2, .55, .2)))
    return o

def hat(bc, s, R):
    return [E(part(bc, R, (0, .78 * s, 0)), (.95 * s, .06 * s, .95 * s), R, (.85, .75, .5)), E(part(bc, R, (0, .92 * s, 0)), (.55 * s, .25 * s, .55 * s), R, (.85, .75, .5))]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = light[0]
    d = drift(t, .12, .35, i * 3)
    cam = (0 + d[0], 2.3 + d[1], -8); tgt = (0, 1.1, 0)
    if i == 0:
        cam = (.3 + d[0], 2.2 + d[1], -8.5); tgt = (0, 1.4, 2)
        o += jungle()
        peek = eout(t, st[1] + .4, .8)
        o += trex((lerp(6.0, 1.7, peek), 1.25, 3.5), 1.1, rotm(0, math.pi, 0), t, bite=.6 * (st[2] < t < st[2] + .6), step=t * 4 * (peek < 1))
        s = .45; bc = (-.6, s * .93, 0); look = ease(t, st[1] + 1.4, .4)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, -.7 * look, 0)
        o += blob(bc, s, R, astro=False, smile=t < st[2], squint=0); o += hat(bc, s, R); o.append(shadow(bc[0], .1, s))
        B.PROJ["rex"] = project(cam, tgt, fov, (1.7, 2.4, 3.5))
    elif i == 1:
        sky = 0; light = SPACEL; sd = light[0]
        cam = orbit_cam(lerp(15, 12, ease(t, 0, 10)), .3, .1); tgt = (0, .3, 0)
        RE = 3.0; o.append(E((0, 0, 0), RE, rotm(.41, 2.2 + t * .03, 0), (1, 1, 1), mat=1))
        hit = st[0] + 3.0; tgtp = np.array(orbit_cam(RE, .45, .15))
        if t < hit:
            u = ease(t, .4, hit - .4) ** 1.5; start = tgtp + np.array([-3.5, 4.5, -2.5])
            ap = start * (1 - u) + tgtp * u
            o.append(E(tuple(ap), .35, rotm(t, t * 2, 0), (.45, .4, .38), mat=4))
            dirn = (tgtp - start) / np.linalg.norm(tgtp - start)
            for k in range(12): o.append(E(tuple(ap - dirn * (.3 + k * .25)), .3 - k * .02, None, (1.5, .7, .2), emit=1.6 * (1 - k / 12), fade=.6))
        else:
            k = t - hit; fl = eout(t, hit, .3) * (1 - ease(t, hit + .3, 2.5))
            o.append(E(tuple(tgtp * 1.02), .15 + .7 * eout(t, hit, 1.2), None, (1.6, .8, .3), emit=2.2, fade=max(.02, fl * .8)))
            for j in range(16):
                a = j * 2 * math.pi / 16; up_ = tgtp / RE
                side = np.cross(up_, [0, 1, 0]); side /= np.linalg.norm(side); fwd = np.cross(up_, side)
                pp = tgtp + (side * math.cos(a) + fwd * math.sin(a)) * (.3 + k * .5) + up_ * .1
                o.append(E(tuple(pp), .12, None, (1.3, .6, .25), emit=1.2, fade=max(.02, .9 - k * .25)))
        B.PROJ["hit"] = project(cam, tgt, fov, tuple(tgtp))
    elif i == 2:
        cam = (.2 + d[0], 1.3 + d[1], -4.5); tgt = (0, .8, 1)
        o += jungle(3)
        o.append(E((1.0, .5, 1.6), (.7, .5, .9), None, (.5, .45, .37)))      # a giant dino foot
        for k in range(3): o.append(E((.45, .12, 1.0 + k * .45), (.15, .1, .12), None, (.85, .8, .7)))
        o += shrew((.1, .2, -.4), .6, face_cam((.1, .2, -.4), cam, (0, 1, 0)) @ rotm(0, -math.pi / 2, 0))
        s = .4; bc = (-.7, s * .93, .4); fadev = 1 - ease(t, st[1] + 4.0, 1.0)
        if fadev > .02:
            o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False, fade=fadev, squint=.5 * (t > st[1] + 3.5))
        B.PROJ["shrew"] = project(cam, tgt, fov, (.1, .2, -.4)); B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 3:
        cam = (.3 + d[0], 2.6 + d[1], -9); tgt = (0, 1.6, 4)
        o.append(ground(GRASS))
        for k in range(-3, 4): o += house((k * 2.6, .55, 7.5), 1.1, 0, lit=.2)
        # the Metro rolls through
        mx = lerp(-7, 7, clamp(t / 6))
        for car in range(3):
            cx = mx - car * 3.1; o.append(E((cx, .75, 4.6), (1.45, .55, .5), None, (1, .82, .05)))
            o.append(E((cx, .95, 4.6), (1.47, .13, .52), None, (.12, .12, .15))); o.append(E((cx, 1.32, 4.6), (1.3, .08, .42), None, (.95, .95, .95)))
        sp, head = sauropod((lerp(-6, 3, clamp(t / 12)), 2.0, 9.5), 1.3, rotm(0, 0, 0), t)
        o += sp
        # EASTER EGG: the duck, riding on its head
        o += duck(part(head, np.eye(3), (0, .35, 0)), .32, face_cam(head, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        bite_t = st[1] + 1.5
        if t > st[1] - .3:
            k = eout(t, st[1] - .3, .7)
            o += trex((lerp(4, 1.3, k), 1.3, 2.4), .9, rotm(0, math.pi, 0), t, bite=.7 * abs(math.sin((t - bite_t) * 6)) * (t > bite_t), step=t * 4 * (k < 1))
            s = .45; bc = (-.7, s * .93, .8); R = face_cam(bc, cam, (0, 1, 0))
            o += blob(bc, s, R, astro=False, squint=.7 * (t > bite_t), smile=False); o += hat(bc, s, R)
        B.PROJ["neck"] = project(cam, tgt, fov, head)
    elif i == 4:
        cam = (.3 + d[0], 2.6 + d[1], -6.5); tgt = (0, .9, 1)
        o.append(ground((.85, .76, .55)))
        o.append(E((0, -400 + .25, 430), 400, None, (.08, .32, .5), mat=8, aux=1))
        s = .45; bc = (-.5, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0))
        swoop = st[1] + .8; u = clamp((t - swoop) / 1.4)
        tray = part(bc, R, (.75 * s, -.3 * s, -.4 * s))
        o += blob(bc, s, R, astro=False, smile=t < swoop + .5, squint=.6 * (t > swoop + .6))
        if u < .45: o.append(E(tray, (.3, .05, .2), R, (.95, .95, .95)))
        for k in range(8):
            if u < .45: cp = part(tray, R, ((k % 4 - 1.5) * .1, .06, (k // 4 - .5) * .1))
            else: cp = None
            if cp: o.append(E(cp, (.035, .035, .1), rotm(k, k * 2, 0), (1, .85, .3)))
        gp = (lerp(-.6, tray[0], ease(u, 0, .45)) if u < .45 else lerp(tray[0], 1.1, ease(u, .45, .55)), lerp(2.3, tray[1] + .3, ease(u, 0, .45)) if u < .45 else lerp(tray[1] + .3, 2.8, ease(u, .45, .55)), tray[2])
        if t < swoop: gp = (-.6 + .25 * math.sin(t), 2.3 + .15 * math.sin(t * 2), tray[2])
        o += gull(gp, .9, rotm(0, 0, -.2), flap=.6 * math.sin(t * 12))
        if u >= .45: o.append(E((gp[0] + .7, gp[1] + .08, gp[2]), (.25, .04, .17), None, (.95, .95, .95)))
        B.PROJ["gull"] = project(cam, tgt, fov, gp)
    elif i == 5:
        cam = (d[0], 2.3 + d[1], -9); tgt = (0, 1.3, 1)
        o += jungle(5)
        o += stego((-1.3, .8, 3.0), .75, rotm(0, -.5, 0))
        o += trex((1.4, 1.0, 3.0), .75, rotm(0, math.pi + .5, 0), t)
        s = .4; bc = (0, s * .93, -.6); o += blob(bc, s, face_cam(bc, cam, (0, 1, 0)), astro=False); o += hat(bc, s, face_cam(bc, cam, (0, 1, 0)))
    elif i == 6:
        cam = (.4 + d[0], 2.4 + d[1], -8.5); tgt = (0, 1.4, 2)
        o.append(ground((.36, .42, .2)))
        o += house((-2.2, .55, 4.5), 1.3, .3, lit=.2)
        for k in range(14): o.append(E((-4 + k * .6, .45, 1.8), (.08, .45, .05), None, (.8, .75, .65)))   # fence
        stomp = abs(math.sin(t * 2))
        o += trex((1.4, 1.15 + .05 * stomp, 3.6), .8, rotm(0, math.pi - .5, 0), t, step=t * 3)
        for k in range(6): o.append(E((1.4 + k * .4, .02, 2.5 + .2 * math.sin(k)), (.25, .01, .18), None, (.25, .18, .1)))   # muddy footprints
        o.append(E((-.6, .35, -.2), (.8, .06, .4), rotm(0, 0, -.25), (.2, .45, .85)))
        s = .45; bc = (-.55, .7, -.2); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.2, 0, -.15)
        o += blob(bc, s, R, astro=False, shades=True); o += hat(bc, s, R)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF DINOSAURS", W / 2, 360, 92, WH, t, .6, st[1] - .2)
        ttext(cr, "NEVER DIED OUT?", W / 2, 470, 100, CY, t, .9, st[1] - .2)
        rx, ry = B.PROJ.get("rex", (W - 250, 700))
        ttext(cr, "...hiya.", clamp(rx, 220, W - 220), ry - 160, 70, WH, t, st[1] + 1.6, st[2] - .1)
        ttext(cr, "STILL KNOCKING ABOUT", W / 2, 260, 84, Y, t, st[2])
    elif i == 1:
        my = int(lerp(0, 66, ease(t, .5, 2.0)))
        ttext(cr, f"{my} MILLION YEARS AGO", W / 2, 240, 76, Y, t, .4, st[1] - .1)
        ttext(cr, "~10 KM SPACE ROCK", W / 2, 350, 80, WH, t, 1.6, st[1] - .1)
        sp = int(lerp(0, 75, ease(t, st[1] + .3, 2)))
        ttext(cr, f"~{sp}% OF SPECIES: GONE", W / 2, 240, 80, RD, t, st[1])
    elif i == 2:
        sx, sy = B.PROJ.get("shrew", (W / 2, 1000))
        label(cr, "YOUR ANCESTOR (roughly)", W / 2, 560, sx, sy - 40, t, 1.2, st[1] + 2)
        ttext(cr, "SHREW-SIZED", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        ttext(cr, "MAMMALS' TURN", W / 2, 240, 110, Y, t, st[1] + .3, st[1] + 3.9)
        ttext(cr, "NO ROCK = NO YOU?", W / 2, 240, 100, RD, t, st[1] + 4.0)
    elif i == 3:
        nx, ny = B.PROJ.get("neck", (W / 2, 400))
        ttext(cr, "3 BUSES LONG", W / 2, 240, 110, Y, t, 1.2, st[1] - .1)
        ttext(cr, "CRUNCH.", W / 2, 260, 150, RD, t, st[1] + 1.5)
        ttext(cr, "(mind your fingers)", W / 2, 380, 64, WH, t, st[1] + 2.2)
    elif i == 4:
        ttext(cr, "THE TWIST", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "BIRDS = DINOSAURS", W / 2, 240, 96, CY, t, st[1], st[1] + 4.2)
        gx, gy = B.PROJ.get("gull", (W / 2, 600))
        ttext(cr, "RADGIE.", W / 2, 260, 150, RD, t, st[1] + 4.3)
        if t > st[1] + 2.2: label(cr, "DINOSAUR", clamp(gx - 100, 260, W - 260), clamp(gy + 300, 600, 1350), gx, gy + 60, t, st[1] + 2.2)
    elif i == 5:
        a = eout(t, .4, .5)
        if a > 0:  # timeline, drawn to scale
            x0, x1, y = 90, W - 90, 330
            cr.set_source_rgba(1, 1, 1, .85 * a); cr.set_line_width(6); cr.move_to(x0, y); cr.line_to(x0 + (x1 - x0) * ease(t, .4, 1.2), y); cr.stroke()
            for name, my, col, tin in [("STEGOSAURUS", 150, (.85, .5, .3), 1.2), ("T. REX", 66, (.45, .8, .35), 2.0), ("US", 0, (1, .45, .65), 2.8)]:
                x = x0 + (x1 - x0) * (1 - my / 155); k = eout(t, tin, .4)
                if k > 0:
                    cr.set_source_rgba(*col, k); cr.arc(x, y, 16, 0, 7); cr.fill()
                    ttext(cr, name, clamp(x, 190, W - 120), y + (60 if name != "T. REX" else -60), 46, col, t, tin)
                    ttext(cr, f"{my} MYA" if my else "NOW", clamp(x, 160, W - 120), y + (110 if name != "T. REX" else -110), 40, WH, t, tin)
        ttext(cr, "160+ MILLION YEARS", W / 2, 560, 76, Y, t, st[1] + .3)
    elif i == 6:
        ttext(cr, "MAYBE.", W / 2, 240, 140, Y, t, 1.5, st[1] - .1)
        ttext(cr, "GARDEN: GEET CLARTY", W / 2, 380, 76, WH, t, 3.0, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF HUMANS", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "COULD FLY?", W / 2, 460, 110, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
