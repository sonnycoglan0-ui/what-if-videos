put(starts[0] + 2.8, tone(1200, 1200, .08, .15, 30))                      # button press
noise_sweep(starts[0] + 3.0, 4, 150, 900, .1, "rise")                     # lift whoosh up
put(starts[1] + 1.0, tone(80, 160, 8.0, .08, .3))                         # long climb hum
put(starts[2] + 1.8, tone(1800, 300, .25, .3, 12)); noise_sweep(starts[2] + 1.8, .4, 2000, 300, .2, "hump")   # SNAP
put(starts[3] + .5, tone(110, 110, 6.0, .05, .2))                         # cabin hum
put(L(3, 1) + .4, tone(500, 250, .25, .12, 6))                            # sandwich unwrap boop
put(starts[4] + 1, tone(260, 390, 2.0, .1, .8))
put(starts[5] + 1.5, tone(70, 50, 2.5, .2, 1.5)); noise_sweep(starts[5] + 1.5, 2.5, 100, 800, .1, "hump")   # rocket roar
put(starts[6] + 1.0, tone(1320, 1320, .5, .15, 3)); put(starts[6] + 1.25, tone(1047, 1047, .7, .15, 3))     # lift ding-dong
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
