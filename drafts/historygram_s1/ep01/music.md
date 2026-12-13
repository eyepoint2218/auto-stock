# 1편 「왕을 버린 장수들」 배경음악 (Suno)

장(챕터)마다 음악 1곡씩, 모두 6곡. 조립 도구가 각 곡의 **앞부분부터 그 장 길이만큼** 잘라 깔고, 장이 바뀔 때 2초 동안 겹쳐 넘긴다. 음량은 나레이션 아래로 작게(`music_volume: 0.12`).

**Suno 설정**
- **Instrumental**: 켬 (가사 없음)
- **Style**: 아래 코드 칸을 그대로 붙여 넣는다
- **Lyrics**: m5만 구성 태그를 넣는다 (아래 참고)
- 두 곡이 나오면 **앞 5초 안에 소리가 바로 시작하는 쪽**을 고른다
- 받은 파일 이름: `m1.mp3` ~ `m6.mp3` → `ep01/music/` 에 넣는다

| 곡 | 장 | 컷 | 들어가는 시간 | 분위기 |
|---|---|---|---|---|
| m1 | 철원의 궁예 (편 오프닝 포함) | a1, c01~c04 | 약 65초 | 신비롭고 불길함, 미륵을 자처한 왕 |
| m2 | 왕비 강씨 | c05~c08 | 약 35초 | 비극, 슬픔 |
| m3 | 의심받는 왕건 | c09~c12 | 약 50초 | 숨 막히는 긴장 |
| m4 | 918년 6월의 밤 | c13~c16 | 약 50초 | 결의, 점점 고조 |
| m5 | 궁예의 최후 | c17~c20 | 약 40초 | 횃불의 웅장함 → 쓸쓸한 최후 |
| m6 | 새 나라 (다음 편 예고 포함) | c21~c24 | 약 45초 | 장엄한 즉위 → 끝에 불길한 예고 |

---

### m1 — 철원의 궁예
```
Instrumental, no vocals. Dark cinematic Korean traditional underscore, slow 60 BPM. Deep Buddhist temple bell, low drone, breathy daegeum flute, soft wordless choir pad. Mysterious, ominous, sparse, documentary.
```

### m2 — 왕비 강씨
```
Instrumental, no vocals, no drums. Tragic Korean traditional lament, slow 55 BPM. Solo haegeum melody over soft low strings and quiet piano. Sorrowful, restrained, minimal, documentary underscore.
```

### m3 — 의심받는 왕건
```
Instrumental, no vocals. Tense suspense underscore, 80 BPM. Plucked gayageum ostinato, low buk drum like a heartbeat, dark cello pulse, high string tremolo. Uneasy, quiet but tight, documentary.
```

### m4 — 918년 6월의 밤
```
Instrumental, no vocals. Cinematic Korean historical, night of decision, 90 BPM. Starts quiet with low strings and daegeum, janggu and buk drums gradually join and build. Resolve, courage, rising tension, no climax drop.
```

### m5 — 궁예의 최후
```
Instrumental, no vocals. Cinematic Korean historical. Epic torchlit march with thunderous buk drums and low brass, then a sudden drop to a lonely solo haegeum. Grand then melancholic, documentary.
```
Lyrics 칸 (구성만 지정):
```
[Intro]
[Epic Drums]
[Break]
[Solo Haegeum]
[Outro]
```

### m6 — 새 나라
```
Instrumental, no vocals. Majestic coronation theme, 70 BPM. Warm strings, gayageum and daegeum melody, ceremonial drums, morning light feeling, hopeful and grand. Ends with a dark ominous low drone.
```

---

곡이 장보다 짧으면 반복되고, 마지막 곡은 끝에서 3초 동안 줄어든다. 음악 파일이 없는 장은 음악 없이 나간다.
음악 하나로 통째로 깔려면: `python tools/build.py ep01 --bgm 곡.mp3`
