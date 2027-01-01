"""공용 분류 페이지를 5초 간격으로 읽어 새별 영상·소리·사진 파일 이름을 모은다. 사용: python survey_pages.py 저장폴더"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from survey import BIRDS, UA
out = Path(sys.argv[1]); (out / "html").mkdir(parents=True, exist_ok=True)
MEDIA = re.compile(r"\.(webm|ogv|ogg|oga|opus|mp3|flac|wav|mpg)$", re.I)

def page(title):
    p = out / "html" / (re.sub(r"[^\w.()-]+", "_", title)[:150] + ".html")
    if p.exists(): return p.read_text()
    for _ in range(4):
        time.sleep(5)
        try:
            t = urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe=":(),!'"), headers=UA), timeout=30).read().decode()
            p.write_text(t); return t
        except urllib.error.HTTPError as e:
            if e.code == 404: p.write_text(""); return ""
            time.sleep(int(e.headers.get("Retry-After") or 20))
    raise SystemExit(f"중단: {title}")

def links(t, ns):
    return sorted({urllib.parse.unquote(x).replace("_", " ").replace("&#039;", "'").replace("&amp;", "&") for x in re.findall(rf'href="/wiki/({ns}:[^"#?]+)"', t)})

if __name__ == "__main__":
    res = {}
    for b in sorted(BIRDS, key=lambda b: (b[0] != "2", b)):
        sci, seen, files = b[4], set(), set()
        todo = [f"Category:{sci}"]
        while todo:
            c = todo.pop(0); seen.add(c); t = page(c)
            files |= set(links(t, "File"))
            todo += [x for x in links(t, "Category") if x not in seen and x not in todo and sci in x
                     and not re.search(r"museum|illustr|egg|skelet|stamp|specimen|map|taxid|by country|captive|zoo", x, re.I)][:6 - len(seen) - len(todo)]
        res[sci] = dict(ep=b[0], n=b[1], ko=b[2], cats=sorted(seen), media=[f for f in sorted(files) if MEDIA.search(f)],
                        photos=[f for f in sorted(files) if re.search(r"\.jpe?g$", f, re.I)])
        (out / "files.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(b[0], b[2], "분류", len(seen), "영상·소리", len(res[sci]["media"]), "사진", len(res[sci]["photos"]), flush=True)
    for c in ["Category:Videos of Aves", "Category:Videos of birds", "Category:Audio files of Aves"]:
        res[c] = links(page(c), "File") + links(page(c), "Category")
    (out / "files.json").write_text(json.dumps(res, ensure_ascii=False, indent=1)); print("끝")
