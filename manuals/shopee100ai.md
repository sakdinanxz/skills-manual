# shopee100ai — คู่มือ & สเปกฉบับสมบูรณ์ (60fps HyperFrames Shopee Affiliate Reel)

ไฟล์นี้รวบรวมระบบ **`shopee100ai` ทั้งหมด** สำหรับนำไปใช้งานบนคอมพิวเตอร์ (ใช้เป็น `SKILL.md` ใน Claude Code / Cursor / Antigravity หรือแนบเป็นบริบทให้ AI Coding Agent สร้างคลิป 9:16 60fps ด้วย **HyperFrames + GSAP** ได้ครบจบในไฟล์เดียว)

---

## 1. Visual & Audio Identity (Locked Baseline)

- **Canvas & Render:** `1080×1920` (9:16), **`60fps`**, HyperFrames `--quality looks` (CRF 16)
- **Typography:** `LINESeedSansTH_A_Bd.otf` (อยู่ใน `assets/fonts/LINESeedSansTH_A_Bd.otf`)
- **Color Palette (ล็อกโทนสี):**
  - Clean Studio / Cream Paper: `#F5F2EB` / `#FAF7F0`
  - Accent Orange (Shopee Energy): `#F25C2A`
  - Highlight Yellow: `#FACC15`
  - Dark Slate 3D Stage: `#12151E`
  - Clinical Proof Navy: `#0F172A`
  - Forest Green Grid Card: `#1E8E4A` (`72px` subtle white grid `rgba(255,255,255,0.12)`)
  - Dark Charcoal CTA Card: `#1A1A1A`
- **Audio Mix (สะอาด มีรสนิยม ไม่รก):**
  - **Voiceover (VO):** ตัดช่องว่างเงียบแบบ tight-cut (`silencedetect=noise=-28dB:d=0.20`, margin `0.05s`, micro-fade `12ms`) + normalize ที่ **`-14 LUFS`** (`loudnorm=I=-14:TP=-1.5:LRA=9`, 48kHz, 192k), `data-volume="1.0"`
  - **BGM:** `assets/sfx/retro_funk.mp3` (`Retro Funk1095`) ที่ `data-volume="0.085"` (กรณีไม่มี VO) หรือ **`data-volume="0.065"`** (กรณีมี VO)
  - **SFX (`data-volume="0.20"`–`"0.24"`):** วางเฉพาะจุดเปลี่ยนฉาก/จังหวะสำคัญเท่านั้น **ห้ามวางซ้อนทับกันใน `data-track-index` เดียวกัน**
    - `pop.mp3` (0.95s)
    - `whoosh.mp3` (1.10s)
    - `click.mp3` (0.28s)
    - `snap.mp3` (0.37s)
    - `boom.mp3` (0.45s)
    - `pipipi.mp3`

---

## 2. โหมดภาพทั้ง 4 แบบ (4 Visual Modes)

> **กฎการเลือกโหมด (MODE SELECTION RULE):**  
> ทุกครั้งที่ผู้ใช้เรียก `shopee100ai` โดยไม่ได้ระบุโหมด **ให้ถามผู้ใช้ก่อนเสมอ** ว่าต้องการโหมดไหนจาก 4 โหมดนี้:

1. **Mode A — Standard High-Converting Affiliate (`shopee100ai`)**
   - ใช้ **14 Locked Motion Styles** ครบทั้ง **7-Scene Conversion Arc** (Clean OS + Yellow Highlighter, Vox Torn Paper + Stop-Motion, 3D Tilt Glass + Props Beside Face, Seoul List Collage, Navy Polaroid + Bar Chart, Forest Green Grid + 3 Fanned Step Deck Cards, Price Drop Tag + Dark Charcoal CTA)
2. **Mode B — Mini-Documentary / Vox Science (`shopee100ai doc`)**
   - สไตล์สารคดีสั้น 20–45 วินาที โครง `CHAPTER 01..04 + FINAL VERDICT`, เคลื่อนกล้องแบบ Slow Ken Burns, ผสมภาพประกอบเชิงบรรณาธิการ/มาโคร (แนว Vox/NYT archival illustration + macro material photography สร้างด้วย AI image generator) เข้ากับภาพสินค้าจริงของผู้ใช้
3. **Mode C — Voxel / Minecraft 3D Scene (`shopee100ai craft`)**
   - สไตล์ 3D Voxel / Minecraft Shader 20–40 วินาที (สร้างฉากด้วย AI image generator) + วางสินค้าจริงซ้อน + Minecraft HUD
4. **Mode D — Live 60fps Animated Pixel-Art Cartoon (`shopee100ai pixel`)**
   - การ์ตูน Pixel-Art เคลื่อนไหวสด 60fps ด้วย HTML5 `<canvas>` 100% procedural (`135×240` native pixel art ขยาย 8× ด้วย `image-rendering: pixelated`) ขับเคลื่อนแบบ deterministic ด้วย GSAP `tl.time()` — ตัวละคร pixel กะพริบตา/โบกมือ, ฉากเลื่อน, ยานพาหนะเคลื่อนไหว, cutaway กลไกสด (ลูกสูบ, คราบสกปรกสลายตัว, ประกายฟ้า) + Inventory Popup สินค้าจริง & ซับ Karaoke
5. **Mode F — Noir Character-Driven Story / What-If (`golden-references/mode-f-noir-story.html`)**
   - สไตล์เล่าเรื่องสถานการณ์จำลอง / "จะเกิดอะไรขึ้นถ้า..." แบบภาพยนตร์ Noir 60fps บน HTML5 `<canvas>` + GSAP Virtual Camera:
     - **ตัวละครเงาดำ + ดวงตาขาวแสดงอารมณ์ (`drawPerson` + `drawWhiteEyes`)**: คงเงาดำเท่ๆ แต่แสดงรีแอคชันด้วยดวงตาขาว (ตกใจ / กังวล / หรี่ตา) และแสง Rim Light จากจอมือถือหรือหลอดไฟจ่อหน้า
     - **ห้ามใช้แผนที่แบนๆ หรือกล่อง Domino/ไดอะแกรมแบบสื่อการสอน**: ทุกฉากต้องเป็นภาพสถานที่จริงที่มีเอกลักษณ์ท้องถิ่น (เช่น เครนยักษ์ท่าเรือ, สายพานโรงงาน + เอฟเฟกต์กดปุ่ม `❚❚` หยุดเวลา, วงเวียน+ลิงบางแสน, ป้าย `PATTAYA city`, ประตูโรงเรียนปิดฉุกเฉิน, หน้าห้อง ER, ชั้นวางห้าง `SOLD OUT`, บ้านไฟตก, ตลาดประมง)
     - **เอาตัวละครและผู้คนลงไปเล่นในทุกสถานการณ์**: เห็นผู้คนเดือดร้อนจริง (เด็ก คนแก่ คนงาน ชาวประมง) ตัวเอกถือตะกร้าเปล่าหน้าชั้นสินค้าหมด หรือยกมือถือดูแสงจ่อหน้าแทนการโชว์แค่การ์ดข้อความ
6. **Mode F+ — Cinematic Light + Multi-Shot Film Grammar (`golden-references/mode-f-plus-cinematic.html`) — LOCKED CHANNEL EVOLUTION**
   - พัฒนาต่อยอดจาก Mode F โดย **คง DNA ความเท่ไร้เส้นขอบการ์ตูนหนา** (ห้ามใช้เส้นขอบดำหนาแบบการ์ตูนแฟลต!) แต่ยกระดับแสง บรรยากาศ และงานภาพยนตร์ให้สดชื่นและมีมิติ:
     - **Lighting & Atmospheric Depth:** แสง Golden Hour / Twilight / Sunbeams ลำแสงอาทิตย์, ฉากหลังสถานที่จริงหลายเลเยอร์ (ท้องฟ้า → ภูเขา/เมืองไกล → อาคาร+พร็อพกลาง → พื้น Perspective + เงา + ฝุ่นแสงลอย), Glass HUD & ซับคาราโอเกะคมๆ ไร้กล่องทึบ
     - **ตัวละคร Mode F+ (`drawModeFPlusChar`):** ทรงมินิมอลไร้เส้นขอบการ์ตูน สวมเสื้อแจ็กเก็ต/สตรีตแวร์โทนเท่ไล่เฉดแสงเงา (เช่น ส้มอิฐ `#E05A47`, เขียวมิ้นต์ตุ่น `#0D9488`, เสื้อกาวน์ขาว) + แว่นกันแดดดำสะท้อน Rim Light หรือตาขาวแสดงอารมณ์
     - **หลักการถ่ายทำ & แตกช็อตภาพยนตร์ (Multi-Shot Cinematography — ต้องใช้ผสมทุกเรื่อง!):**
       - **Establishing / Long Shot (LS):** มุมกว้างเปิดสถานที่ เห็นบรรยากาศเต็มเฟรมและสเกลตัวละคร
       - **Medium Shot (MS):** ครึ่งตัวเอวขึ้นไป สำหรับจังหวะเล่าเรื่องและบทสนทนา
       - **Over-The-Shoulder (OTS / ผ่าไหล่):** ไหล่/ศีรษะตัวละครระยะหน้าเบลอหรือเป็นเงาเข้มอยู่ขอบเฟรม พาไปโฟกัสรีแอคชันหน้าเพื่อนที่อยู่ตรงข้ามอย่างชัดลึก (Depth of Field)
       - **Close-Up / Extreme Close-Up (CU / ECU):** เจาะใกล้แว่นกันแดดสะท้อนแสง, ดวงตาขาวตกใจ, มือที่แอบเปลี่ยนท่า หรือจอมือถือ เพื่อกระแทกอารมณ์/มุกตลก
       - **Shot–Reverse-Shot & Cutaway:** สลับมุมกล้องไปมาระหว่างตัวละคร ไม่แช่มุมแบนสองคนยืนข้างกันตลอดคลิป
     - **Workflow Preferences (LOCKED):**
       - ส่งบทพากย์ ElevenLabs แบบ **ประหยัดเครดิต** (บีบอัดบรรทัด ไม่มีบรรทัดว่าง แท็กสั้น `<break time="0.3s"/>`)
       - ถ่าย **Snapshot Contact Sheet** ให้ผู้ใช้ตรวจแนวภาพก่อนเรนเดอร์จริงทุกครั้งเมื่อทดลองช็อต/สไตล์ใหม่
       - **ส่ง Path โฟลเดอร์และ Path ไฟล์ MP4 แบบก๊อปปี้ได้ตรงๆ ทุกครั้ง** หลังเรนเดอร์เสร็จ
7. **Mode G — `@TongRodStory` 16:9 Survival Story (`golden-references/mode-g-tongrod-16x9.html`)**
   - สไตล์เล่าเรื่องยาว YouTube แนวนอน `1920×1080` (`30fps`) แกะสูตรจากช่อง *ชาตินี้ต้องรอด* ผสมมุมกล้อง **POV / ECU / OTS ผ่าไหล่**:
     - **ตัวละคร Flat-Shaded ไร้เส้นขอบดำหนา (`drawTongRodChar`):** ผิวอุ่น แก้มชมพูระเรื่อ คิ้ว-ตา-ปากแสดงอารมณ์ชัด (ตาลอยกวนๆ / แว่นดำ / แว่นสายตา) ชุดอาชีพ-เสื้อฮาวาย-ป้ายชื่อแยกตัวละครชัดเจน
     - **Game-System UI Modals:** การ์ดกระจกฝ้าเรืองแสง (`✦ เลือกโหมด`, `LEVEL UP`, `✦ กฎเหล็ก/คำเตือน`), ข้อความกระแทกเอียง `-4°` สีเหลือง/แดงขอบดำหนา, มุมซ้ายบน `วันที่ + สถิติ`, มุมขวาบนชื่อตอน, ซับด้านล่าง `36px` กะทัดรัด
     - **ฉากหลังวาดเต็มเฟรมหลายเลเยอร์ + ตัดอารมณ์แสงอุ่นกับพายุฝน** และแบ่งผลิตคลิปยาว 10 นาทีเป็น **5 พาร์ต × ~2 นาที** เพื่อความเสถียรของเสียง ElevenLabs และความเร็วในการเรนเดอร์ก่อนต่อไฟล์ด้วย FFmpeg
8. **Mode I — Three.js 2.5D/3D Warm Thai Diorama (`shopee100ai diorama` / `Mode I` — `golden-references/mode-i-threejs-diorama/`)**
   - **คำสั่งเรียกใช้ (Trigger Aliases):** `shopee100ai diorama`, `Mode I`, `โหมด I`, `PromptKUB 3D`, `3D diorama`
   - **สไตล์ภาพ & วัสดุ Three.js r186 (`WebGLRenderer`):** ฉากไดโอรามา 2.5D/3D บรรยากาศถนนไทยแดดบ่ายอุ่นๆ (แรงบันดาลใจสไตล์ PromptKUB ชาเย็นหน้าโรงเรียน) แบบภาพประกอบแมตต์ไร้เส้นขอบดำหนา ผสมมิติกล้องจริง (Parallax / Push-In / Close-Up / 3/4 Orbit):
     - **Material Stack (ล็อกตาม `/threejs-materials` r186):** `MeshStandardMaterial` (ปูน/ไม้/ถนน/ทางม้าลาย + linear paper-grain `bumpMap` / `roughnessMap`), `MeshPhysicalMaterial` (โหลแก้วใส `transmission: 0.95, ior: 1.5, clearcoat: 1.0` หักเหของเหลว/น้ำแข็งที่อยู่ **opaque pass** ด้านใน, ผ้าร่ม `sheen: 0.65`, สีรถมอเตอร์ไซค์ `clearcoat: 0.85`), `MeshToonMaterial` + `RedFormat NearestFilter DataTexture` (พุ่มไม้เพนต์), `MeshLambertMaterial` (ตัวละครนักเรียน/แม่ค้า/รั้ว), `Line2 + LineMaterial` (สายไฟพาดหน้ากว้างจริงเป็นพิกเซล), `ShaderMaterial` (ท้องฟ้าไล่เฉดแดดบ่าย + แสงลอดใบไม้ `dappleOverlay` ขยับตามลม), `ShadowMaterial` (เงาพื้นโทนน้ำตาลอุ่น), และ `MeshBasicMaterial` โบเก้ใบไม้ระยะหน้า (`depthWrite: false`)
     - **2 โหมดการทำงานในชุดเดียวกัน (พร้อมพัฒนาต่อ):**
       - **Dev Sandbox (`index.html` + `src/main.js`):** รัน `npm run dev` เพื่อหมุนกล้อง, คลิกตรวจวัสดุ (Material Inspector), สลับโหมด **Illustrated / Cel Toon / Normals**, และปรับสไลเดอร์สดๆ
       - **HyperFrames 9:16 60fps Render (`hyperframes-template.html` + `src/renderAt.js`):** ขับเฟรมแบบ deterministic ด้วย `window.__timelines["root"]` + `renderAt(t)` พร้อมสคริปต์มุมกล้องหลายช็อต + ซับ `LINESeedTH` Karaoke + เสียง VO/BGM/SFX ตามมาตรฐาน `shopee100ai`

---

## 3. รายละเอียด 14 Locked Motion Styles — 7-Scene Conversion Arc (Mode A)

นำข้อความ ตัวเลข สเปก สี/ตัวเลือก และรูปสินค้าทั้งหมดมาจากภาพสินค้าและลิงก์ Shopee ที่ผู้ใช้ส่งมา:

1. **Scene 1 — Hook**
   - **`[GHOST-01: Clean OS (Apple-Ad Frame)]`**: หน้าต่าง OS มุมโค้งสไตล์มินิมอล มีจุด macOS 3 จุด, URL pill, เงาสตูดิโอ, ซูมหายใจเบาๆ (`1.00 → 1.07`) พร้อมรูป Hero สินค้า
   - **`[TXT-07: Yellow Highlighter Sweep]`**: แถบไฮไลต์สีเหลือง `#FACC15` ปาดจากซ้ายไปขวา (`scaleX: 0 → 1`) ด้านหลังประโยคจุดขายหลัก
2. **Transition #1 → Scene 2 — Problem / Trend Proof**
   - **`[TRN-03: Light Leak Warm Flash]`**: แสงแฟลชสีทองอุ่นแบบ radial screen-blend (`opacity: 0 → 0.95 → 0`)
   - **`[CARD-18: Vox Torn Paper News Card]`**: การ์ดหนังสือพิมพ์สีครีม ตัดขอบฉีกด้วย `clip-path`, แบดจ์เหลือง `BEAUTY/PRODUCT REPORT`, พาดหัวมีเส้นขอบซ้ายสีส้ม
   - **`[MIMIC-05: Paper Cut-Out Stop-Motion]`**: สติกเกอร์โพลารอยด์/ตัดกระดาษแปะเทป 2 ชิ้น ขอบประ ขยับเอียงจังหวะ `steps(1)` แบบ stop-motion + ป้ายแสตมป์ลอย
3. **Scene 3 — Hero Product 3D Showcase**
   - **`[3D-03: 3D Tilt Glass Product Card]`**: การ์ดกระจกฝ้าใน `perspective: 1200px` เอียงนุ่มนวล (`rotateY: -8° → +9°`, `rotateX: 4° → -4°`) พร้อมแสงสะท้อนเฉียง (specular sheen sweep)
   - **`[GHOST-04: Face RESULT (Props Beside Face)]`**: แบดจ์สเปกกระจกเข้ม + การ์ดเจาะดีเทลวางรอบขอบจออย่างสะอาด **ห้ามบังใบหน้าคน/ตัวสินค้าเด็ดขาด**
4. **Transition #2 → Scene 4 — Lifestyle & Use Cases**
   - **`[TRN-03: Light Leak Warm Flash]`**
   - **`[GHOST-02: Seoul List (Fast B-Roll Collage)]`**: ลิสต์ตัวเลขสไตล์ Editorial (`01`–`04`) พร้อมชิปด้านบน และคอลลาจ 4 รูปซ้อนทับกันเด้งเข้าตามจังหวะ
5. **Scene 5 — Proof & Clinical / Spec Data**
   - **`[GHOST-03: RESULT Style (Navy + Polaroid)]`**: พื้นหลัง Deep Navy `#0F172A` พร้อมกรอบ Polaroid เงาเอียง 2 ใบปักหมุดด้านบน
   - **`[CARD-16: Animated Bar Chart]`**: การ์ดข้อมูลกระจกฝ้าใต้ Polaroid มีกราฟแท่งแนวนอน 4 แท่งไล่สี (`scaleX: 0 → 1`) วิ่งตามตัวเลขที่พูดทีละข้อ
6. **Scene 6 — 3-Step / 3-Point Summary**
   - **`[CARD-03: Green Grid + 3 Fanned Cards]`**: พื้นหลังตารางสีเขียวเข้ม `#1E8E4A`, ป้ายหัวข้อสีส้มอยู่เหนือการ์ดขาวกางพัด 3 ใบ (`-5°`, `0°`, `+5°`), ตั้ง `padding-bottom: 220px` เพื่อไม่ให้ทับซับไตเติล; การ์ดแต่ละใบขยาย (`1.09x`) เมื่อพูดถึง
   - **`[GHOST-07: Step Deck (Giant Italic Numerals)]`**: ตัวเลขเอียงขนาดใหญ่ `01`, `02`, `03` วางยึดหัวการ์ดแต่ละใบ
7. **Transition #3 → Scene 7 — Price Drop & Shopee CTA**
   - **`[TRN-03: Light Leak Warm Flash]`**
   - ตารางตัวเลือกสี/รุ่น 4 คอลัมน์บนพื้น Dark Charcoal `#1A1A1A`
   - **`[CARD-13: Price Drop Tag]`**: ราคาปกติถูกขีดฆ่าด้วยเส้นสีส้ม (`scaleX: 0 → 1`) → ราคาโปรสีเหลือง `#FACC15` เด้งขึ้นมา + ปุ่มตะกร้าส้ม Shopee เต้นเป็นจังหวะ (`กดตะกร้าส้มเลย!`)
- **Global Overlay (ตลอดทั้งคลิป):**
  - **`[TXT-04: Karaoke Word Highlight]`**: ตำแหน่ง `top: 1580px`, ขนาด `52px–54px`, ฟอนต์ `LINESeedTH` สีขาว ขอบดำ `-webkit-text-stroke: 3.5px #111111`, แบ่งเป็นท่อนสั้น 1–3 คำ, เข้าด้วย Rising Blur-In, และไฮไลต์ทีละคำเป็นสีเหลือง `#FACC15` + เด้ง `1.08x`

---

## 4. ขั้นตอนการผลิต (Voice-First Single-Pass — ค่าเริ่มต้น)

> **USER PREFERENCE (LOCKED):**  
> **เขียนและส่งสคริปต์พากย์เสียง ElevenLabs (ภาษาไทย) ให้ผู้ใช้ก่อนเสมอ** ก่อนเริ่มสร้าง/เรนเดอร์วิดีโอ (ยกเว้นผู้ใช้สั่งขอพรีวิวแบบไม่มีเสียงก่อน) เพื่อให้ผู้ใช้สร้างเสียงแล้วส่งไฟล์ MP3 กลับมา จากนั้นจึงซิงก์และเรนเดอร์มาสเตอร์ 60fps จบในรอบเดียว ไม่เสียเวลาเรนเดอร์ซ้ำ

### Step 1: วิเคราะห์สินค้า & ส่งสคริปต์ ElevenLabs VO ก่อน
1. ตรวจสอบรูปสินค้าที่ผู้ใช้อัปโหลด (และลิงก์ Shopee ถ้ามี)
2. ส่ง **สคริปต์พากย์ภาษาไทยพร้อมก๊อปปี้ 2 เวอร์ชัน** ในแชททันที (และบันทึกไฟล์ `elevenlabs_vo_script.txt`):
   - **Variant 1 (SSML `<break time="0.15s" />` / `0.25s`):** สำหรับ Eleven Multilingual v2 / Flash v2.5
   - **Variant 2 (Clean line-break pacing):** สำหรับ Eleven v3
   - **กฎการออกเสียง:** สะกดตัวเลขและชื่อแบรนด์ภาษาอังกฤษเป็นคำอ่านภาษาไทยให้หมด เพื่อให้ ElevenLabs อ่านออกเสียงได้ชัดเจนเป็นธรรมชาติ
3. **หยุดรอ** ให้ผู้ใช้ส่งไฟล์ MP3 ที่เจนจาก ElevenLabs กลับมา

### Step 2: ซิงก์เสียง & เรนเดอร์มาสเตอร์ 60fps รอบเดียวจบ
1. คัดลอกไฟล์ MP3 ของผู้ใช้ไปไว้ที่ `assets/vo_raw.mp3`
2. ถอดเสียงเป็น SRT ด้วย `whisper-cli` (ใช้ `-ng` บน CPU เพื่อกันปัญหา Metal OOM):
   ```bash
   whisper-cli -ng -m /path/to/ggml-large-v3-turbo-q5_0.bin -l th -osrt -of assets/vo_raw assets/vo_raw.mp3
   ```
3. รันสคริปต์ `tight_cut_vo.py` เพื่อตัดช่องว่างเงียบ + normalize `-14 LUFS` → ได้ `assets/vo_tight.mp3` และแผนที่เวลา `assets/vo_tight_map.json`
4. จัดเตรียมไฟล์ในโฟลเดอร์โปรเจกต์:
   - `assets/fonts/LINESeedSansTH_A_Bd.otf`
   - `assets/sfx/*.mp3` (`retro_funk.mp3`, `pop.mp3`, `whoosh.mp3`, `click.mp3`, `snap.mp3`, `boom.mp3`, `pipipi.mp3`)
   - รูปสินค้าทั้งหมดใน `assets/`
   - (เฉพาะ Mode B / C) สร้างภาพประกอบ editorial / voxel เพิ่มเติมตามสคริปต์
5. สร้าง `hyperframes.json` และ `index.html`:
   - ตั้ง `data-duration` ของ `#root` ให้เท่ากับความยาว `vo_tight.mp3` + `0.33s` tail
   - ใส่ `<audio id="vo-main" src="assets/vo_tight.mp3" data-volume="1.0">` และ `bgm-retro` ที่ `data-volume="0.065"`
   - ซิงก์ทุกฉาก, กราฟแท่ง, การ์ดพัด, SFX และคำ Karaoke ทุกคำ (แก้คำผิดจาก Whisper ให้ตรงสคริปต์จริง) ตาม timestamp ใน `assets/vo_tight_map.json`
6. ตรวจสอบภาพก่อนเรนเดอร์จริงด้วย `npx hyperframes snapshot` ตามฉากสำคัญเพื่อให้แน่ใจว่าไม่มีข้อความ/องค์ประกอบทับซ้อน
7. เรนเดอร์มาสเตอร์ 60fps (`*_60fps_vo.mp4`), สร้าง `contact_sheet_vo.jpg` ตรวจความเรียบร้อย แล้วเปิดไฟล์ MP4 ให้ผู้ใช้

---

## 5. สิ่งที่ต้องติดตั้งบนคอมพิวเตอร์ (Setup Checklist)

เพื่อให้รัน `shopee100ai` บนคอมเครื่องใหม่ได้ครบทุกขั้นตอน:

1. **Node.js (v20+)** และ **HyperFrames**:
   ```bash
   npx hyperframes --version
   ```
2. **FFmpeg & FFprobe** (ต้องอยู่ใน PATH):
   - macOS: `brew install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`
3. **Python 3** (ใช้รัน `tight_cut_vo.py`)
4. **whisper.cpp (`whisper-cli`) + โมเดลภาษาไทย**:
   - macOS: `brew install whisper-cpp`
   - ดาวน์โหลดโมเดล `ggml-large-v3-turbo-q5_0.bin` เก็บไว้ เช่น `~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin`
5. **Assets ที่ต้องก๊อปปี้ติดเครื่องไปด้วย:**
   - ฟอนต์: `assets/fonts/LINESeedSansTH_A_Bd.otf`
   - เสียง BGM & SFX:
     - `assets/sfx/retro_funk.mp3`
     - `assets/sfx/pop.mp3`
     - `assets/sfx/whoosh.mp3`
     - `assets/sfx/click.mp3`
     - `assets/sfx/snap.mp3`
     - `assets/sfx/boom.mp3`
     - `assets/sfx/pipipi.mp3`

### โครงสร้างโฟลเดอร์ต่อ 1 โปรเจกต์
```text
my-product-reel/
├── hyperframes.json
├── index.html
├── tight_cut_vo.py
├── elevenlabs_vo_script.txt
├── assets/
│   ├── fonts/
│   │   └── LINESeedSansTH_A_Bd.otf
│   ├── sfx/
│   │   ├── retro_funk.mp3
│   │   ├── pop.mp3
│   │   ├── whoosh.mp3
│   │   ├── click.mp3
│   │   ├── snap.mp3
│   │   ├── boom.mp3
│   │   └── pipipi.mp3
│   ├── product_01.jpg ...
│   ├── vo_raw.mp3
│   ├── vo_raw.srt
│   ├── vo_tight.mp3
│   └── vo_tight_map.json
└── renders/
    ├── final_60fps_vo.mp4
    └── contact_sheet_vo.jpg
```

---

## 6. ไฟล์โค้ดพร้อมใช้งาน (Copy-Paste Ready)

### 6.1 `hyperframes.json`
```json
{
  "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
  "paths": {
    "blocks": "compositions",
    "components": "compositions/components",
    "assets": "assets"
  },
  "media": {
    "autoProxy": false
  }
}
```

### 6.2 `tight_cut_vo.py` (Portable — รันจากโฟลเดอร์โปรเจกต์ได้เลย)
```python
import json, os, re, subprocess, sys

BASE = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
RAW = os.path.join(BASE, "assets", "vo_raw.mp3")
SRT = os.path.join(BASE, "assets", "vo_raw.srt")
OUT_MP3 = os.path.join(BASE, "assets", "vo_tight.mp3")
OUT_MAP = os.path.join(BASE, "assets", "vo_tight_map.json")

# 1. Get duration
dur = float(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", RAW
]).decode().strip())

# 2. Detect silences (-28dB, >= 0.20s)
proc = subprocess.run([
    "ffmpeg", "-i", RAW, "-af", "silencedetect=noise=-28dB:d=0.20", "-f", "null", "-"
], capture_output=True, text=True)

silences = []
cur_start = None
for line in proc.stderr.splitlines():
    m1 = re.search(r"silence_start:\s*([0-9.]+)", line)
    m2 = re.search(r"silence_end:\s*([0-9.]+)", line)
    if m1:
        cur_start = float(m1.group(1))
    elif m2 and cur_start is not None:
        silences.append((cur_start, float(m2.group(1))))
        cur_start = None
if cur_start is not None:
    silences.append((cur_start, dur))

# 3. Build speech intervals with 0.05s natural margin
MARGIN = 0.05
speech = []
pos = 0.0
for s_start, s_end in silences:
    seg_start = max(0.0, pos - MARGIN if pos > 0 else 0.0)
    seg_end = min(dur, s_start + MARGIN)
    if seg_end - seg_start >= 0.15:
        speech.append([seg_start, seg_end])
    pos = s_end
if dur - pos >= 0.15:
    speech.append([max(0.0, pos - MARGIN), dur])

# Merge overlapping segments
merged = []
for seg in speech:
    if merged and seg[0] <= merged[-1][1] + 0.02:
        merged[-1][1] = max(merged[-1][1], seg[1])
    else:
        merged.append(seg)

# 4. Build ffmpeg filter_complex with 12ms micro-fades + loudnorm -14 LUFS
parts = []
concat_in = []
tight_cursor = 0.0
seg_map = []
for i, (a, b) in enumerate(merged):
    d = b - a
    fade_out_st = max(0.0, d - 0.012)
    parts.append(
        f"[0:a]atrim=start={a:.4f}:end={b:.4f},asetpts=PTS-STARTPTS,"
        f"afade=t=in:st=0:d=0.012,afade=t=out:st={fade_out_st:.4f}:d=0.012[a{i}]"
    )
    concat_in.append(f"[a{i}]")
    seg_map.append({
        "orig_start": a, "orig_end": b,
        "new_start": tight_cursor, "new_end": tight_cursor + d
    })
    tight_cursor += d

fc = ";".join(parts) + f";{''.join(concat_in)}concat=n={len(merged)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=9[out]"
subprocess.check_call([
    "ffmpeg", "-v", "error", "-y", "-i", RAW,
    "-filter_complex", fc, "-map", "[out]",
    "-ar", "48000", "-b:a", "192k", OUT_MP3
])

new_dur = float(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1", OUT_MP3
]).decode().strip())

def map_time(t):
    for s in seg_map:
        if t <= s["orig_start"]:
            return s["new_start"]
        if s["orig_start"] <= t <= s["orig_end"]:
            return s["new_start"] + (t - s["orig_start"])
    return new_dur

# 5. Parse SRT and map to tight timeline
def parse_ts(ts):
    h, m, s_ms = ts.split(":")
    s, ms = s_ms.split(",")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000.0

raw_blocks = open(SRT, encoding="utf-8").read().strip().split("\n\n")
phrases = []
for b in raw_blocks:
    lines = b.strip().splitlines()
    if len(lines) >= 3:
        m = re.match(r"(\d\d:\d\d:\d\d,\d\d\d)\s*-->\s*(\d\d:\d\d:\d\d,\d\d\d)", lines[1])
        if m:
            st = parse_ts(m.group(1))
            en = parse_ts(m.group(2))
            phrases.append({
                "idx": int(lines[0]),
                "orig_start": round(st, 3),
                "orig_end": round(en, 3),
                "start": round(map_time(st), 3),
                "end": round(map_time(en), 3),
                "raw_text": " ".join(lines[2:]).strip()
            })

out = {
    "orig_duration": round(dur, 3),
    "tight_duration": round(new_dur, 3),
    "segments": len(merged),
    "phrases": phrases
}
with open(OUT_MAP, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print(f"Orig: {dur:.2f}s -> Tight: {new_dur:.2f}s ({len(merged)} segments)")
for p in phrases:
    print(f"{p['idx']:02d} [{p['start']:5.2f} -> {p['end']:5.2f}] {p['raw_text']}")
```

### 6.3 โครงสร้างหลักของ `index.html` (HyperFrames + GSAP + Karaoke Captions)
```html
<!doctype html>
<html lang="th">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {
        font-family: "LINESeedTH";
        src: url("assets/fonts/LINESeedSansTH_A_Bd.otf") format("opentype");
        font-weight: 700;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body, #root {
        width: 1080px;
        height: 1920px;
        overflow: hidden;
        background: #F5F2EB;
        font-family: "LINESeedTH", sans-serif;
        -webkit-font-smoothing: antialiased;
        position: relative;
      }
      .global-vignette {
        position: absolute; inset: 0; pointer-events: none; z-index: 80;
        background: radial-gradient(ellipse at 50% 48%, rgba(0,0,0,0) 58%, rgba(0,0,0,0.24) 100%);
      }
      /* TXT-04: Karaoke Word Highlight */
      .karaoke-layer {
        position: absolute; top: 1580px; left: 48px; right: 48px;
        z-index: 95; text-align: center; pointer-events: none;
      }
      .cap-line {
        position: absolute; left: 0; right: 0; opacity: 0;
        font-size: 54px; line-height: 1.25; color: #FFFFFF;
        -webkit-text-stroke: 3.5px #111111;
        paint-order: stroke fill;
        text-shadow: 0 8px 22px rgba(0,0,0,0.55);
      }
      .k-word { display: inline-block; margin: 0 6px; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-fps="60" data-duration="30.00">
      <!-- Scenes 1..7 + Transitions go here -->
      <div class="global-vignette"></div>

      <!-- Karaoke Captions Layer -->
      <div class="karaoke-layer">
        <div id="cap-1" class="cap-line">
          <span class="k-word">ตัวอย่าง</span><span class="k-word">ซับ</span><span class="k-word">คาราโอเกะ</span>
        </div>
      </div>

      <!-- Audio Tracks (VO + BGM + SFX) -->
      <audio id="vo-main" src="assets/vo_tight.mp3" data-start="0" data-volume="1.0" data-track-index="0"></audio>
      <audio id="bgm-retro" src="assets/sfx/retro_funk.mp3" data-start="0" data-volume="0.065" data-track-index="1"></audio>
      <audio src="assets/sfx/whoosh.mp3" data-start="3.50" data-volume="0.22" data-track-index="2"></audio>
    </div>

    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });

      // ... Scene animations synced to vo_tight_map.json ...

      // Karaoke Caption Engine
      const captions = [
        { id: "#cap-1", start: 0.00, end: 1.20 }
      ];
      captions.forEach((cap) => {
        const el = document.querySelector(cap.id);
        const words = Array.from(el.querySelectorAll(".k-word"));
        const spanDur = cap.end - cap.start;
        const enterDur = Math.min(0.22, spanDur * 0.3);
        const exitDur = Math.min(0.14, spanDur * 0.2);

        tl.fromTo(el,
          { y: 18, opacity: 0, filter: "blur(8px)", scale: 0.96 },
          { y: 0, opacity: 1, filter: "blur(0px)", scale: 1, duration: enterDur, ease: "power3.out" },
          cap.start
        );

        const activeWindow = Math.max(0.25, spanDur - exitDur - 0.08);
        const perWord = activeWindow / words.length;
        words.forEach((w, idx) => {
          const wt = cap.start + 0.04 + idx * perWord;
          tl.to(w, { color: "#FACC15", scale: 1.08, duration: 0.10, ease: "power2.out" }, wt);
          tl.to(w, { scale: 1.0, duration: 0.14, ease: "power2.inOut" }, wt + Math.max(0.10, perWord * 0.65));
        });

        tl.to(el,
          { y: -8, opacity: 0, filter: "blur(4px)", duration: exitDur, ease: "power2.in" },
          cap.end - exitDur
        );
      });

      tl.set({}, {}, 30.00);
      window.__timelines["root"] = tl;
    </script>
  </body>
</html>
```

---

## 7. คำสั่ง CLI สำหรับรันเรนเดอร์และตรวจสอบ

```bash
# 1. ถอดเสียงภาษาไทยเป็น SRT
whisper-cli -ng -m ~/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin -l th -osrt -of assets/vo_raw assets/vo_raw.mp3

# 2. ตัดช่องว่างเงียบ + Normalize -14 LUFS + สร้างตารางเวลา JSON
python3 tight_cut_vo.py

# 3. ถ่าย Snapshot ตรวจแต่ละฉากก่อนเรนเดอร์จริง
npx hyperframes snapshot --time 1.0,6.0,12.0,18.0,24.0,28.0

# 4. เรนเดอร์มาสเตอร์ 60fps คุณภาพสูง (CRF 16)
npx hyperframes render --fps 60 --quality looks --output renders/final_60fps_vo.mp4

# 5. สร้าง Contact Sheet รวมเฟรมเพื่อตรวจงานเร็วๆ
ffmpeg -y -i renders/final_60fps_vo.mp4 -vf "fps=1/3,scale=270:-1,tile=4x3" renders/contact_sheet_vo.jpg
```

---

## 8. ไฟล์ต้นแบบในเครื่องปัจจุบัน (Golden References)

หากต้องการคัดลอกโฟลเดอร์ต้นแบบไปดูโค้ดเต็มของแต่ละโหมด:
- **Skill & Assets ต้นฉบับ:** `/Users/dovyqwe/.gemini/config/plugins/claude-skills/skills/shopee100ai/`
- **Mode A (Standard 7-Scene 14-Style):** `/Users/dovyqwe/video-agent/edits/hf-salsnow-vline-30s/index.html`
- **Mode B (Mini-Documentary / Vox Science):** `/Users/dovyqwe/video-agent/edits/hf-salsnow-doc-36s/index.html`
- **Mode C (Voxel / Minecraft 3D Craft):** `/Users/dovyqwe/video-agent/edits/hf-bluetec-craft/index.html`
- **Mode D (Live 60fps Pixel-Art Cartoon):** `/Users/dovyqwe/video-agent/edits/hf-bluetec-pixel-anim/index.html`
- **Mode H v2 (16:9 Cinema 2.5D Multi-Shot YouTube Engine, `1920×1080` 30fps, 5-part 10-min modular pipeline):** `golden-references/mode-h-yt16x9-3d-engine/`
  - `engine_3d.js` — Reusable **Cinema 2.5D** visual engine (LOCKED DEFAULT: Warm-Skinned Cel-Shaded Cinema 2.5D `style: "skin"` + มีตัวเลือก `style: "noir"` หน้ามืดตาขาวให้เลือกสลับได้!):
    - **Multi-Angle Cinema Character Rig (`drawChar`):** ค่าเริ่มต้น `style: "skin"` (โครงหน้าเรียวมีมิติ+จมูก+แก้มระเรื่อ+แสงเงา Cel-Shading `keyDir` + Directional Rim Light คมๆ เฉพาะฝั่งแสง, ทรงผมหลายเลเยอร์มีไฮไลต์, ปกเสื้อ+สายเป้+แขนข้อศอกขยับได้ 2 ท่อนพร้อมท่าทาง `pose: "idle" | "talk" | "point" | "wai" | "crossed" | "wipeSweat" | "wave" | "handsOnHips" | "walk"`, ดวงตาหลายเลเยอร์มีแสงสะท้อนในม่านตา, กะพริบตา/Double-Blink, เหลือบตามองคู่สนทนา `lookX, lookY`)
    - **Natural Phrase-Paced Cinema Lip-Sync & Acting (LOCKED):** ห้ามขยับปาก/หัว/คิ้ว/แขนกระตุกทุกพยางค์! ใช้ **5-frame Gaussian-smoothed audio RMS + silence gate (`< 0.12 => ปิดปากสนิท`)**, เปลี่ยนรูปปากนุ่มๆ ตามจังหวะคำพูด (~3.2 จังหวะ/วินาที ไม่กระพริบตามตัวอักษร 20Hz), และขับการพยักหน้า/ยกคิ้ว/ขยับแขนด้วย **wide 0.75s phrase window** เพื่อให้ตัวละครดูเป็นธรรมชาติแบบภาพยนตร์
    - **Direct Dialogue Only Rule (กฎการติด `speaker` ใน `CAPTIONS`):** ติด `speaker` **เฉพาะประโยคที่เป็นบทพูดจริง (Quoted Dialogue / แนะนำตัวคุยกับกล้อง)** เท่านั้น! ช่วงเสียงบรรยายบุคคลที่ 3 หรือบรรยายการกระทำ **ห้าม** ให้ตัวละครขยับปากพร่ำเพรื่อ ให้แสดงสีหน้า กะพริบตา กวาดตา ยิ้ม หรือทำท่าทางแทน
    - **Multi-Shot Cinema Camera & Depth-of-Field:** `E.beginShot({ zoom, panX, panY, roll, shake })` / `E.endShot()`, `E.drawWithBlur(px, fn)` (ฉากหลังเบลอตื้น f/1.8), `E.drawCharBackOTS(...)` (ผ่าไหล่จริงเห็นศีรษะ+ผม+หู+ไหล่+Rim Light เบลอระยะหน้า), `E.drawCharECU(...)` (Extreme Close-Up หน้า/ตา/ปาก), `E.drawAnamorphicFlare(...)`, `E.drawBokeh(...)`, `E.drawDustMotes(...)`, `E.postProcess({ grade, grain, vignette, letterbox })`
    - **18 Upgraded Multi-Layer Thai Environments:** รองรับมุมกล้อง `angle: "wide" | "lowAngle" | "highAngle"` และ `vpX` เลื่อนจุดรวมสายตาไม่อยู่กลางจอซ้ำซาก พร้อมแสงสะท้อนพื้นเปียก, Volumetric Sunbeams, โบเก้บาร์/ขวดเหล้า, รถสิบแปดล้อ 3D เต็มคัน ฯลฯ
    - **การใช้งาน:** เรียก `E.beginFrame(t, CAPTIONS)` ต้นฟังก์ชัน `render(t)` + โหลด `audio_envelopes_natural.js` แล้วเรียก `E.setAudioEnvelope(window.AUDIO_ENV[part], 30)` ระบุ `speaker` เฉพาะบรรทัดบทพูดจริงใน `CAPTIONS`
  - `style_3d.css` — 16:9 broadcast HUD (day/location/money pills + live animated route progress bar) + big crisp `LINESeedTH` `48px` Karaoke word-highlight subtitles (`gap: 26px`, `#F8FAFC → #FACC15`, `-webkit-text-stroke: 8px #070B14`).
  - `template_part.html` — Modular 2-minute part template with natural-paced `-14 LUFS` VO, BGM bed, non-overlapping SFX, `E.beginFrame(t, CAPTIONS)` speaker auto-sync (direct dialogue only), 3/4 two-shots, f/1.8 OTS/CU breakdowns, and `E.postProcess(...)` grading.
  - `process_audio.py` — Batch `whisper-cli -ng -t 6` + **Natural Storytelling Normalization (`loudnorm -14 LUFS`, NO tight-cut pause chopping — preserves natural 0.25–0.95s human breathing pauses!)** + automatic 30fps `audio_envelopes_natural.js` generator for smooth lip-sync.
  - `merge_master.py` — Lossless FFmpeg stream-copy concat (`+faststart`) + 4×4 16-frame Master Contact Sheet generator.
- **Mode I (Three.js r186 2.5D/3D Warm Thai Street Diorama, `shopee100ai diorama`, 9:16 60fps + Interactive Dev Sandbox):** `golden-references/mode-i-threejs-diorama/`
- **Mode H v2 Blocky 3D (`shopee100ai blocky` / `Mode H Blocky` — Three.js 9:16 60fps Minecraft-Style Cinema Storytelling, modeled 100% after `@Ayushkwh`):** `golden-references/mode-h-blocky-3d/`
- **Template `minecraftv1` (Ultra-Shader BSL/Complementary 3D Blocky Cinema · 9:16 60fps):** `golden-references/minecraftv1/`
  - **Trigger Aliases:** `minecraftv1`, `แม่แบบ minecraftv1`, `มายคราฟ v1`
  - **Ultra-Lighting Stack (`engine_minecraftv1.js`):** `4096×4096 PCFSoftShadowMap` Subject-Tracked เงายาวคมกริบ, PMREM Sky IBL Reflections, Warm-Key vs Cool-Shadow + Directional Rim Light, `EffectComposer + UnrealBloomPass + OutputPass` (HDR Bloom จริง), Procedural PBR `bumpMap + baked Edge AO` บนทุกบล็อก, ลำธารน้ำสะท้อนแสง `MeshPhysicalMaterial`, เมฆบล็อก 3D, ลำแสง GLSL Volumetric Godrays, หิ่งห้อย/ละอองแสง Bokeh, ตะเกียงไฟจริง (`createGlowingLantern` / `createLanternPost`), ตัวเอก **Mode H v2 นูน 3D 2 ชั้น** (ผมหน้าม้าและปกเสื้อแจ็กเก็ตฟ้ามีมิติจริง), และ 4 Cinema Lighting Moods (`"golden"`, `"ambush"`, `"storm"`, `"dusk"`)
  - **Visual Storyboard Reference:** `/Users/dovyqwe/video-agent/styles/minecraftv1/minecraftv1_storyboard.png`
- **Template `minecraftv1-cover` (Viral 9:16 3D For You Thumbnail Studio · 1080×1920 PNG):** `/Users/dovyqwe/video-agent/styles/minecraftv1/cover-template/`
  - **Trigger Aliases:** `minecraftv1-cover`, `ปก minecraftv1`, `ทำปกไวรัล minecraft`, `ทำปกหน้า For You`
  - **Design & Safe-Zone Spec (`COVER_STYLE.md`):** จัดฉาก 3D ใหม่จาก `engine_minecraftv1.js` (`fov=50`, `fog.density≈0.0042`, แสงหน้าพอดีไม่ฟุ้ง Bloom ทะลุหน้า) วางตัวเอกหน้าแตกตื่น (`mood: "tear"`) ด้านซ้าย + ตัวร้าย/จุดพีกด้านขวา + ฉากอันตรายด้านล่าง (ลาวา/แอ่งน้ำ/สายฟ้า) โดยเว้น **TikTok For You & Profile 3:4 Safe Zone** เป๊ะ:
    - Top HUD (`Y=185px`): แถบป้ายเรืองแสง + **หัวใจ Minecraft Hardcore แบบพิกเซลแท้ 10 ดวง (เหลือ 1.5 ดวง)**
    - Giant 3D Headline (`Y=300–585px`): ฟอนต์ `Kanit-Black.ttf` เอียง `-2.2deg` วาดด้วย SVG 2 บรรทัด ขอบดำหนานูน 3D (`22–30px`) พาดหัวสั้นหักมุมอ่านจบใน 0.3 วิ **ไม่บังหน้าตัวละคร 100%**
    - Callouts: ป้ายเรืองแสงมุมขวาบน (`top:632px`) + **ลูกศรโค้งแดง-เหลืองขอบดำ** ชี้จุดพีก + ป้ายพูดตกใจมุมซ้ายล่าง (`top:1218px`) + แถบกระตุ้นคลิกด้านล่าง (`top:1388px` เหนือ UI TikTok) + เส้นสปีดไลน์
    - **Deliverables มาตรฐาน:** ส่ง 3 ไฟล์ (`cover_viral_v1_*.png` หักมุมหลัก, `cover_viral_v2_*.png` A/B คำเตือน, `cover_keyart_clean.png` ภาพเปล่า) พร้อมเปิดตรวจภาพจริงทุกครั้งก่อนส่งงาน
  - **Golden Templates:** `cover_studio_creeper.html`, `cover_studio_chicken.html`, `COVER_STYLE.md`
  - **Trigger Aliases:** `shopee100ai blocky`, `Mode H Blocky`, `Mode H v2 9:16`, `มายคราฟโหมด H`, `ตัวสี่เหลี่ยม Mode H`
  - **Character Identity:** นำเอกลักษณ์ตัวละคร **Mode H v2** (ผมดำแสกหน้าม้า + ผิวอุ่น + แก้มชมพูระเรื่อ + เสื้อแจ็กเก็ตฟ้าเปิดอกทับเสื้อยืดกรมท่า + ดวงตาแสดงอารมณ์/น้ำตา/โกรธ/ตาขาวเรืองแสง Bloom) แปลงลงบน **หัวและตัวบล็อกสี่เหลี่ยม 3D แบบ Minecraft แท้** (`createBlockyChar({ skin: "modeH" })`) พร้อมแขน-ขา-หัว-ลำตัวข้อต่ออิสระ และปรับสีชุด/สกินได้ตามเรื่องที่สั่ง
  - **Cinematic 3D Camera & Action Grammar (`engine_blocky_3d.js`):** แสง Golden Hour + Volumetric Godrays + เงาจริง `PCFSoftShadowMap` + ฝุ่นแสงทองลอย, กล้องไหลต่อเนื่อง (Slow Push-In, Natural Foreground Tree Whip-Pan, OTS Close-Up, ECU Dolly น้ำตา→โกรธ), **1-Frame White Flash + สายฟ้าตั้งฉาก + เศษดินลอย**, คอมโบต่อย/เตะ + วงแหวน Shockwave + **ต้นไม้โอ๊ค/เบิร์ช 3D แตกกระเด็นเป็นบล็อก (`createBreakableTree().setShatter`)**, หลุมทุ่มพื้น (`createGroundCrater`), และช็อตจบ Rack-Focus
  - **Modular Storytelling:** สั่งเล่าเรื่องใดก็ได้ในแนวตั้ง 9:16 60fps ทั้งแบบ Silent Visual Cinema หรือใส่เสียงพากย์ ElevenLabs + ซับ `LINESeedTH` Karaoke ได้ทันที!
  - `src/textures.js` — Procedural `SRGBColorSpace` CanvasTextures (ป้ายไทย `โรงเรียน` / `ชาเย็น 30.-` / `เครื่องเขียน`, ธงชาติ, ขอบฟุตบาทแดง-ขาว, ทางม้าลาย, ใบไม้เพนต์, โบเก้ระยะหน้า) + Linear scalar bump/roughness/toon `DataTexture`.
  - `src/materials.js` — Shared Three.js r186 material palette (`MeshPhysicalMaterial`, `MeshStandardMaterial`, `MeshToonMaterial`, `MeshLambertMaterial`, `LineMaterial`, `ShadowMaterial`, GLSL `ShaderMaterial` sky & dappled sunlight) + live mode switcher (`Illustrated / Cel Toon / Normals`) + `dispose()`.
  - `src/scene/buildDiorama.js` — Modular 2.5D/3D scene builders (โรงเรียน, รถเข็นชาเย็น + โหลแก้ว + น้ำแข็ง, นักเรียน, ร้านเครื่องเขียน + สกู๊ตเตอร์, ต้นมะม่วง, สายไฟ `Line2`, ถนน/ทางม้าลาย).
  - `src/renderAt.js` & `hyperframes-template.html` — Deterministic `renderAt(t)` multi-shot camera choreography wired to GSAP `window.__timelines["root"]` + `LINESeedTH` Karaoke captions for 60fps HyperFrames MP4 rendering.
  - `src/main.js` & `index.html` — Interactive Vite dev sandbox (`OrbitControls`, 2.5D parallax, raycast Material Inspector, live sliders) สำหรับปรับแต่งและพัฒนาต่อ
- **Tight-Cut Script ต้นฉบับ:** `/Users/dovyqwe/video-agent/edits/hf-salsnow-vline-30s/tight_cut_vo.py`
