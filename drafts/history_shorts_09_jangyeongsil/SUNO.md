# 장영실 쇼츠: Suno 배경음악 프롬프트

영상 약 85초(더빙 포함), 가사 없는 연주곡. 부서진 가마의 충격 → 관노 소년의 손재주 → 세종과 발명의 빛나는 시절 → 다시 부서진 가마, 의금부 → 사라진 이름, 별빛의 여운.
더빙 목소리 아래에 깔리므로 너무 바쁘지 않게, 낮은 음역 위주.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~8초 | 부서진 임금의 가마 | 낮은 북 한 번, 긴장된 해금 |
| 8~20초 | 관노 출신, 부모 | 잔잔한 가야금 |
| 20~42초 | 세종의 신임, 자격루, 발명품, 대호군 | 밝아지는 대금과 가야금, 째깍이는 리듬 |
| 42~62초 | 다시 부서진 가마, 의금부, 판결 | 어둡고 무거운 현, 북 |
| 62~85초 | 사라진 이름, 별 보는 두 사람, 질문 | 쓸쓸한 대금 독주 → 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, early Joseon court, gayageum, daegeum, haegeum, soft ticking clockwork percussion, wonder and invention, sudden fall, melancholic starry night ending, sparse arrangement for narration, 80 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: single low drum, tense haegeum, broken royal palanquin]

[Verse 1: gentle gayageum, humble boy with clever hands]

[Chorus: rising daegeum, ticking water clock, bright invention, the king's trust]

[Break: silence]

[Verse 2: dark low strings, arrest, heavy drum]

[Bridge: judgment, slow and somber]

[Outro: lonely daegeum under the stars, fade out]
```

**Title**
```
The Water Clock Falls Silent
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
