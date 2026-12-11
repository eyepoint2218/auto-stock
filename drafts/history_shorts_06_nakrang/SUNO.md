# 호동왕자와 낙랑공주 쇼츠: Suno 배경음악 프롬프트

영상 약 68초(자막 65초 + 구독 장면 3초), 가사 없는 연주곡. 설레는 만남 → 신비로운 북 → 밤의 배신 → 무너지는 성 → 눈 내리는 겨울의 비극 → 사랑일까 계략일까, 여운.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~12초 | 호동의 여행, 최리와의 만남, 혼례 | 밝고 설레는 가야금, 대금 |
| 12~20초 | 스스로 울리는 북과 뿔피리 | 낮은 북소리, 신비로운 울림 |
| 20~33초 | 몰래 전한 말, 북을 찢는 공주 | 긴장되는 해금, 점점 빨라지는 장단 |
| 33~42초 | 울리지 않는 북, 항복, 공주의 죽음 | 큰 북 한 번 → 멈춤 → 슬픈 현 |
| 42~55초 | 겨울, 왕비의 모함, 호동의 최후 | 느리고 차가운 피아노 같은 가야금, 대금 |
| 55~68초 | 다른 기록, 사랑일까 계략일까 | 수수께끼 같은 여운, 사라지는 북소리 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, ancient Goguryeo tragic romance, gayageum, daegeum, haegeum, deep ceremonial drums, tense night betrayal, snowy winter sorrow, mysterious unresolved ending, 80 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: bright gayageum, spring journey, hopeful daegeum]

[Verse 1: warm wedding theme, gentle romance]

[Pre-Chorus: low mystical drum and horn, echoing]

[Verse 2: secret night, tense haegeum, quickening rhythm]

[Build: blade tearing the drum, rising tension]

[Break: one heavy drum hit, sudden silence]

[Chorus: sorrowful strings, falling castle, loss]

[Bridge: snowy palace, cold slow gayageum, quiet tragedy]

[Outro: mysterious fading drum, love or deception, unresolved]
```

**Title**
```
The Drum That Fell Silent
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.mp3` 로 넣고 `post.yml` 에 `bgm: bgm.mp3` (앞부분을 건너뛰려면 `bgm_start: 초`). 곡이 영상보다 길면 영상 끝에서 자연스럽게 줄어든다.
