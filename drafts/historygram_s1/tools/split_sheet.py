"""GPT 2x2 시트 이미지를 16:9 컷 4장(1920x1080)으로 자른다.

사용: python tools/split_sheet.py ep01
  ep01/sheets/s1.png ~ s6.png (jpg, webp 도 됨) -> ep01/cuts/c01.png ~ c24.png
  시트 n 의 컷 순서: 좌상, 우상, 좌하, 우하 -> c(4n-3) ~ c(4n)

컷 하나의 위아래 위치를 옮기려면: --shift c07=-0.2  (-1 위쪽 끝 ~ 1 아래쪽 끝, 기본 0 = 가운데)
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageFilter

OUT_W, OUT_H = 1920, 1080
EXTS = (".png", ".jpg", ".jpeg", ".webp")


def _find_gutter(img: Image.Image, axis: str) -> tuple[int, int]:
    """가운데 근처에서 가장 밝은(흰 선) 줄의 범위를 찾는다. axis='x' 세로선, 'y' 가로선."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    n = w if axis == "x" else h
    lo, hi = int(n * 0.40), int(n * 0.60)
    step = 4
    scores = []
    for i in range(lo, hi):
        if axis == "x":
            vals = [px[i, y] for y in range(0, h, step)]
        else:
            vals = [px[x, i] for x in range(0, w, step)]
        scores.append(sum(vals) / len(vals))
    best = max(scores)
    if best < 200:  # 흰 선이 없으면 정확히 반으로
        return n // 2, n // 2
    idx = [lo + k for k, s in enumerate(scores) if s >= best - 12]
    # 가장 밝은 줄과 이어진 범위
    center = lo + scores.index(best)
    a = b = center
    while a - 1 in idx:
        a -= 1
    while b + 1 in idx:
        b += 1
    return a, b + 1


def split(sheet: Path) -> list[Image.Image]:
    img = Image.open(sheet).convert("RGB")
    w, h = img.size
    x0, x1 = _find_gutter(img, "x")
    y0, y1 = _find_gutter(img, "y")
    pad = 3  # 흰 선 가장자리 번짐 제거
    boxes = [
        (pad, pad, x0 - pad, y0 - pad),
        (x1 + pad, pad, w - pad, y0 - pad),
        (pad, y1 + pad, x0 - pad, h - pad),
        (x1 + pad, y1 + pad, w - pad, h - pad),
    ]
    return [img.crop(b) for b in boxes]


def to_169(panel: Image.Image, shift: float = 0.0) -> Image.Image:
    w, h = panel.size
    if w / h > 16 / 9:  # 너무 넓으면 좌우를 자른다
        nw = int(h * 16 / 9)
        left = (w - nw) // 2
        panel = panel.crop((left, 0, left + nw, h))
    else:  # 위아래를 자른다
        nh = int(w * 9 / 16)
        room = h - nh
        top = int(room / 2 + shift * room / 2)
        top = max(0, min(room, top))
        panel = panel.crop((0, top, w, top + nh))
    out = panel.resize((OUT_W, OUT_H), Image.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("episode", help="편 폴더, 예: ep01")
    ap.add_argument("--shift", action="append", default=[], help="c07=-0.2 처럼 컷 위아래 위치")
    args = ap.parse_args()

    ep = Path(args.episode)
    shifts = {}
    script = ep / "script.yml"
    if script.exists():  # script.yml 의 crop_shift: {c02: -0.7} 를 기본값으로
        import yaml
        shifts.update({k: float(v) for k, v in (yaml.safe_load(script.read_text()).get("crop_shift") or {}).items()})
    shifts.update({k: float(v) for k, v in (s.split("=") for s in args.shift)})
    out_dir = ep / "cuts"
    out_dir.mkdir(parents=True, exist_ok=True)
    sheets = sorted(p for p in (ep / "sheets").glob("s*") if p.suffix.lower() in EXTS)
    if not sheets:
        raise SystemExit(f"{ep}/sheets/ 에 s1.png ~ s6.png 를 넣어 주세요")
    for sheet in sheets:
        n = int("".join(ch for ch in sheet.stem if ch.isdigit()))
        for k, panel in enumerate(split(sheet)):
            cid = f"c{(n - 1) * 4 + k + 1:02d}"
            to_169(panel, shifts.get(cid, 0.0)).save(out_dir / f"{cid}.png")
            print(f"{sheet.name} -> {cid}.png")


if __name__ == "__main__":
    main()
