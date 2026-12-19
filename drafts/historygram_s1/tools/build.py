"""역사그램 편 영상 조립: 나레이션(타입캐스트) + 컷 그림/시댄스 영상 + 하단 자막 + 연도 표시.

사용:
  python tools/build.py ep01                # 나레이션 생성(없을 때만) + 영상 조립
  python tools/build.py ep01 --tts-only     # 나레이션만 만든다
  python tools/build.py ep01 --placeholder  # 그림이 없는 컷은 회색 임시 화면으로 (길이·자막 확인용)
  python tools/build.py ep01 --bgm music.mp3

결과 (ep01/out/):
  ep01_A.mp4 / ep01_B.mp4 / ep01_C.mp4  편 오프닝 / 본편 / 다음 편 예고 (합본 때는 B만 이어 붙인다)
  ep01_full.mp4                         업로드용 (A+B+C)
  ep01_full.srt, ep01_B.srt             자막 파일
  chapters.txt                          유튜브 챕터용 시간
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import urllib.request
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

import camera
import radio

# 라디오 극장판(--radio): 컷 id → 카드 내용(radio.yml). None 이면 그림 영상판
RADIO: dict | None = None
RADIO_LABEL = ""

W, H, FPS = 1920, 1080, 30
ROOT = Path(__file__).resolve().parents[3]  # 저장소 루트
FONT_B = ROOT / "assets/fonts/Pretendard-Bold.otf"
FONT_K = ROOT / "assets/fonts/Pretendard-Black.otf"
LEAD, TAIL = 0.6, 1.2  # 컷마다 나레이션 앞뒤 여백(초)
CH_PAUSE = 0.6  # 새 장(chapter)이 시작하는 컷은 앞 여백을 더 둔다
XD = 0.8  # 장면 전환 디졸브 길이(초). 앞 컷 꼬리와 다음 컷 머리가 겹친다 (여백 합 LEAD+TAIL 보다 짧게)
SUB_SIZE, SUB_LINE = 62, 22  # 자막 글자 크기, 한 줄 최대 글자 수 (SUB_LINE 을 바꾸면 문장 나눔이 달라져 camera 의 at 번호가 어긋난다)


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


# ---------- 나레이션 ----------
def tts(text: str, emotion: str, cfg: dict, out: Path) -> None:
    body = {
        "voice_id": cfg["voice"], "text": text, "model": cfg.get("model", "ssfm-v30"), "language": "kor",
        "prompt": {"emotion_preset": emotion, "emotion_intensity": 1},
        "output": {"audio_format": "mp3", "audio_tempo": cfg.get("tempo", 1.0)},
    }
    req = urllib.request.Request(
        "https://api.typecast.ai/v1/text-to-speech", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-API-KEY": os.environ.get("TYPECAST_API_KEY", "proxy")})
    with urllib.request.urlopen(req, timeout=120) as r:
        out.write_bytes(r.read())


def narration(ep: Path, cfg: dict, cut: dict) -> Path:
    emo = cut.get("emotion", "normal")
    key = hashlib.sha1(f"{cfg['voice']}|{cfg.get('model')}|{cfg.get('tempo')}|{emo}|{cut['text']}".encode()).hexdigest()[:8]
    d = ep / "audio"
    d.mkdir(exist_ok=True)
    out = d / f"{cut['id']}_{key}.mp3"
    if not out.exists():
        for old in d.glob(f"{cut['id']}_*.mp3"):
            old.unlink()
        print(f"  나레이션 생성 {cut['id']}")
        tts(cut["text"], emo, cfg, out)
    return out


# ---------- 자막 ----------
def chunks(text: str) -> list[str]:
    """자막 한 화면(최대 2줄) 단위로 나눈다."""
    sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    out = []
    for s in sents:
        while len(s) > SUB_LINE * 2:
            cut = s.rfind(", ", 0, SUB_LINE * 2)
            if cut < SUB_LINE // 2:
                cut = s.rfind(" ", 0, SUB_LINE * 2)
            out.append(s[:cut + 1].strip())
            s = s[cut + 1:].strip()
        out.append(s)
    return out


def wrap(text: str, font: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    words, lines, cur = text.split(" "), [], ""
    for w_ in words:
        t = f"{cur} {w_}".strip()
        if font.getlength(t) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


def sub_png(text: str, out: Path) -> None:
    """영화 자막처럼: 배경 상자 없이 흰 글씨 + 얇은 검은 테두리 + 부드러운 그림자."""
    from PIL import ImageFilter
    font = ImageFont.truetype(str(FONT_B), SUB_SIZE)
    lines = wrap(text, font, int(SUB_SIZE * SUB_LINE * 1.05))
    lh = int(SUB_SIZE * 1.32)
    bottom = H - 72
    top = bottom - lh * len(lines)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for i, l in enumerate(lines):
        sd.text((W / 2 + 2, top + i * lh + 3), l, font=font, fill=(0, 0, 0, 200), anchor="ma",
                stroke_width=5, stroke_fill=(0, 0, 0, 200))
    img = shadow.filter(ImageFilter.GaussianBlur(5))
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        d.text((W / 2, top + i * lh), l, font=font, fill=(255, 255, 255, 255), anchor="ma",
               stroke_width=3, stroke_fill=(0, 0, 0, 230))
    img.save(out)


def year_png(text: str, out: Path) -> None:
    font = ImageFont.truetype(str(FONT_B), 38)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((64, 52), text, font=font, fill=(255, 255, 255, 235), stroke_width=3, stroke_fill=(0, 0, 0, 160))
    img.save(out)


def badge_png(text: str, out: Path) -> None:
    """오른쪽 위 시리즈 표시 (예: 역사그램 · 고려 특집)."""
    font = ImageFont.truetype(str(FONT_B), 32)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((W - 64, 56), text, font=font, fill=(240, 215, 160, 230), anchor="ra",
           stroke_width=3, stroke_fill=(0, 0, 0, 150))
    img.save(out)


def title_png(text: str, out: Path) -> None:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 110))
    d = ImageDraw.Draw(img)
    lines = text.split("\n")
    f1 = ImageFont.truetype(str(FONT_B), 54)
    f2 = ImageFont.truetype(str(FONT_K), 120)
    d.text((W / 2, H / 2 - 150), "역사그램", font=f1, fill=(230, 200, 140), anchor="mm")
    d.text((W / 2, H / 2 - 60), lines[0], font=f1, fill="white", anchor="mm")
    if len(lines) > 1:
        d.text((W / 2, H / 2 + 60), lines[1], font=f2, fill="white", anchor="mm")
    img.save(out)


def fallback_image(src: Path, fb: dict, out: Path) -> None:
    """src 의 focus 영역(가로·세로 비율 0~1: [x0, y0, 너비])을 16:9 로 잘라 키우고, dim 만큼 어둡게."""
    from PIL import ImageEnhance
    img = Image.open(src).convert("RGB")
    x0, y0, fw = fb.get("focus", [0, 0, 1])
    box = (int(x0 * W), int(y0 * H), int((x0 + fw) * W), int((y0 + fw) * H))
    img = img.crop(box).resize((W, H), Image.LANCZOS)
    if fb.get("dim"):
        img = ImageEnhance.Brightness(img).enhance(1 - fb["dim"])
    img.save(out)


def placeholder(cid: str, out: Path) -> None:
    img = Image.new("RGB", (W, H), (58, 56, 52))
    d = ImageDraw.Draw(img)
    d.text((W / 2, H / 2 - 60), f"{cid}  (그림 없음)", font=ImageFont.truetype(str(FONT_B), 72), fill=(150, 145, 135), anchor="mm")
    img.save(out)


# ---------- 컷 영상 ----------
def make_clip(ep: Path, cut: dict, audio: Path, year: str | None, tmp: Path, use_placeholder: bool, badge: Path | None = None) -> tuple[Path, float, list]:
    adur = duration(audio)
    lead = LEAD + (CH_PAUSE if cut.get("chapter") else 0)
    dur = lead + adur + TAIL
    nf = int(round(dur * FPS))
    cid = cut["id"]
    image = ep / "cuts" / f"{cut.get('image', cid)}.png"
    fb = cut.get("fallback")
    if fb and not image.exists():  # 아직 그림이 없으면 다른 컷 일부를 확대해 임시로 쓴다
        src = ep / "cuts" / f"{fb['image']}.png"
        if src.exists():
            image = tmp / f"fb_{cid}.png"
            fallback_image(src, fb, image)
    video = ep / "videos" / f"{cut['video']}.mp4" if cut.get("video") else None
    still = None
    if RADIO is not None:  # 그림 대신 핵심 내용 카드, 카메라는 아주 느린 밀기만
        image = tmp / f"card_{cid}.png"
        radio.card_png(RADIO.get(cid, {}), cut.get("_chapter"), RADIO_LABEL, (FONT_B, FONT_K), image, title=cut.get("title_card"))
        cut = {k: v for k, v in cut.items() if k not in ("drift", "flicker")}
        cut["camera"] = [{"from": [0.5, 0.45, 1.0], "to": [0.5, 0.45, 1.025]}]
        video, year, badge = None, None, None

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    if video and video.exists():
        # 영상이 컷보다 짧으면 최대 1.6배까지 천천히 재생하고, 그래도 남으면 마지막 장면을 멈춘 채 이어 간다
        slow = min(max(dur / duration(video), 1.0), 1.6)
        cmd += ["-i", str(video)]
        base = (f"[0:v]setpts={slow:.3f}*PTS,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                f"minterpolate=fps={FPS}:mi_mode=blend,setsar=1,"
                f"tpad=stop_mode=clone:stop_duration={dur:.3f},trim=duration={dur:.3f}")
    else:
        if not image.exists():
            if not use_placeholder:
                raise SystemExit(f"그림이 없습니다: {image} (임시 화면으로 보려면 --placeholder)")
            image = tmp / f"ph_{cid}.png"
            placeholder(cut.get("image", cid), image)
        # 카메라 연출(camera.py)로 그린 화면을 파이프로 받는다
        cmd += ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", str(FPS), "-i", "-"]
        base = f"[0:v]setsar=1,trim=duration={dur:.3f}"
        still = image
    cmd += ["-i", str(audio)]

    overlays: list[tuple[Path, float, float]] = []
    if cut.get("title_card") and RADIO is None:
        p = tmp / f"title_{cid}.png"
        title_png(cut["title_card"], p)
        overlays.append((p, 0, dur))
    if badge and not cut.get("title_card"):
        overlays.append((badge, 0, dur))
    if year:
        p = tmp / f"year_{cid}.png"
        year_png(year, p)
        overlays.append((p, 0, dur))
    parts = chunks(cut["text"])
    total = sum(len(c) for c in parts)
    t = lead
    subs = []
    chunk_starts = []
    for i, c in enumerate(parts):
        chunk_starts.append(t)
        span = adur * len(c) / total
        p = tmp / f"sub_{cid}_{i}.png"
        sub_png(c, p)
        # 자막은 장면 전환(디졸브) 구간에 걸치지 않게: 앞 컷 마지막 자막은 전환 전에 내리고, 첫 자막은 나레이션 직전에 올린다
        start, end = (max(0.0, lead - 0.2) if i == 0 else t), (dur - XD if i == len(parts) - 1 else t + span)
        overlays.append((p, start, end))
        subs.append((t, t + span, c))
        t += span
    for p, _, _ in overlays:
        cmd += ["-i", str(p)]

    fg = [base + "[v0]"]
    last = "v0"
    anorm = f"[1:a]loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo,adelay={int(lead * 1000)}|{int(lead * 1000)},apad,atrim=duration={dur:.3f}"
    if RADIO is not None:  # 목소리 파형
        fg.append(anorm + ",asplit[aout][aw]")
        fg.append(radio.wave_filter("[aw]", "[wave]", dur))
        fg.append(f"[v0][wave]overlay={(W - radio.WAVE_W) // 2}:{radio.WAVE_Y}:shortest=1:format=rgb[vw]")
        last = "vw"
    else:
        fg.append(anorm + "[aout]")
    for k, (_, a, b) in enumerate(overlays):
        fg.append(f"[{last}][{k + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{k + 1}]")
        last = f"v{k + 1}"
    fg.append(f"[{last}]format=yuv420p[vout]")
    out = tmp / f"clip_{cid}.mp4"
    cmd += ["-filter_complex", ";".join(fg), "-map", "[vout]", "-map", "[aout]", "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", str(out)]
    if still is None:
        run(cmd)
    else:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        camera.render(still, cut, chunk_starts, dur, FPS, (W, H), proc)
        proc.stdin.close()
        if proc.wait():
            raise SystemExit(f"ffmpeg 실패: {cid}")
    return out, dur, subs


def starts_of(durs: list[float]) -> list[float]:
    """디졸브로 XD 초씩 겹칠 때 각 컷이 시작하는 시각."""
    out, t = [], 0.0
    for d in durs:
        out.append(t)
        t += d - XD
    return out


def join(clips: list[Path], durs: list[float], kinds: list[str], out: Path) -> None:
    """컷들을 디졸브(xfade)로 잇는다. kinds[k] 는 k번째 컷으로 넘어갈 때 전환 (fade: 디졸브, fadeblack: 검은 화면 거쳐).
    소리는 겹치지 않고 각 컷 시작 시각에 그대로 놓는다 (겹치는 구간은 여백이라 나레이션이 잘리지 않는다)."""
    st = starts_of(durs)
    total = st[-1] + durs[-1]
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for c in clips:
        cmd += ["-i", str(c)]
    fg, last = [], "0:v"
    for k in range(1, len(clips)):
        fg.append(f"[{last}][{k}:v]xfade=transition={kinds[k]}:duration={XD}:offset={st[k]:.3f}[x{k}]")
        last = f"x{k}"
    fg.append(f"[{last}]fade=t=in:d=0.5,fade=t=out:st={total - 1.0:.3f}:d=1.0,format=yuv420p[vout]")
    for k in range(len(clips)):
        ms = int(round(st[k] * 1000))
        fg.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]")
    fg.append(f"{''.join(f'[a{k}]' for k in range(len(clips)))}amix=inputs={len(clips)}:normalize=0,atrim=duration={total:.3f}[aout]")
    cmd += ["-filter_complex", ";".join(fg), "-map", "[vout]", "-map", "[aout]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", str(out)]
    run(cmd)


# ---------- 배경음악 ----------
XF = 6.0  # 장 음악이 바뀔 때 앞 음악과 다음 음악이 겹치며 바뀌는 시간(초). 경계 앞뒤로 절반씩


def find_music(ep: Path, name: str) -> Path | None:
    if Path(name).exists():
        return Path(name)
    for ext in (".mp3", ".wav", ".m4a"):
        f = ep / "music" / f"{name}{ext}"
        if f.exists():
            return f
    return None


def make_bed(ep: Path, cues: list[tuple[float, str]], total: float, vol: float, out: Path) -> bool:
    """장면별 음악을 이어 붙인 배경음악 한 줄(전체 길이)을 만든다. 파일이 없는 장면은 조용히."""
    inputs, fg, labels = [], [], []
    for i, (start, name) in enumerate(cues):
        f = find_music(ep, name)
        if not f:
            print(f"  (배경음악 없음: {name}, 이 구간은 음악 없이)")
            continue
        end = cues[i + 1][0] if i + 1 < len(cues) else total
        last = i + 1 == len(cues)
        first = start == 0
        start = start if first else max(0.0, start - XF / 2)
        length = (end if last else end + XF / 2) - start
        fade_in = 1.0 if first else XF
        fade_out = 4.0 if last else XF
        k = len(labels)
        inputs += ["-stream_loop", "-1", "-i", str(f)]
        ms = int(start * 1000)
        fg.append(f"[{k}:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,aformat=channel_layouts=stereo,atrim=duration={length:.3f},asetpts=PTS-STARTPTS,"
                  f"afade=t=in:d={fade_in}:curve=qsin,afade=t=out:st={max(0, length - fade_out):.3f}:d={fade_out}:curve=qsin,adelay={ms}|{ms}[m{k}]")
        labels.append(f"[m{k}]")
    if not labels:
        return False
    fg.append(f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0,volume={vol},apad,atrim=duration={total:.3f}[bed]")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fg),
         "-map", "[bed]", "-c:a", "pcm_s16le", str(out)])
    return True


def add_bed(video: Path, bed: Path, offset: float, out: Path) -> None:
    """영상 소리(나레이션)에 배경음악의 offset~ 구간을 섞는다."""
    dur = duration(video)
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(video), "-ss", f"{offset:.3f}", "-i", str(bed),
         "-filter_complex", "[0:a][1:a]amix=inputs=2:duration=first:normalize=0[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", str(out)])


def srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def write_srt(entries: list[tuple[float, float, str]], out: Path) -> None:
    out.write_text("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(entries, 1)))


def setup_radio(ep: Path, cfg: dict) -> None:
    """라디오 극장판 준비: 카드 내용을 읽고, 컷마다 지금 장 이름을 붙인다."""
    global RADIO, RADIO_LABEL
    RADIO = yaml.safe_load((ep / "radio.yml").read_text()) or {}
    RADIO_LABEL = f"역사그램 라디오 극장 · {cfg['series']} {cfg['episode']}편" if cfg.get('episode') else f"역사그램 라디오 극장 · {cfg['series']}"
    chapter, n = None, 0
    for c in cfg["cuts"]:
        if c.get("chapter"):
            n += 1
            chapter = f"{n}장  {c['chapter']}"
        if c["part"] == "C":
            chapter = "다음 편 예고"
        c["_chapter"] = None if c.get("title_card") else chapter


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--tts-only", action="store_true")
    ap.add_argument("--placeholder", action="store_true")
    ap.add_argument("--bgm", type=Path)
    ap.add_argument("--radio", action="store_true", help="라디오 극장판: 그림 대신 radio.yml 핵심 내용 카드 → out_radio/")
    args = ap.parse_args()

    ep = Path(args.episode)
    cfg = yaml.safe_load((ep / "script.yml").read_text())
    cuts = cfg["cuts"]
    audios = {c["id"]: narration(ep, cfg, c) for c in cuts}
    total_audio = sum(duration(a) for a in audios.values())
    print(f"나레이션 합계 {total_audio:.1f}초")
    if args.tts_only:
        return

    out_dir = ep / ("out_radio" if args.radio else "out")
    if args.radio:
        setup_radio(ep, cfg)
    tmp = out_dir / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    name = ep.name
    by_part: dict[str, list[Path]] = {"A": [], "B": [], "C": []}
    info: dict[Path, tuple[float, str]] = {}  # 컷 → (길이, 들어올 때 전환)
    srt_full, srt_b, chapters = [], [], []
    cues: list[tuple[float, str]] = []
    t_full = t_b = 0.0
    badge = None
    if cfg.get("series"):
        badge = tmp / "badge.png"
        badge_png(f"역사그램 · {cfg['series']}", badge)
    for c in cuts:
        clip, dur, subs = make_clip(ep, c, audios[c["id"]], c.get("year"), tmp, args.placeholder, badge)
        print(f"  {c['id']} {dur:5.1f}초")
        by_part[c["part"]].append(clip)
        info[clip] = (dur, "fadeblack" if c.get("chapter") or c.get("title_card") else "fade")
        if c.get("music"):
            cues.append((t_full, c["music"]))
        srt_full += [(t_full + a, t_full + b, s) for a, b, s in subs]
        if c["part"] == "B":
            if c.get("chapter"):
                chapters.append((t_full, c["chapter"]))
            srt_b += [(t_b + a, t_b + b, s) for a, b, s in subs]
            t_b += dur - XD
        t_full += dur - XD

    t_full += XD  # 마지막 컷은 겹치지 않는다
    if args.bgm:  # 음악 하나로 통째로
        cues = [(0.0, str(args.bgm))]
    bed = tmp / "bed.wav"
    has_bed = bool(cues) and make_bed(ep, cues, t_full, cfg.get("music_volume", 0.12), bed)
    parts = {"A": by_part["A"], "B": by_part["B"], "C": by_part["C"], "full": by_part["A"] + by_part["B"] + by_part["C"]}
    offsets = {"A": 0.0, "B": sum(info[c][0] - XD for c in by_part["A"]), "full": 0.0}
    offsets["C"] = offsets["B"] + sum(info[c][0] - XD for c in by_part["B"])
    for part, clips in parts.items():
        if not clips:
            continue
        out = out_dir / f"{name}_{part}.mp4"
        if has_bed:
            raw = tmp / f"raw_{part}.mp4"
            join(clips, [info[c][0] for c in clips], [info[c][1] for c in clips], raw)
            add_bed(raw, bed, offsets[part], out)
        else:
            join(clips, [info[c][0] for c in clips], [info[c][1] for c in clips], out)
    write_srt(srt_full, out_dir / f"{name}_full.srt")
    write_srt(srt_b, out_dir / f"{name}_B.srt")
    if chapters and chapters[0][0] < 10:  # 유튜브 챕터는 0:00 에서 시작해야 한다
        chapters[0] = (0.0, chapters[0][1])
    (out_dir / "chapters.txt").write_text("".join(
        f"{int(t // 60)}:{int(t % 60):02d} {y}\n" for t, y in chapters))
    print(f"완성: {out_dir / (name + '_full.mp4')}  ({t_full / 60:.1f}분)")


if __name__ == "__main__":
    main()
