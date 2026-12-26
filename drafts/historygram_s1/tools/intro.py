"""역사그램 라디오 극장 공통 인트로 (편 영상에는 넣지 않고 따로 쓴다).

python tools/intro.py  → intro/intro.mp4
python tools/intro.py --series 고려  → intro/intro_goryeo.mp4 (고려 특집 공통, "라디오 극장 · 고려 특집")
python tools/intro.py --series 고려2 → intro/intro_goryeo2.mp4 (고려 특집 17~26편 몰아보기용, "고려 특집 · 두 번째 이야기")
 (1920×1080, 약 9초), intro/intro_frame.png (미리보기 한 장)

구성: 먹색 한지 바탕이 밝아짐 → "역사그램" → 금색 "라디오 극장" → 금색 파형(음악·목소리에 맞춰 움직임)
→ "틀어 두면 역사, 눈 감으면 극장" → 어두워지며 끝. 목소리(영환)가 "역사그램 라디오 극장."과 카피, "이제 시작합니다."를 읽는다.
음악은 1편 m5(궁예의 최후) 큰북 부분을 잘라 쓴다.
"""
from __future__ import annotations

import subprocess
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

MUSIC, MUSIC_AT = BASE / "ep01/music/m5.mp3", 18.5   # 큰북이 커지는 곳부터
# 판: 공통(시리즈 이름 없음) / 고려 특집 공통. python tools/intro.py [--series 고려]
VARIANTS = {
    "": dict(name="intro", sub="라디오 극장", voice1="역사그램 라디오 극장.",
             dur=12.0, voice1_at=2.4, tag_at=4.5, voice2_at=4.9, start_at=8.1, voice3_at=8.3),
    "고려": dict(name="intro_goryeo", sub="라디오 극장 · 고려 특집", voice1="역사그램 라디오 극장, 고려 특집.",
               dur=13.0, voice1_at=2.4, tag_at=5.5, voice2_at=5.9, start_at=9.3, voice3_at=9.5),
    "고려2": dict(name="intro_goryeo2", sub="고려 특집 · 두 번째 이야기",
                voice1="역사그램 라디오 극장, 고려 특집 두 번째 이야기.",
                dur=14.0, voice1_at=2.4, tag_at=6.5, voice2_at=6.9, start_at=10.3, voice3_at=10.5),
}
V = VARIANTS[""]
VOICE2_TEXT = "틀어 두면 역사, 눈 감으면 극장."
VOICE3_TEXT = "이제 시작합니다."
CFG = {"voice": "tc_62ce545863c8ddd5a1566299", "model": "ssfm-v30", "tempo": 0.95}
WAVE_Y = 690


def layer(draw_fn) -> Image.Image:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_fn(im)
    return im


def center(d, text, font, y, fill):
    d.text((W / 2, y), text, font=font, fill=fill, anchor="ma")


def title(im):
    big = radio._font(FK, 230)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).text((W / 2 + 6, 250 + 10), "역사그램", font=big, fill=190, anchor="ma")
    im.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    center(ImageDraw.Draw(im), "역사그램", big, 250, radio.CREAM + (255,))


def sub(im):
    d = ImageDraw.Draw(im)
    f = radio._font(FB, 92)
    center(d, V["sub"], f, 535, radio.GOLD + (255,))
    w = d.textlength(V["sub"], font=f)
    for sx in (-1, 1):
        x0 = W / 2 + sx * (w / 2 + 40)
        d.line([(x0, 588), (x0 + sx * 170, 588)], fill=radio.GOLD + (255,), width=4)


def tagline(im):
    center(ImageDraw.Draw(im), "틀어 두면 역사, 눈 감으면 극장", radio._font(FB, 50), 880, (200, 188, 165, 255))


def start(im):
    center(ImageDraw.Draw(im), "이제 시작합니다", radio._font(FB, 40), 965, radio.GOLD + (255,))


def main() -> None:
    global V
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default="", choices=list(VARIANTS))
    V = VARIANTS[ap.parse_args().series]
    DUR = V["dur"]
    VOICE_AT, TAG_AT, VOICE2_AT, START_AT, VOICE3_AT = V["voice1_at"], V["tag_at"], V["voice2_at"], V["start_at"], V["voice3_at"]
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "tmp"
    tmp.mkdir(exist_ok=True)
    radio.background(seed=21).save(tmp / "bg.png")
    for name, fn in (("title", title), ("sub", sub), ("tag", tagline), ("start", start)):
        layer(fn).save(tmp / f"{name}.png")

    voice = OUT / ("intro_voice.mp3" if V["name"] == "intro" else f"{V['name']}_voice.mp3")
    if not voice.exists():
        build.tts(V["voice1"], "normal", CFG, voice)
    voice2 = OUT / "intro_voice2.mp3"
    if not voice2.exists():
        build.tts(VOICE2_TEXT, "normal", CFG, voice2)
    voice3 = OUT / "intro_voice3.mp3"
    if not voice3.exists():
        build.tts(VOICE3_TEXT, "normal", CFG, voice3)

    # 소리: 음악(앞 0.6초 서서히, 끝 2초 서서히) + 목소리
    mix = tmp / "mix.wav"
    build.run(["ffmpeg", "-y", "-loglevel", "error",
               "-ss", str(MUSIC_AT), "-t", str(DUR), "-i", str(MUSIC), "-i", str(voice), "-i", str(voice2), "-i", str(voice3),
               "-filter_complex",
               f"[0:a]volume=0.55,afade=t=in:d=0.6,afade=t=out:st={DUR-2.2}:d=2.2[m];"
               f"[1:a]adelay={int(VOICE_AT*1000)}|{int(VOICE_AT*1000)},volume=1.6[v];"
               f"[2:a]adelay={int(VOICE2_AT*1000)}|{int(VOICE2_AT*1000)},volume=1.6[v2];"
               f"[3:a]adelay={int(VOICE3_AT*1000)}|{int(VOICE3_AT*1000)},volume=1.6[v3];"
               f"[m][v][v2][v3]amix=inputs=4:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,volume=1.2dB,alimiter=limit=0.89[a]",
               "-map", "[a]", "-ar", "48000", "-ac", "2", str(mix)])

    def fade_in(i, st, d=0.9):  # 글자는 효과 없이 처음부터 끝까지 그대로 보인다 (2026-12-20 사용자 요청)
        return f"[{i}:v]format=rgba[l{i}]"

    fc = ";".join([
        f"[0:v]scale={W}:{H},fps=30,format=yuv420p[bg]",
        fade_in(1, 1.0), fade_in(2, 2.1), fade_in(3, TAG_AT), fade_in(4, START_AT, 0.6),
        radio.wave_filter("[5:a]", "[wv]", DUR).replace(f"s={radio.WAVE_W}x", f"s={radio.WAVE_W}x"),
        "[wv]null[wv2]",
        "[bg][l1]overlay=0:0[o1]", "[o1][l2]overlay=0:0[o2]", "[o2][l3]overlay=0:0[o3a]", "[o3a][l4]overlay=0:0[o3]",
        f"[o3][wv2]overlay=(W-w)/2:{WAVE_Y}:shortest=1[o4]",
        "[o4]format=yuv420p[v]",
    ])
    out = OUT / f"{V['name']}.mp4"
    build.run(["ffmpeg", "-y", "-loglevel", "error",
               "-loop", "1", "-t", str(DUR), "-i", str(tmp / "bg.png"),
               "-loop", "1", "-t", str(DUR), "-i", str(tmp / "title.png"),
               "-loop", "1", "-t", str(DUR), "-i", str(tmp / "sub.png"),
               "-loop", "1", "-t", str(DUR), "-i", str(tmp / "tag.png"),
               "-loop", "1", "-t", str(DUR), "-i", str(tmp / "start.png"),
               "-i", str(mix),
               "-filter_complex", fc, "-map", "[v]", "-map", "5:a",
               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", "30",
               "-c:a", "aac", "-b:a", "192k", "-t", str(DUR), "-movflags", "+faststart", str(out)])
    build.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(V["start_at"] + 1.4), "-i", str(out), "-frames:v", "1", str(OUT / f"{V['name']}_frame.png")])
    print(out)


if __name__ == "__main__":
    main()
