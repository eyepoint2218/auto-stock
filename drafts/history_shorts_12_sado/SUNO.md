# 사도세자 쇼츠: Suno 배경음악 프롬프트

영상 약 85초(더빙 포함), 가사 없는 연주곡. 숨 막히는 한여름 궁궐 → 칼과 자결 명령 → 세손의 울음 → 닫힌 뒤주와 8일 → '사도' → 14년 뒤 지워지는 기록 → "과인은 사도세자의 아들이다" → 새벽의 질문.
더빙 목소리 아래에 깔리므로 너무 바쁘지 않게, 낮은 음역 위주.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~10초 | 휘령전, 영조와 세자 | 낮은 북, 긴장된 해금 |
| 10~25초 | 칼, 자결 명령, 엎드린 세자, 세손 | 날카로운 아쟁, 숨 막히는 정적 |
| 25~45초 | 폐서인, 뒤주, 8일, 죽음 | 아주 느리고 무거운 현, 심장 소리 같은 북 |
| 45~55초 | 사도라는 이름 | 슬픈 대금 |
| 55~75초 | 14년 뒤, 기록을 씻어 냄, 즉위, "사도세자의 아들" | 차갑고 고요한 가야금 → 단단해지는 북 |
| 75~85초 | 질문 | 대금 독주 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic tragedy, Joseon royal court, ajaeng, haegeum, daegeum, gayageum, slow heartbeat drum, oppressive summer heat, father and son, grief, quiet resolve, sparse arrangement for narration, 66 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: low drum, tense haegeum, scorching courtyard]

[Verse 1: the king's sword, sharp ajaeng, a child's cry]

[Break: silence, the lid closes]

[Verse 2: eight days, slow heartbeat drum, heavy strings]

[Chorus: mournful daegeum, a name of grief]

[Bridge: fourteen years later, cold gayageum, ink washed away]

[Outro: a new king's resolve, lone daegeum, fade out]
```

**Title**
```
Eight Days in the Rice Chest
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
