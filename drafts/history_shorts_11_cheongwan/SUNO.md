# 김유신과 천관 쇼츠: Suno 배경음악 프롬프트

영상 약 85초(더빙 포함), 가사 없는 연주곡. 명장의 젊은 날 → 어머니의 눈물과 맹세 → 달밤, 말이 찾아간 옛길 → 칼을 든 순간 → 천관의 원망의 노래 → 남은 절터, 고려의 기록 → 질문.
더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 명장 김유신, 엄한 어머니 | 웅장하지만 절제된 북과 대금 |
| 15~25초 | 천관의 집, 어머니의 눈물, 맹세 | 가야금, 애틋한 해금 |
| 25~40초 | 달밤 술에 취해, 말이 옛길로 | 느리고 몽환적인 현 |
| 40~50초 | 천관의 눈물, 칼을 든 순간 | 갑자기 멈춤 → 큰 북 한 번 |
| 50~70초 | 원망의 노래, 절, 절터 | 슬픈 해금 독주 |
| 70~85초 | 삼국사기에 없다, 질문 | 고요한 대금, 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, Silla dynasty romance tragedy, daegeum, gayageum, haegeum, moonlit night, slow horse hoof rhythm, sudden silence and single drum hit, sorrowful lament, sparse arrangement for narration, 72 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: noble daegeum, young general on the hill]

[Verse 1: mother's tears, gentle gayageum, a vow]

[Verse 2: moonlit road, slow hoofbeats, dreamy strings]

[Break: silence, single heavy drum]

[Chorus: lament of the abandoned woman, sorrowful haegeum]

[Outro: ruins of the temple, quiet daegeum, fade out]
```

**Title**
```
The Horse That Knew the Way
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
