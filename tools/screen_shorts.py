"""스크린데일리 캐러셀 카드 + 타입캐스트 내레이션 → 유튜브 쇼츠(1080x1920).

혜택알람용 tools/deal_shorts.py 와 같은 방식(카드 위 검은 칸 후킹 문구 + 장면마다 내레이션)이고,
둘째 줄 강조색만 스크린데일리 색으로 바꾼다. 혜택알람 도구는 건드리지 않는다.

사용: python tools/screen_shorts.py drafts/shorts_xxx/script.yml
script.yml 형식은 deal_shorts.py 와 같음 (cards 폴더의 01.jpg 처럼 확장자까지 적는다).
"""
import sys
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).resolve().parent))
import deal_shorts  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def accent(label: str):
    cfg = yaml.safe_load((ROOT / "config.yml").read_text())
    h = cfg.get("labels", {}).get(label, "#FF4D4D").lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


if __name__ == "__main__":
    sp = Path(sys.argv[1])
    deal_shorts.YELLOW = accent(yaml.safe_load(sp.read_text()).get("label", "ACTOR"))
    deal_shorts.main(sp)
