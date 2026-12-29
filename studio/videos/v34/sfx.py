put(starts[0] + 1, tone(523, 784, 1.5, .08, 1)); ding(starts[0] + 2.5)
for k in range(9): put(starts[1] + .5 + k * .33, tone(300 + 30 * k, 300 + 30 * k, .06, .06, 30))   # books stacking
put(L(1, 1) + .6, tone(523, 523, .25, .1, 6)); put(L(1, 1) + .9, tone(659, 659, .25, .1, 6)); put(L(1, 1) + 1.2, tone(784, 784, .6, .12, 3))   # fanfare
put(starts[2] + 1, tone(330, 220, 3.0, .07, .5))
for k in range(12): put(starts[3] + .4 + k * .4, tone(600 + 50 * (k % 4), 650, .06, .05, 30))      # crowd pops
put(starts[4] + 1, tone(80, 60, 5, .12, .4)); noise_sweep(L(4, 1), 2, 300, 2000, .12, "rise")     # rocket off
put(starts[5] + 1, tone(260, 390, 2.0, .08, .8))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
