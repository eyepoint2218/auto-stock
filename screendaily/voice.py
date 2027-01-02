"""쇼츠 목소리 더빙 (format: shorts, post.yml 의 voice:).

    voice:
      name: tc_65e02cd537dfdac4257ca957   # 나레이션 목소리. tc_ 로 시작하면 타입캐스트, ko-KR-... 이면 Edge 음성
      rate: "+0%"                   # 말 빠르기 (타입캐스트는 audio_tempo 로 바꿔 보냄: +15% → 1.15)
      bubble: tc_...                # 말풍선 대사 목소리 (없으면 나레이션 목소리)
      model: ssfm-v30               # 타입캐스트 모델 (기본 ssfm-v30)
      emotion: normal               # 타입캐스트 감정 (normal, sad, angry, happy, tonedown, toneup, whisper)

타입캐스트 API 키는 환경 변수 TYPECAST_API_KEY 에서 읽는다 (클라우드 세션은 네트워크 프록시가 X-API-KEY 를 넣어 줌).

자막(text)을 읽고, 말풍선(bubble)이 있으면 이어서 대사를 읽는다. 한 자막이 화면에 머무는 시간은
읽는 시간에 맞춘다. 만든 음성은 게시물 폴더 voice/ 에 글자·목소리별 파일로 저장해 커밋해 두면,
다음 렌더(미리보기 워크플로 포함)에서는 다시 만들지 않는다.
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
from pathlib import Path

DEFAULT = "ko-KR-SunHiNeural"
GAP = 0.25        # 자막 읽기와 말풍선 대사 사이
PAD = 0.6         # 한 자막이 끝나고 다음 자막까지 (문장 끝 쉼)


def continues(beat: dict) -> bool:
    """읽는 문장이 쉼표로 끝나 다음 자막과 이어 읽는가 (말풍선 대사가 뒤에 오면 아님)."""
    return say_text(beat.get("say") or beat.get("text", "")).endswith(",") and not beat.get("bubble")


def say_text(text: str) -> str:
    """화면 글자 → 읽을 글자 (*강조*·줄바꿈 정리)."""
    t = re.sub(r"\*", "", str(text)).replace("\n", " ")
    t = re.sub(r"\s+", " ", t).strip()
    if t and t[-1] not in ".?!…,~":  # 문장 끝 억양이 올라가지 않게 마침표
        t += "."
    return t


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def speech_span(path: Path) -> tuple[float, float]:
    """앞뒤 무음을 뺀 말소리 구간 (시작, 끝) 초."""
    total = duration(path)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "silencedetect=n=-40dB:d=0.08",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    a = ends[0] if starts and starts[0] < 0.01 and ends else 0.0
    b = starts[-1] if starts and starts[-1] > a and (len(ends) < len(starts) or ends[-1] >= total - 0.05) else total
    return max(0.0, a - 0.05), min(total, b + 0.08)


# 말풍선 역할별 타입캐스트 목소리 (자막에 speaker: 왕 처럼 적는다. post.yml voice.roles 로 덮어쓸 수 있음)
# 값은 목소리 id, 또는 {voice, model, emotion} (목소리마다 되는 모델·감정이 달라서. 역할마다 고정해 다른 사람처럼 들리지 않게)
ROLES = {
    "왕": "tc_66a1ea9420b813b5c36197f1",        # Wangkwon
    "왕비": "tc_602bd483b1837361b08c1ab6",      # Lady Cho
    "젊은여성": {"voice": "tc_6453435e7a050a4142d4997e", "model": "ssfm-v31", "emotion": "tonedown"},  # Seungah, 낮은 톤 (2026-12-12 사용자 지정)
    "장군": "tc_63da4298fec1d339dd0f4e65",      # Kijang Kim
    "젊은남성": "tc_648aaee9248bcd37dad435e6",  # Mooyeol, 젊은 남자 목소리 (2026-12-25 사용자 지정, 젊은 선비·청년 대사)
    "노인": "tc_60ad08c829e878c3c7d73965",      # 노인 남자 목소리 (2026-12-23 사용자 지정, 노년 인물 대사)
    "할머니": "tc_5ebea242728f5b00075e6211",    # 할머니 목소리 (2027-01-02 사용자 지정, 나이 든 여성 대사)
    "나레이션": "tc_65e02cd537dfdac4257ca957",  # Risan Ji
}
TYPECAST_USED = False  # 이번 실행에서 타입캐스트로 새로 만든 조각이 있는가 (있으면 크레딧을 보여 준다)
_CA = "/root/.ccr/ca-bundle.crt"


def _tc_headers() -> dict:
    return {"X-API-KEY": os.environ.get("TYPECAST_API_KEY") or "proxy-injected"}


def typecast_credits() -> tuple[int, int] | None:
    """타입캐스트 크레딧 (사용, 남은). 알 수 없으면 None."""
    import requests
    try:
        r = requests.get("https://api.typecast.ai/v1/users/me/subscription", headers=_tc_headers(), timeout=30,
                         verify=_CA if Path(_CA).is_file() else True)
        c = r.json()["credits"]
        return int(c["used_credits"]), int(c["plan_credits"]) - int(c["used_credits"])
    except Exception:
        return None


def credits_line() -> str:
    c = typecast_credits()
    return f"타입캐스트 크레딧: 사용 {c[0]:,} / 남은 {c[1]:,}" if c else "타입캐스트 크레딧: 확인 못 함"


def _typecast(text: str, voice: str, rate: str, cfg: dict, out: Path) -> None:
    global TYPECAST_USED
    import requests
    m = re.match(r"([+-]?\d+)%", str(rate or "+0%"))
    tempo = round(1 + (int(m.group(1)) if m else 0) / 100, 2)
    body = {"voice_id": voice, "text": text, "model": cfg.get("model") or "ssfm-v30", "language": "kor",
            "prompt": ({"emotion_type": "smart", "previous_text": cfg.get("context_before", ""),
                        "next_text": cfg.get("context_after", "")} if cfg.get("emotion") == "smart" else
                       {"emotion_preset": cfg.get("emotion") or "normal",
                        **({"emotion_intensity": float(cfg["intensity"])} if cfg.get("intensity") else {})}),
            "output": {"audio_format": "mp3", "audio_tempo": tempo}}
    r = requests.post("https://api.typecast.ai/v1/text-to-speech", json=body, timeout=120,
                      headers=_tc_headers(), verify=_CA if Path(_CA).is_file() else True)
    if r.status_code != 200 or not r.content:
        raise RuntimeError(f"타입캐스트 목소리 만들기 실패 ({r.status_code}): {text[:20]}… {r.text[:200]}")
    out.write_bytes(r.content)
    TYPECAST_USED = True


def clip(post, text: str, voice: str, rate: str, emotion: str = "", model: str = "", intensity: float = 0,
         context: tuple[str, str] = ("", "")) -> Path:
    """emotion "smart": 감정을 정하지 않고 앞뒤 상황(context)을 주어 타입캐스트가 감정을 잡게 한다."""
    """text 를 읽은 mp3 (없으면 만든다)."""
    cfg = dict(post.voice or {})
    if emotion:
        cfg["emotion"] = emotion
    if model:
        cfg["model"] = model
    if intensity:
        cfg["intensity"] = intensity
    if any(context):
        cfg["context_before"], cfg["context_after"] = context
    tc = voice.startswith("tc_")
    extra = f"|{cfg.get('model') or 'ssfm-v30'}|{cfg.get('emotion') or 'normal'}" + (f"|{cfg['intensity']}" if cfg.get("intensity") else "") + ("|" + "|".join(context) if any(context) else "") if tc else ""
    key = hashlib.sha1(f"{voice}|{rate}|{text}{extra}".encode()).hexdigest()[:12]
    d = post.dir / "voice"
    d.mkdir(exist_ok=True)
    p = d / f"{key}.mp3"
    if p.is_file() and p.stat().st_size > 0:
        return p
    if tc:
        _typecast(text, voice, rate, cfg, p)
        return p
    exe = shutil.which("edge-tts")
    if not exe:
        raise RuntimeError("목소리 파일이 없고 edge-tts 도 없어요: pip install edge-tts 후 다시 만드세요")
    cmd = [exe, "--voice", voice, f"--rate={rate}", "--text", text, "--write-media", str(p)]
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if proxy:
        cmd += ["--proxy", proxy]
    env = dict(os.environ)
    if Path("/root/.ccr/ca-bundle.crt").is_file():
        env.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=120)
    if r.returncode or not p.is_file() or p.stat().st_size == 0:
        p.unlink(missing_ok=True)
        raise RuntimeError(f"목소리 만들기 실패: {text[:20]}… {r.stderr.strip()[-200:]}")
    return p


def beat_clips(post, beat: dict) -> tuple[list[tuple[Path, float]], float]:
    """자막 한 개의 음성 조각들 [(파일, 이 자막 시작부터 몇 초 뒤)] 과 읽는 데 걸리는 시간."""
    cfg = post.voice or {}
    name = cfg.get("name") or DEFAULT
    rate = str(cfg.get("rate") or "+0%")
    parts, t = [], 0.0
    text = say_text(beat.get("say") or beat.get("text", ""))
    if text:
        p = clip(post, text, name, rate)
        a, b = speech_span(p)
        parts.append((p, t - a))   # 앞 무음만큼 당겨서 바로 말이 나오게
        t += b - a
    if beat.get("bubble") and beat.get("say_bubble", True):
        roles = {**ROLES, **(cfg.get("roles") or {})}
        who = str(beat.get("speaker") or "").replace(" ", "")
        if who and who not in roles:
            raise RuntimeError(f"모르는 speaker: {who} (쓸 수 있는 역할: {', '.join(roles)})")
        r = roles[who] if who else (cfg.get("bubble") or name)
        r = r if isinstance(r, dict) else {"voice": r}
        # 감정은 대사마다 바꾸지 않는다: 역할에 정한 목소리·모델·감정 그대로 (다른 사람처럼 들리지 않게)
        # bubble_say: 말풍선과 다르게 읽을 문장 (흐느낌·쉼 등), 역할의 rate 는 그 대사만의 빠르기
        p = clip(post, say_text(beat.get("bubble_say") or beat["bubble"]), r["voice"], str(r.get("rate") or rate),
                 r.get("emotion", ""), r.get("model", ""), r.get("intensity", 0),
                 (r.get("context_before", ""), r.get("context_after", "")))
        a, b = speech_span(p)
        t += GAP if parts else 0
        parts.append((p, t - a))
        t += b - a
    return parts, t


def mix_track(parts: list[tuple[Path, float]], length: float, out: Path) -> Path:
    """[(파일, 시작 초)] 를 한 줄 음성 트랙(wav)으로."""
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    flt = []
    for i, (p, at) in enumerate(parts):
        cmd += ["-i", str(p)]
        ms = max(0, int(round(at * 1000)))
        flt.append(f"[{i}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(len(parts)))
               + f"amix=inputs={len(parts)}:normalize=0:duration=longest,apad,atrim=0:{length:.3f}[out]")
    script = out.with_suffix(".txt")
    script.write_text(";\n".join(flt))
    cmd += ["-filter_complex_script", str(script), "-map", "[out]", "-ar", "44100", str(out)]
    subprocess.run(cmd, check=True)
    return out


def peak_db(path: Path) -> float:
    """가장 큰 소리 (dB). 목소리 트랙을 한 번에 고르게 키울 때 쓴다 (리미터로 누르면 소리가 떨린다)."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"max_volume: (-?[0-9.]+) dB", log)
    return float(m.group(1)) if m else -3.0
