"""혜택알람 정보형 유튜브 쇼츠: 숫자가 움직이는 화면 + 직접 합성한 배경음 (더빙 없음, 1080x1920).

사용: python tools/info_shorts.py youtube/<폴더>/script.yml   (--still 이면 장면별 정지 화면만)
같은 폴더에 <output>.mp4 를 만든다. youtube.txt 와 함께 main 에 올리면 publish.yml 이 유튜브에 올린다.

script.yml
  output: 20261230_10.mp4
  scenes:
    - {type: hook, seconds: 2.5, lines: [흰 줄, "*노란 줄"]}
    - {type: number, seconds: 4, label: 국민연금, tone: down|up, from: 14.25, to: 15, fmt: "{:.1f}%",
       old: "지금 9.5%", big_note: "...", notes: [..]}
    - {type: text, seconds: 3, lines: [...], notes: [...]}
"""
import subprocess, sys, wave
from pathlib import Path
import numpy as np
import yaml
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from screendaily.cards import font

BOLD, BLACK = "Pretendard-Bold.otf", "Pretendard-Black.otf"
W, H, FPS, SR = 1080, 1920, 30, 44100
BG, WHITE, GRAY, YELLOW = (14, 15, 20), (255, 255, 255), (165, 168, 180), (255, 229, 0)
TONE = {"down": (255, 92, 80), "up": (60, 214, 130)}
MAXW = 920                      # 오른쪽 버튼 자리를 피해 가운데 폭만 사용


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def fit(d, s, name, size, width=MAXW):
    while size > 30 and d.textlength(s, font=font(name, size)) > width:
        size -= 2
    return font(name, size)


def mix(c, a):                  # 배경색 위에서 투명도 흉내
    return tuple(int(b + (x - b) * a) for x, b in zip(c, BG))


def put(d, y, s, name, size, color, t, delay=0.0):
    a = ease((t - delay) / 0.25)
    if a > 0:
        d.text((W / 2, y + (1 - a) * 60), s, font=fit(d, s, name, size), fill=mix(color, a), anchor="mm")


def frame(sc, t, prog):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W * prog, 14), fill=YELLOW)
    k = sc["type"]
    if k in ("hook", "text"):
        n = len(sc["lines"]); gap = 190
        y0 = 800 - gap * (n - 1) / 2
        for i, ln in enumerate(sc["lines"]):
            c = YELLOW if ln.startswith("*") else WHITE
            # 첫 화면은 0초부터 글자가 다 보여야 넘기지 않는다
            put(d, y0 + i * gap, ln.lstrip("*"), BLACK, 170, c, t + (9 if k == "hook" else 0), i * 0.25)
        for i, ln in enumerate(sc.get("notes", [])):
            put(d, y0 + n * gap + 30 + i * 76, ln, BOLD, 54, GRAY, t + (9 if k == "hook" else 0), 0.7 + i * 0.2)
    else:
        col = TONE[sc["tone"]]
        put(d, 420, sc["label"], BLACK, 120, WHITE, t)
        put(d, 570, sc["old"], BOLD, 64, GRAY, t, 0.2)
        p = ease((t - 0.4) / 0.9)
        if t > 0.35:
            s = sc["fmt"].format(sc["from"] + (sc["to"] - sc["from"]) * p)
            d.text((W / 2, 780), s, font=fit(d, sc["fmt"].format(sc["to"]), BLACK, 250, 960), fill=col, anchor="mm")
        if sc.get("big_note") and t > 1.2:
            a = ease((t - 1.2) / 0.25)
            f = fit(d, sc["big_note"], BLACK, 84, 840)
            w = d.textlength(sc["big_note"], font=f) / 2 + 46
            d.rounded_rectangle((W / 2 - w, 1000 - 72, W / 2 + w, 1000 + 72), radius=36, fill=mix(col, a))
            d.text((W / 2, 1000), sc["big_note"], font=f, fill=mix(BG, 1), anchor="mm")
        for i, ln in enumerate(sc.get("notes", [])):
            put(d, 1160 + i * 78, ln, BOLD, 54, WHITE, t, 1.5 + i * 0.2)
    d.text((W / 2, 1440), "@hyetaek.alarm", font=font(BOLD, 38), fill=(105, 108, 120), anchor="mm")
    return im


def music(total, cuts):
    """저작권 없는 배경음: 사인파·잡음으로 직접 합성 (120bpm)."""
    n = int(total * SR); x = np.zeros(n + SR); rng = np.random.default_rng(1)

    def add(at, s):
        i = int(at * SR); s = s[: max(0, len(x) - i)]; x[i:i + len(s)] += s
    tt = np.arange(int(.35 * SR)) / SR
    kick = np.sin(2 * np.pi * (45 * tt + 12 * (1 - np.exp(-tt * 30)))) * np.exp(-tt * 11) * .7
    hat = rng.standard_normal(int(.05 * SR)) * np.exp(-np.arange(int(.05 * SR)) / SR * 90) * .09
    roots = [220.0, 174.61, 261.63, 196.0]
    b = 0
    while b * .25 < total:
        at = b * .25; r = roots[(b // 8) % 4]
        if b % 2 == 0: add(at, kick)
        else: add(at, hat)
        f = r * [1, 1.5, 2, 1.5][b % 4]
        add(at, (np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9) * .16)
        if b % 4 == 0:
            tb = np.arange(int(.9 * SR)) / SR
            add(at, np.sin(np.pi * r * tb) * np.exp(-tb * 2.5) * .28)
        b += 1
    for c in cuts:              # 장면이 바뀔 때 짧은 알림음
        td = np.arange(int(.6 * SR)) / SR
        add(c, (np.sin(2 * np.pi * 1318.5 * td) + .5 * np.sin(2 * np.pi * 1975.5 * td)) * np.exp(-td * 8) * .2)
    x = x[:n]; fade = int(.4 * SR); x[-fade:] *= np.linspace(1, 0, fade)
    return (np.tanh(x) / np.abs(np.tanh(x)).max() * .8 * 32767).astype("<i2")


def main(path, still=False):
    sp = Path(path); cfg = yaml.safe_load(sp.read_text(encoding="utf-8")); scs = cfg["scenes"]
    total = sum(s["seconds"] for s in scs)
    if still:
        sheet = Image.new("RGB", (360 * len(scs), 640))
        for i, s in enumerate(scs):
            sheet.paste(frame(s, s["seconds"], (i + 1) / len(scs)).resize((360, 640)), (360 * i, 0))
        sheet.save(sys.argv[3]); return
    wav = sp.parent / "_bgm.wav"
    cuts, acc = [], 0
    for s in scs[:-1]:
        acc += s["seconds"]; cuts.append(acc)
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(music(total, cuts).tobytes())
    out = sp.parent / cfg["output"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    done = 0
    for s in scs:
        for i in range(round(s["seconds"] * FPS)):
            ff.stdin.write(frame(s, i / FPS, done / total).tobytes()); done += 1 / FPS
    ff.stdin.close()
    if ff.wait(): sys.exit("ffmpeg 실패")
    wav.unlink(); print(out, f"{total}s")


if __name__ == "__main__":
    main(sys.argv[1], "--still" in sys.argv)
