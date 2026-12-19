"""고려 특집 재생목록 대표 이미지 (라디오 극장판 화풍). python tools/playlist_cover.py → playlist/cover.png, cover_1280.jpg"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import radio

ROOT = Path(__file__).resolve().parents[3]
FB, FK = ROOT / "assets/fonts/Pretendard-Bold.otf", ROOT / "assets/fonts/Pretendard-Black.otf"
OUT = Path(__file__).resolve().parents[1] / "playlist"
W, H = radio.W, radio.H

img = radio.background(seed=11)
d = ImageDraw.Draw(img)
f = radio._font

def center(text, font, y, fill):
    w = d.textlength(text, font=font)
    d.text(((W - w) / 2, y), text, font=font, fill=fill)
    return w

# 위: 채널·형식
k = f(FB, 54)
w = d.textlength("역사그램 라디오 극장", font=k)
center("역사그램 라디오 극장", k, 150, radio.GOLD)
for sx in (-1, 1):  # 금색 곁줄
    x0 = W / 2 + sx * (w / 2 + 30)
    d.line([(x0, 183), (x0 + sx * 120, 183)], fill=radio.GOLD, width=3)

# 가운데: 큰 제목 (살짝 그림자)
big = f(FK, 300)
shadow = Image.new("L", (W, H), 0)
ds = ImageDraw.Draw(shadow)
tw = ds.textlength("고려 특집", font=big)
ds.text(((W - tw) / 2 + 6, 250 + 10), "고려 특집", font=big, fill=200)
img.paste((0, 0, 0), (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(img)
center("고려 특집", big, 250, radio.CREAM)

# 부제
center("궁예의 몰락부터 광종의 숙청까지 · 10세기", f(FB, 56), 640, radio.CREAM)

# 금색 목소리 파형 (정지 그림)
rng = np.random.default_rng(3)
n, bw, gap = 88, 8, 6
amp = np.convolve(rng.random(n), np.ones(5) / 5, "same")
amp = 0.25 + 0.75 * amp / amp.max() * np.hanning(n) ** 0.4
total = n * bw + (n - 1) * gap
x = (W - total) / 2
cy = 820
for a in amp:
    h = a * 70
    d.rounded_rectangle([x, cy - h, x + bw, cy + h], radius=4, fill=radio.GOLD)
    x += bw + gap

# 아래: 편 수
import sys
N = sys.argv[1] if len(sys.argv) > 1 else "10"  # 편 수 (편이 늘면 python playlist_cover.py 12)
center(f"전 {N}편  ·  사료로 듣는 고려의 시작", f(FB, 44), 935, (190, 178, 155))

OUT.mkdir(exist_ok=True)
img.save(OUT / "cover.png")
img.resize((1280, 720), Image.LANCZOS).save(OUT / "cover_1280.jpg", quality=92)
print(OUT / "cover.png")
