"""역사그램 공통 마지막 페이지 (채널 소개 + 구독·좋아요). 고려·조선 등 어느 시대 특집에도 쓰므로 특정 시대·사료 이름은 넣지 않는다. 편 영상에는 넣지 않고 따로 쓴다.

python tools/outro.py  → intro/outro.mp4 (1920×1080), intro/outro_frame.png

인트로와 같은 먹색 한지 바탕·금색 글씨. 글자는 효과 없이 처음부터 끝까지 그대로 보이고, 파형만 소리에 맞춰 움직인다.
목소리(영환)가 채널 소개와 구독·좋아요 부탁을 읽는다. 음악은 1편 m6(새 나라).
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import radio  # noqa: E402
import build  # noqa: E402

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[1]
FB, FK = ROOT / "assets/fonts/Pretendard-Bold.otf", ROOT / "assets/fonts/Pretendard-Black.otf"
OUT = BASE / "intro"
W, H = radio.W, radio.H
CFG = {"voice": "tc_62ce545863c8ddd5a1566299", "model": "ssfm-v30", "tempo": 0.95}

MUSIC, MUSIC_AT = BASE / "ep01/music/m6.mp3", 42.0
VOICE_TEXT = ("역사그램은 지어낸 이야기가 아닌, 기록된 역사를 들려드립니다. "
              "오늘 이야기가 좋으셨다면, 구독과 좋아요 부탁드립니다. 다음 이야기에서 만나요.")
VOICE_AT, TAIL = 1.0, 2.0
WAVE_Y = 750


def center(d, text, font, y, fill):
    d.text((W / 2, y), text, font=font, fill=fill, anchor="ma")


def page() -> Image.Image:
    img = radio.background(seed=21).convert("RGBA")
    big = radio._font(FK, 180)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).text((W / 2 + 5, 120 + 8), "역사그램", font=big, fill=190, anchor="ma")
    img.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(img)
    center(d, "역사그램", big, 120, radio.CREAM + (255,))

    # 채널 소개
    center(d, "지어낸 이야기가 아닌, 기록된 역사", radio._font(FB, 60), 375, radio.GOLD + (255,))
    center(d, "사료에 남은 기록으로 들려 드리는 라디오 극장", radio._font(FB, 40), 462, (200, 188, 165, 255))

    # 구독 · 좋아요 단추
    fbtn = radio._font(FB, 56)
    labels = ["구독", "좋아요"]
    bw, bh, gap = 300, 110, 60
    x = (W - (bw * 2 + gap)) / 2
    y0 = 560
    for i, lab in enumerate(labels):
        box = [x, y0, x + bw, y0 + bh]
        if i == 0:
            d.rounded_rectangle(box, radius=55, fill=radio.GOLD + (255,))
            d.text((x + bw / 2, y0 + bh / 2), lab, font=fbtn, fill=(30, 26, 23, 255), anchor="mm")
        else:
            d.rounded_rectangle(box, radius=55, outline=radio.GOLD + (255,), width=5)
            d.text((x + bw / 2, y0 + bh / 2), lab, font=fbtn, fill=radio.GOLD + (255,), anchor="mm")
        x += bw + gap

    center(d, "다음 이야기에서 만나요", radio._font(FB, 48), 900, radio.CREAM + (235,))
    return img


def main() -> None:
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "tmp"
    tmp.mkdir(exist_ok=True)
    page().convert("RGB").save(tmp / "outro_page.png")

    voice = OUT / "outro_voice.mp3"
    if not voice.exists():
        build.tts(VOICE_TEXT, "normal", CFG, voice)
    dur = round(VOICE_AT + build.duration(voice) + TAIL, 2)

    mix = tmp / "outro_mix.wav"
    build.run(["ffmpeg", "-y", "-loglevel", "error",
               "-ss", str(MUSIC_AT), "-t", str(dur), "-i", str(MUSIC), "-i", str(voice),
               "-filter_complex",
               f"[0:a]volume=0.45,afade=t=in:d=0.6,afade=t=out:st={dur-2.0}:d=2.0[m];"
               f"[1:a]adelay={int(VOICE_AT*1000)}|{int(VOICE_AT*1000)},volume=1.6[v];"
               f"[m][v]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.89[a]",
               "-map", "[a]", "-ar", "48000", "-ac", "2", str(mix)])

    fc = ";".join([
        f"[0:v]scale={W}:{H},fps=30,format=yuv420p[bg]",
        radio.wave_filter("[1:a]", "[wv]", dur),
        f"[bg][wv]overlay=(W-w)/2:{WAVE_Y}:shortest=1,format=yuv420p[v]",
    ])
    out = OUT / "outro.mp4"
    build.run(["ffmpeg", "-y", "-loglevel", "error",
               "-loop", "1", "-t", str(dur), "-i", str(tmp / "outro_page.png"), "-i", str(mix),
               "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", "30",
               "-c:a", "aac", "-b:a", "192k", "-t", str(dur), "-movflags", "+faststart", str(out)])
    build.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "4", "-i", str(out), "-frames:v", "1", str(OUT / "outro_frame.png")])
    print(out, dur)


if __name__ == "__main__":
    main()
