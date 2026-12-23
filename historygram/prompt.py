"""GPT 이미지 프롬프트(한 번에 복붙) 만들기."""
from __future__ import annotations

STYLE = """[4장 모두 공통]
- 한국 역사 웹툰풍 일러스트. 실사와 웹툰의 중간 정도로 자연스럽게 묘사한 인물. 손으로 그린 듯한 선화와 차분하고 자연스러운 채색, 은은한 종이 질감.
- {era} 배경과 복식 고증.
- 4장 모두 같은 화풍, 같은 색감, 같은 주인공({hero})으로 일관되게 그릴 것.
- 2~4번째 그림에서는 주인공의 얼굴과 옆얼굴을 절대 보이지 않게(뒷모습·손·실루엣만). 마지막 그림에서만 정면 얼굴 공개.
- 지나치게 매끈한 AI 질감, 과한 광택, 과장된 표정, 시대에 맞지 않는 복식, 중국·일본풍 복식 금지.
- 그림 안에 글자·한자·로고·서명·워터마크를 넣지 말 것.
- 나중에 글자를 올릴 자리를 비워 둘 것(각 장에 적힌 위치). 중요한 요소는 위아래 가장자리에 두지 않는다."""

SPACE = {"bottom": "화면 아래 1/3은 어둡고 단순하게 비워 둔다.",
         "top": "화면 위 1/3은 하늘이나 지붕처럼 단순하게 비워 둔다."}


GRID_HEAD = """역사 인스타그램 캐러셀에 쓸 삽화 {n}장을 이미지 1장 안에 격자로 그려줘.
- 세로 1024×1536 이미지 한 장을 가로 2칸 × 세로 3칸, 똑같은 크기의 정사각형 칸 {n}개로 나눈다.
- 칸 순서: 맨 윗줄 왼쪽이 1번, 오른쪽이 2번, 가운뎃줄 왼쪽이 3번, 오른쪽이 4번, 아랫줄 왼쪽이 5번, 오른쪽이 6번.
- 칸과 칸 사이는 얇은 흰 줄로만 나누고, 칸 안의 그림은 칸 끝까지 꽉 채운다. 칸 번호·말풍선·제목은 넣지 않는다.
- 각 칸은 나중에 따로 잘라 세로 카드(4:5) 한 장으로 쓰므로, 중요한 인물과 사물은 칸 가운데에 두고 칸 좌우 가장자리 1/6에는 두지 않는다."""


def build(ep: dict, each: bool = False) -> str:
    from .render import story_keys
    img = ep["images"]
    keys = [*story_keys(ep), 5]
    n = len(keys)
    order = " → ".join(f"{i}번" for i in range(1, n + 1))
    head = (f"역사 인스타그램 캐러셀에 쓸 삽화 {n}장을 차례로 만들어줘. 각 장은 별도의 이미지 1장씩, "
            f"세로 1024×1536으로 생성해줘. 한 장 만들 때마다 멈추지 말고 {order} 순서로 이어서 만들어줘.")
    if not each:
        head = GRID_HEAD.format(n=n)
    body = [head, "", STYLE.format(era=img["era"], hero=img["hero"]).replace("4장 모두", f"{n}장 모두")
            .replace("2~4번째 그림", f"1~{n - 1}번째 그림"), ""]
    for i, no in enumerate(keys, 1):
        pos = ep["slides"][no].get("pos", "top" if no == 4 else "bottom")
        scene = img["scenes"][no].strip()
        if no == 5:
            scene += " 인물은 화면 가운데 위쪽에 두고, 화면 아래 1/3은 단순하게 비워 둔다."
            if not each:
                scene += " 머리(갓·사모) 위에 칸 높이의 1/10쯤 여백을 남긴다."
        else:
            scene += " " + SPACE[pos]
        body.append(f"[{i}번 {'그림' if each else '칸'}] {scene}")
        body.append("")
    text = "\n".join(body).strip() + "\n"
    if not each:
        text = (text.replace("[6장 모두 공통]", "[6칸 모두 공통]").replace("6장 모두 같은", "6칸 모두 같은")
                .replace("번째 그림에서는", "번째 칸에서는").replace("마지막 그림에서만", "마지막 칸에서만")
                .replace("화면 아래 1/3", "칸 아래 1/3").replace("화면 위 1/3", "칸 위 1/3")
                .replace("화면 가운데 위쪽", "칸 가운데 위쪽").replace("각 장에 적힌", "각 칸에 적힌").replace("화면 위쪽은", "칸 위쪽은"))
    return text
