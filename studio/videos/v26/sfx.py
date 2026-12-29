put(starts[0] + 1, tone(260, 390, 2.0, .08, .8))
for k in range(5): put(starts[1] + 1 + k * .9, tone(180, 160, .15, .12, 8))      # trudging steps
put(L(1, 1) + 2.5, tone(300, 200, .4, .1, 4))
noise_sweep(starts[2] + 2.5, 3, 200, 600, .08, "hump")                            # sloshing seas
put(starts[3] + .6, tone(600, 1200, .8, .12, 3)); ding(starts[3] + 1.4)          # sun switches on
put(starts[4] + 1.0, tone(900, 200, 1.2, .2, 2)); thud(L(4, 1) + 1.0)            # falls off the edge
put(starts[5] + .6, tone(523, 523, .4, .08, 4)); put(starts[5] + 1.0, tone(659, 659, .5, .08, 4))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
