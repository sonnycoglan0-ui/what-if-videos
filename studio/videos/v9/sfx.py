noise_sweep(.3, 4, 300, 2200, .15, "hump")                     # rocket
for k in range(6): put(L(0, 1) + .4 + k * .3, tone(900 + 100 * k, 900, .03, .07, 60))   # counter ticks
j = L(1, 1) + 1.0
put(j, tone(180, 500, .8, .3, 2)); noise_sweep(j, 2.4, 300, 900, .1, "hump")             # slow floaty boing
put(j + 2.6, tone(700, 300, .2, .2, 12)); put(j + 3.0, tone(120, 80, .2, .25, 12))      # swish + bounce
# scene 2: silence gag — duck music hard under the scream
put(starts[3] + L(3, 1) - starts[3] + 1.6, tone(400, 150, 1.5, .12, 1.5))               # sun sets
for k in range(4): put(L(3, 1) + 2.6 + k * .5, tone(2400, 1800, .08, .07, 30))          # frosty tinkles
for k in range(8): put(starts[4] + .2 + k * .8, tone(140, 110, .06, .15, 30))           # crunchy steps
put(L(4, 1) + 2.0, tone(500, 300, .25, .1, 10))                                          # sniff
for k in range(6): put(starts[5] + .4 + k * .9, tone(130, 100, .06, .12, 30))
ding(L(5, 1) + .2)
put(L(6, 0) + 5.6, tone(300, 200, .5, .15, 3)); quack(starts[2] + 1.2); ding(L(6, 1) + .2)
