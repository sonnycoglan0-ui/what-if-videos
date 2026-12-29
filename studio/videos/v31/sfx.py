for k in range(3): put(starts[0] + 2 + k * 1.0, tone(60, 50, .3, .3, 6)); thud(starts[0] + 2 + k * 1.0)   # giant footsteps
put(starts[1] + 1.0, tone(400, 400, .1, .08, 20)); put(L(1, 1) + .8, tone(300, 600, .6, .1, 3))
put(starts[2] + 1.5, tone(1200, 200, .3, .25, 12)); noise_sweep(starts[2] + 1.6, 1, 3000, 300, .2, "hump")   # crack
put(starts[3] + .6, tone(60, 60, .15, .2, 10)); put(starts[3] + 1.4, tone(60, 60, .15, .2, 10))             # heartbeat
put(L(3, 1) + 1.4, tone(400, 80, 1.0, .25, 3)); put(L(3, 1) + 2.6, tone(50, 30, .8, .45, 2))                # timber... boom
put(starts[4] + 1, tone(120, 90, 2.5, .1, .5))                                                              # whale call
put(starts[5] + 1, tone(260, 390, 2.0, .08, .8))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
