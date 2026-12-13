# 1편 「왕을 버린 장수들」 GPT·시댄스 프롬프트

**화풍: 삽화체** (펜 선 + 수채, 역사 그래픽노블 느낌, 2026-12-13 변경. 기준 그림 `style_ref/`). 이미 받은 그림은 아래 「이미 받은 그림을 삽화로 바꾸기」로 바꾸는 것을 권한다.

**쓰는 법**
- 아래 프롬프트에는 `BIBLE.md` 의 화풍 문구와 시트 형식 문구가 이미 들어 있다. 코드 칸 하나를 통째로 복사해 GPT에 붙여 넣으면 된다.
- 0번에서 받은 인물 기준 그림을 1~6번 생성 때 함께 첨부한다. 화풍 참고 그림(`style_ref/` 중 1장)도 함께 첨부하면 화풍이 더 잘 맞는다.
- 받은 시트는 `ep01/sheets/s1.png` ~ `s6.png` 로 저장한다. 자르기와 영상 조립은 `README.md` 를 본다.

GPT 생성 횟수: 인물 기준 1장(시즌 1회) + 시트 6장.

---

## 0. 인물 기준 시트 (시즌 첫 편에서 1회)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.

Character reference sheet: ONE landscape image (1536x1024), 2x2 grid of four equal panels separated by thin white lines, plain dark warm-grey background in each panel, each character shown from the knees up, facing slightly to the side, neutral expression, mouth closed.
Panel 1 (top-left): Gungye, a gaunt man in his 50s, his left eye closed by an old scar (no eyepatch), wearing a long dark purple monk-like robe and a pointed golden cap.
Panel 2 (top-right): Wang Geon, a sturdy man in his early 40s with a short neat beard, wearing a dark indigo round-collared official robe (dallyeong) and a black bokdu hat.
Panel 3 (bottom-left): the same Wang Geon in black lamellar armor with a dark red cloak, no helmet.
Panel 4 (bottom-right): Lady Yu, a calm woman in her 30s, hair in a neat high bun, wearing a pale ochre long jacket over a high-waisted skirt with a silk shawl.
```

---

## 1. 시트 1 — 철원의 궁예 (c01~c04)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character reference for Gungye.
Panel 1: Wide establishing shot of a 10th-century Korean palace complex at Cheorwon at dawn, wooden halls with grey tiled roofs on a plain surrounded by low mountains, morning mist.
Panel 2: Gungye seated on a raised wooden throne in a dim hall, his scarred closed left eye visible, cold stare, candle light from the side.
Panel 3: Gungye standing before kneeling courtiers, wearing his pointed golden cap and purple robe, raising one hand like a Buddha, incense smoke, two young boys in silk robes standing behind him.
Panel 4: Rows of officials in round-collared robes and bokdu hats bowing low on a stone courtyard, faces tense and fearful, guards with spears at the edges.
```

## 2. 시트 2 — 왕비 강씨 (c05~c08)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character reference for Gungye. Night interior of the palace, cold blue light with warm candles.
Panel 1: Queen Kang, a dignified woman in her 30s in red silk with gold ornaments, kneeling before Gungye and bowing her head, earnestly appealing.
Panel 2: Close shot of Gungye glaring down, his face half in shadow, the single open eye narrowed with suspicion.
Panel 3: Only shadows on a paper screen: a tall figure raising an iron rod above a kneeling figure. No blood, no gore, symbolic and restrained.
Panel 4: An empty royal chamber at night, an overturned cup and a fallen gold hairpin on the wooden floor, a single candle burning out.
```

## 3. 시트 3 — 의심받는 왕건 (c09~c12)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character references for Gungye and Wang Geon.
Panel 1: A fleet of wooden Korean warships with square sails on a grey sea along a southwestern coastline, Wang Geon in lamellar armor standing at the bow of the lead ship.
Panel 2: Inside the throne hall, Gungye seated high and pointing at Wang Geon, who stands below in his indigo robe, calm but alert; courtiers lining the walls.
Panel 3: A young scribe (Choe Eung, thin, green round-collared robe, bokdu hat) stepping down into the courtyard to pick up a brush he dropped, glancing sideways at Wang Geon as he passes close to him.
Panel 4: Wang Geon prostrate on the floor before the throne, forehead to the ground, while Gungye on the throne leans back laughing silently, a servant bringing a saddle decorated with gold and silver.
```

## 4. 시트 4 — 918년 6월의 밤 (c13~c16)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character references for Wang Geon (indigo robe, then armor) and Lady Yu. Summer night, a nobleman's wooden house in Cheorwon, warm candle light.
Panel 1: Four armored generals in dark red cloaks (Hong Yu, Bae Hyeon-gyeong, Sin Sung-gyeom the largest of them, Bok Ji-gyeom) quietly entering a courtyard gate at night, one holding a covered lantern.
Panel 2: The four generals kneeling on the floor of a room, facing Wang Geon in his indigo robe, who sits upright and raises a hand to refuse, stern expression.
Panel 3: Lady Yu stepping out from behind a hanging curtain, holding black lamellar armor in both hands and lifting it onto Wang Geon's shoulders, determined calm face, candle light.
Panel 4: Wang Geon in black lamellar armor and red cloak walking out through the gate, surrounded by the four generals, men with torches gathering in the dark street beyond.
```

## 5. 시트 5 — 궁예의 최후 (c17~c20)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character reference for Gungye.
Panel 1: High wide shot at night: a huge crowd of soldiers and townspeople with torches flowing through streets toward a palace gate, more than ten thousand people, flames and smoke.
Panel 2: Gungye, no longer wearing his golden cap, dressed in plain rough commoner clothes, slipping out of a small north gate of the palace in the dark, looking back over his shoulder.
Panel 3: Gungye alone in a rocky mountain ravine at grey dawn, exhausted and hungry, crouching by the edge of a barley field and holding ears of barley.
Panel 4: Very wide distant shot of a lonely mountain path in Bupyeong at dusk, a few villagers' silhouettes surrounding one small figure far away. No blood, no violence shown, restrained and somber.
```

## 6. 시트 6 — 새 나라 (c21~c24)

```
Korean historical illustration set in the late 9th to early 11th century (late Unified Silla / early Goryeo). Detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic: fine black pen linework with light hatching, soft transparent watercolor wash over the lines, visible watercolor paper texture, semi-realistic proportions and expressive but natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red), rich background detail. Historically plausible clothing and architecture (wooden palaces with grey tiled roofs, round-collared dallyeong robes and bokdu hats for officials, lamellar armor for soldiers). Fill the whole frame with the scene: no dark gradient band, no border, no frame. No text, no letters, no numbers, no captions, no speech bubbles, no watermark, no modern objects.
Make ONE landscape image (1536x1024) divided into a 2x2 grid of four equal panels separated by thin straight white lines. Each panel is a separate wide cinematic shot. Keep the main subject in the vertical middle of each panel, because the top and bottom of each panel will be cropped to 16:9. Order: top-left = 1, top-right = 2, bottom-left = 3, bottom-right = 4. Keep the same characters, faces, costumes, lighting and color grade across all four panels. Do not draw numbers or labels. Characters do not speak: mouths closed or neutral, no shouting faces.
Use the attached character reference for Wang Geon.
Panel 1: Morning in the great hall (Pojeongjeon), Wang Geon in a royal red robe ascending the steps to the throne, rows of officials bowing on both sides, sunbeams through the doors.
Panel 2: A large silk banner and a royal seal on a lacquered table in the throne hall, scholars kneeling and writing on scrolls (no readable text on the banner or scrolls), symbolizing the new state name.
Panel 3: Old East Asian thread-bound books (soft paper covers stitched with thread, no leather or hardcover) and paper scrolls on a low dark wooden desk lit by a single candle, an ink stone and brush beside them, quiet and contemplative.
Panel 4: A silhouette of an armored warlord on horseback (Gyeon Hwon) on a hilltop to the south at sunset, banners behind him, ominous red sky.
```

---

---

## 이미 받은 그림을 삽화로 바꾸기 (구도 유지, 7장)

새로 그리는 것보다 이 방법을 권한다. 지금 그림의 구도와 인물 배치가 그대로 남아서 원고와 컷이 맞는다.
GPT에 **받았던 시트 한 장 + 화풍 참고 그림 1장(`style_ref/ref2_sea.png` 권장)**을 첨부하고 아래 프롬프트를 붙여 넣는다. 0번(인물 기준)부터 바꾸고, 1~6번은 바뀐 인물 기준 그림을 함께 첨부한다.
받은 그림은 전과 같은 이름(`sheets/s1.png` ~ `s6.png`, 인물 기준은 `sheets/ref_characters.png`)으로 보낸다.

```
Redraw the first attached image (the 2x2 sheet) in the illustration style of the other attached style-reference image. Keep EXACTLY the same layout: the same 2x2 grid of four panels separated by thin straight white lines, the same composition, camera angle, characters, poses, costumes and objects in each panel. Change only the rendering style. Do not copy the content of the style reference.
Style: detailed hand-drawn illustration like a high-quality Korean historical graphic novel, NOT photorealistic. Fine black pen linework with light hatching, soft transparent watercolor wash, visible watercolor paper texture, semi-realistic natural faces, clear natural light, fresh colors (sky blue, ochre, deep indigo, jade green, faded red).
Fill every panel completely: no dark gradient band, no border. Same size (1536x1024). No text, no letters, no numbers, no captions, no speech bubbles, no watermark.
```

---

## 시댄스 프롬프트 (1편에서는 쓰지 않음, 참고용)

시작 이미지는 자른 컷(`ep01/cuts/c15.png`, `c17.png`, `c21.png`, 1920×1080)을 쓴다. 받은 영상은 `ep01/videos/v15.mp4`, `v17.mp4`, `v21.mp4` 로 저장한다.
컷 길이: c15 15.2초, c17 9.0초, c21 10.6초. 가장 긴 c15를 10초, 나머지는 6초로 만든다. 영상이 짧으면 최대 1.6배까지 천천히 재생하고, 남는 시간은 마지막 장면을 멈춘 채 이어 간다.

### v15 — 유씨가 갑옷을 입혀 줌 (c15, 10초)
```
Slow cinematic push-in toward the couple. The woman gently presses and straightens the black lamellar armor on the man's shoulders; he slowly lifts his chin and takes a deep breath, eyes fixed ahead with resolve. Candle flames flicker, the sheer curtain on the left sways slightly. No one speaks, mouths stay closed, no lip movement. Keep faces, hairstyles and costumes exactly as in the image. Warm candle light, subtle film grain, no text.
```

### v17 — 궁궐로 향하는 횃불 행렬 (c17, 6초)
```
Slow crane shot rising and gliding forward over the crowd. The torch-carrying soldiers and townspeople surge toward the palace gate, banners wave, torch flames flicker, sparks and smoke drift up into the night sky. Faces are seen from behind, no one speaks, no shouting faces, no lip movement. Keep the palace architecture and costumes as in the image. Dark blue night, orange firelight, no text.
```

### v21 — 왕건 즉위 (c21, 6초)
```
Slow dolly forward following the man in the red dragon robe as he climbs the stone steps toward the golden throne, back to the camera. The officials on both sides remain bowed and bow slightly deeper in unison. Dust floats in the sunbeams from the windows. No one speaks, no lip movement, do not show the man's face. Keep costumes and architecture exactly as in the image. Warm morning light, no text.
```
