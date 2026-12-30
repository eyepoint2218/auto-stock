"""혜택알람 캐러셀 카드(01·02·03) + 타입캐스트 내레이션 → 유튜브 쇼츠(1080x1920).

사용: python tools/deal_shorts.py drafts/shorts_deal_xxx/script.yml
타입캐스트 키는 환경의 네트워크 시크릿으로 자동 주입됨 (api.typecast.ai).

script.yml
  cards: published/2026-12-17_0600/out     # 01.png·02.png·03.png 가 있는 폴더
  hook: "와퍼 4,900원\n12/20까지"            # 위쪽 검은 칸 문구 (1~2줄, 둘째 줄 노란색)
  voice: tc_6050baed630c0d0906e65cc5        # 생략 시 기본 목소리
  extra: false                              # 번외(정규 매일 제작이 아닌 추가 제작)면 true → 파일 이름 끝에 n
  subtitles: false                          # 아래 자막 박스 (기본 끔)
  slides:
    - card: 01.png
      lines:
        - [toneup, "화면 자막", "읽을 문장(생략하면 자막 그대로)"]
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path
import yaml
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from screendaily.cards import font

VOICE = "tc_6050baed630c0d0906e65cc5"   # E-seller Sherri (사용자 지정 2026-12-16)
BOLD, BLACK = "Pretendard-Bold.otf", "Pretendard-Black.otf"
YELLOW = (255, 229, 0)
W, H = 1080, 1920
CARD_Y = 260            # 카드 1080x1350 → 260~1610
SUB_Y = 1640            # 자막 박스 시작 (1640~1760). 그 아래는 유튜브 제목·버튼 자리라 비움


def tts(voice, emo, text, out: Path):
    if out.exists():
        return
    body = {"voice_id": voice, "text": text, "model": "ssfm-v30", "language": "kor",
            "prompt": {"emotion_type": "preset", "emotion_preset": emo, "emotion_intensity": 1.0},
            "output": {"audio_format": "mp3", "audio_tempo": 1.1}}
    req = urllib.request.Request("https://api.typecast.ai/v1/text-to-speech", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "X-API-KEY": "injected-by-proxy"})
    out.write_bytes(urllib.request.urlopen(req, timeout=60).read())


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode())


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w_ in text.split(" "):
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) > width and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    return lines + [cur]


def frame(card: Path, hook: str, text: str, out: Path):
    im = Image.new("RGB", (W, H), (0, 0, 0))
    im.paste(Image.open(card).convert("RGB").resize((W, 1350)), (0, CARD_Y))
    d = ImageDraw.Draw(im)
    # 위쪽 후킹 문구: 첫 줄 흰색, 둘째 줄 노란색
    hl = hook.split("\n")[:2]
    fh = font(BLACK, 92 if len(hl) == 1 else 80)
    ys = [CARD_Y / 2] if len(hl) == 1 else [CARD_Y / 2 - 48, CARD_Y / 2 + 48]
    for i, (ln, y) in enumerate(zip(hl, ys)):
        d.text((W / 2, y), ln, font=fh, fill=(255, 255, 255) if i == 0 else YELLOW, anchor="mm")
    # 아래 자막: 기본은 넣지 않음 (사용자 요청 2026-12-16). script.yml 에 subtitles: true 일 때만
    if text:
        fs = font(BLACK, 56)
        lines = wrap(d, text, fs, W - 140)[:2]
        bh = 40 + 72 * len(lines)
        d.rounded_rectangle((40, SUB_Y, W - 40, SUB_Y + bh), radius=28, fill=(0, 0, 0), outline=YELLOW, width=5)
        for i, ln in enumerate(lines):
            d.text((W / 2, SUB_Y + 20 + 36 + 72 * i), ln, font=fs, fill=(255, 255, 255), anchor="mm")
    im.save(out, quality=92)


ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^(\d{8})_(\d+)(n?)\.mp4$")


def auto_name(base: Path, extra: bool) -> str:
    """쇼츠 파일 이름: 게시일_차수.mp4 (예 20261218_02.mp4), 번외는 끝에 n (20261217_01n.mp4).
    차수는 queue/·published/ 의 쇼츠 중 가장 큰 번호 + 1 (번외 포함, 사용자 요청 2026-12-16)."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", base.parent.name)
    date = "".join(m.groups()) if m else ""
    nums = [int(NAME_RE.match(f.name).group(2)) for d in ("queue", "published")
            for f in (ROOT / d).glob("*/shorts/*.mp4") if NAME_RE.match(f.name)]
    nums += [int(NAME_RE.match(f.name).group(2)) for f in (ROOT / "youtube").glob("*/*.mp4") if NAME_RE.match(f.name)]
    for f in base.glob("*.mp4"):           # 다시 만들 때는 기존 번호 그대로
        if NAME_RE.match(f.name):
            return f.name
    return f"{date}_{max(nums, default=0) + 1:02d}{'n' if extra else ''}.mp4"


def main(script_path):
    sp = Path(script_path); base = sp.parent
    cfg = yaml.safe_load(sp.read_text())
    cards = Path(cfg["cards"]); voice = cfg.get("voice", VOICE)
    tmp = base / "_build"; tmp.mkdir(exist_ok=True)
    (base / "audio").mkdir(exist_ok=True)
    segs = []
    for si, s in enumerate(cfg["slides"]):
        for li, ln in enumerate(s["lines"]):
            emo, text = ln[0], ln[1]
            say = ln[2] if len(ln) > 2 else text
            a = base / "audio" / f"s{si+1}_{li+1}.mp3"
            tts(voice, emo, say, a)
            fr = tmp / f"f{si}_{li}.jpg"; frame(cards / s["card"], cfg["hook"], text if cfg.get("subtitles") else "", fr)
            pad = 0.5 if li == len(s["lines"]) - 1 else 0.15
            seg = tmp / f"seg{si:02d}_{li:02d}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(fr), "-i", str(a),
                            "-filter_complex", f"[1:a]aresample=44100,apad=pad_dur={pad}[a]",
                            "-map", "0:v", "-map", "[a]", "-t", f"{dur(a)+pad:.3f}", "-r", "30",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-ac", "2", str(seg)], check=True)
            segs.append(seg)
    lst = tmp / "list.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in segs))
    name = cfg.get("output") or (auto_name(base, bool(cfg.get("extra"))) if base.name == "shorts" else base.name + ".mp4")
    out = base / name
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
    # 썸네일·검수용으로 첫 장면 저장
    (tmp / "f0_0.jpg").replace(base / "thumb.jpg")
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir()
    print(out, f"{dur(out):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
