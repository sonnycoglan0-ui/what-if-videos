put(L(0, 1) - .3, tone(80, 160, 1.6, .3, 1.5))                                  # inflate
for k in range(8): put(starts[1] + 1 + k * 1.0, tone(110, 90, .15, .3, 15))     # heavy steps
for k in range(4): put(L(1, 1) + .5 + k * .8, tone(220, 160, .3, .15, 8))       # puffing
put(starts[2] + 1.5, tone(150, 60, 2.5, .25, 1.2))                              # squash
noise_sweep(starts[3] + .8, 4.5, 300, 1500, .25, "hump"); put(L(3, 1) + .8, tone(300, 80, 1.2, .3, 2)); thud(starts[3] + 7.8)
noise_sweep(starts[4] + .4, 8, 200, 600, .08, "hump")
put(starts[5] + 1, tone(330, 330, 6, .05, .3))
put(starts[6] + 1.0, tone(300, 200, .8, .15, 2)); quack(starts[6] + 2.4); ding(L(6, 1) + .2)
