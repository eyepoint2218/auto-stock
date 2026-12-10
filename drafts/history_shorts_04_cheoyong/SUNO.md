# 처용랑 쇼츠: Suno 배경음악 프롬프트

영상 약 73초(자막 70초 + 구독 장면 3초), 가사 없는 연주곡. 신비로운 동해와 용 → 서라벌 → 달밤의 불안 → 처용의 춤(슬프지만 의연한) → 축제 같은 처용무 → 수수께끼 여운.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~20초 | 개운포 바닷가, 안개, 용과 일곱 아들 | 파도 같은 거문고, 신비로운 대금 |
| 20~35초 | 서라벌, 아내와 벼슬, 역신이 엿봄 | 따뜻함 → 낮고 불길한 현 |
| 35~50초 | 다리가 넷, 화 대신 노래와 춤 | 멈칫 → 느리고 슬픈 해금 춤곡 |
| 50~62초 | 역신이 무릎 꿇음, 문에 처용 얼굴 | 밝아지는 장단 |
| 62~73초 | 처용무, 처용의 정체는? | 장중한 궁중 춤 장단 → 아련한 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic, mystical Silla seaside legend, geomungo waves, daegeum, haegeum, slow court dance rhythm, ominous moonlit night, sorrowful yet dignified dance, bright festive janggu, mysterious ending, 88 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, horror jump scare
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: ocean waves on geomungo, mystical daegeum, sea fog]

[Verse 1: dragon rising, majestic drums, seven sons dancing]

[Pre-Chorus: warm palace theme, wedding, gentle]

[Verse 2: moonlit night, low ominous strings, creeping ghost]

[Break: sudden stop, one soft gong]

[Chorus: slow sorrowful haegeum dance, dignified and calm]

[Bridge: ghost kneels, music brightens, dawn]

[Interlude: festive janggu, masked court dance, five colors]

[Outro: lonely daegeum by the sea, unresolved mystery, fade out]
```

**Title**
```
The Dance of Cheoyong
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.mp3` 로 넣고 `post.yml` 에 `bgm: bgm.mp3` (앞부분을 건너뛰려면 `bgm_start: 초`). 곡이 영상보다 짧으면 곡 끝에서 자연스럽게 줄어든다.
