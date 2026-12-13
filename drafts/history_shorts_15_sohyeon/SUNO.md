# 소현세자 쇼츠: Suno 배경음악 프롬프트

영상 약 90초(더빙 포함), 가사 없는 연주곡. 눈 덮인 볼모 생활 → 북경에서 만난 새 세상 → 차가운 귀국 → 갑작스러운 죽음 → 실록의 섬뜩한 기록 → 무너진 가족과 질문.
궁중 미스터리라 무겁고 긴장감 있게, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~20초 | 볼모, 심양, 북경, 아담 샬 | 쓸쓸한 해금, 낮은 거문고, 겨울바람 |
| 20~35초 | 귀국, 인조의 냉대, 벼루 | 차갑고 무거운 현, 긴장 |
| 35~55초 | 병, 침, 죽음, 신하와 인조 | 느린 심장 박동 같은 북, 낮은 드론 |
| 55~72초 | 실록의 기록, 약사발 | 섬뜩한 고조, 날카로운 해금 |
| 72~90초 | 장례, 세자빈과 아들들, 질문 | 슬픈 대금 독주 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional dark cinematic mystery, Joseon royal court tragedy, haegeum, geomungo, low daegeum, slow heartbeat drum, cold winter wind, tense suspense drone, sorrowful, sparse arrangement for narration, 66 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror jump scare, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: cold wind, lonely haegeum, a prince taken north]

[Verse 1: distant lands, curious new world, soft geomungo]

[Verse 2: cold homecoming, heavy low strings, tension rises]

[Bridge: slow heartbeat drum, sudden silence, dark drone]

[Chorus: eerie revelation, sharp haegeum, suspense]

[Outro: sorrowful lone daegeum, unanswered question, fade out]
```

**Title**
```
The Prince Who Came Home
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
