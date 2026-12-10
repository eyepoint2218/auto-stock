# 홍길동전이 숨긴 2가지 쇼츠: Suno 배경음악 프롬프트

영상 약 80초, 가사 없는 연주곡. 신나는 의적 모험 → 어두운 실록 → 수수께끼(작가는 누구?) → 여운. 반전마다 분위기가 확 바뀐다.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 서자 길동, 활빈당, 분신술, 율도국 | 경쾌하고 모험적인 국악 액션, 북과 해금 |
| 15~40초 | 실록 속 강도 홍길동, 관아를 드나든 도적 | 갑자기 멈춤 → 낮고 어두운 긴장 |
| 40~65초 | 허균은 정말 작가일까, 『택당집』 한 줄, 처형 | 촛불 같은 고요한 수수께끼, 느린 거문고 |
| 65~80초 | 의적일까 강도일까, 진실은? | 두 주제가 겹치며 아련한 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, Joseon outlaw adventure, haegeum, gayageum, janggu and buk drums, daegeum, energetic heroic start, sudden dark turn, tense low strings, mysterious scholarly mood, bittersweet ending, 100 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy metal, trap, comedy
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: bright haegeum and janggu, playful heroic outlaw theme]

[Verse 1: fast buk drums and gayageum, adventurous chase across mountains]

[Pre-Chorus: triumphant swell, island kingdom]

[Break: music stops suddenly, single low drum hit]

[Verse 2: dark low strings, slow heavy drum, dangerous bandit]

[Chorus: tense pulsing rhythm, menacing haegeum]

[Bridge: quiet geomungo, candlelight mystery, slow and questioning]

[Interlude: solemn and sad, rain, execution]

[Outro: heroic theme returns softly on daegeum mixed with dark theme, unresolved, fade out]
```

**Title**
```
Two Faces of Hong Gil-dong
```

## 받은 뒤
- 마음에 드는 곡을 mp3 로 올려 주면 `bgm.mp3` 로 넣고 `post.yml` 에 `bgm: bgm.mp3` (앞부분을 건너뛰려면 `bgm_start: 초`).
