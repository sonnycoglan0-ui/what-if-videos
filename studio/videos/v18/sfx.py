put(L(0, 1) + .5, tone(500, 380, .12, .25, 25)); put(L(0, 1) + .65, tone(500, 380, .12, .25, 25))   # woof woof
put(L(0, 1) + 1.8, tone(700, 900, .4, .15, 6))                                                      # meh-ow
for k in range(6): put(starts[1] + .6 + k * 1.4, tone(2500, 4200, .25, .1, 8))                     # dolphin whistles
noise_sweep(starts[1] + .3, 9, 200, 700, .1, "hump")
for k in range(6): put(starts[2] + 1 + k * .35, tone(1800, 1500, .06, .12, 40))                     # alarm chirps
n = int(9 * SR); xx = np.arange(n) / SR; put(starts[3] + .2, np.sin(2 * np.pi * 220 * xx + 3 * np.sin(2 * np.pi * 9 * xx)) * .04 * np.sin(np.pi * xx / 9))   # buzzing
put(starts[4] + 1.0, tone(40, 35, 4, .6, .6))                                                        # rumble
put(L(5, 1) + .4, tone(600, 900, .35, .2, 5)); put(L(5, 1) + 1.2, tone(650, 1000, .4, .2, 5))       # meows
put(starts[6] + .8, tone(500, 380, .12, .25, 25)); put(starts[6] + 1.6, tone(700, 900, .4, .15, 6)); quack(starts[6] + 2.6); ding(L(6, 1) + .2)
