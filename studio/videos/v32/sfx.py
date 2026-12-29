for k in range(6): put(starts[0] + 2 + k * .45, tone(500, 700, .1, .06, 10))       # wag swishes
put(starts[1] + 1, tone(260, 390, 2.0, .08, .8)); put(L(1, 1) + .5, tone(800, 300, .4, .1, 6))
for k in range(5): put(starts[2] + .8 + k * 1.1, tone(400, 500, .2, .06, 6))
put(starts[2] + 3, tone(700, 900, .3, .1, 6))                                     # cat meow-ish
put(L(3, 1) + 1.4, tone(300, 90, .45, .3, 6)); thud(L(3, 1) + 1.9)                # falls off chair
for k in range(8): put(starts[4] + .5 + k * .35, tone(500, 700, .08, .05, 10))
put(starts[4] + 3.4, tone(500, 200, .5, .12, 4))                                   # nervous tuck
put(starts[5] + 1, tone(500, 900, .3, .1, 6)); put(starts[5] + 1.5, tone(600, 1000, .3, .1, 6))   # monkey ooh
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
