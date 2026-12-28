"""역사그램 CLI.

  python -m historygram next                 # 다음에 만들 인물(people.yml) 보기
  python -m historygram new 2 김점동 kimjeomdong   # 새 회차 폴더 + episode.yml 뼈대
  python -m historygram check ep02           # 규칙 검사
  python -m historygram prompt ep02          # GPT 이미지 프롬프트(한 번에 복붙) 출력 + gpt_prompt.txt
  python -m historygram ingest ep02 2장.png 3장.png 4장.png 5장.png   # GPT 삽화를 art_02~05.jpg 로 저장
  python -m historygram render ep02          # out/ 에 PNG(삽화 없으면 배치 미리보기) + preview.png (+ 7장 다 있으면 zip)
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

import yaml

from . import prompt as P
from . import render as R

PKG = Path(__file__).resolve().parent
EPISODES = PKG / "episodes"
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿️]")
GREET = ("안녕하세요", "오늘은", "소개해")


def folder_of(key: str) -> Path:
    num = int(re.sub(r"\D", "", key.split("_")[0]) or 0)
    hits = sorted(EPISODES.glob(f"ep{num:02d}_*"))
    if not hits:
        sys.exit(f"회차 폴더 없음: ep{num:02d}_*")
    return hits[0]


def load(folder: Path) -> dict:
    return yaml.safe_load((folder / "episode.yml").read_text(encoding="utf-8"))


def caption_of(ep: dict) -> str:
    tags = " ".join("#" + t.lstrip("#") for t in ep["hashtags"])
    intro = (PKG / "channel_intro.txt").read_text(encoding="utf-8").strip()
    kw = " ".join(ep.get("search_keywords", []))
    kw = f"\n\n{kw}" if kw else ""
    exam = ep.get("exam_keywords")
    exam = f"\n\n[시험에 나오는 키워드] {' · '.join(exam)}" if exam else ""
    q = ep.get("exam_quiz")
    if q:                                           # 7장 한능검 문제의 정답과 풀이
        exam += f"\n\n[7장 정답] {R.NUMS[q['answer'] - 1]} {q['choices'][q['answer'] - 1]}"
        if q.get("explain"):
            exam += f" {q['explain'].strip()}"
    return f"{ep['caption'].strip()}{exam}\n\n{intro}{kw}\n\n{tags}\n"


def check(ep: dict) -> list[str]:
    warn = []
    name = ep["slides"][5]["name"]
    text_keys = [1, *R.story_keys(ep)]
    for no in text_keys:
        for line in ep["slides"][no]["lines"]:
            if name in R.plain(line):
                warn.append(f"{no}장에 이름 노출: {line}")
    for no in R.story_keys(ep):
        if name in ep["images"]["scenes"].get(no, ""):
            warn.append(f"{no}장 그림 프롬프트에 이름이 들어감(얼굴 공개 위험)")
    texts = [ep["caption"], *ep["hashtags"], ep["slides"][5]["desc"]]
    texts += [l for no in text_keys for l in ep["slides"][no]["lines"]]
    if any(EMOJI.search(t) for t in texts):
        warn.append("이모지 사용 금지")
    if len(ep["hashtags"]) > 5:
        warn.append(f"해시태그 {len(ep['hashtags'])}개 (최대 5개)")
    if ep["caption"].strip().startswith(GREET):
        warn.append("게시글이 인사로 시작함")
    if not ep.get("search_keywords"):
        warn.append("search_keywords(검색 노출 키워드) 비어 있음")
    first = ep["caption"].strip().split("\n")[0]
    if len(first) > 125:
        warn.append(f"게시글 첫 줄이 {len(first)}자 (더 보기 전에 보이는 125자 안에 후킹을 끝내기)")
    if not ep.get("sources"):
        warn.append("sources(사료·출처) 비어 있음")
    q = ep.get("exam_quiz")
    if q:
        if not 4 <= len(q.get("choices", [])) <= 5:
            warn.append("exam_quiz 보기는 4~5개")
        elif not 1 <= int(q.get("answer", 0)) <= len(q["choices"]):
            warn.append("exam_quiz answer 가 보기 번호 밖")
        if any(name in c for c in q.get("choices", []) + q.get("question", [])):
            warn.append("7장 문제에 인물 이름이 들어감")
    if not ep.get("staging"):
        warn.append("staging(사실과 연출 구분) 비어 있음")
    for no in text_keys:
        lines = ep["slides"][no]["lines"]
        base = ep["slides"][no].get("size", 104 if no == 1 else R.DEFAULTS.get(no, R.DEFAULTS[2])["size"])
        if R.fit_size(lines, R.BLACK_F, base, 0) < 60:
            warn.append(f"{no}장 글자가 길어 60px 미만으로 줄어듦 → 줄을 나누거나 줄이기")
    # EP.140부터: 쇼츠 30초대, 표지 후킹 유형 번갈아 쓰기
    num = int(ep.get("ep", 0) or 0)
    if num >= 140:
        dub = "".join(ep.get("dub") or [])
        from historygram import credits
        if credits._conf().get("dub_video", True) and len(dub) > 230:
            warn.append(f"더빙 대사 {len(dub)}자 (EP.140부터 190~220자, 30초대)")
        first = "".join(ep["slides"][1]["lines"]).replace("[", "").replace("]", "")
        if re.search(r"있(었)?어요\.?$", first):
            warn.append("1장이 '~가 있어요' 틀로 끝남 → 통념 깨기·질문·숫자·대사·반전 등 다른 유형으로")
        kind = ep.get("hook_type")
        if not kind:
            warn.append("hook_type(표지 후킹 유형) 비어 있음")
        else:
            prev = sorted(EPISODES.glob(f"ep{num - 1:02d}_*"))
            if prev and kind == (load(prev[0]).get("hook_type")):
                warn.append(f"hook_type '{kind}' 가 앞 회차와 같음 → 번갈아 쓰기")
    return warn


def main(argv: list[str]) -> None:
    if not argv:
        sys.exit(__doc__)
    cmd, *rest = argv

    if cmd == "next":
        people = yaml.safe_load((PKG / "people.yml").read_text(encoding="utf-8"))
        todo = [p for p in people if not p.get("done") and not p.get("ep")]
        for p in todo[:5]:
            print(f"- {p['name']} ({p['years']}): {p['hook']}")
        return

    if cmd == "new":
        num, name, slug = int(rest[0]), rest[1], rest[2]
        folder = EPISODES / f"ep{num:02d}_{slug}"
        if folder.exists():
            sys.exit(f"이미 있음: {folder}")
        folder.mkdir(parents=True)
        tpl = (PKG / "template.yml").read_text(encoding="utf-8")
        (folder / "episode.yml").write_text(tpl.replace("{NUM}", str(num)).replace("{NAME}", name), encoding="utf-8")
        print(folder / "episode.yml")
        return

    if cmd == "credits" and not rest:
        from historygram import credits
        print(credits.status()[0])
        return

    folder = folder_of(rest[0])
    ep = load(folder)

    if cmd == "credits":                                # 이 회차 더빙에 들 크레딧 미리보기
        from historygram import credits, shorts
        print(credits.status(credits.cost(shorts.dub_lines(ep)))[0])
        return

    if cmd == "check":
        warn = check(ep)
        print("\n".join(f"경고: {w}" for w in warn) or "문제 없음")
        sys.exit(1 if warn else 0)

    if cmd == "prompt":
        text = P.build(ep, each=len(rest) > 1 and rest[1] == "each")   # 기본은 6칸 격자 한 장, 'each'면 예전처럼 6장 따로
        (folder / "gpt_prompt.txt").write_text(text, encoding="utf-8")
        print(text)
        return

    if cmd == "ingest":
        from PIL import Image
        keys = [*R.story_keys(ep), 5]
        args = rest[1:]
        if len(args) == 1 and "=" not in args[0]:      # 6칸 격자 한 장: ingest epNN 격자.png (2026-12-23부터 기본)
            from historygram import grid
            for no, im in zip(keys, grid.split(args[0], len(keys))):
                stem = R.art_stem(no)
                dst = folder / f"{stem}.jpg"
                im.save(dst, quality=92)
                (folder / f"{stem}.png").unlink(missing_ok=True)
                print(dst, im.size)
            return
        if args and all("=" in a for a in args):        # 한 장만: ingest ep02 3.5=새그림.png
            pairs = [(yaml.safe_load(a.split("=", 1)[0]), a.split("=", 1)[1]) for a in args]
        elif len(args) == len(keys):                    # 전부: 스토리 장 순서 + 마지막 인물 공개
            pairs = list(zip(keys, args))
        else:
            sys.exit(f"사용: ingest epNN 이미지 {len(keys)}개 (장 순서 {keys}) 또는 ingest epNN 키=이미지")
        for no, src in pairs:
            stem = R.art_stem(no)
            dst = folder / f"{stem}.jpg"
            Image.open(src).convert("RGB").save(dst, quality=92)
            (folder / f"{stem}.png").unlink(missing_ok=True)
            print(dst)
        return

    if cmd == "shorts":
        from historygram import shorts
        saved = shorts.images(ep, folder, caption_of(ep))
        print(saved[0].parent / f"{folder.name}_shorts.zip")
        if len(rest) > 1 and rest[1] == "video":      # 영상은 요청할 때만: shorts epNN video [음악파일|분위기]
            arg = rest[2] if len(rest) > 2 else None
            if arg and Path(arg).exists():
                music, start = Path(arg), 0.0           # 곡을 직접 지정
            else:
                music, start = shorts.pick_music(ep, arg)  # episode.yml 의 mood(또는 '슬픔' 같은 분위기 이름)로 자동 선택
            print(f"배경음악: {music.name} ({start:g}초부터)")
            hold = {len(R.story_keys(ep)) + 2: 6.0} if ep.get("exam_quiz") else {}   # 문제 장은 6초
            print(shorts.build(folder, music=music, start=start, hold=hold))
            from historygram import credits
            if not credits._conf().get("dub_video", True):   # 2026-12-21부터 더빙 끔(typecast.yml dub_video)
                print("더빙 영상은 만들지 않음 (typecast.yml dub_video: false)")
                return
            try:                                         # 남자 음성 더빙 영상도 함께
                print(shorts.build_dub(folder, ep, music=music, start=start))
            except ImportError:
                print("더빙 건너뜀: pip install edge-tts 필요")
            except Exception as e:
                print(f"더빙 실패(기본 영상은 완성): {e}")
        return

    if cmd == "render":
        for w in check(ep):
            print(f"경고: {w}")
        saved = R.render_episode(ep, folder)
        z = R.pack(folder, caption_of(ep))
        for p in saved:
            print(p)
        print(folder / "out/preview.png")
        print(z if z else "삽화가 아직 없는 장이 있어 zip 은 만들지 않음 (*_layout.png = 배치 미리보기)")
        return

    sys.exit(f"알 수 없는 명령: {cmd}")


if __name__ == "__main__":
    main(sys.argv[1:])
