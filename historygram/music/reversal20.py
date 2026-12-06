"""역사 쇼츠용 20초 배경음악: 위기(0~11초) → 정적과 큰 북 → 극적 반전(11.5~20초).

외부 음원 없이 numpy 로 직접 합성하므로 저작권 걱정이 없다.
    python3 historygram/music/reversal20.py  →  assets/music/history_reversal_20s.m4a
"""
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 44100
DUR = 20.0
N = int(SR * DUR)
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "music" / "history_reversal_20s.m4a"
rng = np.random.default_rng(7)


def hz(note):
    """'A2' 같은 음 이름 → 주파수."""
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n = names[note[0]]
    rest = note[1:]
    if rest.startswith("#"):
        n += 1; rest = rest[1:]
    elif rest.startswith("b"):
        n -= 1; rest = rest[1:]
    octave = int(rest)
    return 440.0 * 2 ** ((n + (octave - 4) * 12) / 12)


def place(buf, sig, start):
    i = int(start * SR)
    j = min(N, i + len(sig))
    if i < N:
        buf[i:j] += sig[: j - i]


def env_adsr(n, a, d, s, r):
    t = np.arange(n) / SR
    total = n / SR
    e = np.ones(n) * s
    e[t < a] = t[t < a] / a
    m = (t >= a) & (t < a + d)
    e[m] = 1 - (1 - s) * (t[m] - a) / d
    rel = t > total - r
    e[rel] *= np.clip((total - t[rel]) / r, 0, 1)
    return e


def brass(f, dur, amp=0.12, a=0.35):
    """톱니파 배음을 줄여 쌓은 금관 느낌의 화음 음."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5 * t)
    s = sum(np.sin(2 * np.pi * f * k * t * vib) / k ** 1.3 for k in range(1, 9))
    return amp * s * env_adsr(n, a, 0.3, 0.8, 0.6)


def pluck(f, dur=1.2, amp=0.22):
    """가야금처럼 튕기는 소리: 높은 배음일수록 빨리 사라진다."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.5 + 3 * k)) / k for k in range(1, 7))
    bend = np.exp(-t * 30) * 0.3  # 튕길 때 살짝 높게 시작
    s = s * (1 + bend)
    return amp * s * np.minimum(1, t / 0.003)


def flute(f, dur, amp=0.10):
    """대금 느낌의 숨 섞인 선율."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.4)
    s = np.sin(2 * np.pi * f * t * vib) + 0.25 * np.sin(4 * np.pi * f * t * vib)
    breath = rng.normal(0, 0.08, n)
    return amp * (s + breath) * env_adsr(n, 0.08, 0.2, 0.75, 0.25)


def drum(amp=0.9, f0=110, f1=45, dur=0.9):
    """큰 북: 음높이가 빠르게 떨어지는 사인파 + 짧은 잡음."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 18)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 5)
    hit = rng.normal(0, 1, n) * np.exp(-t * 60) * 0.35
    return amp * (body + hit)


def boom(amp=1.0):
    """반전 직전의 큰 한 방."""
    s = drum(amp, 90, 30, 3.0)
    s[: int(1.5 * SR)] += drum(amp * 0.5, 200, 60, 1.5)
    return s


mix = np.zeros(N)
t_all = np.arange(N) / SR

# ── 1. 위기 (0~11초): 낮은 지속음 + 심장 박동 북 + 불협 떨림 + 바람 ──
crisis = t_all < 11.2
drone = (np.sin(2 * np.pi * hz("A1") * t_all) + 0.6 * np.sin(2 * np.pi * hz("E2") * t_all)
         + 0.3 * np.sin(2 * np.pi * hz("A1") * 2.01 * t_all))
drone_env = np.clip(t_all / 2.0, 0, 1) * (0.5 + 0.5 * np.clip((t_all - 4) / 7, 0, 1))
mix += 0.16 * drone * drone_env * crisis

# 불협 떨림(반음 부딪힘)이 점점 커진다
trem = (np.sin(2 * np.pi * hz("A4") * t_all) + np.sin(2 * np.pi * hz("Bb4") * t_all))
trem *= 0.5 + 0.5 * np.sin(2 * np.pi * 9 * t_all)
mix += 0.035 * trem * np.clip((t_all - 2) / 9, 0, 1) ** 1.5 * crisis

# 바람 소리(잡음을 부드럽게)
noise = rng.normal(0, 1, N)
kernel = np.ones(200) / 200
wind = np.convolve(noise, kernel, mode="same") * 6
mix += 0.05 * wind * (0.6 + 0.4 * np.sin(2 * np.pi * 0.3 * t_all)) * crisis

# 심장 박동처럼 두 번씩 치는 북, 점점 빨라진다
beat_t, gap = 0.4, 1.1
while beat_t < 8.0:
    place(mix, drum(0.55), beat_t)
    place(mix, drum(0.35, 100, 45, 0.6), beat_t + 0.22)
    beat_t += gap
    gap = max(0.55, gap * 0.9)

# 위기 선율: 낮은 대금이 한숨처럼
for note, st, d in [("A3", 2.5, 1.4), ("C4", 4.0, 1.0), ("B3", 5.0, 1.6), ("E4", 6.8, 0.8), ("Eb4", 7.6, 1.4)]:
    place(mix, flute(hz(note), d, 0.07), st)

# ── 2. 몰아치기 (8~11초): 북 연타가 빨라지고 소리가 솟구친다 ──
roll_t, gap = 8.0, 0.32
while roll_t < 10.7:
    place(mix, drum(0.35 + 0.35 * (roll_t - 8) / 2.7, 130, 55, 0.4), roll_t)
    roll_t += gap
    gap = max(0.07, gap * 0.86)
riser_m = (t_all >= 8.0) & (t_all < 10.9)
rt = t_all[riser_m] - 8.0
riser = np.sin(2 * np.pi * np.cumsum(200 + 900 * (rt / 2.9) ** 2) / SR)
mix[riser_m] += 0.08 * riser * (rt / 2.9) ** 2
mix[riser_m] += 0.10 * noise[riser_m] * (rt / 2.9) ** 3

# ── 3. 정적 (10.9~11.3초) 후 큰 한 방 (11.3초) ──
mix[(t_all >= 10.9) & (t_all < 11.3)] *= 0.05
place(mix, boom(1.1), 11.3)

# ── 4. 반전 (11.3~20초): 밝은 장조 화음 + 힘찬 북 + 가야금·대금 선율 ──
chords = [
    (11.4, 2.2, ["D3", "A3", "D4", "F#4"]),   # D
    (13.6, 2.0, ["B2", "F#3", "B3", "D4"]),   # Bm
    (15.6, 2.0, ["G2", "D3", "G3", "B3"]),    # G
    (17.6, 2.4, ["A2", "E3", "A3", "C#4"]),   # A
]
for st, d, notes in chords:
    for nt in notes:
        place(mix, brass(hz(nt), d + 0.4, 0.07, a=0.12 if st == 11.4 else 0.3), st)
# 마지막은 다시 D 로 크게
for nt in ["D2", "A2", "D3", "F#3", "A3", "D4"]:
    place(mix, brass(hz(nt), 2.0, 0.07, a=0.05), 19.2 - 1.2)

# 힘찬 북 리듬(쿵 - 쿵쿵 -)
bt = 11.4
pattern = [0, 0.5, 0.75, 1.0, 1.5]
while bt < 19.0:
    for p in pattern:
        place(mix, drum(0.55 if p == 0 else 0.4, 120, 50, 0.6), bt + p)
    bt += 2.0
place(mix, boom(0.9), 18.0)

# 가야금 오음 음계 선율(D 장조 오음: D E F# A B)
mel = [("D5", 11.6), ("E5", 11.85), ("F#5", 12.1), ("A5", 12.6), ("F#5", 13.1), ("A5", 13.35),
       ("B5", 13.6), ("A5", 14.1), ("F#5", 14.6), ("E5", 15.1), ("D5", 15.35), ("E5", 15.6),
       ("F#5", 16.1), ("A5", 16.6), ("B5", 17.1), ("D6", 17.6), ("B5", 18.0), ("A5", 18.4), ("D6", 18.8)]
for nt, st in mel:
    place(mix, pluck(hz(nt), 1.2, 0.16), st)
# 대금이 위에서 길게 받쳐 준다
for nt, st, d in [("A5", 12.0, 1.5), ("B5", 13.6, 1.9), ("D6", 15.6, 1.9), ("E6", 17.6, 1.2), ("F#6", 18.8, 1.2)]:
    place(mix, flute(hz(nt), d, 0.06), st)

# ── 마무리: 끝 1.2초 페이드아웃, 정규화 ──
fade = t_all > DUR - 1.2
mix[fade] *= np.clip((DUR - t_all[fade]) / 1.2, 0, 1)
mix = np.tanh(mix * 1.2)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.89

stereo = np.stack([mix, np.roll(mix, int(0.012 * SR)) * 0.97], axis=1)
pcm = (stereo * 32767).astype(np.int16)

tmp = OUT.with_suffix(".wav")
OUT.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(tmp), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
# 공간감(잔향)을 살짝 더하고 m4a 로
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp),
                "-af", "aecho=0.8:0.6:60|120:0.25|0.15,loudnorm=I=-14:TP=-1.5",
                "-t", str(DUR), "-c:a", "aac", "-b:a", "192k", str(OUT)], check=True)
tmp.unlink()
print(OUT)
