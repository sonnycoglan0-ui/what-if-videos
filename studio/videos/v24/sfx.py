for k in range(8): put(starts[0] + .5 + k, tone(2000, 2000, .03, .06, 60))      # clock tick
put(starts[1] + 3.0, tone(900, 700, .15, .15, 12)); put(starts[1] + 3.4, tone(1800, 600, .2, .2, 10))   # mug clatter
put(L(1, 1) + 1.2, tone(300, 90, .45, .3, 6)); thud(L(1, 1) + 1.7)              # face-plant
for k in range(4): put(starts[2] + 2.0 + k * 2.6, tone(150, 120, .5, .12, 3))  # snore blips on microsleeps
for k in range(10): put(starts[3] + .5 + k * .35, tone(1400, 1400, .03, .07, 60))   # calendar flicks
put(L(4, 1) + .6, tone(200, 140, .3, .2, 6)); put(L(4, 1) + 1.0, tone(500, 300, .2, .2, 8))   # bin lid
for k in range(8): thud(L(4, 1) + 1.5 + k * .6)
for k in range(5): put(starts[5] + 1 + k * 1.4, tone(2500, 3500, .12, .06, 20))   # dolphin clicks
put(starts[6] + 1.0, tone(150, 120, 1.0, .1, 2))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
