"""Música original: ambiental electrónica + sonidos de naturaleza sintetizados.

Uso: python3 music.py <salida.wav> [duracion_seg]
Todo se genera por síntesis (sin samples de terceros): pad, arpegio, bajo,
pulso suave, río (ruido filtrado), viento y cantos de aves.
"""
import sys
import wave
import numpy as np

OUT = sys.argv[1]
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 70.0
SR = 44100
N = int(SR * DUR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)
BPM = 84
BEAT = 60 / BPM
BAR = 4 * BEAT


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lowpass(x, fc):
    """Filtro de un polo aplicado 2 veces (pendiente suave) vía FFT-free IIR."""
    a = np.exp(-2 * np.pi * fc / SR)
    from scipy.signal import lfilter
    y = lfilter([1 - a], [1, -a], x)
    return lfilter([1 - a], [1, -a], y)


def highpass(x, fc):
    return x - lowpass(x, fc)


def env_ar(n, a, r):
    e = np.ones(n)
    na, nr = min(int(a * SR), n // 2), min(int(r * SR), n // 2)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def section(t0, t1, fade=2.0):
    """Envolvente de presencia de una capa entre t0 y t1."""
    e = np.clip((t - t0) / fade, 0, 1) * np.clip((t1 - t) / fade, 0, 1)
    return e


# Progresión: Am9 – Fmaj7 – Cmaj7 – G6 (2 compases cada uno)
CHORDS = [[57, 60, 64, 67, 71], [53, 57, 60, 64, 69], [48, 55, 59, 64, 67], [55, 59, 62, 64, 71]]
ROOTS = [45, 41, 48, 43]
CH_LEN = 2 * BAR

L = np.zeros(N)
R = np.zeros(N)

# ---------------- Pad (saws desafinadas, filtradas, con swell)
pad_l = np.zeros(N)
pad_r = np.zeros(N)
nchunks = int(np.ceil(DUR / CH_LEN))
for c in range(nchunks):
    s, e = int(c * CH_LEN * SR), min(N, int((c + 1) * CH_LEN * SR + 1.5 * SR))
    if s >= N:
        break
    tt = np.arange(e - s) / SR
    ch = CHORDS[c % 4]
    sig_l = np.zeros(e - s)
    sig_r = np.zeros(e - s)
    for m in ch:
        f = midi(m)
        for det, pan in [(-0.12, 0.8), (0.0, 0.5), (0.13, 0.2)]:
            ff = f * 2 ** (det / 12)
            ph = rng.random()
            saw = 2 * ((ff * tt + ph) % 1) - 1
            sig_l += saw * pan
            sig_r += saw * (1 - pan)
    en = env_ar(e - s, 1.6, 1.8)
    pad_l[s:e] += sig_l * en
    pad_r[s:e] += sig_r * en
lfo = 900 + 500 * np.sin(2 * np.pi * t / 16)
# filtro variable aproximado: mezcla de dos lowpass
pad_l = lowpass(pad_l, 700) * (lfo / 1400) + lowpass(pad_l, 1500) * (1 - lfo / 1400)
pad_r = lowpass(pad_r, 700) * (lfo / 1400) + lowpass(pad_r, 1500) * (1 - lfo / 1400)
pad_amp = 0.022 * (0.55 + 0.45 * section(0, DUR, 6))
L += pad_l * pad_amp
R += pad_r * pad_amp

# ---------------- Arpegio pluck con delay estéreo
arp = np.zeros(N)
step = BEAT / 2
pattern = [0, 2, 1, 3, 4, 3, 1, 2]
k = 0
tt0 = 8 * BEAT
while tt0 < DUR - 1:
    c = int(tt0 // CH_LEN) % 4
    m = CHORDS[c][pattern[k % 8]] + 12
    f = midi(m)
    n = int(1.2 * SR)
    s = int(tt0 * SR)
    e = min(N, s + n)
    tt = np.arange(e - s) / SR
    tone = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2 * f * tt)
            + 0.12 * np.sin(2 * np.pi * 3 * f * tt)) * np.exp(-tt * 5.5)
    vel = 0.75 + 0.25 * rng.random()
    arp[s:e] += tone * vel
    tt0 += step
    k += 1
arp = lowpass(arp, 3500)
arp_env = section(10, 58, 4) * 0.8 + section(58, DUR, 3) * 0.35
arp *= 0.07 * arp_env
d1, d2 = int(BEAT * 0.75 * SR), int(BEAT * 1.5 * SR)
arp_l = arp.copy()
arp_r = np.zeros(N)
arp_r[d1:] += arp[:-d1] * 0.55
arp_l[d2:] += arp[:-d2] * 0.35
L += arp_l
R += arp_r + arp * 0.4

# ---------------- Sub bajo
bass = np.zeros(N)
for c in range(nchunks):
    s, e = int(c * CH_LEN * SR), min(N, int((c + 1) * CH_LEN * SR))
    if s >= N:
        break
    tt = np.arange(e - s) / SR
    f = midi(ROOTS[c % 4] - 12)
    bass[s:e] = (np.sin(2 * np.pi * f * tt) + 0.2 * np.sin(2 * np.pi * 2 * f * tt)) * env_ar(e - s, 0.3, 0.4)
bass *= 0.035 * section(19, 60, 3)
L += bass
R += bass

# ---------------- Pulso suave (kick + hats)
kick = np.zeros(N)
hats = np.zeros(N)
b = 0
while b * BEAT < DUR:
    tb = b * BEAT
    s = int(tb * SR)
    n = min(int(0.35 * SR), N - s)
    if n <= 0:
        break
    tt = np.arange(n) / SR
    fsweep = 45 + 70 * np.exp(-tt * 30)
    kick[s:s + n] += np.sin(2 * np.pi * np.cumsum(fsweep) / SR) * np.exp(-tt * 9)
    sh = int((tb + BEAT / 2) * SR)
    nh = min(int(0.06 * SR), N - sh)
    if nh > 0:
        hats[sh:sh + nh] += rng.standard_normal(nh) * np.exp(-np.arange(nh) / SR * 70)
    b += 1
kick *= 0.09 * section(27, 56, 1.5)
hats = highpass(hats, 7000) * 0.05 * section(35, 56, 2)
L += kick + hats * 0.8
R += kick + hats

# ---------------- Naturaleza: río, viento y aves
white = rng.standard_normal((2, N))
river_l = lowpass(highpass(white[0], 250), 2200)
river_r = lowpass(highpass(white[1], 250), 2200)
gurgle = 0.7 + 0.3 * np.sin(2 * np.pi * 0.23 * t) * np.sin(2 * np.pi * 0.07 * t + 1)
river_amp = 0.11 * gurgle * (0.6 + 0.4 * section(0, DUR, 5))
L += river_l * river_amp
R += river_r * river_amp
wind = lowpass(rng.standard_normal(N), 400) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 11) ** 2)
L += highpass(wind, 80) * 0.12
R += highpass(wind, 80) * 0.10

for _ in range(int(DUR / 2.6)):
    t0 = rng.uniform(1, DUR - 2)
    pan = rng.uniform(0.15, 0.85)
    f0 = rng.uniform(2600, 4200)
    for j in range(rng.integers(2, 5)):
        s = int((t0 + j * rng.uniform(0.09, 0.16)) * SR)
        n = int(rng.uniform(0.05, 0.11) * SR)
        if s + n >= N:
            continue
        tt = np.arange(n) / SR
        f = f0 * (1 + 0.35 * np.sin(np.pi * tt / tt[-1])) * (1 + 0.04 * np.sin(2 * np.pi * 38 * tt))
        chirp = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / tt[-1]) ** 2
        amp = rng.uniform(0.012, 0.03)
        L[s:s + n] += chirp * amp * (1 - pan)
        R[s:s + n] += chirp * amp * pan

# ---------------- Reverb por convolución (IR de ruido con decaimiento)
from scipy.signal import fftconvolve
ir_n = int(3.2 * SR)
irt = np.arange(ir_n) / SR
ir_l = rng.standard_normal(ir_n) * np.exp(-irt * 1.9)
ir_r = rng.standard_normal(ir_n) * np.exp(-irt * 1.9)
ir_l = lowpass(ir_l, 5000)
ir_r = lowpass(ir_r, 5000)
ir_l /= np.sqrt(np.sum(ir_l ** 2))
ir_r /= np.sqrt(np.sum(ir_r ** 2))
wet_l = fftconvolve(L, ir_l)[:N]
wet_r = fftconvolve(R, ir_r)[:N]
L = 0.72 * L + 0.42 * wet_l
R = 0.72 * R + 0.42 * wet_r

# ---------------- Master: fades, limitador suave, normalización
master = np.clip(t / 2.5, 0, 1) * np.clip((DUR - t) / 4.0, 0, 1)
L *= master
R *= master
st = np.stack([L, R], axis=1)
st /= np.max(np.abs(st)) + 1e-9
st = np.tanh(st * 1.4) / np.tanh(1.4)
st *= 0.89
pcm = (st * 32767).astype(np.int16)
with wave.open(OUT, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("música ok", OUT, DUR, "s")
