# 조신의 꿈 쇼츠: Suno 배경음악 프롬프트

영상 약 100초(더빙 포함), 가사 없는 연주곡. 젊은 승려의 첫사랑 → 꿈속 행복 → 가난과 슬픔 → 이별 → 새벽에 깨어남 → 돌미륵의 신비와 여운.
꿈결 같은 서정과 덧없음, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~20초 | 조신, 첫사랑, 관음 앞 기도, 잠 | 맑은 가야금, 풍경 소리, 그리움 |
| 20~35초 | 꿈속 재회와 40년 | 따뜻하고 몽환적인 대금 |
| 35~60초 | 가난, 큰아들, 딸, 이별 | 슬픈 해금, 느려지는 장구 |
| 60~80초 | 깨어남, 흰 머리, 돌미륵 | 정적 뒤 신비로운 종소리와 거문고 |
| 80~100초 | 정토사, 질문 | 고요한 대금 독주 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional dreamy Buddhist folk tale, Silla temple by the East Sea, gayageum, daegeum, haegeum, geomungo, temple bell, wind chimes, first love, fleeting dream, sorrow of poverty, awakening at dawn, sparse arrangement for narration, 68 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, chanting, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: wind chimes, clear gayageum, a young monk's longing]

[Verse 1: dreamy daegeum, love comes true, warm years pass]

[Verse 2: sorrowful haegeum, poverty and loss, slowing drum]

[Bridge: sudden silence, temple bell at dawn, waking up]

[Chorus: mystical geomungo, a stone Buddha in the earth]

[Outro: lone daegeum, quiet sunset over the sea, fade out]
```

**Title**
```
Forty Years in One Night
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
