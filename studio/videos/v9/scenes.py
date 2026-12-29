import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base2 as B
from base2 import *
from props import *

SUN = (-400, 260, -150)
MOONL = (SUN, (2.6, 2.5, 2.35), (.025, .027, .035))
REG = (.5, .49, .47)
EARTHP = (55, 42, 160)

def regolith(): return BX((0, -.5, 0), (3000, .5, 3000), None, REG, mat=17)
def earth_up(t, r=7.0): return E(EARTHP, r, rotm(.41, 1.8 + t * .02, 0), (1, 1, 1), mat=1)
def suit(bc, s, R, col=(1, .42, .6), **kw):
    o = blob(bc, s, R, astro=False, col=col, **kw)
    o.append(E(bc, s * 1.32, None, (.8, .9, 1), fade=.16, mat=3))                       # visor bubble
    o.append(E(part(bc, R, (0, -.15 * s, .95 * s)), (.55 * s, .6 * s, .3 * s), R, (.88, .88, .9), mat=13))   # backpack
    o.append(E(part(bc, R, (0, -1.0 * s, 0)), (.9 * s, .12 * s, .9 * s), R, (.9, .9, .92)))  # suit collar ring
    return o
def boulders(seed=3, n=14, spread=18):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        x, z = rr.uniform(-spread, spread), rr.uniform(3, 30); s = rr.uniform(.2, 1.1)
        if abs(x) < 3 and z < 8: continue
        o.append(E((x, s * .25, z), (s, s * .6, s * .8), rotm(0, rr.uniform(0, 3), 0), (.42, .41, .4), mat=4))
    return o
def lander(c, s=1.):
    G, F = (.85, .65, .2), (.8, .8, .82)
    o = [BX((c[0], c[1] + 1.2 * s, c[2]), (.9 * s, .55 * s, .9 * s), rotm(0, .785, 0), G, mat=13),
         BX((c[0], c[1] + 2.0 * s, c[2]), (.6 * s, .4 * s, .6 * s), None, F, mat=13)]
    for a in range(4):
        ang = a * math.pi / 2 + .785; dx, dz = math.cos(ang), math.sin(ang)
        o.append(BX((c[0] + dx * 1.0 * s, c[1] + .5 * s, c[2] + dz * 1.0 * s), (.05 * s, .55 * s, .05 * s), rotm(0, 0, 0), F))
        o.append(E((c[0] + dx * 1.35 * s, c[1] + .05 * s, c[2] + dz * 1.35 * s), (.22 * s, .05 * s, .22 * s), None, F))
    return o
def dome_base(c, s=1.):
    o = [E((c[0], c[1], c[2]), (3.2 * s, 2.4 * s, 3.2 * s), None, (.92, .92, .94), mat=13)]
    for k in range(6):
        a = k * math.pi / 3; o.append(E((c[0] + 3.1 * s * math.cos(a) * .7, c[1] + 1.3 * s, c[2] + 3.1 * s * math.sin(a) * .7 - .1), (.35 * s, .25 * s, .1 * s), rotm(0, -a, 0), (1.0, .8, .45), emit=.8))
    o.append(BX((c[0] - 4.5 * s, .7 * s, c[2]), (1.6 * s, .7 * s, .7 * s), None, (.85, .85, .88), mat=13))   # airlock tunnel
    return o
def hoop(c):
    return [BX((c[0], 1.8, c[2]), (.06, 1.8, .06), None, (.3, .3, .32)), BX((c[0], 3.55, c[2] - .1), (.6, .4, .03), None, (.95, .95, .95)),
            E((c[0], 3.25, c[2] - .45), (.32, .03, .32), None, (1, .4, .1)), E((c[0], 3.0, c[2] - .45), (.26, .25, .26), None, (1, 1, 1), fade=.25)]

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = MOONL; sky = 0; sd = SUN
    d = drift(t, .06, .35, i * 3)
    if i == 0:
        light = ((60, 120, -300), (2.4, 2.3, 2.15), (.02, .02, .03)); sd = light[0]
        u = ease(t, .3, 11.0)
        EP, MP = np.array([-14, -3, 20]), np.array([12, 3, 30])
        o.append(E(tuple(EP), 6.0, rotm(.41, t * .1, 0), (1, 1, 1), mat=1))
        o.append(E(tuple(MP), 1.65, rotm(0, t * .05, 0), (.62, .6, .58), mat=4))
        p0, p1 = EP + np.array([5, 4.2, -2.5]), MP + np.array([-2.6, .8, -1.6])
        rp = p0 * (1 - u) + p1 * u + np.array([0, 1.8 * math.sin(u * math.pi), 0])
        dirn = (p1 - p0) / np.linalg.norm(p1 - p0)
        o += ship(tuple(rp), .8, align_y(dirn) @ rotm(0, 0, -math.pi / 2))
        bc = tuple(rp + np.array([0, .9, 0])); s = .32
        o += suit(bc, s, face_cam(bc, rp + np.array([-3, 1.5, -9]), (0, 1, 0)))
        o.append(E(part(bc, np.eye(3), (.45, -.1, -.3)), (.08, .14, .08), None, (.75, .2, .15), mat=13))   # the flask
        cam = tuple(rp + np.array([-3.2 + d[0], 1.6 + d[1], -9.5])); tgt = tuple(rp + np.array([.6, .3, 6]))
        B.FOCUS['d'] = 9.8; B.FOCUS['k'] = .25
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        o.append(regolith()); o += boulders(); o.append(earth_up(t)); o += hoop((1.4, 0, 3.2))
        jump = st[1] + 1.0; g = 1.62; v0 = 4.8; fl = 2 * v0 / g
        tt = t - jump; s = .42
        if tt < 0: y = 0
        else: y = max(0, v0 * tt - .5 * g * tt * tt) if tt < fl else 0
        x = lerp(-1.2, 1.4, clamp(tt / 2.2)) if tt > 0 else -1.2
        bc = (x, s * .93 + y, 2.2 + 1.0 * clamp(tt / 2.2)); R = face_cam(bc, (0, 2, -8), (0, 1, 0))
        o += suit(bc, s, R, squint=.3 * (tt > 0), smile=True)
        o.append(E((x, .02, bc[2]), (s * .9 * max(.3, 1 - y / 6), .01, s * .9 * max(.3, 1 - y / 6)), None, (0, 0, 0), fade=.5, mat=7))
        if tt < 2.6: ballp = part(bc, R, (.7 * s, .3 * s, -.4 * s))
        else:
            u = tt - 2.6; ballp = (1.4, max(.13, 3.15 - .5 * g * u * u * 1.0), 2.75)
        o.append(E(ballp, .13, None, (.9, .45, .15)))
        cam = (.2 + d[0], 2.0 + d[1] + .55 * y, -9.5); tgt = (.1, 1.2 + .75 * y, 2.5)
        B.FOCUS['d'] = 10.5; B.FOCUS['k'] = .35
        B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["y"] = y
    elif i == 2:
        o.append(regolith()); o += boulders(5); o.append(earth_up(t, 5.5))
        cam = (.3 + d[0], 1.45 + d[1], -6.2); tgt = (.1, 1.15, 2)
        s = .45; bc = (-.45, s * .93 + .03, 0); R = face_cam(bc, cam, (0, 1, 0))
        scream = st[1] + 2.6 < t < st[1] + 4.6
        o += suit(bc, s, R, smile=not scream, squint=.6 * scream)
        if scream: o.append(E(part(bc, R, (0, -.28 * s, -.9 * s)), (.2 * s, .2 * s, .06 * s), R, (.2, .02, .06)))
        dp = (.85, .4, .25); Rd = face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0); o += duck(dp, .4, Rd)
        o.append(E((dp[0], dp[1] + .25, dp[2]), .42, None, (.8, .9, 1), fade=.16, mat=3))
        B.FOCUS['d'] = 6.3; B.FOCUS['k'] = .6
        B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["duck"] = project(cam, tgt, fov, dp)
    elif i == 3:
        o.append(regolith()); o += boulders(7); o += dome_base((4.5, 0, 12), 1.0)
        night = t > st[1] + 2.5; u = ease(t, st[1] + 1.6, 1.8)
        sunp = (lerp(-400, 400, u), lerp(260, -60, u), -150)
        light = (sunp, lerp((2.6, 2.5, 2.35), (.5, .58, .8), u), lerp((.025, .027, .035), (.02, .025, .045), u)) if u < .5 else ((-40, 60, -120), lerp((.5, .58, .8), (.85, .95, 1.3), u), (.03, .035, .06)); sd = sunp
        o.append(earth_up(t))
        cam = (-.2 + d[0], 1.7 + d[1], -7.2); tgt = (.4, .2, 4)
        s = .45; bc = (-.2, s * .93, .2); R = face_cam(bc, cam, (0, 1, 0))
        shiver = .02 * math.sin(t * 50) * night
        o += suit((bc[0] + shiver, bc[1], bc[2]), s, R, col=lerp((1, .42, .6), (.7, .76, 1), ease(t, st[1] + 3, 3)) if night else lerp((1, .42, .6), (1, .25, .3), ease(t, 1, 3)), squint=.5, smile=False)
        if t > st[1] + 4.2:   # coat + sun cream
            o.append(E(part(bc, R, (0, -.5 * s, 0)), (1.08 * s, .62 * s, 1.08 * s), R, (.2, .3, .7)))
            o.append(E(part(bc, R, (0, -.05 * s, -.9 * s)), (.18 * s, .06 * s, .04 * s), R, (1, 1, 1)))
        B.FOCUS['d'] = 6.2; B.FOCUS['k'] = .5
    elif i == 4:
        o.append(regolith()); o += boulders(9)
        cam = (.6 + d[0], 1.5 + d[1], -6); tgt = (0, .9, 2)
        s = .45; wx = lerp(-1.8, 1.0, clamp(t / 6.5)); hop = abs(math.sin(t * 3.3)) * .25 * (t < 6.5)
        bc = (wx, s * .93 + hop, .6); R = face_cam(bc, cam, (0, 1, 0))
        grime = ease(t, 1, 5)
        o += suit(bc, s, R, col=lerp((1, .42, .6), (.62, .55, .55), grime * .6), squint=.6 * (t > st[1] + 3), smile=t < st[1] + 3)
        rr = np.random.default_rng(2)
        for k in range(40):   # dust in perfect parabolas (no air)
            t0 = (k // 8) * .6; u = t - t0 - .3
            if u <= 0 or u > 1.4 or t0 > 6: continue
            fx = lerp(-1.8, 1.0, clamp(t0 / 6.5)); vx, vy = rr.uniform(-.6, .9), rr.uniform(.6, 1.3)
            yy = vy * u - .81 * u * u
            if yy > 0: o.append(E((fx + vx * u, .02 + yy, .6 + rr.uniform(-.3, .3)), .025, None, (.6, .58, .55)))
        if t > st[1] + 2.0:
            for k in range(5): o.append(E(part(bc, R, ((k - 2) * .15 * s, .7 * s, -.4 * s)), .05 * s, None, (.55, .5, .45), fade=.6))
        B.FOCUS['d'] = 6.5; B.FOCUS['k'] = .5
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        o.append(regolith()); o += boulders(11, 10); o.append(earth_up(t, 7.5)); o += lander((-6, 0, 14), 1.3)
        pull = ease(t, .5, 10)
        s = .42; bc = (1.5, s * .93, 6.0); R = face_cam(bc, (0, 2, -8), (0, 1, 0)) @ rotm(0, -.6, 0)
        o += suit(bc, s, R)
        dp = (2.4, .38, 6.2); o += duck(dp, .36, face_cam(dp, (0, 2, -8), (0, 1, 0)) @ rotm(0, .3, 0)); o.append(E((dp[0], dp[1] + .25, dp[2]), .38, None, (.8, .9, 1), fade=.16, mat=3))
        for k in range(18):   # footprints: blob's boots and the duck's webbed feet
            z = 6.0 - .55 * (k + 1); x = 1.5 + .15 * math.sin(k * .7) + (.12 if k % 2 else -.12)
            if z > -6: o.append(E((x, .02, z), (.15, .02, .24), None, (.12, .12, .13), fade=.85))
            dz = 6.2 - .4 * (k + 1); dx = 2.4 + .1 * math.cos(k * .9) + (.06 if k % 2 else -.06)
            if dz > -6: o.append(BX((dx, .02, dz), (.09, .015, .08), rotm(0, .785, 0), (.12, .12, .13), fade=.85))
        cam = (lerp(2.6, 3.2, pull) + d[0], lerp(1.8, 3.0, pull) + d[1], lerp(-2.4, -6.5, pull)); tgt = (lerp(1.9, 12, pull), lerp(.4, 10, pull), lerp(4, 40, pull))
        B.FOCUS['d'] = lerp(5.5, 14, pull); B.FOCUS['k'] = .3
        B.PROJ["prints"] = project(cam, tgt, fov, (1.5, 0, 3.0)); B.PROJ["earth"] = project(cam, tgt, fov, EARTHP)
    elif i == 6:
        o.append(regolith()); o += boulders(13); o.append(E((10, 3.5, 70), 4.5, rotm(.41, 1.8 + t * .02, 0), (1, 1, 1), mat=1))
        light = ((-60, 120, -40), (.75, .82, 1.1), (.03, .035, .06)); sd = (-60, 120, -40)
        o += dome_base((2.8, 0, 6), 1.0)
        sp = (-.55, 0, 2.6)
        o.append(BX((sp[0], 1.0, sp[2]), (.05, 1.0, .05), None, (.6, .55, .45)))
        o.append(BX((sp[0] + .5, 1.75, sp[2]), (.65, .18, .03), rotm(0, 0, .03), (.95, .9, .75)))
        s = .42; bc = (-.2, s * .93, 2.0); R = face_cam(bc, (0, 2, -8), (0, 1, 0)) @ rotm(-.25, .3, 0)
        o += suit(bc, s, R, smile=t > st[1], squint=.4 * (t < st[1]))
        cam = (-.3 + d[0], 1.9 + d[1], -6.0); tgt = (.6, .5, 8)
        B.FOCUS['d'] = 7; B.FOCUS['k'] = .4
        B.PROJ["sign"] = project(cam, tgt, fov, (sp[0] + .5, 1.75, sp[2]))
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU LIVED", W / 2, 360, 92, WH, t, .6, st[1] - .2)
        ttext(cr, "ON THE MOON?", W / 2, 480, 110, CY, t, .9, st[1] - .2)
        km = int(lerp(0, 384400, ease(t, st[1] + .2, 2.4)))
        ttext(cr, f"{km:,} KM", W / 2, 260, 120, Y, t, st[1] + .2, st[2] - .1)
        ttext(cr, "~3 DAYS BY ROCKET", W / 2, 380, 76, WH, t, st[1] + 2.4, st[2] - .1)
        ttext(cr, "(flask packed)", W / 2, 460, 56, WH, t, st[1] + 4.5, st[2] - .1)
        ttext(cr, "LET'S HAVE A LOOK", W / 2, 260, 96, CY, t, st[2])
    elif i == 1:
        ttext(cr, "1/6 GRAVITY", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        kg = int(lerp(0, 90, ease(t, 1.6, 1.0))) if t < 3.4 else int(lerp(90, 15, ease(t, 3.4, 1.4)))
        if t < st[1] - .1: ttext(cr, f"FEELS LIKE: {kg} KG", W / 2, 370, 80, WH, t, 1.6, st[1] - .1)
        ttext(cr, "JUMP x6", W / 2, 240, 140, Y, t, st[1] + .3)
        if B.PROJ.get("y", 0) > 4: ttext(cr, "MINT.", W / 2, 380, 120, CY, t, st[1] + 2.5)
    elif i == 2:
        ttext(cr, "NO AIR", W / 2, 240, 140, Y, t, .4, st[1] - .1)
        ttext(cr, "MIDDAY. PITCH BLACK.", W / 2, 370, 76, WH, t, 2.0, st[1] - .1)
        ttext(cr, "SOUND: 0", W / 2, 240, 130, RD, t, st[1] + .3)
        bx, by = B.PROJ.get("blob", (W / 2, 900))
        bubble(cr, "AAAAAAAA!", clamp(bx, 260, W - 260), by - 380, t, st[1] + 2.6, st[1] + 4.8)
        ttext(cr, "(muted)", clamp(bx, 200, W - 200), by - 200, 50, WH, t, st[1] + 3.0, st[1] + 4.8)
    elif i == 3:
        ttext(cr, "1 DAY = ~2 WEEKS", W / 2, 240, 96, Y, t, .5, st[1] - .1)
        ttext(cr, "1 NIGHT = ~2 WEEKS", W / 2, 350, 80, WH, t, 2.6, st[1] - .1)
        if t > st[1]:
            if t < st[1] + 2.5:
                tv = int(lerp(0, 120, ease(t, st[1] + .2, 1.5))); ttext(cr, f"+{tv}°C", W / 2, 260, 170, RD, t, st[1], st[1] + 2.5)
            else:
                tv = int(lerp(120, -130, ease(t, st[1] + 2.5, 1.5))); ttext(cr, f"{tv:+d}°C", W / 2, 260, 170, CY, t, st[1] + 2.5)
        ttext(cr, "COAT + SUN CREAM", W / 2, 400, 80, Y, t, st[1] + 4.2)
    elif i == 4:
        ttext(cr, "MOON DUST", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        ttext(cr, "SHARP AS GLASS", W / 2, 360, 86, RD, t, 2.6, st[1] - .1)
        ttext(cr, "SMELLS LIKE", W / 2, 240, 90, WH, t, st[1] + .4)
        ttext(cr, "GUNPOWDER", W / 2, 350, 120, Y, t, st[1] + .9)
        bx, by = B.PROJ.get("blob", (W / 2, 900))
        ttext(cr, "*sniff*", clamp(bx + 160, 200, W - 200), by - 220, 64, WH, t, st[1] + 2.0, st[1] + 3.4, rot=-.1)
    elif i == 5:
        ttext(cr, "FOOTPRINTS:", W / 2, 240, 110, WH, t, .5, st[1] - .1)
        y = int(lerp(0, 1, ease(t, 2.0, 1.0)))
        ttext(cr, "MILLIONS OF YEARS", W / 2, 360, 90, Y, t, 2.0, st[1] - .1)
        px, py = B.PROJ.get("prints", (W / 2, 1200))
        label(cr, "DUCK WAS HERE", clamp(px + 150, 300, W - 300), clamp(py - 280, 600, 1350), px + 80, py, t, 3.6, st[1] - .1)
        ex, ey = B.PROJ.get("earth", (W / 2, 400))
        ttext(cr, "EARTH: NEVER MOVES", W / 2, 240, 90, CY, t, st[1] + .3)
        ttext(cr, "BEST VIEW IN THE HOUSE", W / 2, 350, 70, WH, t, st[1] + 3.8)
    elif i == 6:
        ttext(cr, "WITH A BASE? AYE.", W / 2, 240, 96, WH, t, .5, st[1] - .1)
        ttext(cr, "GEET HOMESICK", W / 2, 350, 90, Y, t, 3.5, st[1] - .1)
        sx, sy = B.PROJ.get("sign", (300, 900))
        if t > 4.2 and t < st[1] - .1:
            ttext(cr, "CHIPPY:", sx, sy - 40, 40, (.15, .1, .05), t, 4.2, st[1] - .1)
            ttext(cr, "384,400 KM", sx, sy + 12, 40, (.6, .1, .1), t, 4.4, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF YOU SHRANK", W / 2, 340, 90, Y, t, st[1] + .4)
        ttext(cr, "TO THE SIZE OF AN ANT?", W / 2, 450, 76, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 570, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
