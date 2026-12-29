noise_sweep(L(0, 1) + .2, 1.2, 2500, 300, .2, "hump"); put(L(0, 1) + .3, tone(900, 200, 1.0, .25, 3))   # shrinking zap
put(L(0, 1) + 3.0, tone(140, 90, .8, .35, 3)); noise_sweep(L(0, 1) + 3.0, 1.5, 200, 600, .2, "hump")    # cat purr/rumble
noise_sweep(starts[1] + .2, 8, 300, 800, .09, "hump")                                                    # breeze
put(L(1, 1) + 3.0, tone(600, 900, .12, .15, 20))                                                          # soft landing
put(L(2, 1) + 2.3, tone(150, 300, .6, .25, 4)); ding(L(2, 1) + 3.4)                                       # heave + ding
for k in range(3): put(starts[3] + 1.0 + k * .15, tone(500, 300, .1, .2, 20))                             # blorp
for k in range(14): put(L(3, 1) + rng.uniform(0, 4.5), tone(rng.uniform(250, 500), 150, .12, .2, 15))   # big drops
thud(L(3, 1) + 3.9)
for k in range(10): put(starts[4] + .6 + k * .45, tone(220 + 40 * (k % 3), 160, .07, .14, 30))          # munching
noise_sweep(L(4, 1) + 1.0, 1.0, 2000, 300, .15, "hump")                                                   # blur whoosh
for k in range(24): put(starts[5] + .3 + k * .4, tone(1700, 1700, .015, .05, 120))                        # tiny ant footsteps
quack(L(6, 0) + 1.5); ding(L(6, 1) + .2)
