for k in range(10): put(starts[0] + rng.uniform(.2, 7), tone(220 + rng.uniform(-20, 20), 230, .6, .04, 1))   # buzzing
put(L(0, 1) + 2.6, tone(800, 300, .2, .2, 12)); pop(L(0, 1) + 2.7)          # bees vanish
for k in range(6): put(starts[1] + 1 + k * 1.3, tone(240, 250, .8, .05, 1))  # buzz
put(L(2, 1) + 1.4, tone(600, 200, .3, .2, 8))                                  # almonds shrink
noise_sweep(starts[3] + .3, 5, 300, 800, .05, "hump")                          # wind in wheat
put(L(3, 1) + 2.6, tone(300, 90, .45, .3, 6)); thud(L(3, 1) + 3.0)             # phew flop
put(starts[4] + 1.5, tone(1200, 1500, .1, .1, 30)); put(starts[4] + 3.5, tone(1500, 1800, .1, .1, 30))   # price ticks
put(L(4, 0) + 7.6, tone(180, 140, .8, .25, 2))                                 # moo
put(starts[5] + 1, tone(260, 390, 2.0, .08, .8))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
