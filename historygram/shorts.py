"""캐러셀(1080×1350) → 유튜브 쇼츠·인스타 릴스용 세로 영상(1080×1920, 30fps).

장마다 같은 장을 흐리게 키운 배경 위에 원본 장을 가운데 두고, 천천히 확대하며 넘긴다.
python -m historygram shorts epNN [장당 초]
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
BOLD = str(ROOT / "assets/fonts/Pretendard-Bold.otf")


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


def build(folder: Path, sec: float = 3.0) -> Path:
    out = folder / "out"
    slides = sorted(p for p in out.glob("[0-9][0-9].png"))
    tmp = out / "shorts_tmp"
    tmp.mkdir(exist_ok=True)
    for i, s in enumerate(slides, 1):
        frame_of(s).save(tmp / f"f{i:02d}.png")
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
    final = out / f"{folder.name}_shorts.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[out]",
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-movflags", "+faststart", str(final)], check=True)
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    return final
