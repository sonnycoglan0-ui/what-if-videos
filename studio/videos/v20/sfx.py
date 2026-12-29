noise_sweep(.2, 8, 200, 600, .08, "hump")
n = N; xx = np.arange(n) / SR; fx += lp(rng.standard_normal(n), 250) * .05 * ((xx > starts[1]) & (xx < starts[6]))   # constant hot rumble on the surface
put(starts[1] + 2.0, tone(900, 300, 2.0, .15, 1.5))                       # sizzle
put(starts[2] + 1.0, tone(200, 60, 1.2, .35, 3)); put(starts[2] + 1.6, tone(600, 300, .2, .2, 10))   # squash
for k in range(25): put(starts[3] + rng.uniform(.3, 7), tone(2400, 1600, .05, .07, 50))             # hiss drops
noise_sweep(L(3, 1) + .3, 2, 3000, 6000, .15, "hump")
put(starts[4] + 1, tone(260, 390, 2.0, .1, .8))
for k in range(5): put(starts[5] + 2 + k * .6, tone(1400, 1400, .03, .08, 80))
put(starts[6] + 1.6, tone(200, 100, .6, .2, 4)); quack(starts[6] + 3.0); ding(L(6, 1) + .2)
