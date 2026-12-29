put(L(0, 1) + .3, tone(900, 200, .5, .25, 6))                                     # phone dies
noise_sweep(starts[1] + .3, 9, 150, 500, .08, "hump")
for k in range(10): put(starts[1] + .4 + k * .9, tone(1800, 2400, .05, .06, 50))  # data blips
put(starts[2] + .8, tone(500, 300, .3, .3, 8)); put(starts[2] + 1.1, tone(400, 250, .3, .3, 8))   # declined beeps
for k in range(9): put(L(2, 1) + .4 + k * .25, tone(2600, 2400, .08, .12, 30))   # coins
for k in range(6): noise_sweep(starts[3] + .5 + k * 1.3, .5, 1500, 4000, .1, "hump")  # paper rustle
put(L(4, 1) + 1.2, tone(523, 784, .3, .15, 6))
for k in range(12): put(L(5, 0) + .4 + k * .25, tone(900 + 200 * (k % 3), 900, .05, .06, 60))
put(L(5, 1) + .4, tone(700, 700, .15, .2, 15)); put(L(5, 1) + 1.0, tone(800, 800, .15, .2, 15)); put(L(5, 1) + 1.8, tone(200, 50, .8, .35, 4))
for k in range(20): put(starts[6] + 1.5 + k * .12 + rng.uniform(0, .05), tone(1400, 1600, .05, .1, 60))   # notification storm
quack(starts[6] + 3.5); ding(L(6, 1) + .2)
