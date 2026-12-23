"""GPT가 한 장에 그린 6칸 격자 삽화를 칸별로 잘라 낸다 (2026-12-23부터 기본 방식).

세로 그림(1024×1536)은 가로 2칸 × 세로 3칸, 가로 그림(1536×1024)은 가로 3칸 × 세로 2칸으로 보고,
칸 순서는 왼쪽→오른쪽, 위→아래. 칸 사이 흰 줄·검은 줄(여백)은 찾아서 잘라 낸다.
"""
from __future__ import annotations

from PIL import Image, ImageFilter, ImageStat


def _flat(img: Image.Image, axis: str, i: int) -> bool:
    """한 줄(row/col)이 거의 한 가지 색이면 True (칸 사이 여백)."""
    w, h = img.size
    box = (0, i, w, i + 1) if axis == "row" else (i, 0, i + 1, h)
    return ImageStat.Stat(img.crop(box)).stddev[0] < 10


def _cuts(img: Image.Image, axis: str, n: int) -> list[tuple[int, int]]:
    """axis 방향으로 n칸의 (시작, 끝) 좌표. 경계 근처 여백 띠를 찾아 빼 준다."""
    L = img.size[1] if axis == "row" else img.size[0]
    win = max(4, int(L * 0.04))
    edges = []                                          # 각 경계의 (앞칸 끝, 뒷칸 시작)
    for k in range(n + 1):
        b = round(k * L / n)
        lo, hi = max(0, b - win), min(L, b + win)
        flat = [i for i in range(lo, hi) if _flat(img, axis, i)]
        if k == 0:                                      # 바깥 테두리: 0부터 이어지는 여백
            s = 0
            while s < hi and s in flat:
                s += 1
            edges.append((0, s))
        elif k == n:
            e = L
            while e - 1 >= lo and (e - 1) in flat:
                e -= 1
            edges.append((e, L))
        elif flat:                                      # 경계에 가장 가까운 여백 띠
            c = min(flat, key=lambda i: abs(i - b))
            s = e = c
            while s - 1 in flat:
                s -= 1
            while e + 1 in flat:
                e += 1
            edges.append((s, e + 1))
        else:
            edges.append((b, b))
    return [(edges[k][1], edges[k + 1][0]) for k in range(n)]


def split(src: str, count: int = 6) -> list[Image.Image]:
    img = Image.open(src).convert("RGB")
    w, h = img.size
    cols, rows = (2, 3) if h >= w else (3, 2)
    if cols * rows != count:
        raise SystemExit(f"격자 {cols}×{rows} 칸이 필요한 {count}장과 맞지 않음")
    gray = img.convert("L")
    xs, ys = _cuts(gray, "col", cols), _cuts(gray, "row", rows)
    out = []
    for y0, y1 in ys:
        for x0, x1 in xs:
            p = img.crop((x0, y0, x1, y1))
            p = p.crop((2, 2, p.width - 2, p.height - 2))          # 칸 테두리 선 찌꺼기 제거
            scale = max(1, 1600 / max(p.size))                      # 카드(1080×1350)에 쓰기 좋게 키우기
            if scale > 1:
                p = p.resize((round(p.width * scale), round(p.height * scale)), Image.LANCZOS)
                p = p.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
            out.append(p)
    return out
