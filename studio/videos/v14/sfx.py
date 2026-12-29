put(L(0, 1) + .2, tone(400, 80, 2.5, .3, 1)); noise_sweep(L(0, 1), 3, 900, 150, .25, "hump")   # giant plughole glug
for k in range(4): put(L(0, 1) + .3 + k * .35, tone(250, 120, .2, .2, 10))
noise_sweep(starts[1] + .4, 9, 150, 500, .08, "hump")                                        # desolate wind
for k in range(12): put(starts[2] + .3 + k * .45, tone(130, 100, .06, .15, 30))              # footsteps
for k in range(10): put(L(3, 1) + .4 + k * .14, tone(4000, 3000, .02, .06, 100))             # vinegar shakes
noise_sweep(starts[4] + .3, 8, 200, 600, .1, "hump")
put(L(4, 1) + 3.2, tone(400, 180, .8, .18, 2))                                                 # gutted
noise_sweep(starts[5] + 1.0, 10, 100, 900, .35, "hump"); put(L(5, 1) + .2, tone(55, 40, 4, .5, .6))  # flood roar
noise_sweep(starts[6], 8, 200, 900, .12, "hump"); quack(starts[6] + 2.0); ding(L(6, 1) + .2)   # waves back
