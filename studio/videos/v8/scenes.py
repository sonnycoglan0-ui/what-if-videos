import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *

SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))

def stand(x, z, s): return (x, .12 + s * .93, z)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUN
    d = drift(t, .06, .35, i * 3)
    if i == 0:
        s = .45; lift = 4.2 * ease(t, 5.8, 2.6); bc = stand(-.4, 2.2, s); bc = (bc[0] + .4 * ease(t, 6.5, 2.5), bc[1] + lift, bc[2] - .8 * ease(t, 6, 2.5))
        cam = (.4 + d[0], 1.5 + d[1] + lift * .45, -7.5); tgt = (-.2, 1.7 + lift * .7, 2)
        o.append(ground((.28, .42, .18))); o += street(); o += car((4.6, 0, .1), 0, (.55, .06, .08))
        o += tree_r((-5.5, 0, 1.6), .9, seed=1)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.1 * math.sin(t * 7) * (t > 4.6), 0, 0)
        flap = math.sin(t * 10) if t > 4.6 else -.6
        o += blob(bc, s, R, astro=False); o += wings(bc, s, R, flap); o += goggles(bc, s, R) if t > 3.0 else []
        B.FOCUS['d'] = 11.5 + lift * .2; B.FOCUS['k'] = .8
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        s = .45; cam = (-1.4 + d[0], 2.2 + d[1], -16); tgt = (-1.4, 2.4, 2); fov = 40
        o.append(ground((.28, .42, .18))); o += street(); o += car((2.2, 0, .1), 0, (.2, .3, .55))
        door_x = -6.6 + 2 * 2.2 - 2.2 * .22
        turn = ease(t, st[1] + .6, .6); walk = ease(t, st[1] + 1.0, 1.2) * .55; bonk = st[1] + 2.2
        fall = eout(t, bonk, .45) if t > bonk else 0
        bc = stand(door_x + .1, 2.15 + walk - .5 * fall, s); bc = (bc[0], bc[1] - .2 * fall, bc[2])
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-1.4 * fall, math.pi * turn * (1 - fall), 0)
        span = 3.0 * eout(t, 1.0, 1.2) + .3
        o += blob(bc, s, R, astro=False, squint=.7 * (t > bonk)); o += goggles(bc, s, R)
        o += wings(bc, s, R, -.15 + .08 * math.sin(t * 3) - .5 * fall, span=span)
        tipL = part(bc, R, (-(.55 + .45 * 1.5 + 6 * .08 * 1.5 + 1.75) * s * span, .3 * s, .3 * s)); tipR = part(bc, R, ((.55 + .45 * 1.5 + 6 * .08 * 1.5 + 1.75) * s * span, .3 * s, .3 * s))
        B.PROJ["tipL"] = project(cam, tgt, fov, tipL); B.PROJ["tipR"] = project(cam, tgt, fov, tipR); B.PROJ["blob"] = project(cam, tgt, fov, bc)
        B.FOCUS['d'] = 15.5; B.FOCUS['k'] = .5
    elif i == 2:
        light = ((-1.5, 3.4, -1.5), (1.5, 1.42, 1.3), (.13, .13, .15)); sky = 3
        cam = (.9 + d[0], 1.55 + d[1], -4.6); tgt = (0, 1.05, 1.0); fov = 40
        o.append(BX((0, -.05, 2), (7, .05, 6), None, (.1, .1, .11), mat=4))
        o.append(BX((0, 2, 5.5), (7, 2.2, .2), None, (.72, .72, .7), mat=4)); o.append(BX((-4.5, 2, 2), (.2, 2.2, 6), None, (.68, .68, .66), mat=4))
        o.append(BX((4.5, 2, 2), (.2, 2.2, 6), None, (.68, .68, .66), mat=4)); o.append(BX((0, 4.2, 2), (7, .1, 6), None, (.85, .85, .85)))
        for lx in (-2, 0, 2): o.append(BX((lx, 4.08, 1.5), (.7, .03, .15), None, (1.0, .97, .9), emit=.9))
        o.append(BX((0, 1.5, 5.28), (3.2, 1.1, .02), None, (.14, .15, .17), mat=13))              # mirror
        for k in range(6):                                                                     # dumbbell rack
            x = -3.2 + k * .5; o.append(BX((x, .55, 4.6), (.03, .03, .22), None, (.5, .5, .52), mat=13))
            for dz in (-.2, .2): o.append(E((x, .55, 4.6 + dz), (.09, .09, .06), None, (.08, .08, .09)))
        o.append(BX((-3.0, .3, 4.6), (1.6, .05, .3), None, (.2, .2, .22)))
        o.append(BX((2.0, .45, 2.2), (.25, .08, .9), None, (.15, .15, .17))); o.append(BX((2.0, .2, 2.2), (.08, .2, .6), None, (.3, .3, .32)))  # bench
        s = .45; bc = stand(-.2, 1.0, s); bc = (bc[0], bc[1] - .12, bc[2])
        R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=.3 * (t > st[1]))
        g = eout(t, st[1] - .3, .6)
        for k, side in enumerate((-1, 1)):   # flexing arms
            pump = 1 + .15 * max(0, math.sin(t * 5 + k * math.pi)) * (t > st[1] + .5); m = (.6 + .7 * g) * pump
            sh = part(bc, R, (side * .9 * s, -.05 * s, 0))
            o.append(E(part(sh, R, (side * .45 * s, 0, 0)), (.5 * s, .2 * s, .2 * s), R, (1, .42, .6)))
            o.append(E(part(sh, R, (side * .9 * s, .45 * s, 0)), (.18 * s, .5 * s, .18 * s), R, (1, .42, .6)))
            o.append(E(part(sh, R, (side * .45 * s, .2 * s, -.02 * s)), (.28 * s * m, .26 * s * m, .24 * s * m), R, (.98, .4, .58)))
            o.append(E(part(sh, R, (side * .9 * s, 1.0 * s, 0)), .2 * s, R, (1, .42, .6)))
            o.append(E(part(bc, R, (side * .3 * s, -.45 * s, -.7 * s)), (.3 * s * (.6 + .4 * g), .22 * s * (.6 + .4 * g), .15 * s), R, (.95, .38, .55)))
        # EASTER EGG: the duck, spotting from the bench with a tiny dumbbell
        dp = (2.0, .82, 2.2); Rd = face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .4, 0); o += duck(dp, .32, Rd)
        lift_ = .08 * max(0, math.sin(t * 3))
        o.append(BX(part(dp, Rd, (.25, .1 + lift_, -.1)), (.015, .015, .12), Rd, (.5, .5, .52))); o += [E(part(dp, Rd, (.25, .1 + lift_, -.1 + dz)), .045, None, (.08, .08, .09)) for dz in (-.12, .12)]
        B.FOCUS['d'] = 5.6; B.FOCUS['k'] = 1.2
        B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["duck"] = project(cam, tgt, fov, dp)
    elif i == 3:
        sky = 3.2; light = ((-200, 260, 120), (2.0, 1.9, 1.75), (.08, .11, .2)); sd = light[0]
        dive = ease(t, st[1] + .8, 2.0)
        s = .45; bc = (0, 1.6 - 9 * dive, 0)
        cam = (.6 + d[0], 2.6 + d[1] - 6 * dive, -6.5); tgt = (0, 1.5 - 8 * dive, 2)
        rr = np.random.default_rng(3)
        for k in range(46):
            x, z = rr.uniform(-60, 60), rr.uniform(-10, 160); r = rr.uniform(5, 14)
            o.append(E((x, -4.5 - r * .25 + rr.uniform(-.5, .5), z), (r, r * .45, r * .8), None, (.85, .86, .9), mat=15))
        shiver = .02 * math.sin(t * 50)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(.4 * dive, 0, shiver * 3)
        o += blob((bc[0] + shiver, bc[1], bc[2]), s, R, astro=False, col=lerp((1, .42, .6), (.72, .78, 1), ease(t, 1, 4)), squint=.4, smile=False)
        o += wings(bc, s, R, math.sin(t * 8) * .6); o += goggles(bc, s, R)
        for k in range(4): o.append(E(part(bc, R, ((-.45 + k * .3) * s, .05 * s, -.92 * s)), (.035 * s, .16 * s, .035 * s), R, (.85, .95, 1), fade=.75, mat=3))  # icicles off the goggles
        ap = (lerp(-14, 14, t / 10.2), 8.5, 45); o += airliner(ap, 1.6, np.eye(3))
        o.append(BX((ap[0] - 22, 8.6, 45), (18, .08, .08), None, (1, 1, 1), fade=.5, emit=.3))   # contrail
        B.FOCUS['d'] = 6.6; B.FOCUS['k'] = .35
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 4:
        o.append(ground((.3, .45, .2), 2.0))
        for zc in (-3.8, 3.8): o.append(BX((0, .03, zc), (400, .03, 3.4), None, ASPH, mat=8))
        o.append(BX((0, .06, 0), (400, .06, .35), None, (.3, .42, .22)))
        for zc in (-3.8, 3.8):
            for k in range(-40, 41): o.append(BX((k * 6.0, .065, zc), (1.4, .01, .06), None, (.9, .9, .85)))
        rr = np.random.default_rng(8); cols = [(.75, .76, .78), (.1, .1, .12), (.55, .05, .06), (.12, .2, .45), (.9, .9, .92), (.3, .32, .3)]
        bx = lerp(-10, 26, t / 9.3)
        for k in range(46):
            lane = k % 2; x = -30 + (k // 2) * 5.8 + rr.uniform(-.6, .6) + .15 * t; zc = 2.15 + lane * 3.3
            if abs(x - bx) < 30: o += car((x, 0, zc), 0, cols[k % 6])
        for k in range(10): o += tree_r((rr.uniform(-30, 40), 0, rr.choice([-12, -16, 14, 18]) + rr.uniform(-2, 2)), 1.2, seed=k)
        s = .45; peck = st[1] + 1.2; spin = 2 * math.pi * eout(t, peck + .5, .9) if t > peck + .5 else 0
        bc = (bx, 7 + .25 * math.sin(t * 2), 1.5)
        cam = (bx - 4.0 + d[0], 9.6 + d[1], -5.5); tgt = (bx + .8, 4.0, 2.2); fov = 44
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, spin)
        o += blob(bc, s, R, astro=False, squint=.7 * (peck + .4 < t < peck + 2)); o += wings(bc, s, R, math.sin(t * 9)); o += goggles(bc, s, R)
        if t > peck - 1.6:
            u = clamp((t - (peck - 1.6)) / 3.2); gp = (bc[0] + lerp(5, -6, u), bc[1] + .9 - .7 * math.sin(u * math.pi), bc[2] + lerp(1, -1, u))
            o += gull(gp, .9, rotm(0, math.pi, -.15), flap=.7 * math.sin(t * 14)); B.PROJ["gull"] = project(cam, tgt, fov, gp)
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .45
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        o.append(BX((0, -.5, 0), (3000, .5, 3000), None, (.01, .07, .13), mat=16))
        o += island(0, 172)
        crash = st[1] + 1.6
        z = lerp(0, 157, ease(t, 0, crash + .4) * .3 + t / META[5]["dur"] * .7)
        dip = ease(t, crash, 1.4)
        pc = (0, 3.0 - 3.2 * dip, z); Rp = rotm(0, -math.pi / 2, 0) @ rotm(0, 0, -.5 * dip)
        if dip < .98: o += pedal_plane(pc, .9, Rp, t * 14)
        pilot = part(pc, Rp, (-.85 * .9, -.55 * .9, 0)); o += blob(pilot, .28, face_cam(pilot, (pc[0] - 8, pc[1], pc[2]), (0, 1, 0)), col=(.45, .9, .55), astro=False, squint=.6 * (t > crash))
        if t > crash + 1.0:
            k = t - crash - 1.0; sp = (0, 0, z + 1)
            for j in range(22):
                a = j * 2.4; v = (math.cos(a) * (.6 + .3 * (j % 3)), 2.8 + .8 * (j % 4), math.sin(a) * .6)
                yy = v[1] * k - 4.9 * k * k
                if yy > -.2: o.append(E((sp[0] + v[0] * k, yy, sp[2] + v[2] * k), .14 + .05 * (j % 3), None, (1, 1, 1), fade=max(.05, .8 - k * .4)))
        cam = (-1.6 + d[0], 5.0 + d[1] - 1.5 * dip, z - 10); tgt = (0, .3 - 1.0 * dip, z + 12); fov = 42
        B.FOCUS['d'] = 10.5; B.FOCUS['k'] = .3
    elif i == 6:
        sky = 3.3; SUNS = (40, 24, 420); light = (SUNS, (1.7, 1.1, .7), (.1, .09, .14)); sd = SUNS
        o.append(ground((.26, .36, .16), 2.0)); o += river(60, 26, (.04, .09, .12))
        o += arch_bridge(60, 34, 15); o += town(-35, 40, 26, 2, 22); o += town(38, 82, 22, 5, 22)
        u = t / 10
        bc = (lerp(-2, 2, u), 16 + .5 * math.sin(t * 1.5), lerp(10, 40, u)); s = .45
        cam = (bc[0] - 1.2 + d[0], bc[1] + 1.6 + d[1], bc[2] - 9.5); tgt = (bc[0] + .5, bc[1] - 3, bc[2] + 30); fov = 44
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, math.pi, 0)
        o += blob(bc, s, R, astro=False); o += wings(bc, s, R, math.sin(t * 7)); o += scarf(bc, s, R, t)
        dp = (bc[0] + 1.3, bc[1] - .2 + .2 * math.sin(t * 3), bc[2] + .4); Rd = rotm(0, -math.pi / 2, 0); o += duck(dp, .4, Rd)
        for side in (-1, 1): o.append(E((dp[0] + .05, dp[1] + .18, dp[2] + side * .35), (.22, .03, .2), rotm(side * .6 * math.sin(t * 16), 0, 0), (1, .82, .12)))
        B.FOCUS['d'] = 7.8; B.FOCUS['k'] = .45
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def dimline(cr, a, b, label_, t, tin, tout=None):
    k = eout(t, tin, .5) * (1 - (ease(t, tout, .3) if tout else 0))
    if k <= 0: return
    cr.set_source_rgba(1, 1, 1, .95 * k); cr.set_line_width(5)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 90
    cr.move_to(mx - (mx - a[0]) * k, my); cr.line_to(mx + (b[0] - mx) * k, my); cr.stroke()
    for x in (mx - (mx - a[0]) * k, mx + (b[0] - mx) * k): cr.move_to(x, my - 22); cr.line_to(x, my + 22); cr.stroke()
    ttext(cr, label_, mx, my - 60, 70, Y, t, tin, tout)

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF HUMANS", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "COULD FLY?", W / 2, 480, 120, CY, t, .9, st[1] - .2)
        ttext(cr, "AIRPORT QUEUE: 0", W / 2, 260, 96, Y, t, st[1] + 1.6, st[2] - .1)
        ttext(cr, "LIFT OFF", W / 2, 260, 120, Y, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "WINGSPAN", W / 2, 240, 120, Y, t, .5, st[1] - .1)
        a, b = B.PROJ.get("tipL", (100, 900)), B.PROJ.get("tipR", (W - 100, 900))
        dimline(cr, (max(a[0], 40), a[1]), (min(b[0], W - 40), b[1]), "6-7 M", t, 2.0, st[1] + 1.0)
        ttext(cr, "LONGER THAN YOUR CAR", W / 2, 370, 76, WH, t, 3.5, st[1] - .1)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "BONK.", bx + 150, by - 260, 110, RD, t, st[1] + 2.2, rot=.12)
    elif i == 2:
        ttext(cr, "FLIGHT MUSCLES", W / 2, 240, 100, Y, t, .5, st[1] - .1)
        ttext(cr, "UP TO ~1/3 OF A BIRD'S MUSCLE", W / 2, 350, 60, WH, t, 1.6, st[1] - .1)
        ttext(cr, "CHEST: 2x BODYBUILDER", W / 2, 240, 84, Y, t, st[1] + .2)
        ttext(cr, "NEVER SKIP CHEST DAY", W / 2, 350, 70, RD, t, st[1] + 3.6)
    elif i == 3:
        tv = round(lerp(0, -55, ease(t, 2.0, 3.0)))
        ttext(cr, f"{tv}°C", W / 2, 260, 170, CY, t, 1.6, st[1] + .6)
        ttext(cr, "AIR: TOO THIN", W / 2, 400, 86, WH, t, 4.6, st[1] + .6)
        ttext(cr, "KEEP IT LOW", W / 2, 260, 120, Y, t, st[1] + .8)
    elif i == 4:
        ttext(cr, "THE A1:", W / 2, 230, 96, WH, t, .4, st[1] - .1)
        ttext(cr, "NOT MOVING", W / 2, 340, 110, RD, t, .9, st[1] - .1)
        ttext(cr, "AS THE CROW FLIES", W / 2, 460, 72, Y, t, 3.0, st[1] - .1)
        gx, gy = B.PROJ.get("gull", (W / 2, 600))
        ttext(cr, "OI.", W / 2, 260, 150, RD, t, st[1] + 1.4)
    elif i == 5:
        ttext(cr, "1988", W / 2, 230, 150, Y, t, .4, st[1] - .1)
        km = int(lerp(0, 115, ease(t, 3.2, 2.5)))
        ttext(cr, f"{km} KM BY PEDAL POWER", W / 2, 370, 70, WH, t, 3.2, st[1] - .1)
        ttext(cr, "CRETE -> SANTORINI", W / 2, 460, 62, CY, t, 5.0, st[1] - .1)
        ttext(cr, "7 M SHORT", W / 2, 260, 150, RD, t, st[1] + 2.4)
        ttext(cr, "(re-enacted by blobs)", W / 2, 1230, 50, WH, t, 1.0, st[1] - .1)
    elif i == 6:
        ttext(cr, "COULD WE FLY?", W / 2, 240, 110, WH, t, .4, st[1] - .1)
        ttext(cr, "NOT WITHOUT KIT", W / 2, 360, 90, RD, t, 2.4, st[1] - .1)
        ttext(cr, "CANNY VIEW THOUGH", W / 2, 460, 80, Y, t, 4.4, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF YOU LIVED", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "ON THE MOON?", W / 2, 460, 110, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
