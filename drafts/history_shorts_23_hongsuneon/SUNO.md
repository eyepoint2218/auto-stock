# 홍순언 쇼츠: Suno 배경음악 프롬프트

영상 약 110~120초(더빙 포함), 가사 없는 연주곡. 사신단의 길 → 등불 아래 애틋한 만남과 선행 → 감옥과 나라의 숙원(무겁게) → 북경에서의 재회와 보은(따뜻하고 감동적으로) → 임진왜란과 석성의 최후(비장) → 기록을 따지는 차분한 여운.
조선과 명나라를 오가는 감성 드라마, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~30초 | 사신 길, 통주의 여인, 선행 | 잔잔한 가야금과 해금, 애틋함 |
| 30~50초 | 감옥, 종계변무 | 낮은 거문고와 북, 무거움 |
| 50~70초 | 북경 재회, 보은 | 따뜻하게 차오르는 현과 대금 |
| 70~80초 | 임진왜란 | 짧고 비장한 북 |
| 80~115초 | 기록, 공신, 석성의 최후, 질문 | 차분한 대금, 쓸쓸한 여운, 페이드아웃 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional cinematic drama, Joseon and Ming dynasty, envoy journey, lantern lit night, tender gayageum, haegeum, daegeum, geomungo, soft buk drum, kindness and repaid gratitude, emotional reunion, solemn war drums briefly, melancholic ending, sparse arrangement for narration, 74 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror, busy melody
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: soft gayageum, an envoy's long road]

[Verse 1: tender haegeum, lantern light, a kind stranger]

[Pre-Chorus: low geomungo and drum, prison and a nation's wish]

[Chorus: warm rising strings and daegeum, a tearful reunion, gratitude repaid]

[Bridge: brief solemn war drums]

[Outro: lonely daegeum, quiet memory, fade out]
```

**Title**
```
The Interpreter's Silk
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
