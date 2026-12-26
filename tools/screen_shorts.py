"""스크린데일리 캐러셀 카드 → 유튜브 쇼츠(1080x1920).

혜택알람용 tools/deal_shorts.py 와 같은 화면(카드 위 검은 칸 후킹 문구)이고,
둘째 줄 강조색만 스크린데일리 색으로 바꾼다. 혜택알람 도구는 건드리지 않는다.

사용: python tools/screen_shorts.py drafts/shorts_xxx/script.yml
- narration: false (기본, 사용자 요청 2026-12-26) → 내레이션 없이 장마다 sec 초씩 (무음 오디오 트랙)
  slides: [{card: 01.jpg, sec: 3}, ...]
- narration: true → deal_shorts.py 와 같은 형식(lines)으로 타입캐스트 내레이션
"""
import subprocess, sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
import deal_shorts  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def accent(label: str):
    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    h = cfg.get("labels", {}).get(label, "#FF4D4D").lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def silent(sp: Path, cfg: dict):
    base = sp.parent; cards = ROOT / cfg["cards"]
    tmp = base / "_build"; tmp.mkdir(exist_ok=True)
    lst = []
    for i, s in enumerate(cfg["slides"]):
        fr = tmp / f"f{i:02d}.jpg"
        deal_shorts.frame(cards / s["card"], cfg["hook"], "", fr)
        lst.append(f"file '{fr.name}'\nduration {float(s.get('sec', 3)):.2f}\n")
    lst.append(f"file '{fr.name}'\n")           # concat 마지막 장 길이 유지용
    (tmp / "list.txt").write_text("".join(lst))
    out = base / (cfg.get("output") or base.name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20",
                    "-c:a", "aac", "-movflags", "+faststart", str(out)], check=True)
    (tmp / "f00.jpg").replace(base / "thumb.jpg")
    for p in tmp.iterdir(): p.unlink()
    tmp.rmdir()
    print(out, f"{deal_shorts.dur(out):.1f}s")


if __name__ == "__main__":
    sp = Path(sys.argv[1]); cfg = yaml.safe_load(sp.read_text())
    deal_shorts.YELLOW = accent(cfg.get("label", "ACTOR"))
    if cfg.get("narration"):
        deal_shorts.main(sp)
    else:
        silent(sp, cfg)
