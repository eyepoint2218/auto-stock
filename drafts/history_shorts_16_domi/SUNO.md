# 도미 부인 쇼츠: Suno 배경음악 프롬프트

영상 약 100초(더빙 포함), 가사 없는 연주곡. 강가 부부의 평화 → 왕의 오만한 내기와 계략 → 지혜로 속이는 긴장 → 눈먼 남편과 이별 → 탈출과 기적의 빈 배 → 재회의 감동 → 역사의 반전.
설화 로맨스와 서스펜스가 섞인 곡, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 강가 부부, 왕의 부름 | 따뜻한 가야금, 잔잔한 물소리 |
| 15~45초 | 내기, 가짜 왕, 몸종 | 장난스럽고 긴장된 거문고 피치카토, 낮은 북 |
| 45~60초 | 왕의 분노, 도미의 눈, 강물 | 무겁고 슬픈 해금 |
| 60~80초 | 탈출, 통곡, 빈 배, 재회 | 고조되는 대금 선율, 감동 |
| 80~100초 | 고구려, 두 왕, 불타는 성 | 장엄한 북과 여운, 페이드아웃 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic folk tale, Baekje kingdom, gayageum, geomungo, haegeum, daegeum, gentle river water, tense clever suspense, sorrowful separation, emotional reunion, epic drums at the end, sparse arrangement for narration, 70 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: warm gayageum, peaceful riverside village]

[Verse 1: arrogant king, playful tense geomungo plucks]

[Verse 2: clever trick, low drum suspense]

[Bridge: sorrowful haegeum, blind husband drifting on the river]

[Chorus: escape at night, rising daegeum, miracle boat, reunion]

[Outro: epic drums, burning fortress, lone daegeum, fade out]
```

**Title**
```
The Wife Who Outwitted the King
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
