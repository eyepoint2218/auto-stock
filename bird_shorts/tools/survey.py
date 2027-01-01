"""위키미디어 공용에서 30종의 영상·소리·사진을 찾아 JSON으로 저장한다. 사용: python survey.py out.json"""
import json, os, re, sys, time, html, urllib.error, urllib.parse, urllib.request
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "bird-media-research/1.0 (python; automated client)"}
BIRDS = [l.split("|") for l in """1|1|비명피하|Screaming Piha|Lipaugus vociferans
1|2|웃음물총새|Laughing Kookaburra|Dacelo novaeguineae
1|3|뿔스크리머|Horned Screamer|Anhima cornuta
1|4|카카포|Kakapo|Strigops habroptila
1|5|흰방울새|White Bellbird|Procnias albus
2|1|넓적부리황새|Shoebill|Balaeniceps rex
2|2|카푸친새|Capuchinbird|Perissocephalus tricolor
2|3|세줄방울새|Three-wattled Bellbird|Procnias tricarunculatus
2|4|아메리카알락해오라기|American Bittern|Botaurus lentiginosus
2|5|큰거문고새|Superb Lyrebird|Menura novaehollandiae
3|1|큰포투|Great Potoo|Nyctibius grandis
3|2|회색포투|Common Potoo|Nyctibius griseus
3|3|기름쏙독새|Oilbird|Steatornis caripensis
3|4|덤불돌물떼새|Bush Stone-curlew|Burhinus grallarius
3|5|커먼룬|Common Loon|Gavia immer
4|1|곤봉날개마나킨|Club-winged Manakin|Machaeropterus deliciosus
4|2|안나벌새|Anna's Hummingbird|Calypte anna
4|3|산쑥들꿩|Greater Sage-Grouse|Centrocercus urophasianus
4|4|큰군함조|Magnificent Frigatebird|Fregata magnificens
4|5|기드림극락조|King of Saxony Bird-of-paradise|Pteridophora alberti
5|1|호아친|Hoatzin|Opisthocomus hoazin
5|2|남부화식조|Southern Cassowary|Casuarius casuarius
5|3|에뮤|Emu|Dromaius novaehollandiae
5|4|북섬갈색키위|North Island Brown Kiwi|Apteryx mantelli
5|5|남부땅코뿔새|Southern Ground Hornbill|Bucorvus leadbeateri
6|1|몬테수마오로펜돌라|Montezuma Oropendola|Psarocolius montezuma
6|2|투이|Tui|Prosthemadera novaeseelandiae
6|3|동부채찍새|Eastern Whipbird|Psophodes olivaceus
6|4|음악가굴뚝새|Musician Wren|Cyphorhinus arada
6|5|북섬코카코|North Island Kokako|Callaeas wilsoni""".splitlines()]

def api(**p):
    p.update(format="json", formatversion=2)
    u = API + "?" + urllib.parse.urlencode(p)
    for k in range(12):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
            if d.get("error", {}).get("code") in ("cirrussearch-too-busy-error", "ratelimited", "maxlag"):
                err = RuntimeError(d["error"]["code"]); time.sleep(20); continue
            if "error" in d or "batchcomplete" not in d and "continue" not in d: raise RuntimeError(str(d)[:300])
            if d.get("warnings"): print("warn", str(d["warnings"])[:200], flush=True)
            time.sleep(4); return d
        except urllib.error.HTTPError as e:
            err = e; time.sleep(min(90, int(e.headers.get("Retry-After") or 10)) + 2)
    raise err

def txt(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def info(q):
    r = api(action="query", prop="imageinfo", iiprop="url|size|mime|extmetadata", **q)
    out = []
    for p in r.get("query", {}).get("pages", []):
        if "imageinfo" not in p: continue
        i = p["imageinfo"][0]; m = i.get("extmetadata", {}); g = lambda k: txt(m.get(k, {}).get("value"))
        out.append(dict(title=p["title"], mime=i["mime"], w=i.get("width"), h=i.get("height"), dur=i.get("duration"),
            url=i["url"], page=i["descriptionurl"], lic=g("LicenseShortName"), licurl=g("LicenseUrl"), author=g("Artist"),
            credit=g("Credit"), desc=g("ImageDescription"), date=g("DateTimeOriginal"), restr=g("Restrictions")))
    return out

def one(b):
    ep, n, ko, en, sci = b; f = {}
    gen = lambda s, l=50: info(dict(generator="search", gsrsearch=s, gsrnamespace=6, gsrlimit=l))
    for s in (f'filetype:video "{sci}"', f'filetype:audio "{sci}"', f'filetype:video "{en}"', f'filetype:audio "{en}"'):
        for x in gen(s): f[x["title"]] = x
    for x in gen(f'filetype:bitmap incategory:"{sci}"'): f.setdefault(x["title"], x)
    av = [x for x in f.values() if x["mime"].startswith(("video", "audio", "application/ogg"))]
    ph = [x for x in f.values() if x["mime"].startswith("image/jp") and min(x["w"], x["h"]) >= 1000]
    return dict(ep=ep, n=n, ko=ko, en=en, sci=sci, av=av, photos=ph)

if __name__ == "__main__":   # 요청 제한을 지키려고 한 번에 하나씩, 새마다 저장해 이어 받기
    out, t0 = sys.argv[1], time.time()
    r = json.load(open(out)) if os.path.exists(out) else []
    done = {b["sci"] for b in r}
    for b in BIRDS:
        if b[4] in done: continue
        r.append(one(b)); json.dump(r, open(out, "w"), ensure_ascii=False, indent=1)
        print(b[2], len(r[-1]['av']), round(time.time() - t0), flush=True)
