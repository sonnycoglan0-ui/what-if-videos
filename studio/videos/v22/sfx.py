noise_sweep(starts[0] + 6.5, 3.5, 200, 1500, .12, "rise")                 # starting the plunge
n = N; xx = np.arange(n) / SR; fx += lp(rng.standard_normal(n), 400) * .05 * ((xx > starts[1]) & (xx < starts[3]))   # wind rush while falling
put(starts[2] + .5, tone(300, 120, 1.0, .15, 2))
noise_sweep(starts[2] + 1, 3, 800, 3000, .1, "hump")
put(L(2, 1) + 3.2, tone(220, 160, .5, .18, 5))                              # phwoar
put(starts[3] + 1.0, tone(60, 45, 4.0, .2, .5))                             # storm rumble
xx2 = (xx > starts[4]) & (xx < starts[5]); fx += lp(rng.standard_normal(n), 150) * .08 * xx2 * np.clip((xx - starts[4]) / 8, 0, 1)
put(starts[4] + 6.0, tone(900, 200, .6, .15, 4))                            # creak
put(starts[5] + 3.2, tone(300, 80, .5, .3, 6)); thud(starts[5] + 3.6)       # dizzy fall over
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
