"""스크린데일리 캐러셀 카드 → 유튜브 쇼츠(1080x1920).

혜택알람용 tools/deal_shorts.py 와 같은 화면(카드 위 검은 칸 후킹 문구)이고,
둘째 줄 강조색만 스크린데일리 색으로 바꾼다. 혜택알람 도구는 건드리지 않는다.

사용: python tools/screen_shorts.py drafts/shorts_xxx/script.yml
- post: queue/xxx  → 그 게시물 카드를 쇼츠용으로 다시 그림 (장 번호·'넘기기'·'저장' 문구 없이,
  표지 부제·마지막 장 문구는 shorts_text 로 바꿈). 없으면 cards 폴더의 완성 카드를 그대로 씀.
- narration: false (기본, 사용자 요청 2026-12-26) → 내레이션 없이 장마다 sec 초씩 (무음 오디오 트랙)
  slides: [{card: 01.jpg, sec: 3}, ...]
- narration: true → deal_shorts.py 와 같은 형식(lines)으로 타입캐스트 내레이션
"""
import subprocess, sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import deal_shorts  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def accent(label: str):
    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    h = cfg.get("labels", {}).get(label, "#FF4D4D").lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


SHORTS_TEXT = {  # 캐러셀 전용 문구 → 쇼츠 문구 (script.yml shorts_text 로 덮어쓸 수 있음)
    "subtitle": "끝까지 보면 정답이 나와요",
    "outro_cta": "구독하고 매일 추천 받기",
    "outro_save": "",
    "outro_question": "몇 초 만에 맞히셨나요? 댓글로 알려주세요",
}


def render_cards(cfg: dict, out_dir: Path) -> Path:
    import copy
    from screendaily import cards as C
    from screendaily.post import load_config, load_post
    config = copy.deepcopy(load_config())
    config.setdefault("outro", {})["save"] = None
    post = load_post(ROOT / cfg["post"], config)
    for k, v in {**SHORTS_TEXT, **(cfg.get("shorts_text") or {})}.items():
        if hasattr(post, k):
            setattr(post, k, v)
    C.SHORTS = True
    out_dir.mkdir(exist_ok=True)
    for i, im in enumerate(C.render_all(post, config), 1):
        im.save(out_dir / f"{i:02d}.jpg", quality=92)
    return out_dir


def silent(sp: Path, cfg: dict):
    """내레이션 없는 쇼츠. 카드 부분만 천천히 확대(zoom)해 화면이 멈춰 보이지 않게 하고,
    loop_cover: true 면 끝에 표지를 다시 붙여 반복 재생이 자연스럽게 이어지게 한다."""
    from PIL import Image
    base = sp.parent
    cards = render_cards(cfg, base / "cards") if cfg.get("post") else ROOT / cfg["cards"]
    slides = list(cfg["slides"])
    if cfg.get("loop_cover"):
        slides.append({"card": slides[0]["card"], "sec": float(cfg.get("loop_sec", 0.8)), "zoom": 0})
    fps, W, H, Y = 30, deal_shorts.W, deal_shorts.H, deal_shorts.CARD_Y
    zoom_all = float(cfg.get("zoom", 0.05))
    tmp = base / "_build"; tmp.mkdir(exist_ok=True)
    first = tmp / "first.jpg"
    deal_shorts.frame(cards / slides[0]["card"], cfg["hook"], "", first)
    out = base / (cfg.get("output") or base.name + ".mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(fps), "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac",
                           "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for s in slides:
        fr = tmp / "f.jpg"
        deal_shorts.frame(cards / s["card"], cfg["hook"], "", fr)
        im = Image.open(fr).convert("RGB")
        card = im.crop((0, Y, W, Y + 1350))
        z = float(s.get("zoom", zoom_all)); n = max(1, round(float(s.get("sec", 3)) * fps))
        for k in range(n):
            f = 1 + z * k / n
            if f > 1:
                cw, ch = W / f, 1350 / f
                x0, y0 = (W - cw) / 2, (1350 - ch) / 2
                im.paste(card.resize((W, 1350), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch)), (0, Y))
            ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    first.replace(base / "thumb.jpg")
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
