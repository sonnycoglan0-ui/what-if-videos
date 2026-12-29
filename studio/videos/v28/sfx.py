put(starts[0] + 1, tone(120, 60, 4, .1, .5))                                     # ominous rumble
noise_sweep(starts[1] + .5, 7, 3000, 300, .1, "rise")                            # incoming whoosh
put(starts[2] + .2, tone(60, 30, 2.5, .4, 1)); noise_sweep(starts[2] + .2, 3, 1500, 100, .25, "hump")   # BOOM
for k in range(8): put(starts[2] + 2 + k * .5, tone(900, 300, .25, .05, 10))
noise_sweep(starts[3] + .5, 8, 300, 600, .05, "hump")                            # cold wind
put(starts[4] + 1, tone(260, 390, 2.0, .08, .8))
put(L(5, 0) + 3.6, tone(80, 40, .6, .35, 4)); noise_sweep(L(5, 0) + 3.6, 1, 2000, 200, .2, "hump")   # DART hit
put(L(5, 1) + .8, tone(700, 1400, .2, .1, 8)); put(L(5, 1) + 1.1, tone(700, 1400, .2, .1, 8))       # bumper honk
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
