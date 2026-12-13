"""몇 컷만 뽑아 샘플 영상을 만든다 (연출 확인용).

  python tools/sample.py ep01 c09 c12      # c09~c12 를 음악과 함께 → ep01/out/sample_c09-c12.mp4
"""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import build


def main() -> None:
    ep, a, b = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    cfg = yaml.safe_load((ep / "script.yml").read_text())
    ids = [c["id"] for c in cfg["cuts"]]
    cuts = cfg["cuts"][ids.index(a): ids.index(b) + 1]
    music = next((c["music"] for c in reversed(cfg["cuts"][: ids.index(a) + 1]) if c.get("music")), None)
    tmp = ep / "out" / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    badge = tmp / "badge.png"
    build.badge_png(f"역사그램 · {cfg['series']}", badge)
    clips, durs, kinds = [], [], []
    for c in cuts:
        clip, dur, _ = build.make_clip(ep, c, build.narration(ep, cfg, c), c.get("year"), tmp, False, badge)
        print(f"  {c['id']} {dur:.1f}초", flush=True)
        clips.append(clip)
        durs.append(dur)
        kinds.append("fadeblack" if c.get("chapter") else "fade")
    out = ep / "out" / f"sample_{a}-{b}.mp4"
    raw = tmp / "raw_sample.mp4"
    build.join(clips, durs, kinds, raw)
    total = sum(durs) - build.XD * (len(durs) - 1)
    bed = tmp / "bed_sample.wav"
    if music and build.make_bed(ep, [(0.0, music)], total, cfg.get("music_volume", 0.12), bed):
        build.add_bed(raw, bed, 0.0, out)
    else:
        raw.rename(out)
    print(f"샘플: {out}")


if __name__ == "__main__":
    main()
