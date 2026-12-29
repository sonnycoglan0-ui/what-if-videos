noise_sweep(.3, 3.5, 300, 1800, .1, "hump")
for k in range(8): put(starts[1] + 1.0 + k * .55, tone(2200 + 300 * (k % 4), 1800, .08, .08, 30))   # icy tinkles
put(L(2, 1) + 1.0, tone(300, 600, .2, .2, 8))
for k in range(5): put(L(3, 1) + .3 + k * .12, tone(900 + 80 * k, 900, .05, .1, 50))
put(L(4, 1) + .8, tone(200, 400, .3, .2, 6))
noise_sweep(starts[5] + .6, 1.6, 300, 3000, .2, "rise"); thud(L(5, 1) + .9); blips(L(5, 1) + 1.0, 4, 2200)
quack(starts[6] + 2.0); ding(starts[6] + 1.0)
