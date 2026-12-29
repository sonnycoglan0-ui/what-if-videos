def flap(t0, n=6, gap=.1):
    for k in range(n): noise_sweep(t0 + k * gap, .09, 500, 1600, .07, "hump")
def whoosh(t0, d=1.2, a=.18): noise_sweep(t0, d, 300, 2500, a, "hump")
flap(5.0, 20, .1); whoosh(5.8, 2.2, .2)
flap(starts[1] + 1.0, 8, .14); thud(L(1, 1) + 2.2); put(L(1, 1) + 2.2, tone(300, 150, .2, .3, 10))
for k in range(5): put(L(2, 1) + .6 + k * .63, tone(180, 140, .12, .2, 18))                 # flex grunts
whoosh(starts[3] + .2, 6, .14); put(starts[3] + 1.5, tone(110, 95, 5, .08, .3))             # wind + distant jet
whoosh(L(3, 1) + .8, 2.0, .22)
noise_sweep(starts[4], 9, 150, 500, .1, "hump")                                             # traffic rumble
for k in range(3): put(L(4, 1) + 1.0 + k * .22, tone(1500, 900, .12, .18, 15))             # gull
thud(L(4, 1) + 1.7)
for k in range(30): put(starts[5] + .3 + k * .33, tone(220, 220, .02, .04, 80))            # pedal clicks
noise_sweep(L(5, 1) + 2.4, 1.6, 2500, 400, .3, "hump"); thud(L(5, 1) + 2.5)                # splash
whoosh(starts[6] + .1, 3, .12); quack(starts[6] + 2.0); ding(L(6, 1) + .2)
