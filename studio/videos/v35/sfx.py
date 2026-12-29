noise_sweep(starts[0] + .5, 6, 200, 500, .05, "hump")                                # empty wind
for k in range(6): put(starts[1] + 1 + k * 1.1, tone(300, 120, .2, .1, 10))         # power-down clunks
put(L(1, 1) + .5, tone(400, 60, 1.2, .15, 2))
for k in range(8): put(starts[2] + .5 + k * .35, tone(900, 600, .08, .06, 20))      # crisp packets
put(L(2, 1) + .4, tone(300, 200, .5, .1, 4))
for k in range(4): put(starts[3] + 1 + k * 1.6, tone(2200, 2600, .2, .04, 8))       # birdsong chirps
put(starts[4] + 1, tone(260, 390, 2.0, .08, .8))
put(starts[5] + 1.5, tone(400, 250, 1.5, .08, 1.5))                                  # distant howl
quack(starts[6] + 3.5); ding(L(6, 1) + .2)
