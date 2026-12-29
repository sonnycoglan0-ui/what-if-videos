def roar(t0, dur=1.2, amp=.35):
    n = int(dur * SR); x = np.arange(n) / SR; wn = rng.standard_normal(n)
    put(t0, (lp(wn, 500) + .5 * np.sin(2 * np.pi * np.cumsum(90 + 30 * np.sin(x * 9)) / SR)) * np.sin(np.pi * x / dur) * amp)
def stomp(t0): put(t0, tone(60, 35, .35, .5, 7))
for k in range(4): stomp(L(0, 1) + .4 + k * .55)
roar(L(0, 2) - .1, 1.0, .3)
noise_sweep(starts[1] + .4, 3.0, 300, 3000, .2, "rise"); put(L(1, 0) + 3.0, tone(70, 28, 2.5, .8, 1.5))   # asteroid + boom
blips(starts[2] + 1.2, 3, 2500); put(L(2, 1) + 4.0, tone(800, 300, .3, .15, 8))
for k in range(4): stomp(starts[3] + .5 + k * .9)
noise_sweep(starts[3] + .3, 5, 300, 600, .1, "hump")         # metro rumble
for k in range(4): put(L(3, 1) + 1.5 + k * .17, tone(180, 90, .08, .35, 30))   # chomp chomp
for k in range(3): put(L(4, 1) + .5 + k * .25, tone(1500, 900, .12, .18, 15))  # gull squawks
noise_sweep(L(4, 1) + .8, 1.2, 600, 2000, .15, "hump")
for k in range(3): blips(starts[5] + 1.2 + k * .8, 1, 1200)
for k in range(5): stomp(starts[6] + .4 + k * 1.0)
quack(L(3, 0) + 2.0); ding(L(6, 1) + .2)
