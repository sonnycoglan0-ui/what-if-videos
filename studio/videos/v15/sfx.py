def zap(t0):
    put(t0, tone(300, 2400, .5, .25, 3)); noise_sweep(t0, .6, 1500, 5000, .15, "hump")
    for k in range(6): put(t0 + .1 + k * .07, tone(2000 + 300 * k, 2600, .04, .08, 60))
noise_sweep(starts[0] + 2.6, 3, 150, 400, .1, "hump")          # traffic
zap(L(0, 2) + .4)
put(starts[1] + .4, tone(200, 200, 10, .05, .15))              # scanner hum
for k in range(10): put(starts[1] + .5 + k * 1.0, tone(900, 1400, .3, .06, 6))
for k in range(8): put(starts[2] + 1 + k * 1.0, tone(1800, 1800, .03, .07, 80))    # slow ticks
put(L(3, 0) + 2.0, tone(500, 400, .15, .15, 10)); put(L(3, 0) + 2.3, tone(400, 500, .15, .15, 10))
put(starts[4] + 1.0, tone(1200, 1200, 11, .04, .2))           # beam tone
zap(starts[5] + .1); zap(starts[5] + 2.3); zap(L(5, 1) - .2)
zap(starts[6] + 2.3); quack(starts[6] + 2.9); ding(L(6, 1) + .2)
