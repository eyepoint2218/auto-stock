"""같은 회차를 유튜브 쇼츠(9:16, 1080×1920)용으로 다시 그린다.

- out_shorts/01~08.png : 9:16 이미지 8장 (쇼츠 하단·상단 UI를 피해 글자 배치)
- out_shorts/epNN_shorts.zip : 이미지 8장 + caption.txt
- out_shorts/epNN_shorts.mp4 : 이미지를 장당 3초로 넘기는 영상
- out_shorts/epNN_shorts_dub.mp4 : 남자 음성 더빙 영상(분위기별 인준·현수)(장마다 대사 길이만큼, 마지막 팔로우 장은 대사 없음)
python -m historygram shorts epNN video [분위기|곡파일]
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
BOLD = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
BGM = ROOT / "assets/music/shorts_bgm.m4a"     # 유튜브 쇼츠 배경음악(운영자 제공)


LIBRARY = ROOT / "assets/music/library.yml"   # 분위기별 곡 목록


def pick_music(ep: dict, mood: str | None = None) -> tuple[Path, float]:
    """회차 분위기(mood)에 맞는 곡과 시작 초. 같은 분위기 곡이 여럿이면 회차 번호로 돌아가며 고른다."""
    import yaml
    lib = yaml.safe_load(LIBRARY.read_text(encoding="utf-8"))
    mood = mood or ep.get("mood") or lib.get("default")
    tracks = [t for t in lib["tracks"] if t["mood"] == mood and (LIBRARY.parent / t["file"]).exists()]
    if not tracks:
        tracks = [t for t in lib["tracks"] if t["mood"] == lib.get("default")]
    t = tracks[int(ep.get("ep", 0)) % len(tracks)]
    return LIBRARY.parent / t["file"], float(t.get("start", 0))


def add_music(video: Path, out: Path, music: Path = BGM, start: float = 0) -> Path:
    """영상 길이에 맞춰 음악을 start 초부터 자르고, 끝 1.5초 페이드아웃."""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(video)], capture_output=True, text=True, check=True).stdout)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-ss", f"{start}", "-i", str(music), "-map", "0:v", "-map", "1:a",
                    "-af", f"afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 1.5):.2f}:d=1.5", "-t", f"{dur:.3f}",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    return out


def frame_of(slide: Path) -> Image.Image:
    src = Image.open(slide).convert("RGB")
    bg = src.resize((round(src.width * H / src.height), H), Image.LANCZOS)
    x = (bg.width - W) // 2
    bg = bg.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new("RGB", (W, H)), 0.55)
    y = (H - src.height) // 2 - 40          # 1350 높이를 가운데보다 살짝 위로
    bg.paste(src, (0, y))
    d = ImageDraw.Draw(bg)
    d.text((W / 2, y + src.height + 70), "@historygram.kr  ·  매일 한 장 역사",
           font=ImageFont.truetype(BOLD, 34), fill=(220, 220, 220), anchor="mm")
    return bg


def images(ep: dict, folder: Path, caption: str) -> list[Path]:
    import copy
    import zipfile
    from historygram import render as R
    saved_wh = (R.H, R.BOTTOM, R.TOP_PAD)
    R.H, R.BOTTOM, R.TOP_PAD = H, 470, 170
    try:
        e = copy.deepcopy(ep)
        for k, c in e["slides"].items():   # 1350용 개별 위치 조정(top/size)은 9:16에선 기본값으로
            if k != 5:
                c.pop("top", None)
        saved = R.render_episode(e, folder, "out_shorts")
    finally:
        R.H, R.BOTTOM, R.TOP_PAD = saved_wh
    out = folder / "out_shorts"
    z = out / f"{folder.name}_shorts.zip"
    with zipfile.ZipFile(z, "w") as f:
        for p in saved:
            f.write(p, p.name)
        f.writestr("caption.txt", caption)
    return saved


def build(folder: Path, sec: float = 3.0, music: Path = BGM, start: float = 0, hold: dict | None = None) -> Path:
    """hold: {장 번호(1부터): 초} 특정 장만 더 오래 보여 줌 (예: 한능검 문제 장 6초)."""
    hold = hold or {}
    out = folder / "out_shorts"
    slides = sorted(p for p in out.glob("[0-9][0-9].png"))
    tmp = out / "shorts_tmp"
    tmp.mkdir(exist_ok=True)
    for i, s in enumerate(slides, 1):
        Image.open(s).convert("RGB").save(tmp / f"f{i:02d}.png")
    n = len(slides)
    fade = 0.3
    inputs, filters = [], []
    secs = [hold.get(i + 1, sec) for i in range(n)]
    for i in range(n):
        d = secs[i]
        inputs += ["-loop", "1", "-t", f"{d}", "-framerate", str(FPS), "-i", str(tmp / f"f{i + 1:02d}.png")]
        z = f"zoompan=z='min(1+0.03*on/{int(d * FPS)},1.03)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"
        filters.append(f"[{i}:v]{z},setsar=1[v{i}]")
    chain, last = [], "v0"
    for i in range(1, n):
        off = round(sum(secs[:i]) - i * fade, 3)
        chain.append(f"[{last}][v{i}]xfade=transition=fade:duration={fade}:offset={off}[x{i}]")
        last = f"x{i}"
    fc = ";".join(filters + chain) + f";[{last}]format=yuv420p[out]"
    silent = out / "shorts_tmp" / "silent.mp4"
    final = out / f"{folder.name}_shorts.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[out]",
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-movflags", "+faststart", str(silent)], check=True)
    if music.exists():
        add_music(silent, final, music, start)
    else:
        silent.replace(final)
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    return final


# ---------- 더빙 ----------
RATE = "+15%"                               # 15% 빠르게(EP.112 샘플에서 운영자가 고른 방식)
INJOON, HYUNSU = "ko-KR-InJoonNeural", "ko-KR-HyunsuMultilingualNeural"
VOICES = {"웅장": INJOON, "슬픔": INJOON, "평온": HYUNSU, "반전": HYUNSU}   # 분위기별 남자 목소리
VOICE = None                                # 정해 두면 분위기와 상관없이 이 목소리
# 타입캐스트(API 키가 작업 환경에 있으면 이걸 먼저 쓴다): 운영자가 고른 인화(다큐·내레이션용 중년 여성)
TYPECAST = {"voice_id": "tc_6296a815b958a8ed9610b189", "name": "인화(Inhwa)", "model": "ssfm-v30",
            "emotion": "normal", "intensity": 1.0, "tempo": 1.0}
# 회차마다 번갈아 쓰는 목소리(EP.115부터): 홀수 회차 성호(중년 남성 다큐), 짝수 회차 인화(중년 여성 다큐)
TC_VOICES = [{"voice_id": "tc_6296a815b958a8ed9610b189", "name": "인화(Inhwa)"},
             {"voice_id": "tc_5fe06471a9f79e8f959be96f", "name": "성호(Sungho)", "tempo": 1.2},   # 성호는 조금 빠르게(운영자 요청)
             {"voice_id": "tc_644a05b537254553823492fb", "name": "도희(Dohee)"},       # EP.122부터 추가(중년 여성)
             {"voice_id": "tc_62ce545863c8ddd5a1566299", "name": "영환(Younghwan)"}]   # EP.122부터 추가(중년 남성)
ROTATE4_FROM = 122   # 이 회차부터 영환 → 인화 → 성호 → 도희 순서로 네 목소리를 돌려 쓴다(그 전 회차는 인화·성호 번갈아 그대로)
ROTATE4_ORDER = [3, 0, 1, 2]   # TC_VOICES 번호: 영환, 인화, 성호, 도희(운영자 요청: EP.122를 영환부터)


def _voice_index(n: int) -> int:
    return ROTATE4_ORDER[(n - ROTATE4_FROM) % 4] if n >= ROTATE4_FROM else n % 2


def pick_typecast(ep: dict) -> dict:
    """episode.yml 의 typecast: 가 있으면 그것, 없으면 회차 번호로 목소리를 돌려 쓴다."""
    return {**TYPECAST, **TC_VOICES[_voice_index(int(ep.get("ep", 0)))], **(ep.get("typecast") or {})}


def _typecast(lines: list[str], tmp: Path, ep: dict, cache: Path | None = None) -> list[Path]:
    """줄마다 타입캐스트로 만든다. 만들기 전에 크레딧을 확인해 추가금이 나갈 것 같으면 멈춘다.
    만든 음성은 회차 폴더 tts_cache/ 에 (대사·목소리·속도) 기준으로 저장해, 영상을 다시 만들 때는 크레딧을 쓰지 않는다."""
    import hashlib
    import shutil
    from historygram import credits
    tc = pick_typecast(ep)

    def key(text):
        h = hashlib.sha1(f"{tc['voice_id']}|{tc['model']}|{tc['emotion']}|{tc['intensity']}|{tc['tempo']}|{text}".encode()).hexdigest()[:16]
        return cache / f"{h}.mp3" if cache else None

    todo = [t for t in lines if not (key(t) and key(t).exists())]
    need = credits.cost(todo)
    if todo:
        msg, ok = credits.status(need)
        print(msg)
        if not ok:
            raise RuntimeError("타입캐스트 크레딧 부족 위험으로 중단")
    else:
        print("[타입캐스트 크레딧] 저장해 둔 음성을 다시 써서 이번 사용 0")
    outs = []
    for i, text in enumerate(lines, 1):
        o = tmp / f"t{i:02d}.mp3"
        k = key(text)
        if k and k.exists():
            shutil.copy(k, o)
        else:
            body = {"voice_id": tc["voice_id"], "text": text, "model": tc["model"], "language": "kor",
                    "prompt": {"emotion_preset": tc["emotion"], "emotion_intensity": tc["intensity"]},
                    "output": {"audio_format": "mp3", "audio_tempo": tc["tempo"]}}
            r = credits.http("POST", "/v1/text-to-speech", json=body)
            o.write_bytes(r.content)
            if k:
                k.parent.mkdir(exist_ok=True)
                shutil.copy(o, k)
        outs.append(o)
    if todo:
        credits.record(ep.get("ep"), need, f"typecast {tc['name']}")
        print(credits.status()[0])
    return outs


def pick_voice(ep: dict) -> str:
    """episode.yml 의 voice: 가 있으면 그것, 없으면 mood 로 인준·현수 중 고른다."""
    return VOICE or ep.get("voice") or VOICES.get(ep.get("mood"), INJOON)
DUB_BGM = 0.18                              # 대사 밑에 까는 배경음악 크기
PAD, LEAD, LAST = 0.6, 0.2, 2.5             # 장 길이 = 대사 + PAD(앞 여백 LEAD 포함), 팔로우 장 길이(초)


def dub_lines(ep: dict) -> list[str]:
    """더빙 대사(팔로우 장 제외). episode.yml 의 dub: 목록이 있으면 그대로, 없으면 카드 문구로 만든다."""
    if ep.get("dub"):
        return [str(x) for x in ep["dub"]]
    clean = lambda ls: " ".join(ls).replace("[", "").replace("]", "")
    sl = ep["slides"]
    out = [clean(sl[k]["lines"]) for k in sorted(k for k in sl if k != 5)]
    out.append(clean(ep.get("quiz", ["그는", "누구일까요?"])))
    r = sl[5]
    out.append(f"그의 이름은 {r['name']}. {r.get('desc', '')}이에요.".replace(" 이에요.", ""))
    return out


def _tts(lines: list[str], tmp: Path, voice: str) -> list[Path]:
    import asyncio
    import os
    cafile = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    if not cafile and Path("/root/.ccr/ca-bundle.crt").exists():
        cafile = "/root/.ccr/ca-bundle.crt"          # 프록시 환경의 인증서
    if cafile:
        import certifi
        certifi.where = lambda: cafile
    import edge_tts

    async def run():
        for i, t in enumerate(lines, 1):
            await edge_tts.Communicate(t, voice, rate=RATE).save(str(tmp / f"v{i:02d}.mp3"))
    asyncio.run(run())
    return [tmp / f"v{i:02d}.mp3" for i in range(1, len(lines) + 1)]


def _dur(f: Path) -> float:
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                 str(f)], capture_output=True, text=True, check=True).stdout)


def build_dub(folder: Path, ep: dict, music: Path = BGM, start: float = 0) -> Path:
    """장마다 대사 길이만큼 화면을 두고 남자 음성(분위기별 인준·현수)을 입힌 쇼츠. 배경음악은 작게 깐다."""
    out = folder / "out_shorts"
    slides = sorted(out.glob("[0-9][0-9].png"))
    lines = dub_lines(ep)
    if len(lines) != len(slides) - 1:
        raise SystemExit(f"더빙 대사 {len(lines)}줄 ≠ 팔로우 장을 뺀 이미지 {len(slides) - 1}장 (episode.yml 의 dub 확인)")
    tmp = out / "dub_tmp"
    tmp.mkdir(exist_ok=True)
    given = next((folder / f"dub.{x}" for x in ("m4a", "mp3", "wav") if (folder / f"dub.{x}").exists()), None)
    if given:                                    # 운영자가 만든 더빙 파일(타입캐스트 등)을 장별로 자른다
        print(f"더빙 파일 사용: {given.name}")
        from historygram import credits             # 타입캐스트에서 만든 만큼 기록(같은 파일은 한 번만)
        stamp = f"{given.name}:{given.stat().st_size}"
        if not any(e.get("note") == stamp and e.get("ep") == ep.get("ep") for e in credits._log()):
            credits.record(ep.get("ep"), credits.cost(lines), stamp)
        print(credits.status()[0])
        voices = split_given(given, lines, tmp) + [None]
    else:
        try:
            from historygram import credits
            if ep.get("voice") or not credits.live():   # voice: 를 적었거나 타입캐스트 키가 없으면 Edge
                raise RuntimeError("Edge 음성 사용")
            voices = _typecast(lines, tmp, ep, folder / "tts_cache") + [None]
            print(f"더빙 목소리: 타입캐스트 {pick_typecast(ep)['name']}")
        except RuntimeError as e:
            if "크레딧" in str(e):
                raise
            voices = _tts(lines, tmp, pick_voice(ep)) + [None]
            print(f"더빙 목소리: {pick_voice(ep)}")
    segs = []
    for i, (s, v) in enumerate(zip(slides, voices), 1):
        d = (round(_dur(v), 2) if given else round(_dur(v) + PAD, 2)) if v else LAST
        z = f"zoompan=z='min(1+0.03*on/{int(d * FPS)},1.03)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"
        ms = int(LEAD * 1000)
        a_in = ["-i", str(v)] if v else ["-f", "lavfi", "-t", f"{d}", "-i", "anullsrc=r=44100:cl=stereo"]
        if v and given:
            af = "[1:a]aformat=sample_rates=44100:channel_layouts=stereo[a]"
        elif v:
            af = f"[1:a]adelay={ms}|{ms},apad,atrim=0:{d},aformat=sample_rates=44100:channel_layouts=stereo[a]"
        else:
            af = "[1:a]anull[a]"
        seg = tmp / f"s{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-t", f"{d}", "-i", str(s), *a_in,
                        "-filter_complex", f"[0:v]{z},setsar=1,format=yuv420p[v];{af}", "-map", "[v]", "-map", "[a]",
                        "-t", f"{d}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "aac", "-b:a", "160k",
                        str(seg)], check=True)
        segs.append(seg)
    (tmp / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in segs))
    voice = tmp / "voice.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"),
                    "-c", "copy", str(voice)], check=True)
    final = out / f"{folder.name}_shorts_dub.mp4"
    dur = _dur(voice)
    if music.exists():
        fc = (f"[1:a]volume={DUB_BGM},afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 1.5):.2f}:d=1.5[b];"
              "[0:a][b]amix=inputs=2:duration=first:normalize=0[a]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(voice), "-ss", f"{start}", "-i", str(music),
                        "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-t", f"{dur:.3f}", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final)], check=True)
    else:
        voice.replace(final)
    import shutil
    shutil.rmtree(tmp)
    add_badge(final)
    return final


BADGE_TEXT, BADGE_XY = "음성", (28, 186)   # 더빙 영상 왼쪽 위 표시('재구성 연출'과 같은 높이)


def _badge_png(path: Path) -> list[Path]:
    """반투명 알약 + 흰 스피커 아이콘 + '음성' 글자(이모지 아님, 직접 그림).
    [바탕, 작은 물결, 큰 물결] 세 장을 만들어 물결이 번갈아 깜빡이게 한다."""
    from PIL import Image, ImageDraw, ImageFont
    s = W / 1080
    f = ImageFont.truetype(BOLD, int(30 * s))
    tw = f.getbbox(BADGE_TEXT)[2]
    bh, pad, ic = int(52 * s), int(16 * s), int(30 * s)
    bw = pad + ic + int(10 * s) + tw + pad
    cy, x = bh / 2, pad
    base = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=bh // 2, fill=(0, 0, 0, 150))
    d.rectangle([x, cy - 6 * s, x + 8 * s, cy + 6 * s], fill="white")
    d.polygon([(x + 8 * s, cy - 6 * s), (x + 18 * s, cy - 13 * s), (x + 18 * s, cy + 13 * s), (x + 8 * s, cy + 6 * s)], fill="white")
    d.text((x + ic + 10 * s, cy), BADGE_TEXT, font=f, fill="white", anchor="lm")
    outs = [path.with_suffix(".0.png")]
    base.save(outs[0])
    for i, r in enumerate((6, 12), 1):
        w = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        ImageDraw.Draw(w).arc([x + 18 * s - r * s, cy - r * s, x + 18 * s + r * s + 4 * s, cy + r * s], -50, 50,
                              fill="white", width=max(2, int(3 * s)))
        outs.append(path.with_suffix(f".{i}.png"))
        w.save(outs[-1])
    return outs


BLINK = 1.2   # 물결 한 바퀴(초): 0~0.3 물결 없음, 0.3~ 작은 물결, 0.6~ 큰 물결까지


def add_badge(video: Path) -> None:
    """더빙 영상에 음성 표시를 입힌다(스피커 물결이 깜빡임, 음성은 그대로 복사, 크레딧 안 듦)."""
    pngs = _badge_png(video.with_suffix(".badge.png"))
    tmp = video.with_suffix(".tmp.mp4")
    x, y = BADGE_XY
    fc = (f"[0:v][1:v]overlay={x}:{y}[a];"
          f"[a][2:v]overlay={x}:{y}:enable='gte(mod(t,{BLINK}),{BLINK / 4})'[b];"
          f"[b][3:v]overlay={x}:{y}:enable='gte(mod(t,{BLINK}),{BLINK / 2})',format=yuv420p[v]")
    ins = sum((["-loop", "1", "-i", str(p)] for p in pngs), [])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), *ins,
                    "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-shortest",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart",
                    str(tmp)], check=True)
    tmp.replace(video)
    for p in pngs:
        p.unlink()


def _silences(f: Path) -> list[tuple[float, float]]:
    import re
    err = subprocess.run(["ffmpeg", "-i", str(f), "-af", "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    return list(zip(st, en + [_dur(f)] * (len(st) - len(en))))


def split_given(audio: Path, lines: list[str], tmp: Path) -> list[Path]:
    """한 파일로 된 더빙을 대사 줄 수만큼 자른다. 줄마다 예상 길이(Edge 음성으로 잰 길이, 안 되면 글자 수)를
    비율로 나눠 경계를 추정하고, 가장 가까운 쉼(무음) 가운데에서 자른다. 앞에서부터 하나씩 정하며 남은 길이를 다시 나눈다."""
    total = _dur(audio)
    sil = _silences(audio)
    head = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    inner = [(a, b) for a, b in sil if a > head and b < tail]
    try:
        ref = tmp / "ref"
        ref.mkdir(exist_ok=True)
        w = [_dur(f) for f in _tts(lines, ref, INJOON)]
    except Exception:
        w = [len(x.replace(" ", "")) + 8 for x in lines]
    cuts, pos = [], head
    for i in range(len(lines) - 1):
        guess = pos + w[i] / sum(w[i:]) * (tail - pos)
        left = len(lines) - 2 - i                 # 뒤에 남겨 둘 경계 수
        cand = [(a, b) for a, b in inner if a > pos and sum(1 for c in inner if c[0] > b) >= left]
        a, b = min(cand, key=lambda p: abs((p[0] + p[1]) / 2 - guess))
        cut = (a + b) / 2
        cuts.append(cut)
        pos = b
    edges = [0.0] + cuts + [min(total, tail + 0.6)]
    outs = []
    for i in range(len(lines)):
        o = tmp / f"g{i + 1:02d}.m4a"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{edges[i]:.3f}", "-to", f"{edges[i + 1]:.3f}", "-i", str(audio),
                        "-c:a", "aac", "-b:a", "192k", str(o)], check=True)
        outs.append(o)
    print("더빙 자른 지점(초): " + ", ".join(f"{c:.2f}" for c in cuts))
    return outs
