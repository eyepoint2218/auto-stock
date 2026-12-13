"""정지 그림에 카메라 연출을 준다: 밀고 들어가기(푸시인)·빠지기(풀아웃)·패닝·틸트, 문장마다 다음 구도로 미끄러지듯 옮겨 가는 이어진 카메라, 손떨림, 촛불 깜빡임.

script.yml 컷의 camera 칸 (좌표는 그림 안의 비율 0~1, z 는 확대 배율 1.0 = 그림 전체):

  camera:                              # 샷 목록. 샷마다 from → to 로 부드럽게(가속·감속) 움직인다
    - {from: [0.5, 0.5, 1.0], to: [0.55, 0.4, 1.3]}      # 첫 샷: 컷 시작부터
    - {at: 2, from: [0.7, 0.3, 1.6], to: [0.7, 0.32, 1.7]}  # 자막 2번째 문장(0부터)이 시작할 때 카메라가 미끄러지듯 옮겨 감
    - {at: 3, cut: true, from: [...], to: [...]}            # cut: true 면 미끄러지지 않고 딱 끊는다(하드 컷)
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


GLIDE = 0.9  # 샷이 바뀔 때 경계 앞뒤로 이만큼(초)씩 카메라가 미끄러지듯 옮겨 간다 (끊지 않는다)


def shots_of(cut: dict, chunk_starts: list[float], dur: float) -> list[tuple[float, float, list, list, bool]]:
    spec = cut.get("camera")
    if not spec:
        a, b = MOTION.get(cut.get("motion", "in"), MOTION["in"])
        spec = [{"from": a, "to": b}]
    out = []
    for i, s in enumerate(spec):
        t0 = 0.0 if i == 0 else max(0.0, chunk_starts[s["at"]] - 0.15)
        out.append([t0, None, s["from"], s.get("to", s["from"]), bool(s.get("cut"))])
    for i in range(len(out)):
        out[i][1] = out[i + 1][0] if i + 1 < len(out) else dur
    return [tuple(o) for o in out]


def keyframes(shots) -> list[list[tuple[float, list]]]:
    """샷 목록 → 이어진 카메라 경로의 키프레임. 'cut: true' 인 샷에서만 경로를 끊는다(하드 컷)."""
    paths, cur = [], []
    for i, (t0, t1, a, b, hard) in enumerate(shots):
        if hard and cur:
            paths.append(cur)
            cur = []
        g0 = 0.0 if not cur else min(GLIDE, (t1 - t0) / 3)
        g1 = 0.0 if i + 1 == len(shots) or shots[i + 1][4] else min(GLIDE, (t1 - t0) / 3)
        cur += [(t0 + g0, a), (t1 - g1, b)]
    paths.append(cur)
    return paths


def _log(v):
    return [v[0], v[1], math.log(max(v[2], 1.0))]


def pchip(ts: list[float], ys: list[float]):
    """넘치지 않는 부드러운 곡선 (Fritsch-Carlson). 키프레임에서 멈추지 않고 이어서 움직인다."""
    n = len(ts)
    if n == 1:
        return lambda t: ys[0]
    h = [ts[k + 1] - ts[k] for k in range(n - 1)]
    d = [(ys[k + 1] - ys[k]) / h[k] for k in range(n - 1)]
    m = [0.0] * n
    for k in range(1, n - 1):
        if d[k - 1] * d[k] > 0:
            w1, w2 = 2 * h[k] + h[k - 1], h[k] + 2 * h[k - 1]
            m[k] = (w1 + w2) / (w1 / d[k - 1] + w2 / d[k])
    # 경로 처음과 끝은 천천히 출발·정지

    def f(t):
        if t <= ts[0]:
            return ys[0]
        if t >= ts[-1]:
            return ys[-1]
        k = max(i for i in range(n - 1) if ts[i] <= t)
        u = (t - ts[k]) / h[k]
        h00, h10 = 2 * u**3 - 3 * u**2 + 1, u**3 - 2 * u**2 + u
        h01, h11 = -2 * u**3 + 3 * u**2, u**3 - u**2
        return h00 * ys[k] + h10 * h[k] * m[k] + h01 * ys[k + 1] + h11 * h[k] * m[k + 1]
    return f


def path_fn(shots):
    """시각 t → (cx, cy, z)."""
    segs = []
    for kf in keyframes(shots):
        ts = [k[0] for k in kf]
        # 같은 시각 키프레임이 겹치면 조금 민다
        for i in range(1, len(ts)):
            if ts[i] <= ts[i - 1]:
                ts[i] = ts[i - 1] + 1e-3
        vals = [_log(k[1]) for k in kf]
        fs = [pchip(ts, [v[j] for v in vals]) for j in range(3)]
        segs.append((kf[0][0], fs))

    def at(t):
        fs = segs[0][1]
        for t0, f in segs:
            if t >= t0 - 1e-9:
                fs = f
        return fs[0](t), fs[1](t), math.exp(fs[2](t))
    return at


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
    cam = path_fn(shots)
    drift = float(cut.get("drift", 0))
    flick = float(cut.get("flicker", 0))
    rng = np.random.default_rng(abs(hash(cut["id"])) % 2**32)
    fl_phase = rng.uniform(0, 10, 3)
    nf = int(round(dur * fps))
    for f in range(nf):
        t = f / fps
        cx, cy, z = cam(t)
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
