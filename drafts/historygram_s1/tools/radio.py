"""라디오 극장판 화면: 그림 대신 컷마다 핵심 내용 카드를 보여 준다.

편 폴더의 radio.yml 에 컷별 카드 내용을 적는다:

  c09:
    kicker: 인물              # 위 작은 금색 글씨 (연도·장소·사료 이름 등)
    big: 왕건                 # 가운데 큰 글씨 (인물·사건·사료 속 말)
    lines: [송악 출신 장수, 수군으로 나주를 차지]   # 아래 작은 줄 (0~3줄)

화면 구성 (1920×1080):
  왼쪽 위 장 이름, 오른쪽 위 채널 표시 / 가운데 카드 / 그 아래 목소리 파형(영상에서 움직임) / 맨 아래 자막
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
GOLD = (217, 178, 106)
CREAM = (236, 226, 205)
WAVE_Y, WAVE_H, WAVE_W = 712, 96, 880  # 파형 자리 (자막 위)

_bg_cache: dict[Path, Image.Image] = {}


def background(seed: int = 7) -> Image.Image:
    """짙은 먹색 한지 바탕 + 가장자리 어둡게."""
    rng = np.random.default_rng(seed)
    base = np.zeros((H, W, 3), np.float32)
    base[:] = (30, 26, 23)
    fiber = rng.normal(0, 1, (H // 4, W // 4)).astype(np.float32)
    fiber = np.array(Image.fromarray(((fiber * 18) + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(2)), np.float32) - 128
    grain = rng.normal(0, 4, (H, W)).astype(np.float32)
    base += (fiber * 0.35 + grain)[:, :, None]
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.42) / (H * 0.7)) ** 2)
    base *= np.clip(1.15 - 0.55 * r ** 2, 0.45, 1.15)[:, :, None]
    return Image.fromarray(base.clip(0, 255).astype(np.uint8))


def _font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def _fit(d: ImageDraw.ImageDraw, text: str, path: Path, size: int, max_w: int, min_size: int = 56) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    """큰 글씨: 한 줄에 안 들어가면 글자를 줄이고, 그래도 길면 두 줄로."""
    while size >= min_size:
        f = _font(path, size)
        if d.textlength(text, font=f) <= max_w:
            return f, [text]
        size -= 6
    f = _font(path, min_size + 8)
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return f, lines[:2]


def card_png(key: dict, chapter: str | None, series_label: str, fonts: tuple[Path, Path], out: Path, title: str | None = None) -> None:
    font_b, font_k = fonts
    img = background().convert("RGBA")
    d = ImageDraw.Draw(img)
    # 머리: 왼쪽 위 장 이름, 오른쪽 위 채널
    if chapter:
        d.text((72, 60), chapter, font=_font(font_b, 34), fill=CREAM + (200,))
    d.text((W - 72, 60), series_label, font=_font(font_b, 32), fill=GOLD + (235,), anchor="ra")

    if title:  # 편 오프닝 제목 화면
        l1, _, l2 = title.partition("\n")
        d.text((W / 2, 300), "역사그램 라디오 극장", font=_font(font_b, 50), fill=GOLD, anchor="mm")
        d.text((W / 2, 400), l1, font=_font(font_b, 56), fill=CREAM, anchor="mm")
        f, lines = _fit(d, l2, font_k, 132, W - 300)
        for i, l in enumerate(lines):
            d.text((W / 2, 530 + i * 140), l, font=f, fill="white", anchor="mm")
        img.convert("RGB").save(out)
        return

    kicker, big, lines = key.get("kicker", ""), key.get("big", ""), key.get("lines", []) or []
    fk = _font(font_b, 40)
    f_big, big_lines = _fit(d, big, font_k, 118, W - 320)
    fl = _font(font_b, 46)
    big_h = int(f_big.size * 1.18) * len(big_lines)
    block = 56 + 34 + big_h + (30 + 62 * len(lines) if lines else 0)
    y = max(140, int(H * 0.39 - block / 2))  # 카드 덩어리를 화면 위쪽 40% 높이에 가운데 맞춤
    if kicker:
        tw = d.textlength(kicker, font=fk)
        d.text((W / 2, y), kicker, font=fk, fill=GOLD, anchor="ma")
        for sx in (-1, 1):  # 양옆 가는 금색 선
            x0 = W / 2 + sx * (tw / 2 + 28)
            d.line([(x0, y + 24), (x0 + sx * 90, y + 24)], fill=GOLD + (170,), width=2)
    y += 56 + 34
    for l in big_lines:
        d.text((W / 2 + 3, y + 4), l, font=f_big, fill=(0, 0, 0, 140), anchor="ma")
        d.text((W / 2, y), l, font=f_big, fill=(250, 246, 238), anchor="ma")
        y += int(f_big.size * 1.18)
    if lines:
        y += 30
        for l in lines:
            d.text((W / 2, y), l, font=fl, fill=CREAM + (225,), anchor="ma")
            y += 62
    img.convert("RGB").save(out)


def wave_filter(src: str, out: str, dur: float) -> str:
    """목소리 파형 (가운데 가로 줄). 흰 파형을 가림판으로 써서 금색을 입힌다(색이 변하지 않게)."""
    return (f"{src}aformat=channel_layouts=mono,volume=2.5,showwaves=s={WAVE_W}x{WAVE_H}:mode=cline:rate=30:scale=cbrt:"
            f"colors=white,format=gray[wm];"
            f"color=c=0xD9B26A:s={WAVE_W}x{WAVE_H}:r=30:d={dur:.3f},format=rgba[wc];[wc][wm]alphamerge{out}")
