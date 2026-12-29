"""Voice + plugin music bed (ducked, cut on 'click') + gag sfx, then plugin loudness fit to -16 LUFS / TP <= -1.5."""
import numpy as np, soundfile as sf, json, subprocess, sys, os
from scipy.signal import fftconvolve, lfilter
sys.path.insert(0, os.path.abspath("../../engine"))
from audio_level import fit, loudnorm_json
SR = 44100
M = json.load(open("meta.json")); starts = np.cumsum([0] + [m["dur"] for m in M]); D = starts[-1] + .8
N = int(D * SR); T = np.arange(N) / SR; rng = np.random.default_rng(3)
L = lambda i, k: starts[i] + M[i]["lines"][k][0]

subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "bed.m4a", "-ac", "1", "-ar", str(SR), "bed.wav"], check=True)
bed = sf.read("bed.wav")[0]; bed = np.pad(bed, (0, max(0, N - len(bed))))[:N]

voice = np.concatenate([sf.read(f"a{i}.wav")[0] for i in range(len(M))])
voice = np.interp(T, np.arange(len(voice)) / 24000, voice, right=0)

# ducking (attack ~40 ms, release ~500 ms) ~8 dB under speech
ve = np.convolve(np.abs(voice), np.ones(1764) / 1764, "same"); g = np.where(ve > .008, .4, 1.0)
a_att, a_rel = np.exp(-1 / (.04 * SR)), np.exp(-1 / (.5 * SR)); env = np.empty(N); y = 1.
for n in range(0, N, 64):  # coarse smoothing loop
    tgt = g[n]; k = a_att ** 64 if tgt < y else a_rel ** 64; y = tgt + (y - tgt) * k; env[n:n + 64] = y
cut = np.ones(N)
music = bed * env * cut * .55

fx = np.zeros(N)
def put(t0, s):
    i = int(t0 * SR); e = min(N, i + len(s))
    if 0 <= i < N: fx[i:e] += s[:e - i]
def lp(x, c): a = np.exp(-2 * np.pi * c / SR); return lfilter([1 - a], [1, -a], x)
def tone(f0, f1, dur, amp, decay=6):
    n = int(dur * SR); x = np.arange(n) / SR; fr = f0 * (f1 / f0) ** (x / dur)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-x * decay) * np.minimum(1, x / .005) * amp
ir_n = int(2.5 * SR); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 2.5); ir /= np.abs(ir).sum() / 14

def noise_sweep(t0, dur, c0, c1, amp, shape="rise"):
    n = int(dur * SR); x = np.arange(n) / SR; wn = rng.standard_normal(n); kk = x / dur
    e = kk ** 2 if shape == "rise" else np.sin(np.pi * kk)
    put(t0, (lp(wn, c0) * (1 - kk) + lp(wn, c1) * kk) * e * amp)
def boing(t0): put(t0, tone(160, 620, .45, .35, 4))
def thud(t0): put(t0, tone(90, 45, .4, .6, 7)); put(t0 + .05, lp(rng.standard_normal(int(.25 * SR)), 600) * np.exp(-np.arange(int(.25 * SR)) / SR * 12) * .4)
def pop(t0): put(t0, tone(300, 900, .12, .3, 18))
def quack(t0): put(t0, tone(700, 520, .09, .25, 25)); put(t0 + .12, tone(640, 480, .12, .25, 20))
def ding(t0): put(t0, tone(523, 523, .3, .12, 6)); put(t0 + .25, tone(659, 659, .35, .1, 6))
def blips(t0, k=5, f=1500): [put(t0 + j * .09, tone(f, f, .04, .1, 60)) for j in range(k)]
def cheer(t0, dur=2.2):
    n = int(dur * SR); x = np.arange(n) / SR; ch = lp(rng.standard_normal(n), 2500) - lp(rng.standard_normal(n), 400)
    put(t0, ch * np.sin(np.pi * x / dur) * (1 + .3 * np.sin(x * 23)) * .25)
exec(open("sfx.py").read())
fx = fx * .7 + fftconvolve(fx, ir)[:N] * .3

out = voice + music + fx
out *= np.clip((D - T) / 1.0, 0, 1)
out /= max(1, np.abs(out).max() / .95)
sf.write("mix_raw.wav", np.stack([out, out], 1), SR)

def measure(chain):
    af = (chain + "," if chain else "") + "loudnorm=print_format=json"
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", "mix_raw.wav", "-af", af, "-f", "null", "-"], capture_output=True, text=True)
    return loudnorm_json(r.stderr)
chain = fit(measure)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", "mix_raw.wav", "-af", chain, "-ar", "44100", "aud.wav"], check=True)
print("final", measure("") and None, chain)
