put(L(0, 1) + .4, tone(900, 2000, .12, .3, 20))                    # pop
noise_sweep(starts[1] + .2, 9.5, 200, 700, .12, "hump")            # waves
for k in range(3): put(starts[2] + .8 + k * 1.6, tone(110, 100, .4, .05, 4))
put(starts[2] + 1.0, tone(2500, 2500, .02, .3, 200))                # torch click
put(L(3, 1) + .2, tone(70, 50, 3, .2, .8))                         # wobble rumble
for k in range(8): put(starts[4] + 1.0 + k * .5, tone(1200 + 200 * (k % 3), 1500, .04, .06, 60))
put(L(4, 1) + 1.6, tone(500, 200, .5, .2, 5))                      # sad trombone-ish
noise_sweep(starts[5] + .5, 2.8, 300, 2500, .2, "rise"); put(starts[5] + 3.2, tone(60, 25, 3, .8, 1.2))   # impact
quack(starts[6] + 1.5); ding(L(6, 1) + .2)
