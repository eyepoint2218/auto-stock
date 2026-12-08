"""같은 회차를 유튜브 쇼츠(9:16, 1080×1920)용으로 다시 그린다.

- out_shorts/01~08.png : 9:16 이미지 8장 (쇼츠 하단·상단 UI를 피해 글자 배치)
- out_shorts/epNN_shorts.zip : 이미지 8장 + caption.txt
- out_shorts/epNN_shorts.mp4 : 이미지 8장을 장당 3초로 넘기는 영상
python -m historygram shorts epNN [장당 초]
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


def build(folder: Path, sec: float = 3.0, music: Path = BGM, start: float = 0) -> Path:
    out = folder / "out_shorts"
    slides = sorted(p for p in out.glob("[0-9][0-9].png"))
    tmp = out / "shorts_tmp"
    tmp.mkdir(exist_ok=True)
    for i, s in enumerate(slides, 1):
        Image.open(s).convert("RGB").save(tmp / f"f{i:02d}.png")
    n = len(slides)
    fade = 0.3
    inputs, filters = [], []
    for i in range(n):
        inputs += ["-loop", "1", "-t", f"{sec}", "-framerate", str(FPS), "-i", str(tmp / f"f{i + 1:02d}.png")]
        z = f"zoompan=z='min(1+0.03*on/{int(sec * FPS)},1.03)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}"
        filters.append(f"[{i}:v]{z},setsar=1[v{i}]")
    chain, last = [], "v0"
    for i in range(1, n):
        off = round(i * (sec - fade), 3)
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
