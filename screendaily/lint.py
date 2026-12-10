"""후킹 규칙 검사. 업로드를 막지 않고 경고만 냅니다 (CLAUDE.md '후킹 규칙' 참고)."""
from __future__ import annotations

import re

from .post import Post, channel_config

TITLE_MAX = 20      # 표지 제목 글자 수 (공백·줄바꿈 제외)
BUBBLE_MAX = 10     # 말풍선 글자 수 (공백 제외)
REEL_ITEMS_MAX = 4  # 릴스 작품 수 (표지·마지막 장 포함 약 15~18초)
TOON_REEL_MAX = 5  # 인스타툰 릴스 칸 수 (표지 + 5칸 + 팔로우 카드 = 약 18초)

# 카드 폰트(나눔스퀘어)에 없는 이모지·기호
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️‍]")
GREETING = re.compile(r"^\s*(안녕|오늘은|여러분|이번\s*시간)")


def _len(s: str) -> int:
    return len(re.sub(r"\s", "", s or ""))


def lint_post(p: Post, config: dict | None = None) -> list[str]:
    w: list[str] = []
    if config is not None:
        config = channel_config(config, p)
    if p.images:  # 직접 만든 이미지는 검사하지 않음
        return w
    if p.format == "shorts":
        return lint_shorts(p)
    if p.channel == "deals" and p.cover_style == "photo":  # docs/cover_guide.md 표지 고정 지침
        lines = [t for t in p.title.splitlines() if t.strip()]
        if len(lines) > 3:
            w.append(f"혜택알람 표지는 최대 3줄이에요 (지금 {len(lines)}줄).")
        if _len(p.title) > 25:
            w.append(f"혜택알람 표지가 {_len(p.title)}자예요. 공백 제외 25자 이내로.")
        if len(lines) > 1 and _len(lines[0]) > 10:
            w.append(f"표지 첫 줄(멤버십·브랜드)이 {_len(lines[0])}자예요. 10자 이하로.")
        for b in lines[1:]:
            if _len(b) > 12:
                w.append(f"표지 혜택 줄 '{b}' 이 {_len(b)}자예요. 12자 이하로 줄이거나 줄을 나누세요.")
    elif _len(p.title) > TITLE_MAX:
        w.append(f"표지 제목이 {_len(p.title)}자예요. {TITLE_MAX}자 이하로 줄이면 1초 안에 읽혀요.")
    if GREETING.search(p.title):
        w.append("표지 제목이 인사로 시작해요. 첫 화면은 후킹 문장으로 시작하세요.")
    if _len(p.bubble) > BUBBLE_MAX:
        w.append(f"말풍선이 {_len(p.bubble)}자예요. {BUBBLE_MAX}자 이하, 감정 하나만 담으세요.")

    fields = [("title", p.title), ("subtitle", p.subtitle), ("bubble", p.bubble),
              ("outro_question", p.outro_question), ("reveal_text", p.reveal_text),
              ("reveal_name", p.reveal_name), ("reveal_hint", p.reveal_hint),
              ("outro_title", p.outro_title), ("outro_cta", p.outro_cta), ("outro_save", p.outro_save)]
    fields += [(f"reveal_info[{i}]", v) for i, v in enumerate(p.reveal_info, 1)]
    for i, it in enumerate(p.items, 1):
        fields += [(f"items[{i}].{k}", getattr(it, k)) for k in ("title", "genre", "desc", "bubble", "year", "stage")]
    for name, val in fields:
        if val and EMOJI.search(val):
            w.append(f"{name} 에 이모지가 있어요. 카드에서 네모로 깨지니 caption 에만 쓰세요.")

    for i, it in enumerate(p.items, 1):
        if it.type == "deal":
            for k in ("title", "desc"):
                if _len(getattr(it, k)) > 12:
                    w.append(f"items[{i}].{k} 가 {_len(getattr(it, k))}자예요. 할인 카드는 줄마다 12자 이하로 짧게.")
        if it.type == "toon":
            for part in (it.bubble or "").split("|"):  # 역사 만화: 말풍선 여러 개는 | 로 나눔
                if _len(part) > BUBBLE_MAX:
                    w.append(f"items[{i}] 말풍선 '{part.strip()}' 이 {_len(part)}자예요. {BUBBLE_MAX}자 이하로.")
            if _len(it.title) > 22 or _len(it.desc) > 30:
                w.append(f"items[{i}] 인스타툰 상자 글이 길어요. 위 상자 22자·아래 상자 30자 이하로 한눈에 읽히게.")
    steps = [it for it in p.items if it.type == "steps"]
    if p.channel == "deals" and steps and not any(
            "~" in (it.desc or "") or re.search(r"\d{1,2}/\d{1,2}\s*(오늘\s*)?하루", it.desc or "") for it in steps):
        w.append("혜택알람 2장 STEP 에 기간이 없어요. STEP 안에 '11/19~11/30' 처럼 시작~마감 날짜를 (하루 행사는 '11/19 하루') 넣으세요.")
    if EMOJI.search(p.caption or ""):
        w.append("게시글(caption)에는 이모지를 넣지 않아요.")
    toon = bool(p.items) and all(it.type == "toon" for it in p.items)
    reel_max = TOON_REEL_MAX if toon else REEL_ITEMS_MAX
    long_reel = p.seconds_per_slide > 3.0  # 1분 이야기 릴스: 장면 수·자막 길이 기준을 늘림
    if p.format == "reel" and len(p.items) > reel_max and not long_reel:
        what = "인스타툰 칸" if toon else "릴스 작품"
        w.append(f"{what}이 {len(p.items)}개예요. {reel_max}개 이하면 15~18초 안에 끝나요.")
    if p.layout == "letterbox":
        if len(p.title.splitlines()) > 2:
            w.append("letterbox 후킹 문구는 2줄 이하가 좋아요 (영상 내내 위에 고정됨).")
        for i, it in enumerate(p.items, 1):
            sec = p.seconds_per_slide or 3.0
            lim = int(10 * sec)  # 1초에 약 10자
            if _len(it.desc) > lim:
                w.append(f"items[{i}].desc 자막이 {_len(it.desc)}자예요. {sec:g}초 안에 읽히게 {lim}자 이하로 줄이세요.")
    if config is not None:
        _, dropped = p.hashtag_split(config)
        own = {str(t).strip().lstrip("#") for t in p.hashtags}
        dropped = [t for t in dropped if t in own]  # 기본 해시태그가 밀려나는 건 정상
        if dropped:
            w.append(f"해시태그는 최대 {config.get('hashtag_limit', 5)}개라 빠지는 태그: "
                     + " ".join("#" + t for t in dropped) + " (중요한 태그를 hashtags 앞쪽에)")
    if p.reveal and not p.reveal_text:
        w.append("reveal: true 인데 reveal_text 가 없어요. 마지막 정답 카드로 약속을 지켜 주세요.")
    return w


def lint_shorts(p: Post) -> list[str]:
    """유튜브 쇼츠 이야기 영상: 자막은 짧게, 한 화면에 한 문장."""
    from .cards import font
    from .shorts import BLACK, SUB_W, _wrap_runs, beat_seconds, plain
    w: list[str] = []
    if _len(plain(p.title)) > TITLE_MAX:
        w.append(f"위쪽 고정 제목이 {_len(plain(p.title))}자예요. {TITLE_MAX}자 이하로.")
    total = 0.0
    for i, sh in enumerate(p.shots, 1):
        for j, b in enumerate(sh.get("beats") or [], 1):
            t = plain(str(b.get("text", "")))
            total += beat_seconds(b)
            if _len(t) > 24:
                w.append(f"shots[{i}] 자막 {j} '{t[:12]}…' 이 {_len(t)}자예요. 24자 이하로 쪼개세요.")
            raw = str(b.get("text", ""))
            wrapped = _wrap_runs(raw, font(BLACK, int(b.get("size", 0) or 0) or (86 if sh.get("big") else 74)), SUB_W)
            n_lines = len(wrapped)
            last = "".join(c for c, _ in wrapped[-1]).strip() if wrapped else ""
            if n_lines > 1 and len(last.replace(" ", "")) <= 2 and "\n" not in raw.split("\n")[-1]:
                w.append(f"shots[{i}] 자막 {j} '{t[:12]}…' 마지막 줄에 '{last}'만 남아요. 줄을 직접 나누세요(\\n).")
            if n_lines > 2:
                w.append(f"shots[{i}] 자막 {j} '{t[:12]}…' 이 화면에서 {n_lines}줄로 접혀요. \\n 위치를 바꾸거나 줄이세요.")
            for k in ("text", "bubble"):
                if EMOJI.search(str(b.get(k, "") or "")):
                    w.append(f"shots[{i}] 자막 {j} {k} 에 이모지가 있어요.")
    if p.waiting_images:
        w.append(f"그림 대기 중: {len(p.waiting_images)}장 없음 (GPT 로 그려 split-sheet 로 나누면 됨).")
    if total > 90:
        w.append(f"영상이 약 {total:.0f}초예요. 90초 안쪽이 끝까지 보기 좋아요.")
    if EMOJI.search(p.caption or ""):
        w.append("설명(caption)에는 이모지를 넣지 않아요.")
    if p.channel == "history":
        w += lint_history(p)
    return w


def lint_history(p: Post) -> list[str]:
    """역사야사그램 내용 검수: 표현 목록(data/history_terms.yml) + 편마다 검수표(REVIEW.md)."""
    import yaml
    from . import ROOT
    from .shorts import plain
    w: list[str] = []
    terms_file = ROOT / "data" / "history_terms.yml"
    terms = yaml.safe_load(terms_file.read_text(encoding="utf-8")) if terms_file.exists() else []
    texts = [("제목", plain(p.title)), ("설명", p.caption or "")]
    for i, sh in enumerate(p.shots, 1):
        for j, b in enumerate(sh.get("beats") or [], 1):
            texts.append((f"shots[{i}] 자막 {j}", plain(str(b.get("text", "")))))
            if b.get("bubble"):
                texts.append((f"shots[{i}] 말풍선 {j}", str(b["bubble"])))
    for t in terms or []:
        rx = re.compile(t["pattern"])
        for where, text in texts:
            m = rx.search(text)
            if m:
                w.append(f"[내용 검수] {where} '{m.group(0)}': {t['msg']}")
    review = p.dir / "REVIEW.md"
    if not review.exists():
        w.append("[내용 검수] REVIEW.md(자막별 출처·판정 검수표)가 없어요. 업로드 전에 만들어요.")
    else:
        todo = [ln.strip() for ln in review.read_text(encoding="utf-8").splitlines() if ln.strip().startswith("- [ ]")]
        for ln in todo:
            w.append(f"[내용 검수] 검수표에 끝나지 않은 항목: {ln[5:].strip()}")
        if review.stat().st_mtime + 1 < (p.dir / "post.yml").stat().st_mtime:
            w.append("[내용 검수] post.yml 이 검수표(REVIEW.md)보다 나중에 바뀌었어요. 바뀐 자막도 검수표에 반영하세요.")
    return w
