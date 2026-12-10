"""post.yml → out/ (카드 JPG, 릴스 MP4) 생성."""
from __future__ import annotations

import shutil
from pathlib import Path

from . import ROOT
from .cards import render_all, render_shorts
from .letterbox import render_letterbox
from .post import Post, channel_config
from .reel import build_reel, reel_frame


def outputs(post: Post) -> list[Path]:
    """업로드에 쓰는 파일 목록 (캐러셀: 이미지들, 릴스: 영상 1개)."""
    if post.format == "reel":
        return [post.out_dir / "reel.mp4"]
    if post.format == "shorts":
        from .shorts import video_file
        return [post.out_dir / video_file(post)]
    return sorted(post.out_dir.glob("[0-9][0-9].jpg"))


def is_fresh(post: Post) -> bool:
    h = post.out_dir / ".hash"
    return h.exists() and h.read_text().strip() == post.source_hash() and all(p.exists() for p in outputs(post)) \
        and bool(outputs(post))


def generate(post: Post, config: dict, force: bool = False) -> list[Path]:
    config = channel_config(config, post)
    if not force and is_fresh(post):
        return outputs(post)
    out = post.out_dir
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    if post.format == "shorts" and post.waiting_images:
        raise RuntimeError(f"그림 대기 중 ({len(post.waiting_images)}장 없음: {post.waiting_images[0]} 등). 그림이 오면 만든다")
    if post.format == "shorts":  # 유튜브 쇼츠 이야기 영상
        import zipfile
        from .shorts import build_shorts, video_file, youtube_text
        build_shorts(post, config, out)
        (out / "youtube.txt").write_text(youtube_text(post, config), encoding="utf-8")
        with zipfile.ZipFile(out / f"{post.name}.zip", "w", zipfile.ZIP_STORED) as z:
            for n in (video_file(post), "youtube.txt", "subtitles.srt", "script.txt"):
                z.write(out / n, n)
        (out / ".hash").write_text(post.source_hash())
        return outputs(post)

    letterbox = post.layout == "letterbox"
    slides = render_letterbox(post, config) if letterbox else render_all(post, config)
    for i, im in enumerate(slides, 1):
        im.save(out / f"{i:02d}.jpg", "JPEG", quality=92, optimize=True, progressive=True)
        if config.get("png"):  # 직접 올리거나 보관할 PNG (인스타 API 업로드는 JPG 사용)
            im.save(out / f"{i:02d}.png", "PNG", optimize=True)

    if post.format == "reel":
        fdir = out / "frames"
        fdir.mkdir()
        frames = []
        for i, im in enumerate(slides, 1):
            p = fdir / f"{i:02d}.jpg"
            # letterbox 는 이미 9:16 프레임
            (im if letterbox else reel_frame(im, config.get("brand", "SCREEN DAILY"))).save(p, "JPEG", quality=92)
            frames.append(p)
        rc = config.get("reel", {})
        bgm_rel = post.bgm or rc.get("bgm") or ""
        bgm = None
        if bgm_rel:
            cand = [post.dir / bgm_rel, ROOT / bgm_rel]
            bgm = next((c for c in cand if c.is_file()), None)
            if bgm is None:
                raise FileNotFoundError(f"[{post.name}] 배경음악 파일이 없습니다: {bgm_rel}")
        build_reel(frames, out / "reel.mp4", post.seconds_per_slide or float(rc.get("seconds_per_slide", 3.0)),
                   float(rc.get("transition", 0.4)), bgm, float(rc.get("bgm_volume", 0.8)),
                   zoom=0.0 if letterbox else 0.05)  # letterbox: 후킹 문구가 흔들리지 않게 확대 없음

    if post.format == "carousel" and any(it.type == "scene" for it in post.items):
        # 삽화 장면 캐러셀은 같은 내용으로 유튜브 쇼츠·릴스용 9:16 영상도 함께 만든다 (out/shorts.mp4, 직접 업로드용)
        sdir = out / "shorts"
        sdir.mkdir()
        sframes = []
        for i, im in enumerate(render_shorts(post, config), 1):
            p = sdir / f"{i:02d}.jpg"
            im.save(p, "JPEG", quality=92)
            sframes.append(p)
        sc = config.get("shorts", {})
        durs = [float(sc.get("cover_seconds", 3.5))] + [float(sc.get("scene_seconds", 5.5))] * (len(sframes) - 2) \
            + [float(sc.get("outro_seconds", 4.0))]
        rc = config.get("reel", {})
        bgm_rel = post.bgm or sc.get("bgm") or rc.get("bgm") or ""
        bgm = next((c for c in (post.dir / bgm_rel, ROOT / bgm_rel) if bgm_rel and c.is_file()), None)
        build_reel(sframes, out / "shorts.mp4", transition=0.4, bgm=bgm, bgm_volume=float(rc.get("bgm_volume", 0.8)),
                   zoom=0.0, durations=durs[:len(sframes)])

    (out / "caption.txt").write_text(post.full_caption(config), encoding="utf-8")
    if post.format == "carousel" and any(it.type == "scene" for it in post.items):
        # 한 번에 받기: 캐러셀 장(01.jpg~) + 게시글 + 쇼츠 영상을 zip 하나로 (직접 업로드용)
        import zipfile
        with zipfile.ZipFile(out / f"{post.name}.zip", "w", zipfile.ZIP_STORED) as z:
            for p in sorted(out.glob("[0-9][0-9].jpg")):
                z.write(p, f"carousel/{p.name}")
            z.write(out / "caption.txt", "caption.txt")
            if (out / "shorts.mp4").exists():
                z.write(out / "shorts.mp4", "shorts.mp4")
    (out / ".hash").write_text(post.source_hash())
    return outputs(post)
