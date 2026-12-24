# 어우동 쇼츠 (19금 야사): GPT 프롬프트 (짧은 프롬프트 하나 → 그림 두 장)
지침: `drafts/history_yasa/IMAGE_GUIDE.md`. 시대는 1480년 성종 때 조선 전기 (COSTUME.md '조선 전기' 블록).
19금 야사: 노출 없이 옷을 다 갖춰 입고, 촛불·병풍 그림자·부채·풀린 머리·흐트러진 이불로 분위기만. 잔혹한 형벌 장면 없음.
인물 야사처럼 그림에 이름·글자 없이 (6컷 팔뚝 글자·16컷 책 글씨는 알아볼 수 없게).
말풍선 컷: 4컷 여인(얼굴 위쪽), 6컷 종친 남자(얼굴 위쪽), 10컷 왕(얼굴 위쪽).

## 순서
1. ChatGPT 새 대화에 아래 프롬프트를 한 번 보낸다. 이미지 1만 나오고 멈추면 같은 대화에 "이미지 2도 그려줘".
2. 18컷이 한 장에 몰리면 "다시 그려줘. 1~9컷만, 3줄 x 3칸, 이미지 하나"처럼 그 장만 다시 부탁한다.
3. 두 장을 올려 주면 내용을 보고 나눈다:

       python -m screendaily split-sheet 1장.png --grid 3x3 --out drafts/history_shorts_45_eoudong/img --names s01,s02,s03,s04,s05,s06,s07,s08,s09
       python -m screendaily split-sheet 2장.png --grid 3x3 --out drafts/history_shorts_45_eoudong/img --names s10,s11,s12,s13,s14,s15,s16,s17,s18

## 프롬프트 (그대로 복사)
```
이미지를 2개 따로 만들어줘. 이미지 1 = 1~9컷, 이미지 2 = 10~18컷.
각 이미지는 세로 2:3, 세로로 긴 컷 9개를 3x3 격자로. 18컷을 한 이미지에 넣지 마. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선 없이, 글씨는 알아볼 수 없게 흐릿하게.
분위기: 조선 궁중 스캔들 드라마처럼 은은하고 관능적인 분위기. 노출 없이 모두 옷을 다 갖춰 입고, 촛불 빛·병풍 그림자·부채·눈빛으로만 표현. 잔혹한 장면 없이.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
[시대와 옷] 15세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리(밤 장면은 반쯤 풀어 내린 머리). 왕은 붉은 곤룡포와 익선관. 관리는 단령과 검은 사모. 종친·양반 남자는 도포나 철릭에 챙이 아주 넓지 않은 검은 갓. 백성은 흰 무명 옷.
[복식 금지] 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·청나라 옷 금지. 두 이미지 모두 같은 그림체·같은 인물.

인물
- 여인: 30대, 눈매가 깊고 아름다운 얼굴, 붉은 입술, 자주색 긴 저고리와 남색 치마, 얹은머리에 금비녀
- 종친 남자: 30대, 갸름하고 매끈한 얼굴, 옥색 도포, 검은 갓
- 왕: 20대 초반, 단정하고 엄한 얼굴, 붉은 곤룡포와 익선관

[이미지 1]
1. 궁궐 편전, 웅성거리며 서로 귓속말하는 신하들, 옥좌에 앉은 젊은 왕
2. 기와집 대청, 곱게 차려입은 여인이 남편 곁에 단정히 서 있다
3. 대문 앞, 남편이 손가락으로 밖을 가리키고 여인이 보따리를 든 채 돌아선다
4. 촛불 켜진 방, 꽃 병풍 앞에서 부채로 입가를 가리고 요염하게 미소 짓는 여인 (여인 얼굴 위쪽), 창호지 문 밖에 남자의 그림자
5. 달밤, 갓을 깊이 눌러쓴 남자가 주위를 살피며 여인 집 쪽문으로 들어간다
6. 촛불 아래, 남자가 여인의 팔목을 잡고 붓을 든 채 무언가 말하는 얼굴 (남자 얼굴 위쪽), 여인은 소매를 걷어 팔뚝을 내민다
7. 의금부 마당, 단령과 사모 차림 대신들이 줄줄이 불려 와 고개를 숙인다
8. 촛불에 비친 병풍 위로 여러 남자의 그림자가 겹쳐 보인다
9. 의금부 심문장, 관원이 문서를 펼쳐 읽고 여인이 무릎 꿇고 고개를 든다

[이미지 2]
10. 편전, 붉은 곤룡포의 젊은 왕이 엄한 눈으로 말하는 얼굴 (왕 얼굴 위쪽)
11. 낙엽 지는 가을 길, 흰 옷을 입은 여인이 포졸들 사이로 걸어가는 뒷모습
12. 사랑채에서 술잔을 기울이며 웃는 양반 남자들
13. 짐을 진 하인을 앞세우고 귀양길을 떠나는 남자, 표정은 태연하다
14. 사람 없는 방, 흐트러진 비단 이불 위에 남자의 검은 갓과 여인의 금비녀가 나란히 놓여 있다
15. 마을 어귀 붉은 정려문(열녀문) 앞, 흰 소복의 여인들이 고개 숙여 지나간다
16. 서고, 펼쳐진 두꺼운 옛 기록 책 (글씨는 알아볼 수 없게)
17. 촛불 아래 부채를 내리고 정면을 똑바로 바라보는 여인의 얼굴
18. 해 질 녘 궁궐 뜰, 작은 붉은 옷의 어린 왕자가 홀로 서 있는 뒷모습, 그림자가 길게 드리운다
```

## 제미나이용 (이번 편만, 한 장씩 두 번 따로 요청)
1장을 받은 뒤 같은 대화에서 2장을 보낸다 (인물·그림체 이어지게). 가로로 나오면 "세로 2:3로 다시".

### 1장 (1~9컷)
```
세로 2:3 이미지 한 장. 세로로 긴 컷 9개를 3줄 x 3칸 격자로, 컷 사이에 얇은 흰 테두리. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선·글자·번호 없이, 그림 속 글씨는 알아볼 수 없게 흐릿하게.
분위기: 조선 궁중 스캔들 드라마처럼 은은하고 관능적인 분위기. 노출 없이 모두 옷을 다 갖춰 입고, 촛불 빛·병풍 그림자·부채·눈빛으로만 표현. 잔혹한 장면 없이.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
시대와 옷: 15세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리(밤 장면은 반쯤 풀어 내린 머리). 왕은 붉은 곤룡포와 익선관. 관리는 단령과 검은 사모. 종친·양반 남자는 도포에 챙이 아주 넓지 않은 검은 갓. 백성은 흰 무명 옷.
금지: 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·중국 옷.
인물
- 여인: 30대, 눈매가 깊고 아름다운 얼굴, 붉은 입술, 자주색 긴 저고리와 남색 치마, 얹은머리에 금비녀
- 종친 남자: 30대, 갸름하고 매끈한 얼굴, 옥색 도포, 검은 갓
- 왕: 20대 초반, 단정하고 엄한 얼굴, 붉은 곤룡포와 익선관

9컷 (왼쪽 위부터 오른쪽으로, 줄 순서대로)
1. 궁궐 편전, 웅성거리며 서로 귓속말하는 신하들, 옥좌에 앉은 젊은 왕
2. 기와집 대청, 곱게 차려입은 여인이 남편 곁에 단정히 서 있다
3. 대문 앞, 남편이 손가락으로 밖을 가리키고 여인이 보따리를 든 채 돌아선다
4. 촛불 켜진 방, 꽃 병풍 앞에서 부채로 입가를 가리고 요염하게 미소 짓는 여인 (여인 얼굴은 컷 위쪽에), 창호지 문 밖에 남자의 그림자
5. 달밤, 갓을 깊이 눌러쓴 남자가 주위를 살피며 여인 집 쪽문으로 들어간다
6. 촛불 아래, 남자가 여인의 팔목을 잡고 붓을 든 채 무언가 말하는 얼굴 (남자 얼굴은 컷 위쪽에), 여인은 소매를 걷어 팔뚝을 내민다
7. 의금부 마당, 단령과 사모 차림 대신들이 줄줄이 불려 와 고개를 숙인다
8. 촛불에 비친 병풍 위로 여러 남자의 그림자가 겹쳐 보인다
9. 의금부 심문장, 관원이 문서를 펼쳐 읽고 여인이 무릎 꿇고 고개를 든다
```

### 2장 (10~18컷)
```
앞 그림과 같은 그림체·같은 인물로 한 장 더.
세로 2:3 이미지 한 장. 세로로 긴 컷 9개를 3줄 x 3칸 격자로, 컷 사이에 얇은 흰 테두리. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선·글자·번호 없이, 그림 속 글씨는 알아볼 수 없게 흐릿하게.
분위기: 조선 궁중 스캔들 드라마처럼 은은하고 관능적인 분위기. 노출 없이 모두 옷을 다 갖춰 입고, 촛불 빛·병풍 그림자·부채·눈빛으로만 표현. 잔혹한 장면 없이.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·마루·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
시대와 옷: 15세기 조선 전기. 여자는 엉덩이까지 오는 길고 넉넉한 저고리와 넓은 깃, 치마는 허리에, 머리는 둥글게 얹은머리(밤 장면은 반쯤 풀어 내린 머리). 왕은 붉은 곤룡포와 익선관. 관리는 단령과 검은 사모. 종친·양반 남자는 도포에 챙이 아주 넓지 않은 검은 갓. 백성은 흰 무명 옷.
금지: 조선 후기의 아주 짧고 꼭 맞는 저고리, 커다란 가체, 현대 개량 한복, 사극 드라마풍 과장 의상, 일본·중국 옷.
인물
- 여인: 30대, 눈매가 깊고 아름다운 얼굴, 붉은 입술, 자주색 긴 저고리와 남색 치마, 얹은머리에 금비녀
- 종친 남자: 30대, 갸름하고 매끈한 얼굴, 옥색 도포, 검은 갓
- 왕: 20대 초반, 단정하고 엄한 얼굴, 붉은 곤룡포와 익선관

9컷 (왼쪽 위부터 오른쪽으로, 줄 순서대로)
1. 편전, 붉은 곤룡포의 젊은 왕이 엄한 눈으로 말하는 얼굴 (왕 얼굴은 컷 위쪽에)
2. 낙엽 지는 가을 길, 흰 옷을 입은 여인이 포졸들 사이로 걸어가는 뒷모습
3. 사랑채에서 술잔을 기울이며 웃는 양반 남자들
4. 짐을 진 하인을 앞세우고 귀양길을 떠나는 남자, 표정은 태연하다
5. 사람 없는 방, 흐트러진 비단 이불 위에 남자의 검은 갓과 여인의 금비녀가 나란히 놓여 있다
6. 마을 어귀 붉은 정려문 앞, 흰 소복의 여인들이 고개 숙여 지나간다
7. 서고, 펼쳐진 두꺼운 옛 기록 책 (글씨는 알아볼 수 없게)
8. 촛불 아래 부채를 내리고 정면을 똑바로 바라보는 여인의 얼굴
9. 해 질 녘 궁궐 뜰, 작은 붉은 옷의 어린 왕자가 홀로 서 있는 뒷모습, 그림자가 길게 드리운다
```

## 드리미나용 (이번 편만, 영어, 한 장씩 두 번)
모델 GPT Image, 비율은 화면에서 2:3(세로). 1장 받은 뒤 2장. 글자 수 초과면 아래 '짧은 판'.

### 1장 (1~9컷)
```
One vertical 2:3 image: a 3x3 grid of 9 tall comic panels with thin white gutters, no text, no speech bubbles, no numbers. Korean historical webtoon illustration, ink lines with watercolor, semi-realistic faces. Mood: an elegant, alluring Joseon court scandal drama; everyone fully clothed, no exposure; allure shown only through candlelight, folding-screen shadows, a hand fan and glances. No violence. Each panel's lower third holds no people or key objects, but the scene continues softly into it, slightly paler; no white fog or blank strip.
Era: 15th-century early Joseon Korea. Women: long loose jeogori reaching the hips, wide collar, skirt at the waist, hair coiled up (half loose in night scenes). King: red royal robe and ikseongwan crown. Officials: dallyeong robe, black samo hat. Noblemen: dopo robe, black gat with a modest brim. NOT Chinese hanfu, NOT Japanese kimono, NOT late-Joseon short tight jeogori, NOT big wigs, NOT modern hanbok.
Characters: a beautiful woman in her 30s, deep eyes, red lips, purple long jeogori, navy skirt, gold hairpin. A royal-kinsman nobleman in his 30s, slim smooth face, jade dopo, black gat. A stern young king in his early 20s.
Panels, left to right, row by row:
1. Throne hall, officials whispering to each other, the young king on the throne
2. Tiled-house hall, the woman standing neatly beside her husband
3. At the gate, the husband points outside; the woman turns away holding a bundle
4. Candlelit room, the woman smiles alluringly behind a fan before a flower folding screen (her face in the upper part), a man's shadow on the paper door
5. Moonlit night, a man with his gat pulled low slips through her side gate, glancing around
6. Candlelight, the nobleman holds her wrist with a brush in hand, speaking (his face in the upper part); she rolls up her sleeve and offers her forearm
7. Court of inquiry yard, officials in dallyeong and samo summoned in a row, heads bowed
8. Several men's shadows overlapping on a candlelit folding screen
9. Interrogation, an official reads a document; the woman kneels and raises her head
```

### 2장 (10~18컷)
```
Same art style and same characters as the previous image. One vertical 2:3 image: a 3x3 grid of 9 tall comic panels with thin white gutters, no text, no speech bubbles, no numbers. Korean historical webtoon, ink and watercolor, semi-realistic faces. Elegant Joseon scandal mood, everyone fully clothed, no exposure, no violence. Lower third of each panel without people or key objects, scene continuing softly, slightly paler.
15th-century early Joseon Korea, same clothing rules. NOT Chinese hanfu, NOT Japanese kimono, NOT modern hanbok.
Panels, left to right, row by row:
1. Throne hall, the young king in red royal robe speaks with stern eyes (his face in the upper part)
2. Autumn road with falling leaves, the woman in plain white walking between guards, seen from behind
3. Noblemen laughing and drinking in a guest hall
4. A nobleman leaving for exile with a servant carrying luggage, calm face
5. An empty room, a man's black gat and a woman's gold hairpin side by side on a rumpled silk quilt
6. Village entrance, a red memorial gate for virtuous women, women in white walking past with heads bowed
7. Archive room, a thick old record book open (writing unreadable)
8. Candlelight, the woman lowers her fan and looks straight ahead
9. Palace yard at sunset, a small boy prince in red standing alone seen from behind, long shadow
```

### 드리미나 짧은 판 (글자 수 초과할 때)
1장
```
Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. 15th-century Joseon Korea: long jeogori, coiled hair, dopo, black gat, red royal robe. Not Chinese hanfu. Elegant scandal mood, fully clothed. Same woman throughout (purple jeogori, gold hairpin).
1 Officials whisper in throne hall, young king
2 Woman beside her husband in a hall
3 Husband points her out of the gate
4 Candlelit room, she smiles behind a fan, man's shadow on door
5 Man in gat slips through side gate at night
6 Nobleman writes on her forearm with a brush
7 Officials summoned, heads bowed
8 Men's shadows on a candlelit screen
9 She kneels at interrogation
```
2장
```
Same style and characters. Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. 15th-century Joseon Korea, not Chinese hanfu. Fully clothed.
1 Stern young king speaks, red robe
2 Woman in white walks between guards, autumn
3 Noblemen laughing over drinks
4 Nobleman leaves for exile, calm
5 Gat and gold hairpin on a rumpled silk quilt
6 Women in white pass a red memorial gate
7 Old record book open
8 She looks straight ahead by candlelight
9 Small boy prince alone in palace yard at sunset
```

## 드리미나 GPT Image 2.6용 (한국어, 한 장씩 두 번)
GPT 계열이라 한국어로 충분. 비율 2:3(세로). 1장 받은 뒤 같은 화면에서 2장.

### 1장 (1~9컷)
```
세로 2:3 이미지 한 장, 세로로 긴 컷 9개를 3x3 격자로, 컷 사이 얇은 흰 테두리. 글자·말풍선·번호 없음.
한국 역사 웹툰 삽화, 펜선과 수채, 반실사 얼굴. 조선 궁중 스캔들 드라마의 은은하고 관능적인 분위기, 모두 옷을 다 갖춰 입고 노출 없이 촛불·병풍 그림자·부채·눈빛으로만. 각 컷 아래 1/3은 인물 없이 배경이 옅게 이어지게.
15세기 조선 전기: 여자는 엉덩이까지 오는 긴 저고리와 얹은머리(밤엔 반쯤 풀린 머리), 왕은 붉은 곤룡포와 익선관, 관리는 단령과 사모, 양반은 도포와 검은 갓. 중국 한푸·일본 옷·짧은 저고리·가체·개량 한복 금지.
인물: 30대 아름다운 여인(자주 저고리, 남색 치마, 금비녀), 30대 종친 남자(옥색 도포, 갓), 20대 초 엄한 왕.
1 편전에서 귓속말하는 신하들, 옥좌의 젊은 왕
2 기와집 대청, 남편 곁에 단정히 선 여인
3 대문 앞, 남편이 밖을 가리키고 여인이 보따리 들고 돌아섬
4 촛불 방, 꽃 병풍 앞 부채로 입가 가리고 요염하게 웃는 여인(얼굴은 컷 위쪽), 창호지 문에 남자 그림자
5 달밤, 갓을 눌러쓴 남자가 주위 살피며 쪽문으로 들어감
6 촛불 아래 남자가 붓 들고 여인 팔목을 잡고 말함(남자 얼굴 위쪽), 여인은 소매 걷어 팔뚝을 내밂
7 의금부 마당, 줄줄이 불려 와 고개 숙인 대신들
8 촛불 비친 병풍에 겹친 여러 남자의 그림자
9 심문장, 관원이 문서 읽고 여인이 무릎 꿇고 고개를 듦
```

### 2장 (10~18컷)
```
앞 그림과 같은 그림체·같은 인물. 세로 2:3 이미지 한 장, 컷 9개 3x3 격자, 얇은 흰 테두리, 글자·말풍선 없음. 한국 역사 웹툰, 펜선과 수채. 은은한 스캔들 분위기, 옷 다 갖춰 입고 노출·잔혹 장면 없음. 각 컷 아래 1/3은 배경이 옅게 이어지게. 15세기 조선 전기 옷, 중국 한푸 금지.
1 편전, 붉은 곤룡포의 젊은 왕이 엄한 눈으로 말함(얼굴은 컷 위쪽)
2 낙엽 지는 가을 길, 흰 옷의 여인이 포졸 사이로 걷는 뒷모습
3 사랑채에서 술잔 들고 웃는 양반들
4 하인을 앞세우고 태연하게 귀양길 떠나는 양반
5 빈방, 흐트러진 비단 이불 위 검은 갓과 금비녀
6 마을 어귀 붉은 정려문 앞을 고개 숙여 지나는 흰 소복 여인들
7 서고, 펼쳐진 두꺼운 옛 기록 책(글씨 알아볼 수 없게)
8 촛불 아래 부채를 내리고 정면을 바라보는 여인
9 해 질 녘 궁궐 뜰, 붉은 옷의 어린 왕자 뒷모습, 긴 그림자
```
