off = L(0, 1)
put(off, tone(1000, 200, .4, .35, 4)); noise_sweep(off, 2.0, 200, 1200, .15, "hump")       # power-down
for k in range(5): put(off + k, tone(1400, 1400, .05, .12, 50))                               # countdown beeps
rise = L(2, 1) - 1.0
noise_sweep(rise, 5, 300, 2500, .16, "rise")
put(L(3, 1) + .6, tone(200, 1000, .3, .3, 5)); put(L(3, 1) + 1.15, tone(400, 200, .12, .4, 15))   # gravity back + pint splash
blips(L(3, 1) + 1.2, 6, 900)
put(starts[4] + L(4, 0) - starts[4] + 4.5, tone(1800, 900, .08, .4, 30))                     # ear pop
put(starts[5] + 3.0, tone(500, 800, .2, .2, 6))
noise_sweep(starts[6], 1.6, 3000, 300, .2, "rise"); boing(starts[6] + 1.6); thud(starts[6] + 3.5); quack(starts[6] + 4.4)
