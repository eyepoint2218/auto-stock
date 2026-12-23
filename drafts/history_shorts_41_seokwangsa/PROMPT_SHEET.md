# 이성계와 무학대사 서까래 꿈 쇼츠: 그림 프롬프트 (두 장)
지침: `drafts/history_yasa/IMAGE_GUIDE.md`. 시대는 1384년 고려 말(1~14컷), 15~18컷은 1392년 조선 건국 직후 (COSTUME.md '고려' 블록 + 15~18컷만 '조선 전기' 왕 옷).
인물 야사 편: 그림에 이름·글자 없이 (10컷 땅에 그은 王 모양은 굵은 선 네 개로만). 장수는 18컷 내내 같은 얼굴.
말풍선 컷: 8컷 장수(얼굴 위쪽), 11컷 스님(얼굴 위쪽).

## 순서
1. ChatGPT 새 대화에 아래 프롬프트를 한 번 보낸다. 이미지 1만 나오고 멈추면 같은 대화에 "이미지 2도 그려줘". (GPT 토큰이 없으면 아래 바이트댄스 짧은 판)
2. 18컷이 한 장에 몰리면 "다시 그려줘. 1~9컷만, 3줄 x 3칸, 이미지 하나"처럼 그 장만 다시 부탁한다.
3. 두 장을 올려 주면 내용을 보고 나눈다:

       python -m screendaily split-sheet 1장.png --grid 3x3 --out drafts/history_shorts_41_seokwangsa/img --names s01,s02,s03,s04,s05,s06,s07,s08,s09
       python -m screendaily split-sheet 2장.png --grid 3x3 --out drafts/history_shorts_41_seokwangsa/img --names s10,s11,s12,s13,s14,s15,s16,s17,s18

## ChatGPT 프롬프트 (그대로 복사)
```
이미지를 2개 따로 만들어줘. 이미지 1 = 1~9컷, 이미지 2 = 10~18컷.
각 이미지는 세로 2:3, 세로로 긴 컷 9개를 3x3 격자로. 18컷을 한 이미지에 넣지 마. 한 컷 안을 작은 칸으로 나누지 마.
한국 역사 웹툰 삽화, 펜선과 수채 채색, 반실사 얼굴. 말풍선·글자 없이.
각 컷 아래 1/3에는 인물·중요한 물건을 두지 않는다. 다만 비워 두지 말고, 위의 그림(바닥·땅·배경·옷자락)이 아래로 자연스럽게 이어지면서 색만 조금 옅어지게. 흰 안개·빈 종이·흰 띠로 채우지 마.
[시대와 옷] 1~14컷은 1384년 고려 말. 장수는 붉은 철릭 같은 고려 무장 옷과 허리띠, 바깥에서는 쇠 투구와 비늘 갑옷, 집 안에서는 흰 포에 머리를 틀어 올린 상투. 스님은 삭발, 회색 승복에 붉은 가사. 백성 남자는 흰 저고리와 바지에 두건. 15~18컷은 1392년 조선 건국: 같은 장수가 왕이 되어 붉은 곤룡포와 익선관.
[복식 금지] 1~14컷에 조선 갓, 도포, 쪽머리 금지. 일본 기모노·사무라이 갑옷, 중국 청나라 옷·변발, 몽골 변발, 현대 개량 한복 금지. 두 이미지 모두 같은 그림체·같은 인물, 장수는 18컷 내내 같은 얼굴.

인물
- 장수: 40대 후반, 각진 얼굴, 짙은 눈썹, 검은 수염, 다부진 몸. 15~18컷은 50대 후반 왕
- 스님: 50대 후반, 마르고 깊은 눈, 흰 눈썹이 섞인 온화한 얼굴, 삭발

[이미지 1]
1. 밤, 고려의 방 안, 이불 위에서 이마에 땀을 흘리며 잠든 장수
2. 꿈: 푸른 달빛 속 다 쓰러져 가는 낡은 집 안에 홀로 선 장수
3. 꿈: 무너지는 집에서 서까래 세 개를 가로로 나란히 등에 지고 걸어 나오는 장수, 정면 모습 (가로 서까래 셋과 세로로 선 사람)
4. 꿈: 꽃잎이 우수수 떨어지는 꽃나무
5. 꿈: 둥근 청동 거울이 산산이 깨진다
6. 잠에서 깬 장수가 어두운 방에 앉아 생각에 잠긴다
7. 깊은 산 바위 토굴 앞에서 좌선하는 스님
8. 산길을 올라 토굴 앞에 선 장수가 스님에게 묻는 얼굴 (장수 얼굴 위쪽)
9. 말없이 장수를 바라보는 스님의 얼굴 가까이

[이미지 2]
10. 스님이 흙바닥에 나뭇가지로 굵은 가로줄 셋과 가운데 세로줄 하나를 긋는다, 장수가 내려다본다
11. 미소 지으며 말하는 스님 (스님 얼굴 위쪽)
12. 꽃이 진 가지에 작은 열매가 맺혀 있다
13. 깨진 거울 조각들에서 빛과 울림이 퍼져 나간다
14. 깊은 산속, 목수들이 기와 절을 짓고 있다
15. 궁궐 앞, 붉은 곤룡포와 익선관의 왕(같은 장수 얼굴), 엎드린 신하들
16. 왕과 스님이 마주 앉아 차를 나눈다
17. 안개 낀 깊은 산 속 기와 절의 전경
18. 새벽, 높은 언덕에서 산과 성곽을 내려다보는 곤룡포 차림 왕의 뒷모습
```

## 바이트댄스(드리미나·Seedream)용 짧은 판 (한 장씩 두 번, 비율 2:3 세로)
1장
```
Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. 1384 late Goryeo Korea: general in red Goryeo military robe, topknot; monk shaved head, gray robe, red kasaya. Not Chinese, not Japanese, no Joseon gat. Same general throughout.
1 General asleep at night, sweating
2 Dream: general alone in a ruined old house
3 Dream: he walks out carrying three rafters horizontally on his back
4 Dream: petals falling from a blossom tree
5 Dream: a round bronze mirror shatters
6 He sits awake in the dark, thinking
7 Monk meditating at a mountain cave
8 General at the cave asks the monk
9 Close-up, the monk silently gazing
```
2장
```
Same style and characters. Vertical 2:3, 3x3 grid of 9 comic panels, no text. Korean webtoon, ink and watercolor. Goryeo Korea, not Chinese, not Japanese.
1 Monk draws three horizontal lines and one vertical line in the dirt with a stick
2 Monk smiles and speaks
3 Small fruits on a branch after the blossoms fell
4 Light and echo spread from broken mirror pieces
5 Carpenters building a temple in deep mountains
6 Same general now king in red royal robe before a palace, officials bowing
7 King and monk sit facing each other with tea
8 Misty mountain temple
9 Dawn, the king seen from behind overlooking mountains and city walls
```
