"""한 편을 만든다. 대본·장면 설정은 episodes.json, 실행: python bird_shorts/build.py 2
   python bird_shorts/build.py 2 episodes_cute.json : 귀여운 버전
   --draft : 더빙 없이 글자 수로 길이를 어림잡아 화면만 확인 (출력 work/epN_draft.mp4)
더빙: episodes 파일의 voice 가 "none" 이면 더빙 없이 자막만. 아니면 voice/epN_01.wav(여는 말) … epN_07.wav(닫는 말) → 타입캐스트(목소리는 episodes.json 의 voice)."""
import hashlib, json, os, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parent
RAW, WORK, OUT, VOICE = R / "raw", R / "work", R / "output", R / "voice"
W, H, FPS, SR = 1080, 1920, 30, 48000
SAFE_L, SAFE_R, SAFE_B = 60, int(W * .85), int(H * .8)      # 오른쪽 15%, 아래 20% 비움
CALL, LEAD, TAIL, GAP = 3.0, 0.25, 0.35, 0.35               # 초: 울음, 내레이션 앞뒤, 문장 사이
DUCK = 10 ** (-20 / 20)                                     # 내레이션 중 현장음

def run(*a, **k): return subprocess.run([str(x) for x in a], check=True, capture_output=True, **k).stdout
CUTE = False    # 대본 파일에 "style": "cute" 가 있으면 둥근 글씨와 파스텔 이름표를 쓴다
def font(n, s): return ImageFont.truetype(str(R / "fonts" / ("Jua_400Regular.ttf" if CUTE else f"NotoSansKR_{n}.ttf")), s)
def sentences(t): return [s.strip() for s in re.findall(r"[^.?!]+[.?!]*", t) if s.strip()]

def load(p, ss=0.0, t=None):
    a = ["ffmpeg", "-v", "error", "-ss", ss, "-i", p] + (["-t", t] if t else [])
    return np.frombuffer(run(*a, "-map", "0:a:0", "-ac", 2, "-ar", SR, "-f", "f32le", "-"), np.float32).reshape(-1, 2).copy()

def level(x, db):    # 들리는 구간 기준 크기 맞추기
    f = np.sqrt((x[:len(x) // 2400 * 2400].reshape(-1, 2400 * 2) ** 2).mean(1)) if len(x) > 2400 else np.array([0])
    r = np.sqrt((f[f >= np.percentile(f, 60)] ** 2).mean())
    return x * (10 ** (db / 20) / max(r, 1e-6))

def trim(x):
    i = np.flatnonzero(np.abs(x).max(1) > .004)
    return x[max(0, i[0] - 1000): i[-1] + 2500] if len(i) else x

def fade(x, n=3600):
    n = min(n, len(x) // 2); g = np.linspace(0, 1, n)[:, None]; x[:n] *= g; x[-n:] *= g[::-1]; return x

def tts(text, v, prev, nxt):
    body = {"voice_id": v["id"], "text": text, "model": v["model"], "language": "kor", "seed": 7,
            "prompt": {"emotion_type": "preset", "emotion_preset": v.get("emotion", "normal"), "emotion_intensity": 1.0},
            "output": {"audio_format": "wav", "audio_tempo": v.get("tempo", 1.0), "audio_pitch": v.get("pitch", 0)}}
    js = json.dumps(body, ensure_ascii=False, sort_keys=True)
    p = WORK / "tts" / (hashlib.sha1(js.encode()).hexdigest()[:16] + ".wav")
    if not p.exists():      # 같은 문장은 다시 결제하지 않는다
        p.parent.mkdir(parents=True, exist_ok=True)
        q = urllib.request.Request("https://api.typecast.ai/v1/text-to-speech", js.encode(),
            {"Content-Type": "application/json", "X-API-KEY": os.environ.get("TYPECAST_API_KEY", "injected-by-proxy")})
        p.write_bytes(urllib.request.urlopen(q, timeout=90).read())
    return p

def narrate(ep, i, text, voice, draft):
    """(소리, [(문장, 시작, 끝)])"""
    ss = sentences(text)
    if voice == "none":     # 더빙 없음: 읽는 시간만큼 자막만 보여 준다
        cues, t = [], 0.0
        for s in ss: d = max(1.3, .6 + len(s) * .1); cues.append((s, t, t + d)); t += d
        return np.zeros((round(t * SR), 2), np.float32), cues
    rec = VOICE / f"ep{ep}_{i:02d}.wav"
    if rec.exists() and not draft:
        x = trim(load(rec)); tot = sum(map(len, ss)); t = 0; cues = []
        for s in ss:
            d = len(x) / SR * len(s) / tot; cues.append((s, t, t + d)); t += d
        return level(x, -20), cues
    parts, cues, t = [], [], 0
    for k, s in enumerate(ss):
        x = np.zeros((int(SR * (len(s) * .155 + .3)), 2), np.float32) if draft else level(trim(load(tts(s, voice, "", ""))), -20)
        parts.append(x); cues.append((s, t, t + len(x) / SR)); t += len(x) / SR
        if k < len(ss) - 1: parts.append(np.zeros((int(SR * GAP), 2), np.float32)); t += GAP
    return np.concatenate(parts), cues

def wrap2(d, s, f, w):
    """자막을 최대 2줄짜리 묶음으로 나눈다."""
    lines, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if cur and d.textlength(t, font=f) > w: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur)
    if len(lines) == 2:     # 두 줄이면 길이를 고르게
        ws = s.split(); lines = list(min(((" ".join(ws[:i]), " ".join(ws[i:])) for i in range(1, len(ws))),
                                key=lambda p: max(d.textlength(q, font=f) for q in p)))
    return [lines[i:i + 2] for i in range(0, len(lines), 2)]

def text_png(p, items):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); cx = (SAFE_L + SAFE_R) / 2
    for txt, f, y, stroke, anchor, x in items:
        d.text((cx if x is None else x, y), txt, font=f, fill="white", stroke_width=stroke, stroke_fill="#5B3A29" if CUTE else "black", anchor=anchor)
    im.save(p)

def tag_png(p, ko, en):
    """귀여운 버전 이름표"""
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); cx = (SAFE_L + SAFE_R) / 2; fs = 104
    while d.textlength(ko, font=font("", fs)) > SAFE_R - SAFE_L - 110: fs -= 4
    f, g = font("", fs), font("", 42); hw = max(d.textlength(ko, font=f), d.textlength(en, font=g)) / 2 + 50
    for o, c in ((10, "#5B3A29"), (0, "#FFE38A")): d.rounded_rectangle((cx - hw, 270 + o, cx + hw, 480 + o), 70, fill=c, outline="#5B3A29", width=7)
    d.text((cx, 385), ko, font=f, fill="#5B3A29", anchor="ms"); d.text((cx, 445), en, font=g, fill="#B5562F", anchor="ms"); im.save(p)

def visual(v, dur, p):
    """한 장면을 1080x1920 로. v: file, start, cx(크롭 중심 0~1), cy, zoom, mode(crop|blur), still"""
    src, n = RAW / v["file"], round(dur * FPS); cx, cy, z = v.get("cx", .5), v.get("cy", .5), v.get("zoom", 1)
    if re.search(r"\.(jpe?g|png)$", v["file"], re.I):
        im = Image.open(src).convert("RGB"); w, h = im.size
        if v.get("mode") == "blur":
            from PIL import ImageFilter, ImageEnhance
            k = max(W / w, H / h); bg = im.resize((round(w * k), round(h * k))); l, t = (bg.width - W) // 2, (bg.height - H) // 2
            bg = ImageEnhance.Brightness(bg.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(40))).enhance(.55)
            base = bg.resize((W * 2, H * 2)); q = im.resize((W * 2, round(h * W * 2 / w)), Image.LANCZOS)
            base.paste(q, (0, (H * 2 - q.height) // 2)); im = base; w, h = im.size; cx = cy = .5; z = 1
        ch = min(h, w * H / W) / z; cw = ch * W / H; a, b = v.get("ken", [1.0, 1.1])
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", str(p)], stdin=subprocess.PIPE)
        for i in range(n):
            k = a + (b - a) * i / max(1, n - 1); qw, qh = cw / k, ch / k
            l = min(max(cx * w - qw / 2, 0), w - qw); t = min(max(cy * h - qh / 2, 0), h - qh)
            ff.stdin.write(im.transform((W, H), Image.EXTENT, (l, t, l + qw, t + qh), Image.BICUBIC).tobytes())
        ff.stdin.close(); assert ff.wait() == 0; return
    sub = f"[0:v]fps={FPS},"
    if v.get("mode") == "blur":
        fc = (f"{sub}split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.12[bg];"
              f"[b]crop=iw/{z}:ih:(iw-iw/{z})*{cx}:0,scale={W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,format=yuv420p")
    else:
        fc = (f"{sub}crop=min(iw\\,ih*9/16)/{z}:min(ih\\,iw*16/9)/{z}:max(0\\,min(iw-ow\\,iw*{cx}-ow/2)):max(0\\,min(ih-oh\\,ih*{cy}-oh/2)),"
              f"scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p")
    run("ffmpeg", "-v", "error", "-y", "-ss", v.get("start", 0), "-i", src, "-filter_complex", fc, "-an", "-frames:v", n,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", 14, p)
    got = int(run("ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p))
    if got < n: raise SystemExit(f"{v['file']}: {v.get('start', 0)}초부터 {dur:.1f}초가 필요한데 {got / FPS:.1f}초뿐입니다")

def srt_t(t): return f"{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"

def main(ep, draft, src="episodes.json"):
    global CUTE
    cfg = json.loads((R / src).read_text()); CUTE = cfg.get("style") == "cute"; tagn = "_cute" if CUTE else ""; E = cfg["episodes"][ep]; w = WORK / f"ep{ep}{tagn}"; w.mkdir(parents=True, exist_ok=True); OUT.mkdir(exist_ok=True)
    if not draft and not cfg["voice"] and not (VOICE / f"ep{ep}_01.wav").exists(): raise SystemExit("목소리를 정하지 않았습니다 (episodes.json 의 voice 또는 voice/ 녹음)")
    segs = [dict(text=E["open"], scene=E["open_scene"])] + [dict(text=b["text"], bird=b, scene=b["scene"]) for b in E["birds"]] + [dict(text=E["close"], scene=E["close_scene"])]
    f_sub, f_name, f_en, f_tag, f_call = font("800ExtraBold", 62), font("900Black", 108), font("700Bold", 44), font("700Bold", 32), font("700Bold", 44)
    dd = ImageDraw.Draw(Image.new("RGB", (8, 8))); vids, mix, srt, shots, t0 = [], [], [], [], 0.0; jobs, segj, pool = [], [], ThreadPoolExecutor(max(2, os.cpu_count() // 2))
    for i, s in enumerate(segs, 1):
        nar, cues = narrate(ep, i, s["text"], cfg["voice"], draft); b = s.get("bird"); sc = s["scene"]; call = sc.get("call")
        dn = round((LEAD + len(nar) / SR + TAIL) * FPS) / FPS; dc = call.get("dur", CALL) if call else 0.0; D = dn + dc
        n = round(D * SR); a = np.zeros((n, 2), np.float32); bed = sc.get("bed") or call     # 소리
        if bed:
            x = level(load(RAW / bed["file"], bed["start"], dn), bed.get("db", -18)); x = np.resize(x, (round(dn * SR), 2)) if len(x) else x
            a[:len(x)] += fade(x.copy()) * (.5 if cfg["voice"] == "none" else DUCK)
        st = int(LEAD * SR); a[st:st + len(nar)] += nar
        if call:
            x = level(load(RAW / call["file"], call["start"], dc), call.get("db", -17)); k = round(dn * SR); x = fade(x[:n - k]); a[k:k + len(x)] += x
        mix.append(a)
        parts, sh = [], sc["narr"]; tot = sum(v.get("w", 1) for v in sh); left = dn      # 화면
        for j, v in enumerate(sh):
            d = left if j == len(sh) - 1 else round(dn * v.get("w", 1) / tot * FPS) / FPS; left -= d
            p = w / f"{i}_n{j}.mp4"; jobs.append(pool.submit(visual, v, d, p)); parts.append((p, jobs[-1]))
        if call: p = w / f"{i}_c.mp4"; jobs.append(pool.submit(visual, sc["show"], dc, p)); parts.append((p, jobs[-1]))
        ov = []
        for s1, c0, c1 in cues:
            gs = wrap2(dd, s1, f_sub, SAFE_R - SAFE_L - 20); tot = sum(len("".join(g)) for g in gs); c = c0 + LEAD
            for g in gs:
                e = c + (c1 - c0) * len("".join(g)) / tot; p = w / f"{i}_s{len(ov)}.png"
                text_png(p, [(l, f_sub, SAFE_B - 40 - 84 * (len(g) - 1 - q), 7, "ms", None) for q, l in enumerate(g)])
                ov.append((p, c, e)); srt.append((t0 + c, t0 + e, "\n".join(g))); c = e
        if b:
            p = w / f"{i}_name.png"; fs = 108
            if CUTE: tag_png(p, b["ko"], b["en"]); ov.append((p, 0.1, min(dn, 3.2)))
            while dd.textlength(b["ko"], font=font("900Black", fs)) > SAFE_R - SAFE_L - 20: fs -= 4
            if not CUTE: text_png(p, [(b["ko"], font("900Black", fs), 380, 10, "ms", None), (b["en"], f_en, 450, 5, "ms", None)]); ov.append((p, 0.1, min(dn, 3.2)))
        if b and call:
            p = w / f"{i}_call.png"; lab = f"({sc.get('label', b['sound'])})"; text_png(p, [(lab, f_call, SAFE_B - 40, 5, "ms", None)]); ov.append((p, dn, D))
            srt.append((t0 + dn, t0 + D, lab))
        for lo, hi, on in ((0, dn, sc.get("tag_narr")), (dn, D, sc.get("tag_call"))):
            if on and hi > lo: p = w / f"{i}_tag{int(lo > 0)}.png"; text_png(p, [("자료 화면", f_tag, 210, 4, "ls", SAFE_L)]); ov.append((p, lo, hi))
        lst = w / f"{i}.txt"; lst.write_text("".join(f"file '{p}'\n" for p, _ in parts)); seg = w / f"{i}.mp4"
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", lst]; fc, last = "", "0:v"
        for q, (p, x0, x1) in enumerate(ov, 1):
            cmd += ["-i", p]; fc += f"[{last}][{q}:v]overlay=y={'8*sin(6.28*t)' if CUTE and p.name.endswith('_name.png') else 0}:enable='gte(t,{x0:.3f})*lt(t,{x1:.3f})'[o{q}];"; last = f"o{q}"
        cmd += ["-filter_complex", fc + f"[{last}]format=yuv420p[v]", "-map", "[v]", "-r", FPS, "-c:v", "libx264", "-preset", "fast", "-crf", 18, seg]; segj.append((cmd, parts))
        vids.append(seg); shots.append((t0 + dn * .35, t0 + dn + dc * .5)) if b else None
        print(f"{i} {b['ko'] if b else ''} 내레이션 {dn:.1f} 울음 {dc:.1f} 시작 {t0:.1f}", flush=True); t0 += D
    for j in jobs: j.result()
    for j in [pool.submit(run, *c) for c, _ in segj]: j.result()
    x = np.concatenate(mix); wav = w / "mix.wav"; run("ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", SR, "-ac", 2, "-i", "-", "-c:a", "pcm_f32le", wav, input=x.tobytes())
    (w / "all.txt").write_text("".join(f"file '{p}'\n" for p in vids)); out = (WORK / f"ep{ep}{tagn}_draft.mp4") if draft else OUT / f"ep{ep}{tagn}.mp4"
    lim = "alimiter=limit=0.63:level=false:attack=3:release=80,"     # 울음 봉우리를 눌러 -14 LUFS 를 맞출 여유를 만든다
    def measure(f, af): return json.loads(re.search(r"\{[^{}]+\}\s*$", subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", af + "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr)[0])
    g = 0.0
    for _ in range(4): g += -14 - float(measure(wav, f"volume={g}dB,{lim}")["input_i"])
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", w / "all.txt", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", f"volume={g}dB,{lim}aresample={SR}", "-c:a", "aac", "-b:a", "192k", "-ar", SR, "-movflags", "+faststart", out)
    m = measure(out, "")
    (w / "draft.srt" if draft else OUT / f"ep{ep}{tagn}.srt").write_text("".join(f"{i}\n{srt_t(a)} --> {srt_t(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(srt, 1)))
    shot = [q for pr in shots for q in pr]
    for i, t in enumerate(shot): run("ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", out, "-frames:v", 1, "-vf", "scale=432:-2", w / f"shot{i:02d}.jpg")
    ims = [Image.open(w / f"shot{i:02d}.jpg") for i in range(len(shot))]; sheet = Image.new("RGB", (432 * 5, 768 * 2))
    for i, im in enumerate(ims): sheet.paste(im, (432 * (i // 2), 768 * (i % 2)))
    sheet.save(w / "sheet.jpg", quality=88)
    print(out, f"{t0:.2f}초", "60초 미만" if t0 < 60 else "!! 60초 초과", "음량", m["input_i"], "LUFS 최대", m["input_tp"], "dBTP")

if __name__ == "__main__": main(sys.argv[1], "--draft" in sys.argv, next((a for a in sys.argv if a.endswith(".json")), "episodes.json"))
