import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

SUNP = (-60, 40, -45)
DAY = (SUNP, (1.35, 1.25, 1.12), (.14, .15, .19))
GRASS = (.28, .5, .2)
RE = 4.0  # earth radius in the cutaway

def hardhat(bc, s, R):
    return [E(part(bc, R, (0, .78 * s, 0)), (.78 * s, .42 * s, .78 * s), R, (1, .78, .1)), E(part(bc, R, (0, .6 * s, -.1 * s)), (.95 * s, .06 * s, .95 * s), R, (1, .78, .1))]

def cutaway(spin, cut=1.):
    o = [E((0, 0, 0), RE, rotm(.41, spin, 0), (1, 1, 1), mat=1, fade=.32)]
    o.append(E((0, 0, 0), RE * .82, None, (.9, .3, .08), fade=.45, emit=.25))     # mantle
    o.append(E((0, 0, 0), RE * .55, None, (1.2, .55, .1), fade=.55, emit=.9))     # outer core
    o.append(E((0, 0, 0), RE * .2, None, (1.4, 1.2, .6), emit=1.5, fade=.55))       # inner core
    o.append(E((0, 0, 0), (.16, RE * 1.01, .16), None, (0, 0, 0), fade=.55, mat=7))  # the tunnel
    return o

def tunnel_pos(t, t0, dur, amp=1.0, decay=0.):
    u = clamp((t - t0) / dur); return RE * .98 * amp * math.cos(math.pi * u) * math.exp(-decay * u)

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3; sd = SUNP
    d = drift(t, .12, .35, i * 3)
    cam = (.4 + d[0], 2.4 + d[1], -7.5); tgt = (0, .9, 0)
    if i == 0:
        o.append(ground(GRASS)); o += [x for k in range(8) for x in tree(((-1) ** k * (4 + k), 0, 6 + k * 2.5), 1.0)]
        o.append(E((.75, .02, .5), (.8, .01, .6), None, (0, 0, 0), mat=7))            # the hole
        o.append(E((-2.4, .25, .8), (.6, .3, .5), None, (.45, .32, .2), mat=8))        # dirt pile
        jump = st[2] + .9
        s = .45
        if t < jump: bc = (-.45, s * .93 + abs(math.sin(t * 2.5)) * .05, 0); rot = 0
        else:
            u = t - jump; bc = (-.45 + 1.2 * min(u / .6, 1), s * .93 + 1.6 * u - 6 * u * u, .5 * min(u / .6, 1)); rot = -3 * u
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, rot)
        if bc[1] > -1: o += blob(bc, s, R, astro=False, smile=True); o += hardhat(bc, s, R)
        if t < jump: o.append(shadow(bc[0], 0, s))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i in (1, 2, 3, 5):
        sky = 0; light = ((-30, 20, -40), (1.2, 1.15, 1.05), (.12, .1, .12)); sd = light[0]
        spin = .2 + t * .05
        o += cutaway(spin)
        if i == 1:
            cam = orbit_cam(lerp(19, 15, ease(t, 0, 10)), .35 + .02 * t, .12); tgt = (0, .3, 0)
        else:
            if i == 2: y = tunnel_pos(t, .3, 2 * META[2]["dur"] - .6) if t > .3 else RE * .98
            elif i == 3: y = tunnel_pos(t + META[3]["dur"] - .6, .3, 2 * META[3]["dur"] - .6)
            else: y = RE * .98 * math.cos(t * 2.4) * math.exp(-t * .33)
            s = .5; bc = (0, y, 0)
            cam = (11 * math.sin(.4) + d[0], y * .4 + 1.0, -11 * math.cos(.4)); tgt = (0, y * .7, 0); fov = 42
            if i == 5: cam = (5.2, 1.5, -11.5); tgt = (0, .3, 0)
            vel = -math.sin(t * 2.4) if i == 5 else 1
            R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, t * (3 if i != 5 else 0))
            red = ease(t, META[5]["lines"][1][0] + 4.5, 2) if i == 5 else 0
            o += blob(bc, s, R, astro=False, smile=i == 2 and t < 2, squint=.6 if i != 2 else 0, red=red)
            o += hardhat(bc, s, R)
            B.PROJ["blob"] = project(cam, tgt, fov, bc); B.PROJ["y"] = y
        B.PROJ["core"] = project(cam, tgt, fov, (0, 0, 0)); B.PROJ["mantle"] = project(cam, tgt, fov, (RE * .7, RE * .2, 0))
        B.PROJ["crust"] = project(cam, tgt, fov, (-RE * .7, RE * .7, 0))
    elif i == 4:
        if t < st[1] - .3:  # clock over the cutaway
            sky = 0; light = ((-30, 20, -40), (1.2, 1.15, 1.05), (.12, .1, .12)); sd = light[0]
            o += cutaway(.2 + t * .05)
            cam = orbit_cam(15, .5, .1); tgt = (0, 0, 0)
            y = -RE * .98; s = .3; bc = (0, y, 0)
            o += blob(bc, s, face_cam(bc, cam, (0, -1, 0)), astro=False); o += hardhat(bc, s, face_cam(bc, cam, (0, -1, 0)))
        else:  # pop out in the Pacific
            o.append(ground((.05, .24, .42), 1.0))
            o.append(E((.2, .02, .4), (.9, .01, .7), None, (0, 0, 0), mat=7))
            pop = eout(t, st[1] - .1, .5); s = .45
            bc = (.1, -.5 + pop * (s * .93 + .45) + .05 * math.sin(t * 3), .3)
            R = face_cam(bc, cam, (0, 1, 0))
            o += blob(bc, s, R, astro=False, smile=True); o += hardhat(bc, s, R)
            # EASTER EGG: the duck got here first
            dp = (1.25, .22 + .04 * math.sin(t * 2.5), -.2); o += duck(dp, .4, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .6, 0))
            B.PROJ["duck"] = project(cam, tgt, fov, dp)
    elif i == 6:
        sky = 0; light = ((-30, 20, -40), (1.4, 1.3, 1.15), (.05, .05, .07)); sd = light[0]
        cam = orbit_cam(lerp(16, 18, ease(t, 0, 10)), .3 + .03 * t, .15); tgt = (0, 2.3, 0)
        o.append(E((0, 0, 0), RE, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        s = .4; bc = (0, RE + s * .9, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .15 * math.sin(t * 3))
        o += blob(bc, s, R, astro=False, smile=t > META[6]["lines"][1][0]); o += hardhat(bc, s, R)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF YOU FELL", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "THROUGH THE EARTH?", W / 2, 470, 90, CY, t, .9, st[1] - .2)
        ttext(cr, "NO LADDER.", W / 2, 260, 100, WH, t, st[1] + .3, st[2] - .1)
        ttext(cr, "NO PARACHUTE.", W / 2, 380, 100, RD, t, st[1] + 1.2, st[2] - .1)
        ttext(cr, "GERONIMO!", W / 2, 300, 120, Y, t, st[2] + 1.0)
    elif i == 1:
        km = int(lerp(0, 12742, ease(t, .8, 2.6)))
        ttext(cr, f"{km:,} KM".replace(",", ","), W / 2, 240, 120, Y, t, .6, st[1] - .1)
        ttext(cr, "STRAIGHT DOWN", W / 2, 370, 80, WH, t, 1.2, st[1] - .1)
        cx, cy = B.PROJ["crust"]; mx, my = B.PROJ["mantle"]; kx, ky = B.PROJ["core"]
        label(cr, "CRUST", 230, 360, cx, cy, t, st[1] + .3)
        label(cr, "MANTLE", W - 250, 480, mx, my, t, st[1] + 1.2)
        label(cr, "CORE: ~5,000°C+", W / 2, 1330, kx, ky + 40, t, st[1] + 2.4)
        ttext(cr, "SUN-HOT", W / 2, 240, 120, RD, t, st[1] + 3.0)
    elif i == 2:
        ttext(cr, "JUMP IN", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        v = int(lerp(0, 30000, ease(t, st[1] - .5, META[2]["dur"] - st[1] + .3)) / 100) * 100
        if t > st[1] - .5: ttext(cr, f"~{v:,} KM/H", W / 2, 260, 110, Y, t, st[1] - .5)
        bx, by = B.PROJ.get("blob", (W / 2, H / 2))
        ttext(cr, "WHEEE", bx + 170, by - 120, 70, WH, t, 1.6, 4.0, rot=.12)
    elif i == 3:
        ttext(cr, "NOW IT SLOWS DOWN", W / 2, 240, 86, Y, t, .5, st[1])
        ttext(cr, "...AND STOPS.", W / 2, 260, 110, WH, t, st[1] + 2.2)
    elif i == 4:
        if t < st[1] - .3:
            m = int(lerp(0, 40, ease(t, .5, 2.8)))
            ttext(cr, f"~{m} MINUTES", W / 2, 250, 120, Y, t, .4, st[1] - .4)
            ttext(cr, "(faster than getting served", W / 2, 380, 54, WH, t, 3.0, st[1] - .4)
            ttext(cr, "on the Bigg Market)", W / 2, 450, 54, WH, t, 3.2, st[1] - .4)
        else:
            ttext(cr, "THE PACIFIC", W / 2, 240, 120, CY, t, st[1])
            ttext(cr, "(SE of New Zealand)", W / 2, 360, 64, WH, t, st[1] + .4)
            dx, dy = B.PROJ.get("duck", (W - 200, H / 2))
            bubble(cr, "took your time", clamp(dx, 300, W - 300), dy - 330, t, st[1] + 2.0)
    elif i == 5:
        ttext(cr, "THE CATCH", W / 2, 240, 120, RD, t, .4, st[1] - .1)
        ttext(cr, "YO-YO MODE", W / 2, 240, 120, Y, t, st[1] + .2, st[1] + 4.0)
        ttext(cr, "COOKED.", W / 2, 260, 170, RD, t, st[1] + 4.8)
    elif i == 6:
        ttext(cr, "PHYSICS: AYE", W / 2, 240, 110, Y, t, 1.0, st[1] - .1)
        ttext(cr, "YOUR BODY: NOPE", W / 2, 370, 100, RD, t, 2.6, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF EARTH", W / 2, 340, 100, Y, t, st[1] + .4)
        ttext(cr, "HAD RINGS?", W / 2, 460, 110, Y, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 1230, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
