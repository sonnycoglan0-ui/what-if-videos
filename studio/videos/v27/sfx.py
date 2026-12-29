noise_sweep(starts[0] + .3, 3, 300, 3000, .12, "rise")
for k in range(6): put(starts[1] + .6 + k * .3, tone(1200 + 100 * k, 1300 + 100 * k, .12, .06, 10))   # zips round Earth
put(L(1, 1) + .2, tone(2000, 400, .25, .15, 10))
put(starts[2] + .6, tone(880, 880, .2, .08, 8)); put(L(2, 1) + .4, tone(660, 660, .3, .08, 6))
noise_sweep(starts[3] + .5, 6, 200, 2500, .1, "rise"); put(L(3, 1) + 1.5, tone(400, 120, .6, .2, 4))   # strains, fails
for k in range(10): put(starts[4] + .5 + k * .8, tone(2000, 2000, .03, .06, 60))
put(L(4, 1) + .5, tone(500, 250, .8, .15, 2))                     # old mate appears
put(starts[5] + 1, tone(260, 390, 2.0, .08, .8))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
