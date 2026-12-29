import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.abspath("../../engine"))
import base as B
from base import *

SUNP = (-60, 40, -45)
DAY = (SUNP, (1.3, 1.24, 1.15), (.13, .15, .2))
SNOW = (.9, .93, 1.0)

def house(c, s, rz=0, snow=1.):
    R = rotm(0, rz, 0); o = [E(c, (.9 * s, .7 * s, .8 * s), R, (.85, .72, .55))]
    o.append(E(part(c, R, (0, .72 * s, 0)), (1.05 * s, .38 * s, .92 * s), R, lerp((.7, .2, .15), SNOW, snow)))
    o.append(E(part(c, R, (0, -.15 * s, -.78 * s)), (.2 * s, .38 * s, .06 * s), R, (.4, .22, .12)))
    for wx in (-.5, .5): o.append(E(part(c, R, (wx * s, .15 * s, -.76 * s)), (.17 * s, .15 * s, .05 * s), R, (1.0, .8, .4), emit=.6))
    return o

def scenery(snow=1.):
    o = [ground(lerp((.25, .45, .18), SNOW, snow), snow)]
    rr = np.random.default_rng(2)
    for k in range(12):
        x, z = rr.uniform(-12, 12), rr.uniform(4, 26)
        if abs(x) < 3: x += 4 * np.sign(x or 1)
        o += tree((x, 0, z), rr.uniform(.8, 1.3), snow)
    o += house((-3.2, .5, 5), 1.0, .3, snow)
    return o

def food(c, k):
    o = []
    items = [((-.35, 0, 0), (.22, .1, .22), (.95, .85, .6)), ((.0, 0, .05), (.25, .09, .22), (.85, .55, .2)),
             ((.35, 0, 0), (.22, .1, .22), (.95, .85, .6)), ((-.15, .18, .02), (.2, .09, .2), (.85, .55, .2)),
             ((.2, .17, 0), (.2, .1, .2), (.95, .85, .6)), ((.02, .34, 0), (.18, .08, .18), (.85, .55, .2))]
    for j, (d, r, col) in enumerate(items):
        if j < len(items) - k: o.append(E(tuple(np.array(c) + np.array(d)), r, None, col))
    return o

def scene(i, t):
    st = LS(i); o = []; disk = (3, 12, 0); fov = 40; light = DAY; sky = 3; sd = SUNP
    d = drift(t, .12, .35, i * 3)
    cam = (0 + d[0], 2.3 + d[1], -8); tgt = (0, 1.05, 0)
    if i == 0:
        o += scenery()
        s = .5; bc = (0, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .08 * math.sin(t * 2))
        yawn = st[2] - .6 < t < st[2] + .8
        o += blob(bc, s, R, astro=False, smile=not yawn, squint=.6 if yawn else 0); o += nightcap(bc, s, R)
        o.append(E(part(bc, R, (0, -.45 * s, 0)), (1.02 * s, .32 * s, 1.02 * s), R, (.2, .35, .8)))   # scarf
        o.append(shadow(0, .1, s))
    elif i == 1:
        cam = (.5 + d[0], 2.0 + d[1], -6.5); tgt = (0, .8, 0)
        o += scenery()
        o.append(E((.6, 0, 2.2), (2.8, 1.6, 2.0), None, SNOW, mat=8, aux=1))          # snowy den mound
        breathe = 1 + .03 * math.sin(t * 1.2)
        o += bear((.2, .55 * breathe, 0), .55, rotm(0, -.4, 0))
        if t > st[1] - .2:  # ground squirrel, frosty
            k = eout(t, st[1] - .2, .5); sc = (.55, 1.12, -.1)
            o.append(E(sc, (.26 * k + 1e-3, .2 * k + 1e-3, .2 * k + 1e-3), rotm(0, .4, 0), (.75, .72, .8)))
            o.append(E((sc[0] - .25, sc[1] + .08, sc[2] - .05), .13 * k + 1e-3, None, (.78, .75, .85)))
            o.append(E((sc[0] + .3, sc[1] + .2, sc[2] + .1), (.12 * k + 1e-3, .3 * k + 1e-3, .12 * k + 1e-3), rotm(0, 0, -.5), (.8, .78, .88)))
            B.PROJ["squirrel"] = project(cam, tgt, fov, sc)
        B.PROJ["bear"] = project(cam, tgt, fov, (.2, .9, 0))
    elif i == 2:
        cam = (.3 + d[0], 2.1 + d[1], -6.8); tgt = (0, .95, 0)
        o += scenery()
        o.append(E((.75, .55, 0), (.7, .05, .5), None, (.55, .38, .22)))                 # table
        o.append(E((.75, .28, 0), (.07, .28, .07), None, (.45, .3, .18)))
        eaten = int(clamp((t - st[1] - .3) / 4.5) * 6)
        o += food((.75, .7, 0), eaten)
        s = lerp(.45, .68, ease(t, st[1], 5)); bc = (-.55, s * .93, 0); R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, .35, 0)
        chew = t > st[1] and int(t * 6) % 2 == 0
        o += blob(bc, s, R, astro=False, smile=not chew); o.append(shadow(bc[0], .1, s))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 3:
        cam = (.2 + d[0], 2.2 + d[1], -6.5); tgt = (0, .7, 0)
        o += scenery()
        o.append(E((0, 0, 1.6), (2.6, 1.5, 1.6), None, SNOW, mat=8, aux=1))
        k = lerp(1, .78, ease(t, 1.0, 9.0))
        o.append(E((-.2, .3, 0), (1.1 * k, .32 * k, .5 * k), None, (.2, .5, .35)))          # sleeping bag
        bc = (.85, .38 * k + .1, 0); s = .38 * k; R = face_cam(bc, cam, (-.6, 1, 0))
        o += blob(bc, s, R, astro=False, squint=1); o += nightcap(bc, s, R)
        dp = (-.4, .72 * k, -.05); o += duck(dp, .3, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .6, 0))
        o.append(E((dp[0] + .02, dp[1] + .3, dp[2] - .05), (.11, .08, .11), None, (.2, .4, .9)))  # duck's nightcap
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 4:
        o += scenery(.5)
        wake = st[0] + 1.0; fall = st[1] - .2
        s = .45; wob = .25 * math.sin(t * 7) * ease(t, wake, .5) if t < fall else 0
        rot = 1.5 * eout(t, fall, .35) if t > fall else wob
        bc = (.3 * clamp(rot / 1.5), s * .93 - .08 * clamp(rot / 1.5), 0)
        R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, -rot)
        o += blob(bc, s, R, astro=False, squint=.6 if t > fall else 0, smile=t < wake); o += nightcap(bc, s, R)
        o.append(shadow(bc[0], .1, s))
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 5:
        sky = 0; light = ((-60, 30, -45), (1.5, 1.38, 1.2), (.04, .04, .06)); sd = light[0]
        cam = orbit_cam(lerp(16, 13, ease(t, 0, 11)), .4 + .03 * t, .15); tgt = (0, .6, 0)
        o.append(E((-7, 5, 14), 2.2, rotm(.41, t * .2, 0), (1, 1, 1), mat=1))
        o.append(E((6, 2.5, 22), 1.8, rotm(.44, t * .1, 0), (1, 1, 1), mat=5))
        Rr = rotm(0, -.5, .05 * math.sin(t))
        o += ship((0, 0, 0), 1.3, Rr)
        bc = part((0, 0, 0), Rr, (-.4, .95, 0)); s = .38; R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, squint=1); o += nightcap(bc, s, R)
        o.append(E(bc, s * 1.4, None, (.75, .9, 1), fade=.2, mat=3))                   # sleep pod
        B.PROJ["blob"] = project(cam, tgt, fov, bc)
    elif i == 6:
        spring = ease(t, .3, 3.0); o += scenery(1 - spring)
        light = (SUNP, (1.4, 1.3, 1.15), (.12, .13, .16))
        s = .5; stretch = 1 + .18 * math.sin(clamp((t - 1.5) / 1.2) * math.pi)
        bc = (0, s * .93 * stretch, 0); R = face_cam(bc, cam, (0, 1, 0))
        o += blob(bc, s, R, astro=False, stretch=stretch, smile=True)
        o.append(shadow(0, .1, s))
        dp = (1.0, .3 + abs(math.sin(t * 3)) * .25 * (t > st[1]), -.3); o += duck(dp, .38, face_cam(dp, cam, (0, 1, 0)) @ rotm(0, .5, 0))
    return cam, tgt, fov, 0, disk, 0, 1.0, light, o, sky, sd

def overlay(i, t, cr):
    st = LS(i)
    if i == 0:
        ttext(cr, "HOWAY MAN!", W / 2, 240, 110, Y, t, .3, st[1] - .2)
        ttext(cr, "WHAT IF HUMANS", W / 2, 360, 96, WH, t, .6, st[1] - .2)
        ttext(cr, "COULD HIBERNATE?", W / 2, 480, 100, CY, t, .9, st[1] - .2)
        mon = ["NOV", "DEC", "JAN", "FEB", "MAR"]; k = int(clamp((t - st[1] - .6) / 3.2) * 4.99)
        if st[1] < t < st[2] + .1:
            ttext(cr, mon[k], W / 2, 300, 170, RD if mon[k] == "JAN" else Y, t, st[1], st[2])
            if mon[k] == "JAN": ttext(cr, "(skipped)", W / 2, 430, 64, WH, t, st[1] + 1.9, st[1] + 2.6)
        ttext(cr, "SOUNDS CANNY", W / 2, 300, 110, Y, t, st[2] + .3)
    elif i == 1:
        ttext(cr, "BEARS", W / 2, 240, 140, Y, t, .5, st[1] - .2)
        # slowing heartbeat line
        a = eout(t, 1.2, .4) * (1 - ease(t, st[1] - .3, .3))
        if a > 0:
            bpm = lerp(70, 8, ease(t, 1.5, 3.0)); cr.set_source_rgba(1, .4, .45, a); cr.set_line_width(6); cr.set_line_join(cairo.LINE_JOIN_ROUND)
            x0, y0 = 120, 430
            cr.move_to(x0, y0)
            for xx in range(0, 840, 4):
                ph = ((xx / 840) * 4 * bpm / 70 + t * bpm / 60) % 1
                yy = -90 if .45 < ph < .48 else (60 if .48 <= ph < .51 else 0)
                cr.line_to(x0 + xx, y0 + yy)
            cr.stroke()
            ttext(cr, f"{round(bpm)} BPM", W / 2, 560, 70, WH, t, 1.2, st[1] - .3)
        ttext(cr, "GROUND SQUIRRELS", W / 2, 240, 96, Y, t, st[1])
        sx, sy = B.PROJ.get("squirrel", (300, 1100))
        label(cr, "NEAR FREEZING", clamp(sx + 80, 300, W - 300), sy - 330, sx, sy - 40, t, st[1] + 1.4)
    elif i == 2:
        ttext(cr, "BULKING SEASON", W / 2, 240, 110, Y, t, .6)
        for k, (w, tin) in enumerate([("STOTTIES", st[1] + .4), ("CHEESY CHIPS", st[1] + 1.2), ("PIES", st[1] + 2.0)]):
            ttext(cr, w, W / 2, 370 + k * 95, 76, WH, t, tin)
        if t > st[1] + 3.2: ttext(cr, "(for science)", W / 2, 650, 60, CY, t, st[1] + 3.2)
    elif i == 3:
        mon = ["DEC", "JAN", "FEB", "MAR"]; k = int(clamp((t - .8) / 8.0) * 3.99)
        ttext(cr, mon[k], W / 2, 250, 150, Y, t, .5)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "z z z", bx + 120, by - 220, 76, CY, t, .9)
        w = int(lerp(0, 25, ease(t, st[1] + .3, 3)))
        ttext(cr, f"WEIGHT: -{w}%", W / 2, 390, 84, WH, t, st[1] + .3)
        ttext(cr, "(gym: still taking your money)", W / 2, 490, 52, RD, t, st[2] + 1.0)
    elif i == 4:
        ttext(cr, "THE CATCH", W / 2, 240, 120, RD, t, .4)
        ttext(cr, "MUSCLES + BONES:", W / 2, 360, 76, WH, t, 2.5)
        ttext(cr, "WASTING AWAY", W / 2, 460, 90, RD, t, 3.2)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "oof.", bx + 180, by - 180, 80, WH, t, st[1] + .2, rot=.12)
    elif i == 5:
        ttext(cr, "SLEEP TO MARS", W / 2, 240, 120, Y, t, .6)
        ttext(cr, "LESS FOOD", W / 2, 370, 84, WH, t, st[1] + 1.4)
        ttext(cr, "LESS OXYGEN", W / 2, 470, 84, WH, t, st[1] + 2.4)
        bx, by = B.PROJ.get("blob", (W / 2, 1000))
        ttext(cr, "z z z", bx + 150, by - 200, 70, CY, t, 1.0)
    elif i == 6:
        ttext(cr, "NOT YET.", W / 2, 240, 140, Y, t, .5, st[1] - .1)
        ttext(cr, "BUT ONE DAY, MAYBE", W / 2, 370, 76, WH, t, 1.5, st[1] - .1)
        ttext(cr, "JANUARY:", W / 2, 240, 100, WH, t, st[1], st[2] - .1)
        ttext(cr, "SKIPPED", W / 2, 360, 140, Y, t, st[1] + .4, st[2] - .1)
        ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, st[2] + .1)
        ttext(cr, "WHAT IF YOU FELL", W / 2, 340, 96, Y, t, st[2] + .4)
        ttext(cr, "THROUGH THE EARTH?", W / 2, 450, 90, Y, t, st[2] + .7)
        ttext(cr, "STAY CURIOUS, PET", W / 2, 580, 72, CY, t, st[2] + 2.3)
    words_caption(cr, t, i)

B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
