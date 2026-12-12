# 연오랑·세오녀 쇼츠: Suno 배경음악 프롬프트

영상 약 85초(더빙 포함), 가사 없는 연주곡. 잔잔한 동해 바닷가 → 바위에 실려 가는 신비 → 다시 만남 → 해와 달이 빛을 잃은 어둠 → 비단 제사로 빛이 돌아옴 → 해 뜨는 바다의 여운.
더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~10초 | 동해 바닷가 부부 | 파도 소리 같은 가야금, 맑은 대금 |
| 10~35초 | 바위에 실려 감, 왕이 됨, 세오도 건너감, 다시 만남 | 신비로운 현, 물결 같은 리듬 |
| 35~50초 | 해와 달이 빛을 잃음, 일관, 사신 | 낮고 어두운 해금, 느린 북 |
| 50~65초 | 연오의 거절, 비단, 제사, 빛이 돌아옴 | 점점 밝아지는 합주 |
| 65~85초 | 영일, 일연의 덧붙임, 질문 | 고요한 대금 독주 → 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean ancient folk legend, Silla seaside, gayageum, daegeum, haegeum, gentle ocean waves, mystical drifting, eclipse darkness then radiant sunrise, sparse arrangement for narration, 78 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, Japanese koto, shamisen, happy pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: calm sea, gentle gayageum, morning light]

[Verse 1: the rock drifts away, mystical strings, rolling waves]

[Chorus: reunion across the sea, warm daegeum]

[Break: the sun and moon go dark, low haegeum, slow drum]

[Verse 2: envoy over a grey sea, waiting]

[Bridge: silk offering, light returns, rising ensemble]

[Outro: sunrise over the bay, lonely daegeum, fade out]
```

**Title**
```
The Rock That Crossed the Sea
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
