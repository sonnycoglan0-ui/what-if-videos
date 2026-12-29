put(starts[0] + .5, tone(400, 900, 4.0, .08, .5)); put(starts[0] + .5, tone(403, 905, 4.0, .06, .5))   # saucer warble
noise_sweep(starts[0] + 4.5, 1.2, 300, 100, .15, "hump"); thud(starts[0] + 5.5)
put(starts[1] + 1, tone(260, 390, 2.0, .08, .8))
for k in range(4): put(starts[2] + 2.0 + k * 3, tone(900, 700, .12, .12, 10))   # pigeon coo-ish
put(L(2, 1) + 1.2, tone(500, 900, .3, .15, 6))
put(starts[3] + .6, tone(700, 1200, .4, .1, 4)); put(L(3, 1) + .3, tone(300, 600, .5, .12, 4)); pop(L(3, 1) + 1.4)   # stottie handover
for k in range(6): put(starts[4] + .8 + k * .25, tone(1600 + 200 * (k % 2), 1600 + 200 * (k % 2), .12, .07, 12))   # beep message
noise_sweep(starts[4] + 1, 3, 2000, 5000, .06, "hump")
put(starts[5] + .8, tone(330, 330, 3, .06, .5)); put(starts[5] + .8, tone(495, 495, 3, .04, .5))   # record hum
quack(starts[6] + 3.0); ding(L(6, 1) + .2); ding(L(6, 1) + 1.0)
