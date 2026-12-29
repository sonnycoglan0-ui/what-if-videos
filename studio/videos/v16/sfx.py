put(L(0, 1) - .2, tone(1200, 3000, .8, .2, 3)); noise_sweep(L(0, 1) - .2, 1.2, 2500, 6000, .12, "hump")   # vanish shimmer
put(L(1, 1) + 2.5, tone(400, 60, 1.2, .2, 2))
for k in range(10): put(starts[2] + .3 + k * .6, tone(220, 180, .08, .18, 25))                           # crunchy snow steps
put(L(2, 1) + 1.0, tone(300, 150, .2, .35, 12)); thud(L(2, 1) + 1.05)
for k in range(10): put(starts[3] + .5 + k * .9, tone(160, 130, .1, .12, 20))
put(starts[4] + 2.0, tone(800, 2500, .6, .15, 4))
for k in range(8): put(starts[5] + 1 + k * 1.1, tone(rng.uniform(400, 800), rng.uniform(800, 1400), .06, .1, 40))
put(starts[6] + 1.5, tone(150, 80, .3, .4, 10)); thud(starts[6] + 1.55); quack(starts[6] + 2.6); ding(L(6, 1) + .2)
