"""한 장에 여러 칸으로 그린 그림(콘티 시트)을 칸별 이미지로 나누기.

ChatGPT 에 9칸(3x3) 같은 한 판을 그리게 한 뒤:
  python -m screendaily split-sheet 시트.png --grid 3x3 --out drafts/<폴더>/img
→ img/p1.jpg ~ p9.jpg (왼쪽 위부터 오른쪽으로, 줄 순서)

칸 사이 여백(흰 줄·검은 줄)을 찾아 그 안쪽만 잘라 낸다. 여백이 없으면 똑같은 크기로 나눈다.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageFilter, ImageStat


def _line_std(g: Image.Image, axis: str) -> list[float]:
    """세로줄(axis='x') 또는 가로줄(axis='y')마다 밝기 표준편차. 여백 줄은 거의 0."""
    w, h = g.size
    if axis == "x":
        return [ImageStat.Stat(g.crop((x, 0, x + 1, h))).stddev[0] for x in range(w)]
    return [ImageStat.Stat(g.crop((0, y, w, y + 1))).stddev[0] for y in range(h)]


def _band(std: list[float], lo: int, hi: int) -> tuple[int, int] | None:
    """lo~hi 안에서 가장 고른(여백) 줄 묶음 (시작, 끝). 없으면 None."""
    lo, hi = max(0, lo), min(len(std) - 1, hi)
    if hi <= lo:
        return None
    best = min(range(lo, hi + 1), key=lambda i: std[i])
    thresh = max(6.0, std[best] * 1.5 + 3)
    if std[best] > 12:  # 고른 줄이 없음 (여백 없이 붙은 칸)
        return None
    a = b = best
    while a - 1 >= lo and std[a - 1] <= thresh:
        a -= 1
    while b + 1 <= hi and std[b + 1] <= thresh:
        b += 1
    return a, b


def _cuts(std: list[float], n: int) -> list[tuple[int, int]]:
    """한 축을 n 칸으로: [(시작, 끝)] 픽셀 범위."""
    size = len(std)
    win = int(size * 0.06)
    # 바깥 테두리 여백
    start, end = 0, size
    lb = _band(std, 0, win)
    if lb and lb[0] <= 2:
        start = lb[1] + 1
    rb = _band(std, size - 1 - win, size - 1)
    if rb and rb[1] >= size - 3:
        end = rb[0]
    edges = [start]
    for k in range(1, n):
        c = start + (end - start) * k // n
        b = _band(std, c - win, c + win)
        edges += [b[0], b[1] + 1] if b else [c, c]
    edges.append(end)
    return [(edges[2 * i], edges[2 * i + 1]) for i in range(n)]


def split_sheet(src: Path, rows: int, cols: int, out_dir: Path, names: list[str] | None = None,
                width: int = 1080, inset: int = 3) -> list[Path]:
    im = Image.open(src).convert("RGB")
    g = im.convert("L")
    xs = _cuts(_line_std(g, "x"), cols)
    ys = _cuts(_line_std(g, "y"), rows)
    names = names or [f"p{i}" for i in range(1, rows * cols + 1)]
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for r, (y0, y1) in enumerate(ys):
        for c, (x0, x1) in enumerate(xs):
            i = r * cols + c
            if i >= len(names) or not names[i]:
                continue
            cell = im.crop((x0 + inset, y0 + inset, x1 - inset, y1 - inset))
            if cell.width < width:  # 작은 칸은 키우고 살짝 선명하게
                h = round(cell.height * width / cell.width)
                cell = cell.resize((width, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
            p = out_dir / f"{names[i]}.jpg"
            cell.save(p, "JPEG", quality=92)
            saved.append(p)
            print(f"  {p.name}: 원본 칸 {x1 - x0}x{y1 - y0} → {cell.width}x{cell.height}")
    return saved
