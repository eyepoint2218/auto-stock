"""유튜브 쇼츠 이야기 영상 (format: shorts).

인스타 캐러셀처럼 장마다 제목·설명을 다는 대신, 그림 한 장(shot) 위에 짧은 자막(beat)을
2~3초씩 바꿔 가며 이야기를 들려준다.

  화면: 위쪽 검은 띠에 고정 제목 → 그림(천천히 확대) → 그림 아래쪽에 자막 한두 줄
  말풍선: 그 자막이 나오는 동안만, 꼬리가 말하는 사람을 가리킴 (bubble_pos "말풍선x,y>입x,y")
  결과: out/<video_name>.mp4 (인물·내용 이름), out/frames/NN.jpg(자막별 미리보기), out/subtitles.srt, out/script.txt,
        out/youtube.txt(제목·설명), out/<이름>.zip

post.yml 예:
  format: shorts
  title: "가짜 소문으로\\n*공주*와 결혼한 남자"     # 위쪽 고정 제목, *강조*
  shots:
    - image: img/p3.jpg
      beats:
        - text: "백제의 가난한 청년 *서동*"
        - text: "마를 캐서 팔며\\n어머니와 살았다"
          bubble: "오늘은 마 풍년이다!"
          bubble_pos: "0.78,0.10>0.36,0.17"
          sec: 2.5                              # 없으면 글자 수로 자동
"""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

from .cards import cover_crop, crop_mapper, draw_speech, font, hex2rgb, open_img

W, H = 1080, 1920
TOP = 380                    # 위쪽 제목 띠 높이 (쇼츠 위쪽 아이콘 줄을 피해 제목은 그 아래)
IMG_H = H - TOP              # 그림 칸
SUB_Y = 1390                 # 자막 가운데 (아래쪽 쇼츠 제목·채널 줄 위)
SUB_X = W // 2            # 자막 가운데 정렬
SUB_W = 840
BUBBLE_BOTTOM = 1180         # 말풍선은 자막 위로만
BLACK = "Pretendard-Black.otf"
SUB_FONT = BLACK
HL = (255, 214, 10)          # *강조* 글자색
FPS = 30
XFADE = 0.35
VOICE_XFADE = 0.7           # 더빙 영상: 장면 사이 페이드를 길게
VOICE_SHOT_HOLD = 0.5       # 더빙 영상: 장면이 바뀌기 전 그림을 조금 더 보여 준다
ZOOM = 0.04


# ---------- 글자 ----------
def _runs(text: str):
    """'*강조*' 표시 → [(글자, 강조여부)]"""
    out, hl = [], False
    for ch in text:
        if ch == "*":
            hl = not hl
            continue
        out.append((ch, hl))
    return out


def plain(text: str) -> str:
    return text.replace("*", "")


def _wrap_runs(text: str, f, max_w: float):
    lines = []
    for para in text.split("\n"):
        chars = _runs(para)
        words, cur = [], []
        for c in chars:
            cur.append(c)
            if c[0] == " ":
                words.append(cur)
                cur = []
        if cur:
            words.append(cur)
        line: list = []
        for wd in words:
            trial = line + wd
            if line and f.getlength("".join(c for c, _ in trial).rstrip()) > max_w:
                lines.append(line)
                line = list(wd)
            else:
                line = trial
        lines.append(line)
    return [[c for c in ln] for ln in lines]


def draw_text(d: ImageDraw.ImageDraw, text: str, cx: float, cy: float, size: int, max_w: float,
              color=(255, 255, 255), hl=HL, stroke: int = 0, gap: float = 1.22, face: str = BLACK):
    f = font(face, size)
    lines = _wrap_runs(text, f, max_w)
    lh = size * gap
    y = cy - lh * len(lines) / 2
    segs = []
    for ln in lines:
        while ln and ln[-1][0] == " ":
            ln = ln[:-1]
        x = cx - f.getlength("".join(c for c, _ in ln)) / 2
        i = 0
        while i < len(ln):  # 같은 색끼리 묶어서
            j = i
            while j < len(ln) and ln[j][1] == ln[i][1]:
                j += 1
            seg = "".join(c for c, _ in ln[i:j])
            segs.append((x, y + lh / 2, seg, hl if ln[i][1] else color))
            x += f.getlength(seg)
            i = j
        y += lh
    # 테두리를 먼저 모두 그리고 글자를 위에: 색이 바뀌는 곳에서 뒷글자 테두리가 앞글자 획('짜'의 ㅏ)을 덮지 않게
    if stroke:
        for x, yy, seg, _ in segs:
            d.text((x, yy), seg, font=f, fill=(0, 0, 0), anchor="lm", stroke_width=stroke, stroke_fill=(0, 0, 0))
    for x, yy, seg, col in segs:
        d.text((x, yy), seg, font=f, fill=col, anchor="lm")
    return len(lines)


# ---------- 화면 ----------
def _shot_bg(post, shot: dict, accent) -> Image.Image:
    """그림 칸 (W x IMG_H). 자막 자리 아래쪽만 살짝 어둡게."""
    im = open_img(post.asset(shot["image"])) if shot.get("image") else None
    if im is None:
        bg = Image.new("RGB", (W, IMG_H), (16, 14, 12))
    else:
        bg = cover_crop(im.convert("RGB"), (W, IMG_H), _focus(shot))
    dim = float(shot.get("dim", 0) or 0)
    if dim:
        bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), dim)
    grad = Image.new("L", (1, IMG_H), 0)
    g0 = SUB_Y - TOP - 260
    for y in range(IMG_H):
        grad.putpixel((0, y), int(min(1, max(0, (y - g0) / 360)) * 110))
    shade = Image.new("RGB", (W, IMG_H), (0, 0, 0))
    bg.paste(shade, (0, 0), grad.resize((W, IMG_H)))
    top = Image.new("L", (1, 120), 0)  # 위 띠와 이어지게
    for y in range(120):
        top.putpixel((0, y), int((1 - y / 120) * 170))
    bg.paste(shade.crop((0, 0, W, 120)), (0, 0), top.resize((W, 120)))
    return bg


def _focus(shot: dict):
    try:
        x, y = (float(v) for v in str(shot.get("focus", "")).split(","))
        return (x, y)
    except ValueError:
        return (0.5, 0.3)


def title_layer(post, config) -> Image.Image:
    """위쪽 검은 띠 + 고정 제목 + 채널 이름 (영상 내내 그대로)."""
    accent = hex2rgb(config.get("labels", {}).get("default", "#D9A441"))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rectangle((0, 0, W, TOP), fill=(0, 0, 0, 255))
    brand = config.get("brand", "")
    if brand:
        f = font(BLACK, 30)
        d.text((W / 2, 150), brand, font=f, fill=accent, anchor="mm")
    draw_text(d, post.title, W / 2, 265, 70, W - 120, hl=HL, gap=1.18)
    return lay


def beat_layer(post, shot: dict, beat: dict) -> Image.Image:
    """자막 + 말풍선 (투명 배경, 그 자막이 나오는 동안만 얹음)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im = open_img(post.asset(shot["image"])) if shot.get("image") else None
    bubbles = [s.strip() for s in str(beat.get("bubble", "") or "").split("|") if s.strip()]
    poss = str(beat.get("bubble_pos", "") or "").split("|")
    if bubbles and im is not None:
        m = crop_mapper(im.size, (W, IMG_H), _focus(shot))
        for k, text in enumerate(bubbles):
            p = poss[k] if k < len(poss) else ""
            try:
                bc, sp = ([float(v) for v in s.split(",")] for s in p.split(">"))
            except ValueError:
                bc, sp = (0.5, 0.12), (0.5, 0.3)
            cx, cy = m(*bc)
            sx, sy = m(*sp)
            cx = min(max(cx, 240), W - 240)
            cy = min(max(cy + TOP, TOP + 110), BUBBLE_BOTTOM - 80)
            draw_speech(lay, text, (cx, cy), (sx, sy + TOP), size=46, pull=True, gap=8, max_tail=300)  # 꼬리 끝이 입에 거의 닿게, 풍선은 얼굴을 덜 가리게 떨어뜨려 둠
    d = ImageDraw.Draw(lay)
    size = int(beat.get("size", 0) or 0) or (86 if shot.get("big") else 74)
    draw_text(d, str(beat.get("text", "")), SUB_X, SUB_Y if not shot.get("big") else (TOP + IMG_H * 0.45),
              size, SUB_W, stroke=9, face=SUB_FONT)
    return lay


def end_card(config: dict) -> Image.Image | None:
    """마지막 구독·좋아요 장면 (config shorts.end_card: logo, handle). 없으면 None."""
    from . import ROOT
    ec = (config.get("shorts") or {}).get("end_card") or {}
    if not ec:
        return None
    im = Image.new("RGB", (W, H), (0, 0, 0))
    # 위는 따뜻한 갈색, 아래로 검게
    top = (58, 36, 18)
    grad = Image.new("RGB", (1, H))
    for y in range(H):
        k = max(0.0, 1 - y / (H * 0.75))
        grad.putpixel((0, y), tuple(int(c * k) for c in top))
    im = grad.resize((W, H))
    d = ImageDraw.Draw(im)
    cy = 640
    logo = ROOT / str(ec.get("logo", ""))
    if ec.get("logo") and logo.is_file():
        size = 560
        lg = Image.open(logo).convert("RGB").resize((size, size), Image.LANCZOS)
        mask = Image.new("L", (size * 4, size * 4), 0)
        ImageDraw.Draw(mask).ellipse((8, 8, size * 4 - 8, size * 4 - 8), fill=255)
        im.paste(lg, ((W - size) // 2, cy - size // 2), mask.resize((size, size), Image.LANCZOS))
    name = str(ec.get("name") or config.get("brand", ""))
    handle = str(ec.get("handle") or config.get("handle", ""))
    d.text((W / 2, cy + 380), name, font=font(BLACK, 100), fill=(255, 255, 255), anchor="mm")
    d.text((W / 2, cy + 480), handle, font=font("Pretendard-Bold.otf", 44), fill=(200, 200, 200), anchor="mm")
    # 버튼 두 개: 구독(빨강) · 좋아요(회색)
    bw, bh, gap, by = 380, 130, 40, cy + 660
    x0 = (W - (bw * 2 + gap)) / 2
    for i, (label, fill, fg) in enumerate([("구독", (255, 0, 51), (255, 255, 255)),
                                           ("좋아요", (255, 255, 255), (15, 15, 15))]):
        bx = x0 + i * (bw + gap)
        d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=bh // 2, fill=fill)
        d.text((bx + bw / 2, by + bh / 2), label, font=font(BLACK, 62), fill=fg, anchor="mm")
    msg = str(ec.get("text", ""))
    if msg:
        d.text((W / 2, by + bh + 110), msg, font=font("Pretendard-Bold.otf", 46), fill=(230, 200, 140), anchor="mm")
    return im


def beat_seconds(beat: dict) -> float:
    if beat.get("sec"):
        return float(beat["sec"])
    n = len(re.sub(r"\s|\*", "", str(beat.get("text", ""))))
    extra = 0.4 if beat.get("bubble") else 0
    return round(min(4.0, max(1.6, 0.8 + n * 0.105 + extra)), 2)


# ---------- 영상 ----------
def _srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def build_shorts(post, config: dict, out: Path) -> float:
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg 가 설치되어 있지 않습니다")
    shots = post.shots
    accent = hex2rgb(config.get("labels", {}).get("default", "#D9A441"))
    work = out / "_work"
    work.mkdir(parents=True, exist_ok=True)
    fdir = out / "frames"
    fdir.mkdir(exist_ok=True)

    title = title_layer(post, config)
    title.save(work / "title.png")

    shot_files, shot_durs, beats = [], [], []  # beats: (start, end, png, text)
    voice_parts = []  # 더빙 조각 (파일, 시작 초)
    t = 0.0
    n = 0
    for si, shot in enumerate(shots):
        bg = _shot_bg(post, shot, accent)
        bp = work / f"shot{si:02d}.jpg"
        bg.save(bp, quality=94)
        shot_files.append(bp)
        total = 0.0
        blist = shot.get("beats") or []
        for bi, beat in enumerate(blist):
            sec = beat_seconds(beat)
            if post.voice:  # 더빙: 읽는 시간에 맞춘다
                from .voice import PAD, beat_clips, continues
                parts, said = beat_clips(post, beat)
                voice_parts += [(p, t + total + at) for p, at in parts]
                link = continues(beat)  # 쉼표로 끝나면 다음 문장과 이어 읽는다
                sec = round(max(1.2, said + (0.2 if link else PAD)), 2) if not beat.get("sec") else sec
                if bi == len(blist) - 1 and not link:
                    sec += VOICE_SHOT_HOLD
            lay = beat_layer(post, shot, beat)
            n += 1
            lp = work / f"beat{n:03d}.png"
            lay.save(lp)
            beats.append((t + total, t + total + sec, lp, plain(str(beat.get("text", "")))))
            # 미리보기 (확대 없는 정지 화면)
            fr = Image.new("RGB", (W, H))
            fr.paste(bg, (0, TOP))
            fr = fr.convert("RGBA")
            fr.alpha_composite(title)
            fr.alpha_composite(lay)
            fr.convert("RGB").save(fdir / f"{n:02d}.jpg", quality=88)
            total += sec
        shot_durs.append(total)
        t += total
    length = t

    # 자막 파일·대본 (나레이션 녹음, 유튜브 자막용)
    srt = []
    for i, (a, b, _, txt) in enumerate(beats, 1):
        srt.append(f"{i}\n{_srt_time(a)} --> {_srt_time(b)}\n{txt}\n")
    (out / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    (out / "script.txt").write_text(
        "\n".join(f"[{a:5.1f}s] {txt.replace(chr(10), ' ')}" for a, _, _, txt in beats) + "\n", encoding="utf-8")

    # ffmpeg: 그림 칸 확대 + 장면 사이 페이드 → 위 띠 붙이기 → 제목 → 자막·말풍선
    # 자막·말풍선 PNG 들을 시간대로 이어 붙인 목록 (한 줄기로 만들어 한 번만 겹친다 → 빠름)
    blank = work / "blank.png"
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(blank)
    lines, cur = [], 0.0
    for a, b, lp, _ in beats:
        if a > cur + 1e-3:
            lines += [f"file '{blank.name}'", f"duration {a - cur:.3f}"]
        lines += [f"file '{lp.name}'", f"duration {b - a:.3f}"]
        cur = b
    lines.append(f"file '{beats[-1][2].name}'")  # concat 마지막 항목 규칙
    (work / "beats.txt").write_text("\n".join(lines) + "\n")

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for f in shot_files:
        cmd += ["-i", str(f)]
    cmd += ["-loop", "1", "-i", str(work / "title.png")]
    cmd += ["-f", "concat", "-safe", "0", "-i", str(work / "beats.txt")]
    bgm_rel = post.bgm or config.get("shorts", {}).get("bgm") or ""
    bgm = next((c for c in (post.dir / bgm_rel, Path(bgm_rel)) if bgm_rel and c.is_file()), None)
    if bgm:
        start = ["-ss", f"{post.bgm_start:.2f}"] if post.bgm_start else []
        try:  # 곡 길이: 영상보다 짧으면 반복하지 않고 곡 끝에서 줄인다
            bgm_len = float(subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(bgm)],
                capture_output=True, text=True).stdout.strip()) - (post.bgm_start or 0)
        except ValueError:
            bgm_len = 0.0
        loop = [] if bgm_len > 0 else ["-stream_loop", "-1"]
        cmd += [*loop, *start, "-i", str(bgm)]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]  # 길이는 출력 -t 로 자름

    vi = None
    if voice_parts:  # 더빙 트랙 (구독 장면 길이까지 넉넉히)
        from .voice import mix_track, peak_db
        vtrack = mix_track(voice_parts, length + 4.0, work / "voice.wav")
        from . import voice as _v
        if _v.TYPECAST_USED:  # 새로 만든 타입캐스트 음성이 있으면 크레딧 표시
            print(_v.credits_line())
        vgain = 10 ** ((-2.0 - peak_db(vtrack)) / 20)  # 목소리 최고 음량을 -2dB 로 고르게 (압축·리미터 없이)
        vi_pending = ["-i", str(vtrack)]
    else:
        vi_pending = []

    xf = VOICE_XFADE if voice_parts else XFADE
    parts = []
    ns = len(shot_files)
    for i, d in enumerate(shot_durs):
        dur = d + xf  # 마지막 컷도 xf 만큼 길게: 이어 붙인 영상이 length 와 같아야 끝의 구독 장면 페이드가 걸린다
                      # (더빙 때 xf 0.7초가 끝 장면 페이드 0.5초보다 길어 구독 장면이 통째로 빠졌었음)
        nf = int(round(dur * FPS))
        parts.append(
            f"[{i}:v]scale={W * 2}:{IMG_H * 2},"
            f"zoompan=z='1+{ZOOM}*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s={W}x{IMG_H}:fps={FPS},"
            f"setsar=1,format=yuv420p[s{i}]")
    last, off = "s0", 0.0
    for i in range(1, ns):
        off += shot_durs[i - 1]
        parts.append(f"[{last}][s{i}]xfade=transition=fade:duration={xf}:offset={off - xf:.3f}[x{i}]")
        last = f"x{i}"
    ti = ns
    parts.append(f"[{last}]pad={W}:{H}:0:{TOP}:black,trim=0:{length:.3f}[bg]")
    parts.append(f"[bg][{ti}:v]overlay=0:0:shortest=1[t0]")
    parts.append(f"[{ti + 1}:v]fps={FPS},format=rgba,setpts=PTS-STARTPTS[sub]")
    parts.append("[t0][sub]overlay=0:0:eof_action=pass[vout]")
    last = "vout"
    ai = ti + 2
    card = end_card(config)
    if card is not None:  # 마지막 구독·좋아요 장면을 페이드로 붙인다
        ec_sec = float((config.get("shorts") or {}).get("end_card", {}).get("seconds", 3.0))
        card.save(work / "end.png")
        card.save(fdir / f"{n + 1:02d}.jpg", quality=88)
        ei = ai + 1
        cmd += ["-loop", "1", "-t", f"{ec_sec + 0.5:.3f}", "-i", str(work / "end.png")]
        parts.append(f"[{ei}:v]fps={FPS},scale={W}:{H},setsar=1,format=yuv420p[end]")
        parts.append(f"[vout]fps={FPS},setsar=1,format=yuv420p[vm]")
        parts.append(f"[vm][end]xfade=transition=fade:duration=0.5:offset={length - 0.5:.3f}[vend]")
        last = "vend"
        length = length - 0.5 + ec_sec + 0.5
    if vi_pending:
        vi = ai + (2 if card is not None else 1)
        cmd += vi_pending
    music = "aout" if vi is None else "music"
    if bgm:
        end = min(length, bgm_len) if bgm_len > 0 else length
        vol = float((post.voice or {}).get("bgm_volume", 0.45)) if vi is not None else 0.8
        parts.append(f"[{ai}:a]atrim=0:{end:.3f},asetpts=PTS-STARTPTS,volume={vol},"
                     f"afade=t=in:d=0.5,afade=t=out:st={max(0, end - 2.0):.3f}:d=2.0,apad[{music}]")
    else:
        parts.append(f"[{ai}:a]anull[{music}]")
    if vi is not None:  # 목소리가 나올 때 배경음악을 더 낮춘다 (사이드체인)
        parts.append(f"[{vi}:a]volume={vgain:.3f},asplit=2[vsc][vmix]")
        parts.append(f"[{music}]aformat=channel_layouts=stereo,aresample=44100[mu]")
        parts.append("[mu][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck]")
        parts.append("[duck][vmix]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.97:attack=5:release=300:level=false[aout]")  # 넘칠 때만 (목소리엔 거의 안 걸림)
    script = work / "filter.txt"
    script.write_text(";\n".join(parts))
    cmd += ["-filter_complex_script", str(script), "-map", f"[{last}]", "-map", "[aout]",
            "-t", f"{length:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-movflags", "+faststart",
            str(out / video_file(post))]
    subprocess.run(cmd, check=True)
    shutil.rmtree(work)
    return length


def video_file(post) -> str:
    """쇼츠 영상 파일 이름: video_name, 없으면 유튜브 제목('|' 앞) 또는 위쪽 제목에서 만든다."""
    name = post.video_name or (post.youtube_title.split("|")[0] if post.youtube_title else plain(post.title))
    name = re.sub(r'[\\/:*?"<>|\n]+', " ", name).strip()
    name = re.sub(r"\s+", "_", name)
    return (name or "shorts") + ".mp4"


def youtube_text(post, config) -> str:
    title = post.youtube_title or plain(post.title).replace("\n", " ")
    tags = " ".join("#" + h.lstrip("#") for h in (["Shorts"] + post.hashtags))
    return f"[제목]\n{title}\n\n[설명]\n{post.caption.strip()}\n\n{tags}\n"
