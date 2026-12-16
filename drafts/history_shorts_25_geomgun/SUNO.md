# 검군 쇼츠: Suno 배경음악 프롬프트

영상 약 120초(더빙 포함), 가사 없는 연주곡. 서리와 흉년(쓸쓸) → 곡식을 훔치는 밤(낮은 긴장) → 홀로 거절하는 검군(곧고 담담) → 독살 음모와 작별(무겁고 애틋) → 독이 든 술자리(조용한 긴장) → 『삼국사기』의 평가와 질문(차분한 여운).
슬프지만 과장하지 않는 담담한 비극, 더빙 목소리 아래에 깔리므로 성기게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~20초 | 서리, 흉년 | 쓸쓸한 대금, 낮은 거문고 |
| 20~45초 | 곡식 도둑질, 검군의 거절 | 낮은 북의 긴장, 곧은 해금 선율 |
| 45~80초 | 독살 음모, 근랑과의 작별과 문답 | 애틋한 가야금과 해금 |
| 80~95초 | 술자리, 독 | 조용히 조여 오는 북, 숨죽인 현 |
| 95~120초 | 『삼국사기』의 평가, 질문 | 차분한 대금 독주, 여운, 페이드아웃 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic drama, Silla kingdom, famine and frost, quiet integrity, solemn daegeum, haegeum, gayageum, low geomungo, soft buk drum, restrained tragedy, tense hushed banquet, dignified farewell, calm reflective ending, sparse arrangement for narration, 70 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, horror, epic battle, Japanese shakuhachi, Chinese erhu pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: lonely daegeum, frost on dead fields]

[Verse 1: low drum, grain stolen in the night, one man refuses]

[Pre-Chorus: tender gayageum and haegeum, a farewell to his master]

[Chorus: dignified haegeum melody, he will not run]

[Bridge: hushed drums, a poisoned feast]

[Outro: solo daegeum, an old historian's judgment, fade out]
```

**Title**
```
Heavier Than Mount Tai
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a` 로 넣고 `post.yml` 의 `# bgm: bgm.m4a` 주석을 푼다. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
