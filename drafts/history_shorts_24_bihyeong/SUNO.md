# 비형랑 쇼츠: Suno 배경음악 프롬프트

영상 약 120초(더빙 포함), 가사 없는 연주곡. 복숭아꽃 마을의 고운 여인 → 왕 앞에서의 거절(긴장) → 왕의 폐위와 죽음(쓸쓸) → 죽은 왕의 방문과 오색구름(신비) → 귀신들과 노는 밤, 하룻밤 다리(장난스럽고 신비하게) → 여우로 변한 길달(짧은 긴장) → 기록을 따지는 차분한 여운.
신라 설화의 신비로운 밤 분위기, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~25초 | 도화녀, 왕 앞의 거절 | 맑은 가야금, 단호한 거문고 한 줄 |
| 25~45초 | 왕의 폐위, 죽은 왕의 방문, 오색구름 | 낮은 대금, 신비로운 종소리 같은 울림 |
| 45~85초 | 비형, 귀신들의 밤, 하룻밤 다리, 길달 | 장난스럽게 통통 튀는 장구와 가야금, 신비로운 해금 |
| 85~95초 | 여우로 변한 길달 | 짧은 긴장, 빠른 북 |
| 95~120초 | 『삼국사기』, 김춘추, 질문 | 차분한 대금, 쓸쓸한 여운, 페이드아웃 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional mystical folktale, Silla kingdom, moonlit night, playful goblin spirits, gayageum, haegeum, daegeum, janggu, geomungo, temple bell resonance, peach blossom village, ghost king visit, mischievous yet mysterious, brief tense drums, calm melancholic ending, sparse arrangement for narration, 80 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, horror jump scare, Japanese shakuhachi, Chinese erhu pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: clear gayageum, peach blossoms in a Silla village]

[Verse 1: firm geomungo, a woman refuses the king]

[Pre-Chorus: low daegeum and distant bell, the dead king returns, five-colored clouds]

[Chorus: playful janggu and gayageum, goblin spirits dance by the river, a bridge in one night]

[Bridge: brief tense drums, a fox runs into the dark]

[Outro: lonely daegeum, old records, quiet dawn, fade out]
```

**Title**
```
The Bridge of Spirits
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
