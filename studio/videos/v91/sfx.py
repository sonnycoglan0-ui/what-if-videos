import math
put(L(0, 1), tone(392, 262, 1, .08, 2))
pop(starts[1] + 1.2)
ding(starts[2] + 1.2)
for k in range(6): put(starts[3] + .8 + .12 * k, tone(900, 700, .05, .06, 30))
for k in range(20): put(starts[4] + .5 + .1 * k, tone(1800 + 200 * math.sin(k), 1900, .06, .02, 10))
for k in range(4): put(starts[5] + 1 + .2 * k, tone(2000, 2000, .1, .06, 20))
quack(starts[6] + 3.0); ding(L(6, 1) + .2)
