# 양녕대군 쇼츠: Suno 배경음악 프롬프트

영상 약 100초(더빙 포함), 가사 없는 연주곡. 호방한 세자의 자유 → 어리 사건과 아버지와의 충돌 → 폐세자와 세종 즉위 → 익살스러운 야사(미친 척, 효령 북가죽) → 형을 감싼 세종 → 진실을 묻는 여운.
궁중 드라마 긴장감과 야사 장면의 장난스러움이 섞인 곡, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 세자 책봉, 사냥 | 경쾌한 장구와 태평소 느낌의 피리, 자유로움 |
| 15~40초 | 어리, 대드는 글, 태종의 분노, 폐세자 | 무겁고 긴장된 거문고와 북 |
| 40~50초 | 세종 즉위 | 장엄한 현 |
| 50~75초 | 야사: 미친 척, 효령, 북가죽 | 장난스럽고 익살스러운 가야금 피치카토와 작은 북 |
| 75~100초 | 감싸는 세종, 풍류, 질문 | 따뜻하고 여운 있는 대금 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic court drama, Joseon royal family, gayageum, geomungo, piri, janggu, buk drum, rebellious prince, tense father and son conflict, playful folk tale humor, warm brotherly bond, sparse arrangement for narration, 80 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: lively janggu, free-spirited prince hunting]

[Verse 1: tense geomungo, the king's anger, heavy drum]

[Chorus: solemn strings, a new king rises]

[Verse 2: playful gayageum plucks, comic folk tale, a drum beaten all day]

[Bridge: warm daegeum, brothers' bond]

[Outro: gentle daegeum, sunset question, fade out]
```

**Title**
```
The Prince Who Gave Up the Throne
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
