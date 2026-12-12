"""타입캐스트 크레딧 계산과 사용 기록. 추가금이 나가지 않게 더빙 전마다 알린다.

python -m historygram credits          이번 달 사용량·남은 크레딧
python -m historygram credits epNN     이 회차 더빙에 들 크레딧 + 남은 크레딧 미리보기
"""
import datetime as dt
from pathlib import Path

import yaml

PKG = Path(__file__).resolve().parent
CONF = PKG / "typecast.yml"
LOG = PKG / "typecast_log.yml"


def cost(lines: list[str]) -> int:
    """크레딧(=글자 수). 공백·문장부호까지 세어 실제보다 넉넉하게 잡는다."""
    return sum(len(x) for x in lines)


def _conf() -> dict:
    return yaml.safe_load(CONF.read_text(encoding="utf-8")) or {}


def _log() -> list[dict]:
    return (yaml.safe_load(LOG.read_text(encoding="utf-8")) or []) if LOG.exists() else []


def period_start(today: dt.date | None = None) -> dt.date:
    today = today or dt.date.today()
    day = int(_conf().get("reset_day") or 1)
    start = today.replace(day=min(day, 28))
    if start > today:                                   # 지난달 결제일부터
        m = today.month - 1 or 12
        y = today.year - (today.month == 1)
        start = dt.date(y, m, min(day, 28))
    return start


def used() -> int:
    s = period_start()
    return sum(int(e["credits"]) for e in _log() if dt.date.fromisoformat(str(e["date"])) >= s)


API = "https://api.typecast.ai"


def http(method: str, path: str, **kw):
    """타입캐스트 API 호출. 키는 작업 환경의 네트워크 비밀값으로 프록시가 넣어 주므로 자리표시 값만 보낸다."""
    import os
    import requests
    verify = os.environ.get("REQUESTS_CA_BUNDLE") or ("/root/.ccr/ca-bundle.crt" if Path("/root/.ccr/ca-bundle.crt").exists() else True)
    key = os.environ.get("TYPECAST_API_KEY", "set-by-proxy")
    r = requests.request(method, API + path, headers={"X-API-KEY": key}, verify=verify, timeout=60, **kw)
    r.raise_for_status()
    return r


def live() -> tuple[str, int, int] | None:
    """타입캐스트 계정의 실제 (요금제, 월 크레딧, 사용 크레딧). 안 되면 None."""
    try:
        d = http("GET", "/v1/users/me/subscription").json()
        return d.get("plan", ""), int(d["credits"]["plan_credits"]), int(d["credits"]["used_credits"])
    except Exception:
        return None


def status(need: int = 0) -> tuple[str, bool]:
    """알림 문구와 진행 가능 여부. 타입캐스트 계정의 실제 잔량을 먼저 보고, 안 되면 기록으로 계산한다."""
    c = _conf()
    limit, safety = c.get("monthly_credits"), int(c.get("safety") or 0)
    u = used()
    head = f"[타입캐스트 크레딧] 이번 달({period_start():%m/%d}부터) 사용 {u:,}"
    lv = live()
    if lv:
        plan, limit, u = lv
        head = f"[타입캐스트 크레딧] {plan} 요금제(계정 실제값) 사용 {u:,}"
    if not limit:
        return head + f" · 이번 {need:,} 예정 · 월 한도 미입력(historygram/typecast.yml 의 monthly_credits 를 채워 주세요)", True
    left = int(limit) - u
    after = left - need
    ok = after >= safety
    msg = f"{head} / {int(limit):,} · 남음 {left:,} · 이번 {need:,} → 사용 후 {after:,}"
    if not ok:
        msg += f" · 중단: 여유분 {safety:,} 아래로 내려가 추가금 위험"
    elif after < safety + 3000:
        msg += " · 주의: 거의 다 썼어요"
    return msg, ok


def record(ep: int | str, need: int, note: str = "") -> None:
    log = _log()
    log.append({"date": dt.date.today().isoformat(), "ep": ep, "credits": need, "note": note})
    LOG.write_text(yaml.safe_dump(log, allow_unicode=True, sort_keys=False), encoding="utf-8")
