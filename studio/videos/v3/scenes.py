import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

SPACEL = ((-40, 18, -30), (1.45, 1.35, 1.2), (.04, .04, .06))
RE = 3.0
TILT = .41
def ringed_earth(spin, ring_alpha=.75):
    Rt = rotm(TILT, 0, 0)
    return [E((0, 0, 0), RE, Rt @ rotm(0, spin, 0), (1, 1, 1), mat=1), ring((0, 0, 0), RE * 2.4, .58, Rt, col=(1, .95, .85), fade=ring_alpha, emit=.18)]

def chunks(t, n=45, seed=3, spread=6.0):
    rr = np.random.default_rng(seed); o = []
    for k in range(n):
        p = np.array([rr.uniform(-spread, spread), rr.uniform(-.25, .25), rr.uniform(-2, spread * 2)])
        p[0] += t * .25 * (1 + k % 3 * .2); s = rr.uniform(.04, .22) * (1 if k % 7 else 2.0)
        col = (.92, .95, 1) if k % 3 else (.55, .5, .47)
        o.append(E(tuple(p), (s, s * rr.uniform(.6, 1), s * rr.uniform(.7, 1.1)), rotm(k, k * 1.7 + t * .2, k * .3), col))
    return o

def scene(i, t):
    st = LS(i); o = []; fov = 40; light = SPACEL; sky = 0; sd = light[0]
    d = drift(t, .12, .35, i * 3)
    if i == 0:
        cam = orbit_cam(lerp(26, 19, ease(t, 0, 10)), -.35 + .05 * t, lerp(.35, .18, ease(t, 0, 10))); tgt = (0, 0, 0)
        o += ringed_earth(t * .2)
        # blob sitting on the ring, waving
        a = .9 + t * .04; Rt = rotm(TILT, 0, 0); rp = Rt @ np.array([RE * 1.9 * math.sin(a), .0, -RE * 1.9 * math.cos(a)])
        bc = tuple(rp + Rt @ np.array([0, .45, 0])); R = face_cam(bc, cam, Rt @ np.array([0, 1, 0])) @ rotm(0, 0, .15 * math.sin(t * 4))
        o += astro(bc, .4, R)
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 1:
        light = ((-30, 25, -20), (1.4, 1.35, 1.25), (.06, .06, .09))
        cam = (lerp(-1.5, 1.0, ease(t, 0, 10)) + d[0], 1.6 + d[1], -7.5); tgt = (.3, .3, 3)
        o += chunks(t)
        # a chunk as big as a house... with a house on it
        hc = np.array([1.4 + t * .08, -.2, 4.5]); o.append(E(tuple(hc), (1.4, .6, 1.2), rotm(.1, .3, 0), (.9, .93, 1)))
        o += house(tuple(hc + np.array([0, .9, 0])), .7, .4)
        # the blob surfing a chunk
        sc = np.array([-1.0 + t * .18, .1 + .1 * math.sin(t * 1.5), 1.2]); o.append(E(tuple(sc), (.55, .18, .4), rotm(0, .2, .1 * math.sin(t)), (.92, .95, 1)))
        bc = tuple(sc + np.array([0, .55, 0])); o += astro(bc, .35, face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .2 * math.sin(t * 2)))
        B.PROJ["house"] = project(cam, tgt, fov, tuple(hc + np.array([0, 1.4, 0])))
    elif i in (2, 3, 4) and i != 4:
        night = i == 3
        sky = 4 if night else 3
        lat = math.radians(55); n = np.array([0, math.sin(lat), -math.cos(lat)])
        Rr = align_y(n); EC = (0, -400, 0)
        cam = (0 + d[0], .95 + d[1], -6.5); tgt = (0, 1.65, 6); fov = 44
        if night: light = ((20, 30, 40), (.35, .38, .5), (.07, .08, .13)); sd = (0, -1, 0)
        else: light = ((-60, 40, 30), (1.35, 1.25, 1.12), (.14, .15, .2)); sd = light[0]
        o.append(ground((.26, .46, .2))); o.append(ring(EC, 1350, .62, Rr, fade=.85 if night else .7, emit=.55 if night else .12))
        rr = np.random.default_rng(5)
        for k in range(7):
            x = rr.uniform(-9, 9); z = rr.uniform(8, 22); o += house((x, .55, z), 1.0, rr.uniform(0, 3), lit=1.2 if night else .2)
        for k in range(6): o += tree((rr.uniform(-10, 10), 0, rr.uniform(6, 25)), rr.uniform(.8, 1.2))
        s = .45
        if night:
            wx = lerp(-1.6, 1.6, clamp(t / 6.5)) if t < st[1] + 1 else .6
            bc = (wx, s * .93 + abs(math.sin(t * 5)) * .05 * (t < st[1] + 1), 1.5); R = face_cam(bc, cam, (0, 1, 0))
            o += blob(bc, s, R, astro=False, smile=t < st[1] + 1, squint=.5 if t > st[1] + 1 else 0)
            o.append(E(part(bc, R, (.6 * s, -.3 * s, -.3 * s)), (.22, .12, .15), R, (.95, .95, .92)))      # takeaway box
            if t > st[1] + 1:  # telescope
                o.append(E((-.15, .7, 1.8), (.06, .45, .06), rotm(.7, 0, -.3), (.2, .2, .25)))
            B.PROJ["blob"] = project(cam, tgt, fov, bc)
        else:
            bc = (.3, s * .93, 1.5); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(-.3, 0, 0)
            o += blob(bc, s, R, astro=False, shades=True); o.append(shadow(.3, 1.6, s))
            B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 4:
        cam = orbit_cam(lerp(17, 15, ease(t, 0, 10)), .8, .12); tgt = (0, -.3, 0)
        light = ((-40, -12, -25), (1.45, 1.35, 1.2), (.03, .03, .05)); sd = light[0]
        o += ringed_earth(t * .15)
        s = .45; fw_, rt_, up_ = basis(cam, tgt)
        dirn = rt_ * .55 - up_ * .25 - fw_ * .8; dirn /= np.linalg.norm(dirn); bc = tuple(dirn * (RE + s * .9))
        R = face_cam(bc, cam, dirn)
        o += blob(bc, s, R, astro=False, squint=.4, col=(.8, .75, 1))
        o.append(E(part(bc, R, (0, -.5 * s, 0)), (1.08 * s, .62 * s, 1.08 * s), R, (.2, .3, .7)))          # coat
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        cam = orbit_cam(18, -.2 + .02 * t, .25); tgt = (0, .5, 0)
        o += ringed_earth(t * .15)
        launch = .6; u = clamp((t - launch) / 3.5)
        Rt = rotm(TILT, 0, 0); start = Rt @ np.array([0, RE, -.0]) * 1.0
        start = np.array([0, RE * .95, -RE * .3]); endp = Rt @ np.array([1.5, 0, -RE * 2.0])
        rp = start * (1 - u) + endp * u
        hit = st[1] + .9
        if t < hit:
            dirn = endp - start; o += ship(tuple(rp), .6, align_y(dirn) @ rotm(0, 0, -math.pi / 2))
        else:
            k = t - hit
            for j in range(10):
                v = np.array([math.cos(j * 2.1), math.sin(j * 1.3) * .6, math.sin(j * 2.1)]) * k * .9
                o.append(E(tuple(endp + v), .14 + .06 * (j % 3), rotm(j, j + t * 3, 0), (.8, .8, .85) if j % 2 else (.9, .3, .25)))
            o.append(E(tuple(endp), .5 * eout(t, hit, .25) * (1 - ease(t, hit + .3, .6)) + 1e-3, None, (1.6, 1.0, .4), emit=2.0))
        B.PROJ["hit"] = project(cam, tgt, fov, tuple(endp))
    elif i == 6:
        cam = orbit_cam(lerp(16, 19, ease(t, 0, 10)), .3 + .04 * t, .2); tgt = (0, .8, 0)
        o += ringed_earth(t * .2)
        a = .4 + t * .05; Rt = rotm(TILT, 0, 0); rp = Rt @ np.array([RE * 1.95 * math.sin(a), 0, -RE * 1.95 * math.cos(a)])
        bc = tuple(rp + Rt @ np.array([0, .55, 0])); o += astro(bc, .5, face_cam(bc, cam, Rt @ np.array([0, 1, 0])))
        dc = tuple(rp + Rt @ np.array([.7, .3, -.2])); o += duck(dc, .3, face_cam(dc, cam, (0, 1, 0)) @ rotm(0, .5, 0))
        B.PROJ["duck"] = project(cam, tgt, fov, dc)
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF EARTH", W / 2, 360, 100, WH, t, .6, st[1] - .2)
        ttext(cr, "HAD RINGS?", W / 2, 480, 120, CY, t, .9, st[1] - .2)
        ttext(cr, "LET'S HAVE A GANDER", W / 2, 260, 84, Y, t, st[2] + .2)
    elif i == 1:
        ttext(cr, "ICE + ROCK", W / 2, 240, 130, Y, t, .5, st[1] - .1)
        hx, hy = B.PROJ.get("house", (W / 2, 800))
        label(cr, "HOUSE-SIZED", clamp(hx, 280, W - 280), max(hy - 300, 560), hx, hy - 30, t, 3.0, st[1] - .1)
        ttext(cr, "~10 M THICK", W / 2, 240, 130, Y, t, st[1] + .3)
        ttext(cr, "(in places)", W / 2, 360, 64, WH, t, st[1] + .8)
    elif i == 2:
        ttext(cr, "THE VIEW FROM", W / 2, 240, 86, WH, t, .5, st[1] - .1)
        ttext(cr, "NEWCASTLE", W / 2, 350, 120, Y, t, .8, st[1] - .1)
        ttext(cr, "GIANT ARCH IN THE SOUTH", W / 2, 470, 64, CY, t, 2.4, st[1] - .1)
        ttext(cr, "(don't tell the Angel)", W / 2, 260, 70, WH, t, st[1] + 3.0)
    elif i == 3:
        ttext(cr, "NEVER PROPERLY DARK", W / 2, 240, 84, Y, t, .5, st[1] - .1)
        ttext(cr, "WALKING HOME: 10/10", W / 2, 240, 76, Y, t, st[1] - .1, st[1] + 1.0)
        ttext(cr, "STARGAZING: 0/10", W / 2, 240, 84, RD, t, st[1] + 1.0)
    elif i == 4:
        ttext(cr, "RING SHADOW", W / 2, 240, 130, Y, t, .5)
        ttext(cr, "COLDER, DARKER WINTERS", W / 2, 360, 66, WH, t, st[1] + .4)
        bx, by = B.PROJ.get("blob", (W / 2, 1100))
        if 100 < bx < W - 100: label(cr, "GEORDIE IN A COAT (RARE)", W / 2, clamp(by + 260, 600, 1350), bx, by + 40, t, st[1] + 3.5)
    elif i == 5:
        ttext(cr, "ROCKET LAUNCHES", W / 2, 240, 100, Y, t, .4)
        ttext(cr, "PROPER NIGHTMARE", W / 2, 360, 84, RD, t, 1.4)
        hx, hy = B.PROJ.get("hit", (W / 2, 800))
        ttext(cr, "CLONK.", clamp(hx, 250, W - 250), hy - 150, 110, WH, t, st[1] + .9, rot=-.1)
    elif i == 6:
        ttext(cr, "WORTH IT?", W / 2, 240, 120, WH, t, .5, st[1] - .1)
        ttext(cr, "AYE, PROBABLY.", W / 2, 370, 110, Y, t, 2.8, st[1] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[1] + .1)
        ttext(cr, "WHAT IF ALL THE", W / 2, 340, 96, Y, t, st[1] + .4)
        ttext(cr, "ICE MELTED?", W / 2, 460, 110, CY, t, st[1] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 1230, 72, CY, t, st[1] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
