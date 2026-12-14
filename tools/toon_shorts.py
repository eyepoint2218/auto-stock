"""식빵찐빵 카드 + 타입캐스트 더빙 → 유튜브 쇼츠(1080x1920) 만들기.

사용: python tools/toon_shorts.py drafts/shorts_xxx/script.yml
타입캐스트 키는 환경의 네트워크 시크릿(X-API-KEY)으로 자동 주입됨.
"""
import json, subprocess, sys, urllib.request
from pathlib import Path
import yaml
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from screendaily.cards import font, TOON_FONT

VOICES = {"jjin": ("tc_6080369d3211aa112ab131db", "찐빵", (255, 140, 160)),
          "sik": ("tc_69c1f8e4f8842d80fbe7fa4f", "식빵", (245, 160, 40))}
W, H = 1080, 1920
CARD_Y = 180
SUB_Y = 1580


def tts(who, emo, text, out: Path):
    if out.exists():
        return
    body = {"voice_id": VOICES[who][0], "text": text, "model": "ssfm-v30", "language": "kor",
            "prompt": {"emotion_type": "preset", "emotion_preset": emo, "emotion_intensity": 1.0},
            "output": {"audio_format": "mp3"}}
    req = urllib.request.Request("https://api.typecast.ai/v1/text-to-speech", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "X-API-KEY": "injected-by-proxy"})
    out.write_bytes(urllib.request.urlopen(req, timeout=60).read())


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(p)]).decode())


def frame(card: Path, who, text, out: Path):
    im = Image.new("RGB", (W, H), (255, 250, 236))
    c = Image.open(card).convert("RGB")
    im.paste(c, (0, CARD_Y))
    if who:
        d = ImageDraw.Draw(im)
        name, col = VOICES[who][1], VOICES[who][2]
        f = font(TOON_FONT, 54)
        # 줄바꿈
        words, lines, cur = text.split(" "), [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if d.textlength(t, font=f) > W - 160 and cur:
                lines.append(cur); cur = w_
            else:
                cur = t
        lines.append(cur)
        y = SUB_Y
        d.rounded_rectangle((60, y - 20, W - 60, y + 70 + 70 * len(lines)), radius=36, fill=(255, 255, 255), outline=(17, 17, 17), width=6)
        d.rounded_rectangle((90, y - 50, 90 + d.textlength(name, font=font(TOON_FONT, 40)) + 50, y + 10), radius=24, fill=col, outline=(17, 17, 17), width=5)
        d.text((115, y - 20), name, font=font(TOON_FONT, 40), fill=(17, 17, 17), anchor="lm")
        for i, ln in enumerate(lines):
            d.text((W / 2, y + 60 + 70 * i), ln, font=f, fill=(17, 17, 17), anchor="mm")
    im.save(out, quality=92)


def main(script_path):
    sp = Path(script_path); base = sp.parent
    cfg = yaml.safe_load(sp.read_text())
    cards = Path(cfg["cards"]); tmp = base / "_build"; tmp.mkdir(exist_ok=True)
    (base / "audio").mkdir(exist_ok=True)
    segs = []
    for si, s in enumerate(cfg["slides"]):
        for li, (who, emo, text) in enumerate(s["lines"]):
            a = base / "audio" / f"s{si+1}_{li+1}_{who}.mp3"
            tts(who, emo, text, a)
            fr = tmp / f"f{si}_{li}.jpg"; frame(cards / s["card"], who, text, fr)
            pad = 0.7 if li == len(s["lines"]) - 1 else 0.3
            seg = tmp / f"seg{si:02d}_{li:02d}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(fr), "-i", str(a),
                            "-filter_complex", f"[1:a]aresample=44100,apad=pad_dur={pad}[a]",
                            "-map", "0:v", "-map", "[a]", "-t", f"{dur(a)+pad:.3f}", "-r", "30",
                            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-ac", "2", str(seg)], check=True)
            segs.append(seg)
    lst = tmp / "list.txt"; lst.write_text("".join(f"file '{p.name}'\n" for p in segs))
    out = base / (cfg.get("output") or (base.name + ".mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir()
    print(out, f"{dur(out):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
