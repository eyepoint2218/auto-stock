"""정지 그림에 카메라 연출을 준다: 밀고 들어가기(푸시인)·빠지기(풀아웃)·패닝·틸트, 문장마다 바뀌는 샷(클로즈업 삽입), 손떨림, 촛불 깜빡임.

script.yml 컷의 camera 칸 (좌표는 그림 안의 비율 0~1, z 는 확대 배율 1.0 = 그림 전체):

  camera:                              # 샷 목록. 샷마다 from → to 로 부드럽게(가속·감속) 움직인다
    - {from: [0.5, 0.5, 1.0], to: [0.55, 0.4, 1.3]}      # 첫 샷: 컷 시작부터
    - {at: 2, from: [0.7, 0.3, 1.6], to: [0.7, 0.32, 1.7]}  # 자막 2번째 문장(0부터)이 시작할 때 끊어서 새 샷
  drift: 0.004                         # 손떨림 (화면 폭 대비 비율, 긴장감 있는 장면에만 작게)
  flicker: 0.03                        # 촛불·횃불 깜빡임 (밝기 ±비율)

camera 가 없으면 예전 motion(in/out/left/right) 을 느린 움직임으로 바꿔 쓴다.
"""
from __future__ import annotations

import math
import subprocess

import numpy as np
from PIL import Image

try:
    import cv2
except ImportError:  # 없으면 PIL 로 (느림)
    cv2 = None

MOTION = {  # 예전 motion 값 → 기본 카메라
    "in": [[0.5, 0.5, 1.0], [0.5, 0.5, 1.08]],
    "out": [[0.5, 0.5, 1.08], [0.5, 0.5, 1.0]],
    "left": [[0.54, 0.5, 1.1], [0.46, 0.5, 1.1]],
    "right": [[0.46, 0.5, 1.1], [0.54, 0.5, 1.1]],
}


def ease(u: float) -> float:
    """천천히 출발해서 천천히 멈춘다."""
    u = min(max(u, 0.0), 1.0)
    return 0.5 - 0.5 * math.cos(math.pi * u)


def shots_of(cut: dict, chunk_starts: list[float], dur: float) -> list[tuple[float, float, list, list]]:
    spec = cut.get("camera")
    if not spec:
        a, b = MOTION.get(cut.get("motion", "in"), MOTION["in"])
        spec = [{"from": a, "to": b}]
    out = []
    for i, s in enumerate(spec):
        t0 = 0.0 if i == 0 else max(0.0, chunk_starts[s["at"]] - 0.15)
        out.append([t0, None, s["from"], s.get("to", s["from"])])
    for i in range(len(out)):
        out[i][1] = out[i + 1][0] if i + 1 < len(out) else dur
    return [tuple(o) for o in out]


def window(cx: float, cy: float, z: float, iw: int, ih: int) -> tuple[float, float, float]:
    """보이는 창(왼쪽 위 x, y, 배율). 그림 밖이 보이지 않게 가둔다."""
    z = max(z, 1.0)
    vw, vh = iw / z, ih / z
    x = min(max(cx * iw - vw / 2, 0.0), iw - vw)
    y = min(max(cy * ih - vh / 2, 0.0), ih - vh)
    return x, y, z


def render(image_path, cut: dict, chunk_starts: list[float], dur: float, fps: int, size: tuple[int, int], proc: subprocess.Popen) -> None:
    W, H = size
    img = Image.open(image_path).convert("RGB")
    if img.size != (W, H):
        img = img.resize((W, H), Image.LANCZOS)
    src = np.asarray(img)[:, :, ::-1].copy() if cv2 is not None else None  # cv2 는 BGR
    shots = shots_of(cut, chunk_starts, dur)
    drift = float(cut.get("drift", 0))
    flick = float(cut.get("flicker", 0))
    rng = np.random.default_rng(abs(hash(cut["id"])) % 2**32)
    fl_phase = rng.uniform(0, 10, 3)
    nf = int(round(dur * fps))
    for f in range(nf):
        t = f / fps
        for t0, t1, a, b in shots:
            if t0 <= t < t1 or t1 == shots[-1][1] and t >= t0:
                u = ease((t - t0) / max(t1 - t0, 1e-6))
                cx, cy, z = (a[k] + (b[k] - a[k]) * u for k in range(3))
                break
        if drift:
            cx += drift * (math.sin(2 * math.pi * 0.11 * t) + 0.5 * math.sin(2 * math.pi * 0.27 * t + 1.3)) / z
            cy += drift * (math.sin(2 * math.pi * 0.13 * t + 2.1) + 0.5 * math.sin(2 * math.pi * 0.23 * t)) / z
            z = max(z, 1.0 + 4 * drift)
        x, y, z = window(cx, cy, z, W, H)
        if cv2 is not None:
            M = np.float32([[z, 0, -x * z], [0, z, -y * z]])
            fr = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        else:
            fr = np.asarray(img.transform((W, H), Image.AFFINE, (1 / z, 0, x, 0, 1 / z, y), resample=Image.BICUBIC))[:, :, ::-1]
        if flick:
            k = 1 + flick * (0.6 * math.sin(2 * math.pi * 1.7 * t + fl_phase[0]) + 0.3 * math.sin(2 * math.pi * 4.3 * t + fl_phase[1])
                             + 0.1 * math.sin(2 * math.pi * 9.1 * t + fl_phase[2]))
            fr = np.clip(fr.astype(np.float32) * k, 0, 255).astype(np.uint8)
        proc.stdin.write(fr.tobytes())
