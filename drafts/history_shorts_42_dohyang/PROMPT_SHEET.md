# 퇴계 이황과 두향 쇼츠: GPT 프롬프트 (짧은 프롬프트 하나 → 그림 두 장)
지침: `drafts/history_yasa/IMAGE_GUIDE.md`. 시대는 1548~1570년 명종·선조 초 조선 전기 (COSTUME.md '조선 전기' 블록).
인물 야사 편: 그림에 이름·글자 없이. 선비는 18컷 내내 같은 얼굴(4~10컷 48세, 1~3·12~16컷 일흔 노인).
말풍선 컷: 2컷 노학자(얼굴 위쪽), 10컷 두향(얼굴 위쪽).

## 순서
1. ChatGPT 새 대화에 아래 프롬프트를 한 번 보낸다. 이미지 1만 나오고 멈추면 같은 대화에 "이미지 2도 그려줘".
2. 18컷이 한 장에 몰리면 "다시 그려줘. 1~9컷만, 3줄 x 3칸, 이미지 하나"처럼 그 장만 다시 부탁한다.
3. 두 장을 올려 주면 내용을 보고 나눈다:

       python -m screendaily split-sheet 1장.png --grid 3x3 --out drafts/history_shorts_42_dohyang/img --names s01,s02,s03,s04,s05,s06,s07,s08,s09
       python -m screendaily split-sheet 2장.png --grid 3x3 --out drafts/history_shorts_42_dohyang/img --names s10,s11,s12,s13,s14,s15,s16,s17,s18

## 프롬프트 (그대로 복사)
```
이미지를 2개 따로 만들어줘. 이미지 1 = 1~9컷, 이미지 2 = 10~18컷.
각 이미지는 세로 2:3, 세로로 긴 컷 9개를 3x3 격자로. 18컷을 한 이미지에 넣지 마. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선 없이, 글씨는 알아볼 수 없게 흐릿하게.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·물·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
[시대와 옷] 16세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리. 관아의 군수는 단령과 검은 사모. 선비는 흰 직령이나 도포, 챙이 아주 넓지 않은 검은 갓, 방 안에서는 탕건. 백성은 흰 무명 옷.
[복식 금지] 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·청나라 옷 금지. 두 이미지 모두 같은 그림체·같은 인물.

인물
- 선비: 단정하고 온화한 얼굴, 맑은 눈. 젊은 시절(4~10컷)은 40대 후반, 검은 수염. 노년(1~3, 12~16컷)은 일흔, 흰 수염과 흰 머리, 야윈 얼굴. 같은 사람으로 보이게
- 관기: 열여덟 살쯤, 맑고 단아한 얼굴, 연분홍 긴 저고리와 옥색 치마, 얹은머리
- 매화 화분: 낮은 흰 도자기 화분에 심은 작은 매화나무, 흰 꽃

[이미지 1]
1. 겨울 새벽, 낡은 서당 방, 흰 이불에 누운 야윈 노학자, 창밖 눈
2. 노학자가 힘겹게 고개를 돌려 앞을 보며 말하는 모습, 곁에 무릎 꿇은 제자 (노학자 얼굴 위쪽)
3. 방 한쪽 탁자 위 매화 화분, 흰 꽃이 피어 있다
4. 산과 강이 아름다운 고을, 관아 앞에 단령과 사모 차림의 40대 선비 군수
5. 관아 방 안에서 홀로 앉아 슬픈 눈으로 등불을 보는 40대 선비
6. 관아 마당, 거문고를 안은 젊은 관기가 고개를 숙이고 서 있다
7. 젊은 관기가 두 손으로 매화 화분을 선비에게 내민다
8. 달밤 정자, 선비는 시를 쓰고 관기는 거문고를 탄다
9. 강가 나루, 이별하는 두 사람, 관기가 눈물을 참는다

[이미지 2]
10. 떠나는 가마 곁, 관기가 매화 화분 쪽을 보며 말하는 얼굴 (관기 얼굴 위쪽), 뒤로 짐을 진 하인
11. 남한강 강가 깎아지른 바위 아래 작은 초가, 홀로 강을 바라보는 여인의 뒷모습
12. 흰 머리 노학자가 매화 화분 곁에서 붓으로 시를 쓴다
13. 노학자가 매화 화분 앞에 앉아 다정한 눈으로 꽃을 바라본다
14. 병든 노학자가 손짓하고, 제자가 매화 화분을 들어 방 밖으로 옮긴다
15. 문 너머 옆방에 놓인 매화 화분, 꽃잎 몇 장이 떨어진다
16. 겨울 저녁, 눈 덮인 서당 지붕 위 노을, 창에 비친 꺼져 가는 등불
17. 눈 내린 강가 언덕의 작은 무덤과 흰 매화 한 그루, 강 건너 깎아지른 바위
18. 봄날, 흰 매화가 가득 핀 나무 아래 놓인 작은 매화 화분, 꽃잎이 바람에 흩날린다
```

## 제미나이용 (이미지 한 장씩, 두 번 따로 요청)
제미나이는 한 번에 한 장을 그리므로 프롬프트 두 개를 따로 보낸다. 2번은 같은 대화에서 보내야 인물·그림체가 이어진다. 가로로 나오면 "세로 2:3로 다시"라고 부탁한다.

### 1장 (1~9컷)
```
세로 2:3 이미지 한 장. 세로로 긴 컷 9개를 3줄 x 3칸 격자로, 컷 사이에 얇은 흰 테두리. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선·글자·번호 없이, 그림 속 글씨는 알아볼 수 없게 흐릿하게.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·물·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
시대와 옷: 16세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리. 관아의 군수는 단령과 검은 사모. 선비는 흰 직령이나 도포, 챙이 아주 넓지 않은 검은 갓, 방 안에서는 탕건. 백성은 흰 무명 옷.
금지: 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·중국 옷.
인물
- 선비: 단정하고 온화한 얼굴, 맑은 눈. 40대 후반 모습은 검은 수염, 일흔 노년 모습은 흰 수염과 흰 머리, 야윈 얼굴. 같은 사람으로 보이게
- 관기: 열여덟 살쯤, 맑고 단아한 얼굴, 연분홍 긴 저고리와 옥색 치마, 얹은머리
- 매화 화분: 낮은 흰 도자기 화분에 심은 작은 매화나무, 흰 꽃

9컷 (왼쪽 위부터 오른쪽으로, 줄 순서대로)
1. 겨울 새벽, 낡은 서당 방, 흰 이불에 누운 야윈 노학자, 창밖 눈
2. 노학자가 힘겹게 고개를 돌려 앞을 보며 말하는 모습, 곁에 무릎 꿇은 제자 (노학자 얼굴은 컷 위쪽에)
3. 방 한쪽 탁자 위 매화 화분, 흰 꽃이 피어 있다
4. 산과 강이 아름다운 고을, 관아 앞에 단령과 사모 차림의 40대 선비 군수
5. 관아 방 안에서 홀로 앉아 슬픈 눈으로 등불을 보는 40대 선비
6. 관아 마당, 거문고를 안은 젊은 관기가 고개를 숙이고 서 있다
7. 젊은 관기가 두 손으로 매화 화분을 40대 선비에게 내민다
8. 달밤 정자, 40대 선비는 시를 쓰고 관기는 거문고를 탄다
9. 강가 나루, 이별하는 두 사람, 관기가 눈물을 참는다
```

### 2장 (10~18컷)
```
앞 그림과 같은 그림체·같은 인물로 한 장 더.
세로 2:3 이미지 한 장. 세로로 긴 컷 9개를 3줄 x 3칸 격자로, 컷 사이에 얇은 흰 테두리. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선·글자·번호 없이, 그림 속 글씨는 알아볼 수 없게 흐릿하게.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·물·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
시대와 옷: 16세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리. 관아의 군수는 단령과 검은 사모. 선비는 흰 직령이나 도포, 챙이 아주 넓지 않은 검은 갓, 방 안에서는 탕건. 백성은 흰 무명 옷.
금지: 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·중국 옷.
인물
- 선비: 단정하고 온화한 얼굴, 맑은 눈. 40대 후반 모습은 검은 수염, 일흔 노년 모습은 흰 수염과 흰 머리, 야윈 얼굴. 같은 사람으로 보이게
- 관기: 열여덟 살쯤, 맑고 단아한 얼굴, 연분홍 긴 저고리와 옥색 치마, 얹은머리
- 매화 화분: 낮은 흰 도자기 화분에 심은 작은 매화나무, 흰 꽃

9컷 (왼쪽 위부터 오른쪽으로, 줄 순서대로)
1. 떠나는 가마 곁, 관기가 매화 화분 쪽을 보며 말하는 얼굴 (관기 얼굴은 컷 위쪽에), 뒤로 짐을 진 하인
2. 남한강 강가 깎아지른 바위 아래 작은 초가, 홀로 강을 바라보는 여인의 뒷모습
3. 흰 머리 노학자가 매화 화분 곁에서 붓으로 시를 쓴다
4. 노학자가 매화 화분 앞에 앉아 다정한 눈으로 꽃을 바라본다
5. 병든 노학자가 손짓하고, 제자가 매화 화분을 들어 방 밖으로 옮긴다
6. 문 너머 옆방에 놓인 매화 화분, 꽃잎 몇 장이 떨어진다
7. 겨울 저녁, 눈 덮인 서당 지붕 위 노을, 창에 비친 꺼져 가는 등불
8. 눈 내린 강가 언덕의 작은 무덤과 흰 매화 한 그루, 강 건너 깎아지른 바위
9. 봄날, 흰 매화가 가득 핀 나무 아래 놓인 작은 매화 화분, 꽃잎이 바람에 흩날린다
```

## 바이트댄스(드리미나·Seedream)용 (영어, 한 장씩 두 번)
중국 회사 모델이라 한복을 중국 한푸로 그리기 쉬워 금지 문구를 세게 넣었다. 비율은 화면에서 2:3(세로)로 고른다. 격자가 어긋나면 컷 하나씩 18번 그려도 된다(파일을 s01~s18 순서로 주면 나누지 않고 그대로 씀).

### 1장 (1~9컷)
```
One vertical 2:3 image: a 3x3 grid of 9 tall comic panels with thin white gutters, no text, no speech bubbles, no numbers. Korean historical webtoon illustration, ink lines with watercolor, semi-realistic faces. Each panel's lower third holds no people or key objects, but the scene (floor, water, ground, robes) continues softly into it, slightly paler; no white fog or blank strip.
Era: 16th-century early Joseon Korea. Women wear a long loose Korean jeogori reaching the hips with a wide collar, skirt tied at the waist, hair coiled up on the head (eonjeun meori). The county magistrate wears a dallyeong robe with a black samo hat. The scholar wears a white Korean dopo robe and a black Korean gat hat with a modest brim, a tanggeon cap indoors.
Strictly NOT Chinese hanfu, NOT Chinese hairstyles or crowns, NOT Japanese kimono, NOT late-Joseon short tight jeogori, NOT big wigs, NOT modern hanbok. Korean tiled-roof and thatched houses only.
Characters: the scholar, gentle calm face, clear eyes; at 48 with a black beard, at 70 with white beard and hair, thin face; clearly the same man. A young gisaeng about 18, graceful face, pale pink long jeogori and jade-green skirt. A small plum tree with white blossoms in a low white porcelain pot.
Panels, left to right, row by row:
1. Winter dawn, old study room, a thin old scholar lying under a white quilt, snow outside the window
2. The old scholar turns his head with effort and speaks, a kneeling disciple beside him (his face in the upper part of the panel)
3. The potted plum tree with white blossoms on a low table in the corner
4. A beautiful county of mountains and river; the 48-year-old scholar as magistrate in dallyeong and samo in front of the government office
5. The 48-year-old scholar sitting alone in his room, sad eyes on an oil lamp
6. Government office courtyard, the young gisaeng holding a geomungo zither, head bowed
7. The young gisaeng offers the potted plum tree with both hands to the 48-year-old scholar
8. Moonlit pavilion, the scholar writing a poem while the gisaeng plays the geomungo
9. River ferry landing, the two parting, the gisaeng holding back tears
```

### 2장 (10~18컷)
```
Same art style and same characters as the previous image. One vertical 2:3 image: a 3x3 grid of 9 tall comic panels with thin white gutters, no text, no speech bubbles, no numbers. Korean historical webtoon illustration, ink lines with watercolor, semi-realistic faces. Each panel's lower third holds no people or key objects, but the scene continues softly into it, slightly paler; no white fog or blank strip.
Era: 16th-century early Joseon Korea, the same clothing rules: long Korean jeogori and coiled hair for women, white dopo and black gat for the scholar. Strictly NOT Chinese hanfu, NOT Japanese kimono, NOT late-Joseon short jeogori, NOT modern hanbok.
Panels, left to right, row by row:
1. Beside a departing palanquin, the young gisaeng looks toward the potted plum tree and speaks (her face in the upper part of the panel), a servant carrying luggage behind
2. A small thatched hut under a steep cliff by the Namhan River, a woman seen from behind gazing at the river alone
3. The white-haired old scholar writing a poem with a brush next to the potted plum tree
4. The old scholar sitting before the potted plum tree, looking at the blossoms tenderly
5. The sick old scholar gestures, and a disciple carries the potted plum tree out of the room
6. The potted plum tree placed in the next room beyond a door, a few petals falling
7. Winter evening, sunset glow over the snowy roof of the study, a fading lamp in the window
8. A small grave on a snowy riverside hill with one white plum tree, a steep cliff across the river
9. Spring, a small potted plum tree under a big tree full of white plum blossoms, petals blowing in the wind
```

### 바이트댄스 짧은 판 (글자 수 초과할 때, 약 550자)
1장
```
Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. 16th-century Joseon Korea: long Korean jeogori, coiled hair, white dopo, black gat. Not Chinese hanfu. Same scholar throughout.
1 Old scholar dying in bed, winter dawn
2 Old scholar speaking to kneeling disciple
3 White plum blossoms in a pot
4 Scholar at 48 as magistrate, mountains and river
5 Scholar alone, sad, by a lamp
6 Young gisaeng with a zither, head bowed
7 Gisaeng offers the potted plum to him
8 Moonlit pavilion, he writes, she plays
9 Riverside farewell, she holds back tears
```
2장
```
Same style and characters. Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. 16th-century Joseon Korea, not Chinese hanfu.
1 Gisaeng speaks beside a departing palanquin
2 Woman alone at a hut under a river cliff
3 White-haired scholar writes beside the potted plum
4 He gazes tenderly at the plum blossoms
5 Sick, he has a disciple carry the pot out
6 The pot in the next room, petals falling
7 Snowy roof at sunset, fading lamp
8 Small grave on a snowy riverside hill, plum tree
9 Spring, plum petals blowing over the pot
```
