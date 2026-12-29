import os, sys; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open("../../engine/common_head.py").read()); exec(open("../../engine/kit6.py").read()); exec(open("../../engine/kit7.py").read())
def wardrobe(o, c, k):
    W_ = (.75, .58, .4)
    o.append(BX((c[0], c[1] + .9, c[2] + .3 * k), (.6, .9, .03), rotm(-1.3 * k, 0, 0), W_, mat=4))
    for sgn in (-1, 1): o.append(BX((c[0] + sgn * (.6 + .8 * k), c[1] + .9 - .8 * k, c[2] - .3), (.03, .9, .3), rotm(0, 0, sgn * 1.4 * k), W_, mat=4))
    o.append(BX((c[0], c[1] + 1.8 - 1.6 * k, c[2] - .3 - .6 * k), (.6, .03, .3), None, W_, mat=4))
    for j in range(4): o.append(BX((c[0] - .5 + .33 * j + .6 * k * (j - 1.5), .03, c[2] - .7 - .5 * k * j), (.015, .015, .06), rotm(0, j, 0), (.6, .6, .65), mat=13))
def scene(i, t):
    st = LS(i); o = []; fov = 40; light = DAY; sky = 3
    d = drift(t, .06, .35, i * 3)
    cam = (.2 + d[0], 1.2 + d[1], -3.0); tgt = (0, 1.1, 4)
    grass(o); trees(o, 4, 12)
    if i == 0:
        w = math.sin(t * 2.5) * ease(t, 1, .6); bc, R = hero(o, -.3 + .1 * w, 2.3, cam, tilt=0, squint=.3)
    elif i == 1:
        bc = (-.4 + .4 * math.sin(t * 3) * (1 - ease(t, st[1], .2)), .54, 2.3)
        if t < st[1]: R = face_cam(bc, cam, (0, 1, 0)) @ rotm(0, 0, .3 * math.sin(t * 6)); o += blob(bc, s, R, astro=False, squint=.4)
        else: fallen(o, -.4, 2.3, cam, t, st[1])
    elif i == 2:
        wardrobe(o, (.45, 0, 3.5), ease(t, .8, 2.0)); hero(o, -.7, 2.4, cam, squint=.4 * ease(t, 1.5, .4), smile=t < 1.5)
    elif i == 3:
        o.append(BX((0, .01, 3), (30, .01, 2), None, (.75, .88, 1), mat=3, fade=.9))
        x = lerp(-2.2, 1.0, clamp((t - .4) / (st[1] + 1.5))); bc = (x, .54, 2.6); R = face_cam(bc, cam, (0, 1, 0)); o += blob(bc, s, R, astro=False, squint=-.3)
        o.append(BX((1.9, .4, 2.6), (.4, .4, .9), None, (.9, .92, 1), mat=4)); o.append(BX((1.9, .82, 2.6), (.38, .03, .85), None, (.5, .7, 1)))
    elif i == 4:
        o.append(BX((0, .01, 7.5), (40, .01, 1.6), None, (.09, .09, .1), mat=8)); o += car((.9, 0, 7.5), rot=2.8, col=(.85, .2, .2))
        for k in range(6): ph = (t * 1.5 + k / 6) % 1; o.append(E((.9 + (k % 2 - .5) * 3.4, .15 + .2 * ph, 7.5 + (k // 2 - 1) * .5), .1 + .15 * ph, None, (.85, .85, .85), fade=.5 * (1 - ph) + .01))
        bc, R = hero(o, -.5, 2.4, cam, squint=.3)
    else:
        hot = ease(t, .4, 2.0); bc, R = hero(o, -.2, 2.3, cam, red=.6 * hot, squint=.5 * hot)
        for k in range(10): ph = (t * .8 + k / 10) % 1; o.append(E((bc[0] + .5 * math.sin(k * 2.3), bc[1] + .3 + .8 * ph, bc[2] - .3), .03, None, (1, .6, .2), emit=4 * hot, fade=(1 - ph) * hot + .01))
    if i == 6:
        wardrobe(o, (1.4, 0, 4.5), 1.0); hero(o, -.4, 2.3, cam); duck7(o, .5, 2.2, cam)
    B.FOCUS['d'] = 4.4; B.FOCUS['k'] = .3
    return cam, tgt, fov, 0, (3, 12, 0), 0, 1.0, light, o, sky, light[0]

def overlay(i, t, cr):
    st = LS(i); head7(cr, t, i, ("HOLD ON TO SOMETHING!", 78), ("SLIPPY. CHAOTIC.", "BYE BYE WARDROBE"))
    if i == 1: two(cr, t, "NO GRIP =", "NO WALKING", cb=RD)
    elif i == 2: two(cr, t, "KNOTS UNDO", "SCREWS SLIDE OUT")
    elif i == 3: two(cr, t, "PUSH ONCE...", "SLIDE FOREVER", ca=CY)
    elif i == 4: two(cr, t, "TYRES NEED", "FRICTION")
    elif i == 5: two(cr, t, "RUBBING HANDS", "= FRICTION HEAT", cb=(1, .6, .3))
    words_caption(cr, t, i)
B.scene = scene; B.overlay = overlay
if __name__ == "__main__": main(sys.argv)
