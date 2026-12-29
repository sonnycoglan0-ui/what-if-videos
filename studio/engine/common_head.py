import os, sys, math
sys.path.insert(0, os.path.abspath("../../engine"))
import base2 as B
from base2 import *
from props import *
from shared import *
SUN = (-70, 50, 15)
DAY = (SUN, (2.3, 2.1, 1.8), (.1, .13, .19))
SPACEL = ((-300, 120, -200), (2.4, 2.3, 2.15), (.02, .02, .03))
LAB = ((-200, 400, -300), (1.5, 1.5, 1.6), (.16, .17, .22))
s = .45
def stand(x, z, y0=.12): return (x, y0 + s * .93, z)
def street_set(o, snow=False):
    o.append(ground((.9, .92, .95) if snow else (.28, .42, .18), 1.0 if snow else 0)); o += street()
    if snow: o.append(BX((0, .13, 2.1), (40, .01, .9), None, (.95, .96, 1), mat=8, aux=1))
def lab_set(o):
    o += [BX((0, -.05, 3), (8, .05, 8), None, (.5, .52, .56), mat=8), BX((0, 2.5, 7), (8, 2.5, .1), None, (.7, .73, .78), mat=8)]
def tray_of_chips(o, c):
    o.append(BX(c, (.3, .04, .2), None, (.95, .95, .95)))
    for k in range(8): o.append(BX((c[0] + (k % 4 - 1.5) * .12, c[1] + .07, c[2] + (k // 4 - .5) * .1), (.025, .025, .09), rotm(0, k, 0), (1, .82, .35)))
def end_cards(cr, t, t0, a, b, last=False):
    if last:
        ttext(cr, "THAT'S THE SERIES", W / 2, 260, 90, WH, t, t0 + .1); ttext(cr, "STAY CURIOUS, PET", W / 2, 380, 90, CY, t, t0 + 1.0); return
    ttext(cr, "NEXT TIME:", W / 2, 230, 84, WH, t, t0 + .1)
    ttext(cr, a, W / 2, 340, 92, Y, t, t0 + .4); ttext(cr, b, W / 2, 455, 96, CY, t, t0 + .7)
    ttext(cr, "STAY CURIOUS, PET", W / 2, 575, 72, CY, t, t0 + 2.3)
def title(cr, t, st, l1, l2):
    ttext(cr, "HOWAY!", W / 2, 240, 120, Y, t, .3, st[1] - .2)
    ttext(cr, l1, W / 2, 360, 92, WH, t, .6, st[1] - .2); ttext(cr, l2, W / 2, 475, 100, CY, t, .9, st[1] - .2)
