for k in range(6): put(starts[0] + 2 + k * .7, tone(700 + 80 * k, 760 + 80 * k, .1, .05, 10))   # bubbly O2 pops
for k in range(8): put(starts[1] + .5 + k * .63, tone(300, 500, .12, .1, 10))                     # boing boing
put(starts[2] + .9, tone(2500, 1500, .1, .2, 30)); noise_sweep(starts[2] + 1.1, 4, 300, 1500, .14, "rise")   # spark then whoosh of fire
put(starts[3] + .6, tone(180, 190, 6, .07, .3))                                                   # dragonfly buzz
put(starts[4] + 1, tone(260, 390, 2.0, .08, .8))
for k in range(5): put(starts[5] + 1 + k * 1.3, tone(1500, 2200, .15, .05, 10))                   # underwater bloops
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
