n = N; x = np.arange(n) / SR
rainn = lp(rng.standard_normal(n), 3500) - lp(rng.standard_normal(n), 600)
fx += rainn * .045 * np.clip(x / 1.0, 0, 1)                 # steady rain bed all the way through
for k in range(25): put(rng.uniform(1, D - 2), tone(rng.uniform(1500, 3000), 900, .03, .05, 80))   # drips
noise_sweep(starts[2] + .5, 7, 200, 700, .15, "hump")      # flood rush
quack(starts[2] + 3.0)
for k in range(6): put(starts[3] + 2 + k * .7, tone(300, 200, .15, .08, 10))
for k in range(8): put(starts[4] + .6 + k * .5, tone(500 + 80 * (k % 3), 300, .12, .15, 15))       # ribbit-ish
put(L(5, 0) + 2.0, tone(80, 50, 1.0, .25, 3))              # dino rumble
for k in range(3): put(starts[6] + 1.2 + .95 + k * 2.4, tone(300, 120, .3, .3, 8))                 # splashes
ding(L(6, 1) + .2)
