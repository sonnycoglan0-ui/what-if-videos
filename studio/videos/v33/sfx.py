put(starts[0] + .5, tone(600, 620, 7, .05, .2)); put(starts[0] + .5, tone(612, 640, 7, .04, .2))   # whine
put(starts[1] + .5, tone(580, 600, 5, .07, .2)); put(L(1, 1) + .3, tone(200, 150, .6, .15, 3))
put(starts[2] + .5, tone(620, 640, 3, .05, .3)); put(L(2, 1) + .5, tone(700, 900, .3, .1, 6))
for k in range(3): put(starts[3] + 1 + k * 2, tone(400, 900, .25, .1, 6)); put(starts[3] + 1.9 + k * 2, tone(300, 150, .2, .12, 8))   # fish splash
put(L(3, 1) + .5, tone(1200, 300, .15, .15, 20))                                                            # frog tongue thwip
for k in range(20): put(starts[4] + .4 + k * .12, tone(1000 + 40 * k, 1000 + 40 * k, .04, .04, 40))       # tally pops
put(L(5, 1) + .3, tone(200, 200, .8, .06, 3)); put(L(5, 1) + 2.4, tone(400, 200, .5, .15, 5))              # holds breath... gasp
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
