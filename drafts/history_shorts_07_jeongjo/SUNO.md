# 정유역변 쇼츠: Suno 배경음악 프롬프트

영상 약 90초(더빙 포함), 가사 없는 연주곡. 고요한 밤의 독서 → 지붕 위 발소리 긴장 → 추격 → 두 번째 침입 → 배후와 형제의 비극 → 새벽의 여운.
더빙 목소리 아래에 깔리므로 너무 바쁘지 않게, 낮은 음역 위주.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~12초 | 경희궁 밤, 책 읽는 정조 | 고요한 거문고, 낮은 대금 |
| 12~30초 | 지붕 위 발소리, 외침, 달아나는 자객 | 심장 박동 같은 북, 긴장되는 해금 |
| 30~45초 | 거처 이동, 두 번째 침입, 체포 | 빨라지는 장단 → 큰 북 |
| 45~70초 | 심문, 배후, 은전군 | 무겁고 어두운 현 |
| 70~90초 | 정조의 고뇌, 은전군의 죽음, 새벽 | 슬픈 대금 독주 → 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic thriller, Joseon palace night, geomungo, daegeum, haegeum, low heartbeat drums, suspense, tragic royal brothers, sorrowful ending, sparse arrangement for narration, 76 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: quiet geomungo, candlelit night, calm reading]

[Verse 1: footsteps on the roof, low heartbeat drum, rising tension]

[Build: sudden cry, chase over rooftops, fast haegeum]

[Break: silence, distant night]

[Verse 2: second intruder over the wall, pounding drums]

[Chorus: dark interrogation, heavy low strings]

[Bridge: tragic brothers, slow sorrowful daegeum]

[Outro: dawn over the palace, lonely flute, fade out]
```

**Title**
```
Footsteps on the Royal Roof
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
