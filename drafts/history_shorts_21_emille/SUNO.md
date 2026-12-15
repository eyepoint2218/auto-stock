# 에밀레종 쇼츠: Suno 배경음악 프롬프트

영상 약 100~120초(더빙 포함), 가사 없는 연주곡. 거대한 종의 장엄함 → 슬프고 으스스한 전설(가난한 어머니와 아이) → 명문과 과학 분석이 밝히는 다른 이야기(차분한 탐구) → 백성의 울음이라는 여운.
깊은 종소리 울림이 곡 전체를 감싸되, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~10초 | 거대한 종 | 깊고 긴 종소리 울림, 낮은 현 |
| 10~40초 | 전설: 시주, 어머니, 꿈, 쇳물, 에밀레 | 애절한 해금, 서늘한 긴장 |
| 40~70초 | 명문: 경덕왕, 혜공왕, 완성 | 장엄하고 차분한 거문고와 대금 |
| 70~95초 | 성분 분석, 우물, 해석 | 잔잔한 탐구, 가벼운 북 |
| 95~120초 | 박물관, 질문 | 종소리 여운과 대금, 페이드아웃 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic documentary, Silla dynasty, giant bronze temple bell resonance, deep low hum, haegeum, daegeum, geomungo, soft buk drum, sorrowful mother and child legend, mysterious, solemn, contemplative, sparse arrangement for narration, 68 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror jump scare, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: deep bronze bell toll, long resonance]

[Verse 1: sorrowful haegeum, a poor mother and her child, cold tension]

[Chorus: solemn geomungo and daegeum, a king's bell for his father]

[Verse 2: calm investigation, light drum, quiet strings]

[Outro: final bell toll fading, gentle daegeum, fade out]
```

**Title**
```
The Bell That Cries Emille
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
