"""고려 특집 몰아보기 표지 (라디오 극장판 화풍, 1920×1080).

python tools/compilation_cover.py 17 26 → full_17_26/cover.png, cover_1280.jpg
문구는 아래 TEXTS 에 편 묶음마다 적는다. 시즌이라는 말은 쓰지 않는다(2026-12-20 사용자 결정).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import radio

ROOT = Path(__file__).resolve().parents[3]
FB, FK = ROOT / "assets/fonts/Pretendard-Bold.otf", ROOT / "assets/fonts/Pretendard-Black.otf"
BASE = Path(__file__).resolve().parents[1]
W, H = radio.W, radio.H

TEXTS = {
    (17, 26): {
        "line1": "가장 빛나던 고려,",
        "line2": "무신의 칼끝까지",
        "tag": "고려 특집 17~26편 몰아보기",
        "names": "최충 · 의천 · 윤관 · 이자겸 · 묘청 · 김부식 · 정중부",
        "seed": 23,
    },
}


def main(a: int, b: int) -> Path:
    t = TEXTS[(a, b)]
    img = radio.background(seed=t["seed"])
    d = ImageDraw.Draw(img)
    f = radio._font

    def center(text, font, y, fill):
        w = d.textlength(text, font=font)
        d.text(((W - w) / 2, y), text, font=font, fill=fill)
        return w

    # 위: 채널·형식 + 금색 곁줄
    k = f(FB, 52)
    w = center("역사그램 라디오 극장", k, 95, radio.GOLD)
    for sx in (-1, 1):
        x0 = W / 2 + sx * (w / 2 + 30)
        d.line([(x0, 127), (x0 + sx * 120, 127)], fill=radio.GOLD, width=3)

    # 가운데: 큰 두 줄 (그림자)
    big = f(FK, 190)
    lines = [(t["line1"], 210, radio.CREAM), (t["line2"], 430, radio.GOLD)]
    shadow = Image.new("L", (W, H), 0)
    ds = ImageDraw.Draw(shadow)
    for text, y, _ in lines:
        tw = ds.textlength(text, font=big)
        ds.text(((W - tw) / 2 + 6, y + 10), text, font=big, fill=210)
    img.paste((0, 0, 0), (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img)
    for text, y, fill in lines:
        center(text, big, y, fill)

    # 몰아보기 띠 (금색 바탕 + 어두운 글자)
    tf = f(FK, 64)
    tw = d.textlength(t["tag"], font=tf)
    px, top = 48, 700
    d.rounded_rectangle([(W - tw) / 2 - px, top, (W + tw) / 2 + px, top + 104], radius=18, fill=radio.GOLD)
    center(t["tag"], tf, top + 14, (28, 24, 20))

    # 금색 파형 (정지 그림)
    rng = np.random.default_rng(5)
    n, bw, gap = 80, 8, 6
    amp = np.convolve(rng.random(n), np.ones(5) / 5, "same")
    amp = 0.25 + 0.75 * amp / amp.max() * np.hanning(n) ** 0.4
    x = (W - (n * bw + (n - 1) * gap)) / 2
    cy = 880
    for v in amp:
        h = v * 40
        d.rounded_rectangle([x, cy - h, x + bw, cy + h], radius=4, fill=radio.GOLD)
        x += bw + gap

    # 아래: 인물 이름
    center(t["names"], f(FB, 46), 955, (200, 188, 165))

    out = BASE / f"full_{a:02d}_{b:02d}"
    out.mkdir(exist_ok=True)
    img.save(out / "cover.png")
    img.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out / "cover_1280.jpg", quality=92)
    return out / "cover.png"


if __name__ == "__main__":
    a, b = (int(v) for v in sys.argv[1:3]) if len(sys.argv) >= 3 else (17, 26)
    print(main(a, b))
