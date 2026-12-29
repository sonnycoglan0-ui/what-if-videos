put(L(0, 2) + .9, tone(500, 900, .3, .3, 6)); noise_sweep(L(0, 2) + 1.0, 1.5, 300, 2500, .2, "rise")   # jump + falling whoosh
noise_sweep(starts[2] + .3, META_DUR := 9.0, 400, 3000, .14, "rise")                                     # speeding up
noise_sweep(starts[3], 6.0, 3000, 300, .14, "hump")                                                       # slowing
for k in range(4): put(starts[4] + .6 + k * .7, tone(1800, 1800, .03, .12, 120))                          # clock ticks
put(L(4, 1) - .1, tone(200, 600, .25, .35, 8)); quack(L(4, 1) + 1.6)                                     # splash-pop, quack
for k in range(6): noise_sweep(L(5, 1) + k * .8, .7, 600, 1400, .1, "hump")                               # yo-yo whooshes
put(L(5, 1) + 4.8, tone(1200, 1200, .25, .2, 4)); put(L(5, 1) + 5.1, tone(1500, 1500, .4, .2, 4))         # oven ding
ding(starts[6] + 1.0)
