"""혜택알람 쇼츠를 유튜브에 자동 업로드 (YouTube Data API v3, 무료 할당량 안에서).

인스타 업로드가 끝난 게시물(published/*/shorts/*.mp4) 중 아직 유튜브에 안 올린 것을 올린다.
- 제목·설명·해시태그: 같은 폴더 youtube.txt ("제목:" 다음 줄, "설명:" 아래 전부)
- AI 합성 음성 표시(containsSyntheticMedia) 켬, 아동용 아님
- 올린 뒤 shorts/youtube.json 에 영상 주소 기록 (다시 올리지 않음)
- 최근 2일 안에 인스타에 올라간 게시물만 (예전 것을 한꺼번에 올리지 않게)
- 인스타 없이 쇼츠만 올리는 것은 youtube/<폴더>/ (tools/info_shorts.py, 더빙이 없어 AI 합성 표시 끔)

필요한 GitHub Secrets (없으면 아무것도 안 하고 끝남):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
선택 Variables: YT_PRIVACY (public | unlisted | private, 기본 public)
  ※ 구글 API 감사를 통과하기 전에는 유튜브가 자동으로 '비공개'로 잠근다. 감사 후에는 그대로 공개.

사용: python tools/youtube_upload.py [--dry-run]
"""
import json, os, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
KST = timezone(timedelta(hours=9))


def parse_txt(p: Path):
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    title, desc = "", []
    mode = None
    for ln in lines:
        s = ln.strip()
        if s == "제목:":
            mode = "t"; continue
        if s == "설명:":
            mode = "d"; continue
        if mode == "t" and s and not title:
            title = s
        elif mode == "d":
            desc.append(ln)
    desc = "\n".join(desc).strip()
    tags = [w[1:] for w in desc.split() if w.startswith("#") and w[1:].lower() != "shorts"]
    return title[:100], desc[:4900], tags[:15]


def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def upload(tok, mp4: Path, title, desc, tags, privacy, synthetic=True):
    meta = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "22",
                        "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
            "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": False,
                       "containsSyntheticMedia": synthetic}}
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos",
                      params={"uploadType": "resumable", "part": "snippet,status"},
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                               "X-Upload-Content-Type": "video/mp4",
                               "X-Upload-Content-Length": str(mp4.stat().st_size)},
                      data=json.dumps(meta), timeout=60)
    r.raise_for_status()
    r2 = requests.put(r.headers["Location"], data=mp4.read_bytes(),
                      headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"}, timeout=600)
    r2.raise_for_status()
    return r2.json()


def targets():
    now = datetime.now(KST)
    for d in sorted((ROOT / "published").iterdir()):
        sh = d / "shorts"
        if not sh.is_dir() or (sh / "youtube.json").exists() or not (sh / "youtube.txt").exists():
            continue
        res = d / "result.json"
        if not res.exists():
            continue
        try:
            post = yaml.safe_load((d / "post.yml").read_text(encoding="utf-8"))
            at = datetime.fromisoformat(json.loads(res.read_text())["published_at"])
        except Exception:
            continue
        if post.get("channel") != "deals" or now - at > timedelta(days=2):
            continue
        mp4s = sorted(sh.glob("*.mp4"))
        if mp4s:
            yield sh, mp4s[0]
    for d in sorted((ROOT / "youtube").glob("*/")):   # 쇼츠 단독
        mp4s = sorted(d.glob("*.mp4"))
        if mp4s and (d / "youtube.txt").exists() and not (d / "youtube.json").exists():
            yield d, mp4s[0]


def main():
    if "--check" in sys.argv:   # 키 3개로 토큰을 받을 수 있는지만 확인 (업로드 안 함)
        missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN") if not os.environ.get(k)]
        if missing:
            sys.exit(f"유튜브 연결: Secrets 없음 {missing}")
        r = requests.post("https://oauth2.googleapis.com/token", data={
            "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
            "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=30)
        if r.status_code != 200:
            sys.exit(f"유튜브 연결 실패: {r.status_code} {r.json().get('error')} {r.json().get('error_description', '')}")
        info = requests.get("https://oauth2.googleapis.com/tokeninfo", params={"access_token": r.json()["access_token"]}, timeout=30).json()
        print("유튜브 연결 성공, 권한:", info.get("scope"))
        return
    dry = "--dry-run" in sys.argv
    todo = list(targets())
    if not todo:
        print("유튜브: 올릴 쇼츠 없음"); return
    if not all(os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")):
        print("유튜브: Secrets(YT_CLIENT_ID·YT_CLIENT_SECRET·YT_REFRESH_TOKEN) 없음, 건너뜀"); return
    privacy = os.environ.get("YT_PRIVACY") or "public"
    tok = None if dry else token()
    for sh, mp4 in todo:
        title, desc, tags = parse_txt(sh / "youtube.txt")
        print(f"유튜브 업로드: {mp4.relative_to(ROOT)} / {title}")
        if dry:
            continue
        v = upload(tok, mp4, title, desc, tags, privacy, synthetic=sh.name == "shorts")
        info = {"video_id": v["id"], "url": f"https://youtube.com/shorts/{v['id']}",
                "privacy": v.get("status", {}).get("privacyStatus"),
                "uploaded_at": datetime.now(KST).isoformat(timespec="seconds"), "file": mp4.name}
        (sh / "youtube.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
        print(" →", info["url"], info["privacy"])


if __name__ == "__main__":
    main()
