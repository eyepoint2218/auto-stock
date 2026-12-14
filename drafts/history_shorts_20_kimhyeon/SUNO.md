# 김현감호 쇼츠: Suno 배경음악 프롬프트

영상 약 100초(더빙 포함), 가사 없는 연주곡. 달밤의 탑돌이와 설레는 만남 → 호랑이 오라비들과 하늘의 소리(긴장) → 처녀의 고백과 이별 약속(슬픔) → 숲속의 마지막 만남 → 절을 지어 명복을 비는 여운.
신비롭고 애틋한 신라 설화 분위기, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 달밤 탑돌이, 만남 | 맑은 풍경 소리와 가야금, 설렘 |
| 15~35초 | 초가, 호랑이 세 마리, 하늘의 소리 | 낮은 북과 거문고, 긴장 |
| 35~55초 | 고백, 거절, 부탁 | 애절한 해금과 대금 |
| 55~80초 | 성안의 호랑이, 숲속 마지막 만남 | 고조되는 북, 그 뒤 고요 |
| 80~100초 | 호원사, 명복, 질문 | 목탁과 범종 여운, 따뜻한 대금 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic folk tale, Silla dynasty, moonlit pagoda, gayageum, daegeum, haegeum, geomungo, soft buk drum, temple bell, mysterious romance, tiger spirit, tragic sacrifice, sorrowful and tender, sparse arrangement for narration, 72 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror jump scare, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: temple wind chimes, moonlit pagoda, gentle gayageum]

[Verse 1: low drum and geomungo, three tigers, a voice from the sky]

[Chorus: sorrowful haegeum and daegeum, a promise of farewell]

[Bridge: rising drum, a tiger in the city, then silence in the forest]

[Outro: temple bell, warm daegeum, prayer for her soul, fade out]
```

**Title**
```
The Tiger Maiden of Heungnyunsa
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
