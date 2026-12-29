put(starts[0] + .5, tone(55, 40, 5, .25, .5)); noise_sweep(starts[0] + 1, 5, 200, 800, .1, "hump")   # rumbling eruptions
put(starts[1] + 1, tone(90, 70, 6, .08, .3))                                                       # lava bubbling hum
for k in range(5): put(starts[1] + 1.5 + k * 1.3, tone(300, 150, .15, .08, 8))
put(starts[2] + .6, tone(784, 659, .5, .12, 4)); put(starts[2] + 1.1, tone(659, 523, .6, .12, 4))     # airport chime
put(starts[3] + 1, tone(260, 390, 2.0, .08, .8))
noise_sweep(starts[4] + .5, 8, 300, 600, .05, "hump")                                               # cold wind
put(starts[5] + 1, tone(80, 70, 6, .1, .4))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
