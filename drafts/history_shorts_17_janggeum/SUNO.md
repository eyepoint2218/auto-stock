# 대장금 쇼츠: Suno 배경음악 프롬프트

영상 약 100초(더빙 포함), 가사 없는 연주곡. 드라마와 다른 진짜 장금 → 왕비의 죽음과 위기 → 인정받는 의녀 → 왕의 마지막 병 → 기록에서 사라진 여인의 여운.
따뜻하고 서정적인 궁중 분위기에 쓸쓸한 여운, 더빙 목소리 아래에 깔리므로 너무 바쁘지 않게.

## 영상 흐름과 음악
| 구간 | 장면 | 음악 |
|---|---|---|
| 0~15초 | 수라간과 약방, 실록 | 맑은 가야금, 궁금증 |
| 15~35초 | 왕비의 죽음, 벌하라는 신하 | 슬프고 긴장된 해금 |
| 35~55초 | 인정받는 장금, 대장금, 상 | 따뜻하게 밝아지는 가야금과 대금 |
| 55~75초 | 중종의 병, 증세 보고, 죽음 | 조용한 심장 박동 같은 북, 슬픈 해금 |
| 75~100초 | 사라진 이름, 드라마, 질문 | 쓸쓸하고 아름다운 대금 독주 여운 |

## Suno 입력 (Custom 모드)
**Instrumental: 켜기**

**Style of Music**
```
Korean traditional lyrical court drama, Joseon palace, gayageum, haegeum, daegeum, soft janggu, warm herbal medicine room, gentle healing, sorrow and loss, bittersweet nostalgia, sparse arrangement for narration, 74 bpm, instrumental, no vocals
```

**Exclude Styles**
```
vocals, choir, lyrics, EDM, heavy rock, trap, happy pop, Chinese erhu pop, Japanese shakuhachi, horror, busy melody, TV drama theme song
```

**Lyrics** (가사 칸에 구간 태그만)
```
[Intro: clear gayageum, curious palace morning]

[Verse 1: sorrowful haegeum, the queen's death, tension]

[Chorus: warm gayageum and daegeum, a skilled healer recognized]

[Verse 2: quiet heartbeat drum, the king's last illness]

[Bridge: silence, a name fades from history]

[Outro: lone daegeum, bittersweet sunset, fade out]
```

**Title**
```
The Healer in the Annals
```

## 받은 뒤
- 마음에 드는 곡을 mp3·m4a 로 올려 주면 `bgm.m4a`(또는 mp3) 로 넣고 `post.yml` 에 `bgm:`. 더빙이 있으므로 목소리가 나올 때 배경음악은 자동으로 낮아진다.
