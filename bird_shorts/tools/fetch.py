"""공용 원본 파일을 하나씩 받는다. 429면 서버가 말한 시간만큼 기다린다. 사용: python fetch.py 목록.tsv 저장폴더  (한 줄: 파일명<TAB>주소)"""
import sys, time, urllib.error, urllib.request
from pathlib import Path
from survey import UA
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for line in Path(sys.argv[1]).read_text().splitlines():
    name, url = line.split("\t"); p = out / name
    if p.exists(): continue
    for _ in range(6):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300).read()
            p.with_suffix(".part").write_bytes(d); p.with_suffix(".part").rename(p)
            print("받음", name, len(d), flush=True); time.sleep(10); break
        except urllib.error.HTTPError as e:
            w = int(e.headers.get("Retry-After") or 60) + 5; print(time.strftime("%H:%M:%S"), name, e.code, "대기", w, flush=True); time.sleep(w)
    else: print("실패", name, flush=True)
