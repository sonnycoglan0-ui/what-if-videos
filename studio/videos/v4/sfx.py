for k in range(4): put(L(0, 1) + 1.0 + k * .7, tone(1800, 1200, .06, .1, 40))     # drips
noise_sweep(starts[1] + .3, 4, 400, 900, .1, "hump")
noise_sweep(L(1, 1) + .3, 3.5, 200, 900, .18, "rise")                                # rising water
noise_sweep(starts[2] + .6, 3.5, 200, 900, .16, "rise")
put(L(2, 1) + 2.9, tone(600, 400, .15, .15, 10))
noise_sweep(starts[3] + .8, 4, 200, 700, .14, "hump"); put(L(3, 1) + 1.6, tone(400, 700, .15, .15, 10))
noise_sweep(starts[4] + .4, 5, 200, 800, .14, "hump")
ding(starts[6] + .8); quack(starts[6] + 2.2)
