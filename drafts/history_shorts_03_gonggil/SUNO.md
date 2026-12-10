# 광대 공길 쇼츠: Suno 배경음악 프롬프트

영상 약 70초, 가사 없는 연주곡. 흥겨운 궁중 연회 → 날 선 침묵 → 형벌과 유배의 슬픔 → 역사의 반전 → 아련한 여운.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~20초 | 연산군의 연회, 늙은 선비로 꾸민 공길의 익살 | 흥겨운 장구·피리, 장난스러운 해금 |
| 20~30초 | 논어 구절, 웃음이 뚝 그친다 | 점점 느려지다 뚝 멈춤 |
| 30~40초 | 왕의 분노, 곤장, 유배길 | 무거운 북, 슬픈 해금 |
| 40~60초 | 실록 한 줄, 반정, 새 조정이 엮은 실록 | 촛불 같은 고요한 수수께끼 → 긴장 |
| 60~70초 | 500년 뒤 영화, 진실은? | 따뜻하고 아련한 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, Joseon royal banquet, playful janggu and piri, witty haegeum, sudden silence, heavy buk drum, sorrowful haegeum, mysterious gayageum, nostalgic ending, 96 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, comedy sound effects
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: festive janggu and piri, royal banquet, lively]

[Verse 1: playful haegeum melody, clown dance, witty]

[Pre-Chorus: melody slows down, tension rises]

[Break: music stops suddenly, silence, one soft drum hit]

[Verse 2: heavy slow buk drum, anger, punishment]

[Chorus: sorrowful haegeum, exile in the snow]

[Bridge: quiet gayageum, candlelight, old record, mystery]

[Interlude: building tension, fall of the king]

[Outro: warm nostalgic daegeum, lingering question, fade out]
```

**Title**
```
The Jester Who Spoke Truth
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a` 로 넣고 `post.yml` 에 `bgm: bgm.m4a` (앞부분을 건너뛰려면 `bgm_start: 초`). 곡이 영상보다 짧으면 곡 끝에서 자연스럽게 줄어든다.
