# 역사그램 고려 특집 (시즌 1 「고려, 나라를 세우고 지키다」) 시리즈 바이블

모든 편이 이 문서를 따른다. 편마다 따로 올리고, 나중에 본편(B)만 이어 붙여 합본 한 편을 만든다.

## 1. 형식

| 항목 | 값 |
|---|---|
| 화면 | 16:9, 1920×1080, 30fps |
| 길이 | 편당 약 5분. A 편 오프닝 약 10초 + B 본편 약 4분 40초 + C 다음 편 예고 약 10초 |
| 소리 | 나레이션 한 목소리만 쓴다(인물 대사 없음) + 배경음악. 효과음은 쓰지 않는다 |
| 나레이션 | 타입캐스트 영환 `tc_62ce545863c8ddd5a1566299`, 모델 ssfm-v30, 속도 1.0. 기본 normal, 죽음·비극 장면은 tonedown |
| 자막 | 화면 하단 가운데, Pretendard Bold, 흰 글씨 + 반투명 검은 띠, 한 줄 20자 안팎, 최대 2줄 |
| 시리즈 표시 | 오른쪽 위에 늘 `역사그램 · 고려 특집` (편 오프닝 제목 화면에서는 뺌). 제목 화면은 `고려 특집 N편` |
| 유튜브 제목 | `[고려 특집 N편] 편 제목` 예: [고려 특집 1편] 왕을 버린 장수들 |
| 연도 표시 | 왼쪽 위, 장면 시점이 바뀔 때만. 예: `918년 · 태조 원년` |
| 그림 | 편당 GPT 6장(2×2 시트) = 24컷. 컷 하나에 나레이션 한두 문장 |
| 시댄스 | 선택 사항. 마음에 드는 영상이 나올 때만 쓴다(1편은 쓰지 않음). 쓸 때는 인물이 말하지 않음 |

## 2. 이어 붙이기 규칙

- B(본편)에는 인사, 구독 멘트, "이번 편/지난 편" 같은 말을 넣지 않는다.
- B의 마지막 문장은 다음 편 B의 첫 문장으로 바로 이어지게 쓴다.
- 요약과 제목은 A에만, 다음 편 예고는 C에만 넣는다. 음성·영상도 A·B·C를 따로 만든다.

## 3. 고증 규칙

- 사료에 있는 내용만 쓴다. 문장마다 근거를 `REVIEW.md` 에 적는다.
- 사료 속 말은 나레이터가 전한다. 예: "고려사는 적었습니다."
- 사료마다 다르거나 해석이 갈리는 것은 단정하지 않는다.
- 승자의 기록이라는 한계는 필요한 곳에서 밝힌다.
- 야사·드라마 설정(궁예 안대 등)은 쓰지 않는다.

## 4. 화풍 문구 (모든 GPT 프롬프트 맨 앞에 붙인다)

삽화체: 펜 선 + 수채, 역사 그래픽노블 느낌. 사진·실사 느낌은 쓰지 않는다. (2026-12-13 변경)
기준 그림: `style_ref/` 의 4장. GPT에서 그릴 때 1~2장을 **화풍 참고용**으로 함께 첨부한다(내용은 따라 하지 않음).

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo).
Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic:
fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture,
semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors
(sky blue, ochre, deep indigo, jade green, faded red), rich background detail.
Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes
and bokdu hats for officials, lamellar armor for soldiers).
Fill the whole frame with the scene: no dark gradient band, no border, no frame.
No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
```

## 5. 시트 형식 문구 (화풍 문구 다음에 붙인다)

```
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines.
Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel,
because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4.
Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels.
Characters do not speak: mouths closed or neutral, no shouting faces.
```

## 6. 인물 기준 (시즌 시작 때 1장 생성, 이후 매 시트에 첨부)

인물 기준 시트 프롬프트는 `ep01/prompts.md` 의 0번. 새 인물이 나오는 편에서 기준 시트를 한 장 더 만든다.

| 인물 | 고정 외모 |
|---|---|
| 궁예 | 50대 남성, 마른 얼굴, 왼쪽 눈은 오래된 흉터로 감겨 있음(안대 없음), 짙은 자주색 승복풍 긴 도포, 금빛 고깔형 관 |
| 왕건 | 40대 초반 남성, 단단한 체격, 짧게 다듬은 수염, 평소엔 짙은 남색 단령·복두, 거사 때는 검은 찰갑 |
| 부인 유씨 (신혜왕후) | 30대 여성, 단정한 올림머리, 연한 황토색 긴 저고리와 높은 허리 치마, 비단 숄 |
| 왕비 강씨 | 30대 여성, 붉은 비단 옷, 금 장신구, 꼿꼿한 자세 |
| 최응 | 20대 문관, 마른 체구, 녹색 단령·복두, 붓과 두루마리 |
| 네 장수 | 홍유·배현경·신숭겸·복지겸. 30~40대, 찰갑과 붉은 전포. 신숭겸이 가장 큰 체격 |
