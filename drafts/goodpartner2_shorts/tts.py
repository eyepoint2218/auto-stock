"""script.txt -> lines/NN.wav (Typecast POST /v1/text-to-speech, ssfm-v31).
API 키는 코드에 두지 않는다: TYPECAST_API_KEY 가 있으면 쓰고, 없으면 프록시가 X-API-KEY 를 넣는다."""
import json, os, sys, time, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import load_script, HERE

VOICES = {"민수": "tc_68d4b115f0486108a7eefb37",  # 강일
          "지연": "tc_69f2e455ea79fd197aa0476f"}  # 서현 (이전: 희수 tc_6afe5f98176d7a1ba4cde0d0)
TEMPO = {"민수": 1.05, "지연": 1.1}
EMOTION = {1: "happy", 13: "happy", 10: "sad"}  # 나머지 normal
KEY = os.environ.get("TYPECAST_API_KEY", "proxy-injected")

os.makedirs(os.path.join(HERE, "lines"), exist_ok=True)
ONLY = sys.argv[1:]  # 예: python3 tts.py 지연  -> 해당 화자만 다시 생성
LOG = os.path.join(HERE, "lines/tts_log.json")
log = [x for x in (json.load(open(LOG)) if os.path.exists(LOG) else []) if ONLY]
SMART = True  # 앞뒤 대사 문맥으로 감정 추론 (False 면 EMOTION 프리셋)
SCRIPT = load_script()
for i, t in enumerate(SCRIPT):
    if ONLY and t["speaker"] not in ONLY:
        continue
    log = [x for x in log if x["no"] != t["no"]]
    body = {"model": "ssfm-v31", "voice_id": VOICES[t["speaker"]], "text": t["text"], "language": "kor",
            "prompt": ({"emotion_type": "smart",
                        "previous_text": " ".join(x["text"] for x in SCRIPT[max(0, i - 2):i]),
                        "next_text": " ".join(x["text"] for x in SCRIPT[i + 1:i + 3])} if SMART else
                       {"emotion_type": "preset", "emotion_preset": EMOTION.get(t["no"], "normal"), "emotion_intensity": 1.0}),
            "output": {"audio_tempo": TEMPO[t["speaker"]], "audio_format": "wav"}}
    body["prompt"] = {k: v for k, v in body["prompt"].items() if v != ""}  # 첫·끝 대사는 문맥 한쪽 생략
    out = os.path.join(HERE, f"lines/{t['no']:02d}.wav")
    for attempt in range(4):
        req = urllib.request.Request("https://api.typecast.ai/v1/text-to-speech", data=json.dumps(body).encode(),
                                     headers={"X-API-KEY": KEY, "Content-Type": "application/json",
                                              "User-Agent": "screendaily-shorts/1 typecast-integration/1 (source=api-docs)"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                open(out, "wb").write(r.read())
            log.append({"no": t["no"], "status": 200, "attempts": attempt + 1, **{k: body[k] for k in ("model",)}, "voice_id": body["voice_id"],
                        "emotion": body["prompt"].get("emotion_preset", "smart"), "tempo": body["output"]["audio_tempo"]})
            print(t["no"], "ok", os.path.getsize(out))
            break
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            print(t["no"], "HTTP", e.code, msg)
            if e.code not in (429, 500, 502, 503, 504):
                raise SystemExit(1)
            time.sleep(2 ** attempt * 2)
    else:
        raise SystemExit(f"{t['no']} failed")
json.dump(sorted(log, key=lambda x: x["no"]), open(LOG, "w"), ensure_ascii=False, indent=1)
