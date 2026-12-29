noise_sweep(.2, 4, 500, 900, .1, "hump")                     # winter wind
for k in range(4): put(L(0, 1) + .9 + k * .8, tone(900, 1300, .05, .12, 30))   # calendar flips
put(L(0, 2) - .5, tone(300, 180, .9, .15, 2))                # yawn-ish
for k in range(6): put(starts[1] + 1.5 + k * (.6 + k * .25), tone(60, 50, .18, .35, 10))  # slowing heartbeat
for k in range(10): put(L(2, 1) + .4 + k * .45, tone(220 + 40 * (k % 3), 160, .07, .18, 30))  # munching
blips(L(3, 0) + 1, 3, 600); quack(starts[3] + 2.5)
thud(L(4, 1) - .2 + .3)
noise_sweep(starts[5] + .2, 3.0, 300, 2000, .15, "hump")     # rocket
ding(starts[6] + 1.0); quack(L(6, 1) + .5)
