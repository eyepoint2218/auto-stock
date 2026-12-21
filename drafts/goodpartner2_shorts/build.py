"""굿파트너2 오디오 리뷰 쇼츠 빌드.

python3 build.py preview   # 표지 + 가장 긴 자막 PNG
python3 build.py audio     # lines/*.wav -> voice.wav (+ timings.json)
python3 build.py video     # subtitles.srt + output/굿파트너2_쇼츠_완성본.mp4
TTS 는 tts.py 에서 따로 생성한다.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BG = "#12161F"
GOLD, WHITE_ISH, GRAY, HANDLE_GRAY = "#E2B866", "#F4F1EA", "#B8BFCC", "#9AA3B5"
SPK_COLOR = {"지연": "#E2B866", "민수": "#8FB3FF"}
SAFE_BOTTOM = H - 300
GAP = 0.3

FONT_DIR = "/usr/share/fonts/opentype/noto"
KR_INDEX = 1  # NotoSansCJK *.ttc: 0 JP, 1 KR, 2 SC, 3 TC, 4 HK


def font(weight, size):
    return ImageFont.truetype(f"{FONT_DIR}/NotoSansCJK-{weight}.ttc", size, index=KR_INDEX)


# 읽기용 표기 -> 자막 표기
DISPLAY = [("굿파트너 투", "굿파트너2"), ("팔 회", "8회"), ("오 회", "5회"), ("이 년", "2년"),
           ("백억", "100억"), ("에스비에스", "SBS"), ("아홉 시 오십 분", "9시 50분")]


def load_script():
    turns = []
    with open(os.path.join(HERE, "script.txt"), encoding="utf-8") as f:
        lines = f.read().splitlines()[4:]  # 위 4줄은 설정 메모
    for ln in lines:
        m = re.match(r"\s*(\d+)\.\s*(\S+?):\s*(.+)", ln)
        if m:
            turns.append({"no": int(m[1]), "speaker": m[2], "text": m[3].strip()})
    return turns


def to_display(t):
    for a, b in DISPLAY:
        t = t.replace(a, b)
    return t


def split_chunks(text, limit=26):
    """문장 단위로 나누고, 긴 문장(공백 제외 limit자 초과)은 구 경계(쉼표·'에서'·조사)에서 한 번 더 나눈다."""
    sents = [s.strip() for s in re.findall(r'[^.?!]+[.?!]+["”]?\S*|[^.?!]+$', text) if s.strip()]
    out = []
    for s in sents:
        if len(s.replace(" ", "")) > limit:
            spaces = [i for i, c in enumerate(s) if c == " " and 0.3 < i / len(s) < 0.7]
            def score(i):
                w = s[:i].split(" ")[-1]
                bonus = 0 if w.endswith(",") else 0.1 if re.search(r"(에서|가|고|며|면|는데)$", w) else 1
                return bonus + abs(i - len(s) / 2) / len(s)
            i = min(spaces, key=score)
            out += [s[:i].strip(), s[i + 1:].strip()]
        else:
            out.append(s)
    return out


def wrap(draw, text, fnt, maxw):
    """단어 단위 줄바꿈. 최소 줄 수를 유지하면서 줄 길이를 고르게(쉼표 뒤 우선)."""
    words = text.split(" ")
    greedy, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            greedy.append(cur)
            cur = w
    greedy.append(cur)
    n = len(greedy)
    if n == 1:
        return greedy
    from itertools import combinations
    best = None
    for cuts in combinations(range(1, len(words)), n - 1):
        b = (0,) + cuts + (len(words),)
        lines = [" ".join(words[b[k]:b[k + 1]]) for k in range(n)]
        ws = [draw.textlength(l, font=fnt) for l in lines]
        if max(ws) > maxw:
            continue
        sc = max(ws) - min(ws) - sum(200 for l in lines[:-1] if l.endswith(","))
        if best is None or sc < best[0]:
            best = (sc, lines)
    return best[1] if best else greedy


def text_c(draw, y, s, fnt, fill, tracking=0):
    """y = 글자 윗선(ascender) 기준, 가로 가운데."""
    if tracking:
        widths = [draw.textlength(c, font=fnt) for c in s]
        total = sum(widths) + tracking * (len(s) - 1)
        x = (W - total) / 2
        for c, w in zip(s, widths):
            draw.text((x, y), c, font=fnt, fill=fill, anchor="la")
            x += w + tracking
    else:
        draw.text((W / 2, y), s, font=fnt, fill=fill, anchor="ma")


def rounded_poster(width):
    p = Image.open(os.path.join(HERE, "poster.jpg")).convert("RGB")
    h = round(p.height * width / p.width)
    p = p.resize((width, h), Image.LANCZOS)
    mask = Image.new("L", p.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width - 1, h - 1), 16, fill=255)
    return p, mask


HEADER = "SCREEN DAILY · 오디오 리뷰"


def draw_cover(path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    poster, mask = rounded_poster(700)
    items = [  # (kind, payload, height, gap_after)
        ("t", (HEADER, font("Bold", 34), GOLD, 5), 34, 22),
        ("t", ("굿파트너2, 8회까지 몰아듣기", font("Black", 58), WHITE_ISH, 0), 58, 40),
        ("p", None, poster.height, 34),
        ("t", ("스포일러 주의 · SBS 금토 밤 9시 50분 · 넷플릭스", font("Regular", 32), GRAY, 0), 32, 30),
        ("t", ("출근길, 드라마 한 편 몰아듣기", font("Bold", 40), GOLD, 0), 40, 26),
        ("t", ("@screendaily.mag", font("Regular", 30), HANDLE_GRAY, 0), 30, 0),
    ]
    total = sum(h + g for _, _, h, g in items)
    y = (H - 160 - total) / 2
    for kind, pl, h, g in items:
        if kind == "p":
            im.paste(poster, ((W - poster.width) // 2, round(y)), mask)
        else:
            s, f, c, tr = pl
            text_c(d, y, s, f, c, tr)
        y += h + g
    im.save(path)


def draw_main(path, speaker, text):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    text_c(d, 120, HEADER, font("Bold", 34), GOLD, 5)
    text_c(d, 183, "굿파트너2 · 8회까지 줄거리", font("Regular", 30), GRAY)
    poster, mask = rounded_poster(600)
    im.paste(poster, ((W - 600) // 2, 268), mask)
    y = 268 + poster.height + 64
    f = font("Bold", 34)
    tw = d.textlength(speaker, font=f)
    pw = tw + 2 * 30
    d.rounded_rectangle(((W - pw) / 2, y, (W + pw) / 2, y + 60), 30, fill=SPK_COLOR[speaker])
    d.text((W / 2, y + 30), speaker, font=f, fill=BG, anchor="mm")
    y += 60 + 24
    fs = font("Black", 58)
    lines = wrap(d, text, fs, 920)
    for i, ln in enumerate(lines):
        text_c(d, y + i * 81, ln, fs, "#FFFFFF")
    bottom = y + (len(lines) - 1) * 81 + d.textbbox((0, 0), lines[-1], font=fs, anchor="la")[3]
    if bottom > SAFE_BOTTOM:
        raise SystemExit(f"자막이 하단 300px 침범: {text!r} bottom={bottom}")
    im.save(path)
    return lines, bottom


def segments():
    turns = load_script()
    segs = []
    for t in turns:
        for c in split_chunks(to_display(t["text"])):
            segs.append({"turn": t["no"], "speaker": t["speaker"], "text": c})
    return turns, segs


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).strip())


def cmd_preview():
    os.makedirs(os.path.join(HERE, "preview"), exist_ok=True)
    _, segs = segments()
    for s in segs:
        print(s["turn"], s["speaker"], s["text"])
    draw_cover(os.path.join(HERE, "preview/cover.png"))
    longest = max((s for s in segs if s["turn"] != 1), key=lambda s: len(s["text"]))
    lines, bottom = draw_main(os.path.join(HERE, "preview/main_longest.png"), longest["speaker"], longest["text"])
    print("longest:", longest["text"], lines, "bottom", bottom, "limit", SAFE_BOTTOM)


def cmd_audio():
    turns = load_script()
    tmp = os.path.join(HERE, "build")
    os.makedirs(tmp, exist_ok=True)
    timings, t0, parts = [], 0.0, []
    sil = os.path.join(tmp, "sil.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-t", str(GAP), "-c:a", "pcm_s16le", sil], check=True)
    for i, t in enumerate(turns):
        src = os.path.join(HERE, f"lines/{t['no']:02d}.wav")
        norm = os.path.join(tmp, f"{t['no']:02d}_48k.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", norm], check=True)
        d = dur(norm)
        timings.append({"no": t["no"], "speaker": t["speaker"], "start": t0, "dur": d, "src_dur": dur(src)})
        parts.append(norm)
        t0 += d
        if i < len(turns) - 1:
            parts.append(sil)
            t0 += GAP
    lst = os.path.join(tmp, "audio_list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    raw = os.path.join(tmp, "voice_raw.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw], check=True)
    # 2-pass loudnorm -> -16 LUFS
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", "48000", "-ac", "2",
                    "-c:a", "pcm_s16le", os.path.join(HERE, "output/voice.wav")], check=True)
    with open(os.path.join(tmp, "timings.json"), "w") as f:
        json.dump(timings, f, ensure_ascii=False, indent=1)
    print("voice.wav", dur(os.path.join(HERE, "output/voice.wav")))


def srt_t(x):
    ms = round(x * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def cmd_video():
    tmp = os.path.join(HERE, "build")
    timings = {t["no"]: t for t in json.load(open(os.path.join(tmp, "timings.json")))}
    turns, segs = segments()
    total = dur(os.path.join(HERE, "output/voice.wav"))
    if total > 180:
        raise SystemExit(f"총 길이 {total:.1f}s > 3분")
    # 턴 안에서 글자 수 비율로 배분, 턴 사이 무음은 앞 자막이 이어서 보여 줌
    cues = []
    for t in turns:
        ss = [s for s in segs if s["turn"] == t["no"]]
        n = [len(s["text"].replace(" ", "")) for s in ss]
        st = timings[t["no"]]["start"]
        for s, k in zip(ss, n):
            d = timings[t["no"]]["dur"] * k / sum(n)
            cues.append({**s, "start": st, "end": st + d})
            st += d
    for a, b in zip(cues, cues[1:]):
        a["end"] = b["start"]
    cues[-1]["end"] = total
    with open(os.path.join(HERE, "output/subtitles.srt"), "w", encoding="utf-8") as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{srt_t(c['start'])} --> {srt_t(c['end'])}\n{c['speaker']}: {c['text']}\n\n")
    # 구간별 PNG -> 정지 영상. 프레임 단위로 반올림해 누적 오차 없앰
    fps = 30
    clips = []
    cover_png = os.path.join(tmp, "cover.png")
    draw_cover(cover_png)
    frames_prev = 0
    for i, c in enumerate(cues):
        png = cover_png if c["turn"] == 1 else os.path.join(tmp, f"cue{i:02d}.png")
        if c["turn"] != 1:
            draw_main(png, c["speaker"], c["text"])
        fe = round(c["end"] * fps)
        nf = fe - frames_prev
        frames_prev = fe
        mp4 = os.path.join(tmp, f"cue{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(fps), "-i", png,
                        "-frames:v", str(nf), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                        "-pix_fmt", "yuv420p", "-r", str(fps), mp4], check=True)
        clips.append(mp4)
    lst = os.path.join(tmp, "video_list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in clips)
    silent = os.path.join(tmp, "video_silent.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
    out = os.path.join(HERE, "output/굿파트너2_쇼츠_완성본.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(HERE, "output/voice.wav"),
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-shortest", out], check=True)
    print("done", out, dur(out))


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "output"), exist_ok=True)
    {"preview": cmd_preview, "audio": cmd_audio, "video": cmd_video}[sys.argv[1]]()
