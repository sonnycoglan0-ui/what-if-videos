def blub(t0, k=6):
    for j in range(k): put(t0 + j * .11 + rng.uniform(0, .05), tone(rng.uniform(300, 700), rng.uniform(700, 1400), .06, .14, 40))
noise_sweep(0, 3.5, 200, 900, .12, "hump")                  # splash in
blub(.6, 8); blub(L(0, 1) + 2.0, 5); quack(L(0, 1) + 2.3)
blub(starts[1] + 2.0, 4); boing(L(1, 1) + 3.2)                 # gills go massive
for k in range(8): blub(starts[2] + .4 + k * .5, 2)
put(L(2, 1) + .6, tone(600, 300, .4, .15, 4)); put(L(2, 1) + 2.1, tone(300, 700, .15, .2, 15))
noise_sweep(starts[3] + .2, 9, 150, 500, .14, "hump")       # cold murk
put(L(4, 2) - .2 + .5, tone(110, 55, .5, .7, 5)); thud(L(4, 2) + .5)   # car lands
put(L(5, 1) + 2.5, tone(70, 60, 1.5, .5, 1.2))               # something big
blub(starts[6] + 1.0, 4); ding(starts[6] + .6); quack(starts[6] + 3.0)
