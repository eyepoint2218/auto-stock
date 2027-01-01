"""공용 파일 페이지에서 작가·라이선스·설명·원본 주소를 읽는다. 사용: python filepage.py 저장폴더 "File:..." ..."""
import html, json, re, sys
from pathlib import Path
import survey_pages as sp

def clean(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<(style|script).*?</\1>|<[^>]+>", " ", s or "", flags=re.S))).strip()

def read(title):
    t = sp.page(title)
    t = t.replace("&#95;", "_")
    body = clean(t[t.find('id="mw-imagepage-content"') + 26:]).split("File history")[0]
    def row(a, *ends):   # 설명 표는 '이름 값 이름 값' 순서라 이름 사이를 잘라 읽는다
        m = re.search(rf"(?:^| ){a} (.*?)(?= (?:{'|'.join(ends)}) |$)", body)
        return m[1][:500] if m else ""
    K = ("Date", "Source", "Author", "Permission", "Other versions", "Licensing", "Camera location", "Location")
    orig = re.search(r'class="fullMedia".*?href="([^"]+)"', t, re.S)
    meta = re.search(r'class="fileInfo"[^>]*>(.*?)</span>', t, re.S)
    return dict(title=title, url=html.unescape(orig[1]).split("?utm")[0] if orig else None, info=clean(meta[1]) if meta else None,
        lic=sorted({clean(x) for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)</span>', t, re.S)}),
        licurl=sorted({clean(x) for x in re.findall(r'class="licensetpl_link"[^>]*>(.*?)</span>', t, re.S)}),
        author=row("Author", *K), source=row("Source", *K), desc=row("Description", *K), date=row("Date", *K),
        warn=[w for w in ("nominated for deletion", "needs to be reviewed", "has been reviewed", "was reviewed", "No permission") if w in t])

if __name__ == "__main__":
    sp.out = Path(sys.argv[1])
    for f in sys.argv[2:]:
        print(json.dumps(read(f), ensure_ascii=False, indent=1))
