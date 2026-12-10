# 선덕여왕 지기삼사 쇼츠: Suno 배경음악 프롬프트

영상 약 80초, 가사 없는 연주곡. 수수께끼 세 개를 차례로 푸는 구성이라 "신비 → 풀이" 를 세 번 반복하고 마지막은 여운.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 처음 | 신라 첫 여왕, 세 번 맞혔다 | 신비롭고 장엄한 시작 |
| 첫 번째 | 당 태종의 모란 그림, 향기 없는 꽃, 나비가 없다 | 우아하고 궁금한, 가벼운 반전 |
| 두 번째 | 겨울 연못 개구리, 여근곡 매복, 신라군 돌격 | 긴장 → 북소리 빠르게 → 승리 |
| 세 번째 | 죽을 날 예언, 장례, 사천왕사와 도리천 | 엄숙하고 경건하게 → 천상의 밝음 |
| 끝 | 실제 모란은 향기가 있다, 진실은? | 멈칫 → 아련한 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, royal and mysterious, gayageum, geomungo, daegeum flute, buk war drums, soft strings, riddle-like motif, tension then triumph, solemn and ethereal, 92 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, comedy
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: mysterious daegeum over low geomungo, royal and enigmatic]

[Verse 1: elegant gayageum riddle motif, curious and graceful]

[Pre-Chorus: playful pizzicato reveal, light surprise]

[Verse 2: cold winter mood, tense low strings, ticking rhythm]

[Chorus: buk war drums, fast and heroic, cavalry charge]

[Bridge: solemn slow geomungo, quiet prophecy, funeral procession]

[Interlude: ethereal bells and strings, heavenly light]

[Breakdown: music stops, single daegeum note, doubt]

[Outro: haunting gayageum and daegeum, lingering mystery, fade out]
```

**Title**
```
Three Prophecies of the Queen
```

## 받은 뒤
- 마음에 드는 곡을 mp3 로 올려 주면 `bgm.mp3` 로 넣고 `post.yml` 에 `bgm: bgm.mp3` (앞부분을 건너뛰려면 `bgm_start: 초`).
