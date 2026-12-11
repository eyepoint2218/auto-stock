"""post.yml / config.yml 로딩과 검증."""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

from . import ROOT

GENERATOR_VERSION = "11"  # 디자인을 바꾸면 올려서 미리보기를 다시 만들게 함


def channel_config(config: dict, post: "Post | str | None") -> dict:
    """게시물 채널에 맞춘 설정. channels.<이름> 의 값이 기본값을 덮어씀 (outro·labels 는 항목별로 합침)."""
    name = post if isinstance(post, str) else (post.channel if post else "")
    if not name:
        return config
    ch = (config.get("channels") or {}).get(name)
    if ch is None:
        raise ValueError(f"config.yml channels 에 '{name}' 채널이 없습니다")
    out = dict(config)
    for k, v in ch.items():
        out[k] = {**config.get(k, {}), **v} if isinstance(v, dict) and isinstance(config.get(k), dict) else v
    return out


def load_config() -> dict:
    with open(ROOT / "config.yml", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


@dataclass
class Item:
    title: str
    ott: str = ""
    genre: str = ""
    desc: str = ""
    image: str = ""
    bubble: str = ""
    wiki: str = ""    # 영문 위키백과 문서 제목 → 이미지 자동 가져오기
    tmdb: str = ""    # TMDB 작품 지정 (예: tv/93405), 비우면 제목으로 검색
    credit: str = ""  # 카드에 작게 표시할 이미지 출처 (자동)
    poster: str = ""  # 표지 콜라주용 세로 포스터 (자동)
    layout: str = ""  # cover = 사진을 꽉 채움 (자동)
    role: str = ""    # 배우 소개: 배역 이름 (비우면 TMDB 출연 기록에서 자동)
    year: str = ""    # 배우 스토리: 큰 숫자 대신 연도 표시 (예: 1997)
    stage: str = ""   # 배우 스토리: 단계 표시 (예: 데뷔, 첫 주연, 전환점)
    type: str = ""    # story = 글 중심 이야기 카드, quote = 인용 카드 (작품 사진 없음), deal = 사진 + 두 줄 할인 카드, coupon = 쿠폰 티켓 정보 카드, steps = 혜택 받는 법(STEP), list = 분야별 혜택 모음(사진 + 목록), toon = 인스타툰 칸(위 상자 title + 가운데 그림 + 아래 상자 desc), scene = 역사 삽화 만화 장면(그림 전체 + stage 나레이션 상자 + 말풍선 + 아래 title·desc)
    note: str = ""    # list 카드 맨 아래 작은 안내 (줄바꿈으로 여러 줄)
    bubble_pos: str = ""  # 인스타툰 말풍선 위치: left / right + top / bottom (예: "left-top"). 비우면 장마다 번갈아
    still: str = ""   # 이야기 카드(story/quote) 배경으로 쓸 작품 스틸 번호 (tmdb: "movie/ID" 와 함께, 1부터). 한 작품을 여러 장에 걸쳐 이야기할 때
    brand: str = ""   # 이야기 카드 색을 config.yml brands: 의 브랜드 색으로 (예: SKT, KT, LGU)


@dataclass
class Post:
    dir: Path
    publish_at: datetime
    format: str  # carousel | reel
    title: str
    label: str = "MOOD"
    subtitle: str = ""
    bubble: str = ""
    bubble_pos: str = ""       # 인스타툰 표지 말풍선 위치 (items 의 bubble_pos 와 같음)
    theme: str = "dark"
    cover_image: str = ""
    items: list[Item] = field(default_factory=list)
    images: list[str] = field(default_factory=list)  # 직접 만든 이미지로 올릴 때
    outro: bool = True
    caption: str = ""
    hashtags: list[str] = field(default_factory=list)
    credits: str = ""
    draft: bool = False
    bgm: str = ""
    seconds_per_slide: float = 0.0  # 릴스 장당 노출 시간(초). 비우면 config.yml reel.seconds_per_slide (1분 이야기 릴스 등)
    actor: str = ""            # 배우 소개 게시물: 배우 이름
    actor_tmdb: str = ""       # 동명이인일 때 person/ID
    actor_image: str = ""      # (자동) 배우 프로필 사진
    actor_name: str = ""       # (자동) TMDB 의 배우 이름
    outro_question: str = ""   # 마지막 장 질문 문구 (비우면 config 기본값)
    outro_title: str = ""      # 마지막 장 큰 문구 (비우면 config 기본값 "매일 한 편, 오늘 뭐 볼지 고민 끝")
    outro_cta: str = ""        # 마지막 장 버튼 문구
    outro_save: str = ""       # 마지막 장 저장 유도 문구
    cover_style: str = ""      # deal = 사진 + 두 줄, alarm = 잠금화면 알림 표지, photo = 3장 형식 사진 표지 (혜택알람), toon = 인스타툰 표지
    label_text: str = ""       # (자동) label 원래 글자 (대소문자 그대로)
    cover_credit: str = ""     # cover_image 사진 출처 (표지에 작게)
    cover_slide: str = ""      # 완성된 표지 이미지를 01장으로 그대로 (사용자가 직접 만든 표지)
    cover_shade: str = ""      # none = 표지 글자 뒤 어두운 그라데이션 없이 사진 그대로
    cover_fit: str = ""        # contain = 표지 사진을 자르지 않고 가로에 맞춰 위쪽에 전체 표시 (아래는 같은 사진을 흐리게 채움)
    cover_focus: str = ""      # 표지 사진에서 가운데로 올 위치 "가로,세로" (0~1, 예: 0.62,0.5)
    period: str = ""           # 혜택 기간 (2장 제목 아래, 예: 11.19(목) ~ 11.30(월))
    alarm: str = ""            # alarm 표지 위쪽 큰 글씨 (예: 11.18, D-1)
    alarm_sub: str = ""        # alarm 표지 큰 글씨 위 작은 줄 (예: 11월 18일 수요일)
    channel: str = ""          # 운영 채널 (config.yml channels: 의 이름). 비우면 기본 채널(스크린데일리)
    brand: str = ""            # 캐러셀 전체 색 (config.yml brands: 의 splash). 표지·마지막 장·brand 없는 이야기 카드에 적용
    reveal: bool = False       # 배우 맞히기: 이름을 숨기고 마지막에 정답 공개
    reveal_text: str = ""      # 정답 카드의 한 줄 소개
    reveal_name: str = ""      # 정답 카드 큰 이름 (작품 맞히기면 작품 제목, 비우면 배우 이름)
    reveal_image: str = ""     # 정답·이야기 카드 사진 (작품 맞히기용, 비우면 배우 사진)
    reveal_credit: str = ""    # reveal_image 출처 (정답 카드 오른쪽 위에 작게)
    reveal_hint: str = ""      # 이야기 카드 오른쪽 위 문구 (비우면 "이 배우는 누구?")
    reveal_info: list[str] = field(default_factory=list)  # 정답 카드 작품 정보 "항목|내용" (예: "공개|12월 11일")
    recommend: list[Item] = field(default_factory=list)  # 정답 뒤 추천작 카드 (최대 4편)
    recommend_title: str = ""  # 추천작 카드 제목
    shots: list = field(default_factory=list)   # format: shorts 의 그림·자막 (screendaily/shorts.py)
    youtube_title: str = ""
    video_name: str = ""  # 쇼츠 영상 파일 이름 (인물·내용, 예: 선덕여왕_지기삼사)
    bgm_start: float = 0.0     # 배경음악을 몇 초부터 쓸지 (format: shorts)
    voice: dict = field(default_factory=dict)  # 목소리 더빙 (format: shorts, screendaily/voice.py)
    waiting_images: list = field(default_factory=list)  # 아직 안 온 그림 (format: shorts)
    layout: str = ""           # letterbox = 위쪽 검은 칸 릴스 (format: reel 전용)

    @property
    def name(self) -> str:
        return self.dir.name

    @property
    def out_dir(self) -> Path:
        return self.dir / "out"

    def asset(self, rel: str) -> Path | None:
        if not rel:
            return None
        p = (self.dir / rel).resolve()
        if not p.is_file():
            raise FileNotFoundError(f"[{self.name}] 이미지 파일이 없습니다: {rel}")
        return p

    def hashtag_split(self, config: dict) -> tuple[list[str], list[str]]:
        """(붙일 해시태그, 개수 제한으로 빠진 해시태그).
        게시물 hashtags 를 먼저, 그다음 config 의 default_hashtags. 본문에 직접 쓴 #태그도 개수에 포함."""
        limit = int(config.get("hashtag_limit", 5))
        in_body = len(re.findall(r"(?<![\w&])#[^\s#]+", self.caption or ""))
        tags: list[str] = []
        for t in list(self.hashtags) + list(config.get("default_hashtags", [])):
            t = str(t).strip().lstrip("#")
            if t and t not in tags:
                tags.append(t)
        n = max(0, limit - in_body)
        return tags[:n], tags[n:]

    def full_caption(self, config: dict) -> str:
        tags, _ = self.hashtag_split(config)
        parts = [self.caption.strip()]
        intro = str(config.get("channel_intro") or "").strip()  # 모든 게시글 끝에 붙는 채널 소개 (config.yml)
        if intro and intro not in self.caption:
            parts.append(intro)
        search = self.search_line(config)
        if search:
            parts.append(search)
        if self.credits:
            parts.append(self.credits.strip())
        if tags:
            parts.append(" ".join("#" + t for t in tags))
        return "\n\n".join(p for p in parts if p)

    def search_line(self, config: dict) -> str:
        """인스타 검색 노출용 키워드 한 줄: 이 게시물 작품명 + 채널 키워드 (config search_keywords)."""
        words: list[str] = []
        for it in self.items:
            if it.type not in ("deal", "coupon", "steps", "note", "photo", "list", "story", "quote", "toon", "scene") and it.title:
                words.append(it.title.replace("\n", " ").strip())
        words += [str(k).strip() for k in (config.get("search_keywords") or []) if str(k).strip()]
        seen, out = set(), []
        for w in words:
            if w and w not in seen and w not in self.caption:
                seen.add(w)
                out.append(w)
        return " · ".join(out)

    def source_hash(self) -> str:
        h = hashlib.sha256(GENERATOR_VERSION.encode())
        files = [ROOT / "config.yml"]
        for f in sorted(self.dir.rglob("*")):
            rel = f.relative_to(self.dir)
            if f.is_file() and rel.parts[0] != "out" and f.name not in ("failures.json", "result.json"):
                files.append(f)
        for f in files:
            h.update(f.name.encode())
            h.update(f.read_bytes())
        return h.hexdigest()


def _parse_time(value, tz: ZoneInfo) -> datetime:
    if isinstance(value, datetime):
        dt = value
    else:
        s = str(value).strip().replace("T", " ")
        for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                dt = datetime.strptime(s, fmt)
                break
            except ValueError:
                continue
        else:
            raise ValueError(f"publish_at 형식이 잘못됐습니다: {value!r} (예: 2026-11-17 19:00)")
    return dt.replace(tzinfo=tz) if dt.tzinfo is None else dt.astimezone(tz)


def load_post(slot_dir: Path, config: dict) -> Post:
    path = slot_dir / "post.yml"
    with open(path, encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}
    tz = ZoneInfo(config.get("timezone", "Asia/Seoul"))

    if "publish_at" not in raw:
        raise ValueError(f"[{slot_dir.name}] publish_at 이 없습니다")
    fmt = str(raw.get("format", "carousel")).lower()
    if fmt not in ("carousel", "reel", "shorts"):
        raise ValueError(f"[{slot_dir.name}] format 은 carousel, reel, shorts 중 하나여야 합니다")

    sources_file = slot_dir / "img" / "sources.json"
    sources = json.loads(sources_file.read_text(encoding="utf-8")) if sources_file.exists() else {}
    by_title = sources.get("by_title", {})
    via = {"tmdb": "TMDB", "wikipedia": "Wikipedia"}

    def parse_items(lst, kind="items"):
        out = []
        for i, it in enumerate(lst or [], 1):
            if isinstance(it, str):
                it = {"title": it}
            if not it.get("title"):
                raise ValueError(f"[{slot_dir.name}] {kind} {i}번에 title 이 없습니다")
            item = Item(**{k: str(v) for k, v in it.items() if k in Item.__dataclass_fields__ and v is not None})
            auto = by_title.get(item.title)
            if auto and not item.role and re.search(r"[가-힣]", auto.get("role") or ""):
                item.role = auto["role"]
            if not item.image and auto and (slot_dir / auto["image"]).is_file():
                item.image = auto["image"]
                item.poster = auto.get("poster", "")
                item.layout = auto.get("layout", "")
                if not item.credit:
                    item.credit = f"이미지 © {item.ott or '제작사'} · via {via.get(auto.get('source'), '웹')}"
            out.append(item)
        return out

    recommend = parse_items(raw.get("recommend"), "recommend")[:4]
    items = []
    for i, it in enumerate(raw.get("items") or [], 1):
        if isinstance(it, str):
            it = {"title": it}
        if not it.get("title"):
            raise ValueError(f"[{slot_dir.name}] items {i}번에 title 이 없습니다")
        item = Item(**{k: str(v) for k, v in it.items() if k in Item.__dataclass_fields__ and v is not None})
        auto = by_title.get(item.title)
        # TMDB 배역은 영어인 경우가 많아, 한글이 들어 있을 때만 자동으로 쓴다 (아니면 role: 로 직접)
        if auto and not item.role and re.search(r"[가-힣]", auto.get("role") or ""):
            item.role = auto["role"]
        if not item.image and auto and (slot_dir / auto["image"]).is_file():
            item.image = auto["image"]
            item.poster = auto.get("poster", "")
            item.layout = auto.get("layout", "")
            if not item.credit:
                item.credit = auto.get("credit") or \
                    f"이미지 © {item.ott or '제작사'} · via {via.get(auto.get('source'), '웹')}"
        items.append(item)

    post = Post(
        dir=slot_dir,
        publish_at=_parse_time(raw["publish_at"], tz),
        format=fmt,
        title=str(raw.get("title", "")),
        label=str(raw.get("label", "MOOD")).upper(),
        subtitle=str(raw.get("subtitle", "") or ""),
        bubble=str(raw.get("bubble", "") or ""),
        theme=str(raw.get("theme", "dark")).lower(),
        cover_image=str(raw.get("cover_image", "") or "") or (
            (sources.get("cover") or {}).get("image", "")
            if (slot_dir / (sources.get("cover") or {}).get("image", "_")).is_file() else ""),
        items=items,
        images=[str(x) for x in raw.get("images") or []],
        outro=bool(raw.get("outro", True)),
        caption=str(raw.get("caption", "") or ""),
        hashtags=[str(x) for x in raw.get("hashtags") or []],
        credits=str(raw.get("credits", "") or ""),
        draft=bool(raw.get("draft", False)),
        bgm=str(raw.get("bgm", "") or ""),
        seconds_per_slide=float(raw.get("seconds_per_slide") or 0),
        actor=str(raw.get("actor", "") or ""),
        actor_tmdb=str(raw.get("actor_tmdb", "") or ""),
        outro_question=str(raw.get("outro_question", "") or ""),
        outro_title=str(raw.get("outro_title", "") or ""),
        outro_cta=str(raw.get("outro_cta", "") or ""),
        outro_save=str(raw.get("outro_save", "") or ""),
        brand=str(raw.get("brand", "") or ""),
        channel=str(raw.get("channel", "") or ""),
        cover_style=str(raw.get("cover_style", "") or ""),
        bubble_pos=str(raw.get("bubble_pos", "") or ""),
        alarm=str(raw.get("alarm", "") or ""),
        cover_focus=str(raw.get("cover_focus", "") or ""),
        cover_fit=str(raw.get("cover_fit", "") or ""),
        cover_shade=str(raw.get("cover_shade", "") or ""),
        cover_slide=str(raw.get("cover_slide", "") or ""),
        period=str(raw.get("period", "") or ""),
        cover_credit=str(raw.get("cover_credit", "") or "") or (
            (sources.get("cover") or {}).get("credit", "") if not raw.get("cover_image") else ""),
        label_text=str(raw.get("label", "") or ""),
        alarm_sub=str(raw.get("alarm_sub", "") or ""),
        reveal=bool(raw.get("reveal", False)),
        reveal_text=str(raw.get("reveal_text", "") or ""),
        reveal_name=str(raw.get("reveal_name", "") or ""),
        reveal_image=str(raw.get("reveal_image", "") or ""),
        reveal_credit=str(raw.get("reveal_credit", "") or ""),
        reveal_hint=str(raw.get("reveal_hint", "") or ""),
        reveal_info=[str(x) for x in raw.get("reveal_info") or []],
        recommend=recommend,
        recommend_title=str(raw.get("recommend_title", "") or ""),
        layout=str(raw.get("layout", "") or "").lower(),
        shots=list(raw.get("shots") or []),
        youtube_title=str(raw.get("youtube_title", "") or ""),
        video_name=str(raw.get("video_name", "") or ""),
        bgm_start=float(raw.get("bgm_start") or 0),
        voice=dict(raw.get("voice") or {}),
    )

    act = sources.get("actor", {})
    if post.actor and act.get("image") and (slot_dir / act["image"]).is_file():
        post.actor_image = act["image"]
        post.actor_name = act.get("name", "")
    if post.reveal_image and not post.actor:  # 작품 맞히기: 흐린 표지·이야기 배경·정답 사진으로 사용
        post.actor_image = post.reveal_image

    if fmt == "shorts":  # 유튜브 쇼츠 이야기 영상 (screendaily/shorts.py, 인스타 자동 업로드 안 함)
        if not post.shots:
            raise ValueError(f"[{slot_dir.name}] format: shorts 는 shots(그림과 자막)가 필요합니다")
        # 그림은 사용자가 GPT 로 그려 오므로, 없으면 '그림 대기'로 두고 영상만 건너뛴다
        post.waiting_images = [sh["image"] for sh in post.shots
                               if sh.get("image") and not (slot_dir / sh["image"]).is_file()]
    elif not post.images:
        if not post.title:
            raise ValueError(f"[{slot_dir.name}] title 이 없습니다")
        slides = 1 + len(items) + (1 if post.outro else 0) + (1 if post.reveal else 0) + (1 if recommend else 0)
        if slides > 10 and fmt != "reel":  # 10장 제한은 인스타 캐러셀 제한 (릴스 영상은 해당 없음)
            raise ValueError(f"[{slot_dir.name}] 표지+작품+마지막장이 {slides}장입니다. 최대 10장(작품 최대 8개)")
        if post.format == "carousel" and slides < 2:
            raise ValueError(f"[{slot_dir.name}] 캐러셀은 최소 2장이 필요합니다")
    if post.layout not in ("", "letterbox"):
        raise ValueError(f"[{slot_dir.name}] layout 은 letterbox 만 쓸 수 있습니다")
    if post.layout == "letterbox" and post.format != "reel":
        raise ValueError(f"[{slot_dir.name}] layout: letterbox 는 format: reel 에서만 쓸 수 있습니다")
    if post.layout == "letterbox" and not post.items:
        raise ValueError(f"[{slot_dir.name}] layout: letterbox 는 items(장면)가 필요합니다")
    if post.theme not in ("dark", "light"):
        raise ValueError(f"[{slot_dir.name}] theme 은 dark 또는 light")
    if len(post.full_caption(config)) > 2200:
        raise ValueError(f"[{slot_dir.name}] 캡션이 2200자를 넘습니다")
    return post


def list_posts(base: Path, config: dict) -> list[Post]:
    posts = []
    for d in sorted(p for p in base.iterdir() if p.is_dir() and (p / "post.yml").exists()):
        posts.append(load_post(d, config))
    return posts
