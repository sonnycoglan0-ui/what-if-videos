click = L(0, 1) + .9
put(click, tone(2500, 2500, .02, .4, 200)); put(click + .02, tone(600, 120, .6, .25, 5))   # click + tape-stop
for k in range(3): put(starts[1] + 1 + k * 1.2, tone(80, 80, .3, .06, 4))
put(L(1, 1) + .3, tone(400, 60, 1.2, .2, 2))
for k in range(5): put(starts[2] + 1.2 + k * .6, tone(160, 120, .2, .2, 10))              # straining
put(L(3, 1) + 2.1, tone(300, 700, .15, .2, 12))                                            # chip grab
put(starts[4] + 1.5, tone(200, 80, .2, .2, 20)); put(starts[4] + 3.6, tone(800, 1200, .1, .15, 20))   # telly off, swap
for k in range(6): put(L(5, 1) + .4 + k * .45, tone(1800, 1800, .03, .08, 80))            # clock ticks
put(starts[6] + 1.0, tone(2500, 2500, .02, .4, 200)); put(starts[6] + 1.02, tone(120, 600, .5, .25, 5))  # unpause
for k in range(3): put(starts[6] + 1.4 + k * .22, tone(1500, 900, .12, .15, 15))          # gull squawk
quack(L(4, 1) + 2.4); ding(L(6, 1) + .2)
