# 서동요 쇼츠: Suno 배경음악 프롬프트

영상 약 81초. 자막·나레이션을 가리지 않게 **가사 없는 연주곡**, 이야기 흐름에 맞춰 분위기가 바뀌게 구간 태그를 쓴다.
Suno 곡은 보통 2분 넘게 나오므로 앞 81초만 쓰고 끝은 자동으로 페이드아웃된다.

## 영상 흐름과 음악
| 시간 | 장면 | 음악 |
|---|---|---|
| 0~11초 | 후킹, 삼국유사, 마 캐는 서동 | 신비로운 시작 → 가볍고 장난스럽게 |
| 11~36초 | 공주 소문, 마로 아이들 꾀기, 노래 퍼뜨리기 | 통통 튀는 장난기, 장구 리듬 |
| 36~52초 | 궁궐 발칵, 공주 귀양, 길목의 서동 | 긴장 → 따뜻하고 설레게 |
| 52~68초 | 흙처럼 쌓인 금, 하룻밤 새 신라로, 무왕 | 웅장하고 환하게 |
| 68~81초 | 2009년 석탑 금판, 선화는 없었다, 질문 | 멈칫 → 아련하고 미스터리하게, 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional fusion, cinematic storytelling, gayageum, daegeum flute, haegeum, janggu drum, light strings, playful and mischievous then grand, mysterious ending, 100 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM drop, heavy rock, trap
```

**Lyrics** (가사 칸에 구간 태그만 넣는다)
```
[Intro: mysterious daegeum solo, soft moonlight mood]

[Verse 1: playful gayageum plucks, light janggu rhythm, mischievous]

[Verse 2: bouncy and cheeky, children's game feel, haegeum melody]

[Bridge: sudden tension, low drums, palace in uproar]

[Interlude: warm and tender strings, fateful meeting]

[Chorus: grand and bright, full ensemble, golden triumph]

[Breakdown: music stops, single gayageum note, mystery]

[Outro: haunting daegeum over soft strings, lingering question, fade out]
```

**Title**
```
Seodong's Song
```

## 받은 뒤
- 마음에 드는 곡을 mp3 로 내려받아 올려 주면 `bgm.mp3` 로 넣고 `post.yml` 에 `bgm: bgm.mp3` 를 적어 영상을 다시 만든다.
- 앞부분이 너무 길거나 분위기가 영상과 어긋나면 Suno 의 Extend/Crop 으로 맞추거나, 몇 초부터 쓸지 알려 주면 잘라서 넣는다.
- 나레이션을 녹음해 얹을 경우 배경음악 볼륨을 낮춘다.
