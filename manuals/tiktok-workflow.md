# tiktok-workflow (House Style from Project 1214)

Full workflow to turn unorganized raw footage in a CapCut project into a ready-to-voiceover Thai TikTok product reel (`9:16`, `1080×1920`, `60 fps`), verified with `capcut-cli`.

## Prerequisites & Safety

> **SKILL LOCK RULE:** ห้ามแก้ไขหรือดัดแปลงข้อความ/สเปคใน `tiktok-workflow/SKILL.md` นี้โดยพลการเด็ดขาด จนกว่าผู้ใช้จะสั่งและให้เตือนเพื่อยืนยันการเปลี่ยนแปลงอีกครั้งก่อนทุกครั้ง

1. **Check CapCut is closed / unlocked** before writing:
   ```bash
   capcut-cli diagnose "<project-dir>" -H
   ```
   Confirm `Editor: not detected` and `Diverged: no`. Never use `--force-write` unless explicitly instructed.
2. **Canonical My Preset (`tiktok version2`) & Donor Project:**
   - Saved CapCut My Preset path: **`/Users/dovyqwe/Movies/CapCut/User Data/Presets/Combination/Presets/tiktok version2/preset_draft/draft_content.json`** (inner draft at `materials.drafts[0].draft`; legacy donor: `1214/draft_info.json`).
   - **Native Preset Cloning Rule:** Whenever building or updating a draft, **preserve/clone** `Adjust1`, `Vignette 26`, `Green Orange 15`, `Retro Funk1095` (`0.018`), and the SFX track (`Finger patchon` `1.0`, `Snap Finger 1` `1.0`, `Boom` `0.343`, `click` `0.549`, `Pipipi` `0.184`) directly from `tiktok version2`, and **clone text materials directly from the preset's own tracks** (updating only `text`, `styles[].range`, `styles[].size`, `clip.scale`, and `target_timerange`) rather than recreating them via `capcut-cli add-text`.
   - **Exact CapCut 9.9.0 Shadow Schema:** Always place `angle: -45`, `distance: 5.0`, `diffuse: ~0.0101–0.0107`, `alpha: ~0.623–0.673` at the top level of each `styles[].shadows[]` item with `"content": {"solid": {"color": [0, 0, 0]}, "render_type": "solid"}` (never nest `alpha`/`angle` inside `content`), and attach exact `Rising Blur-In` (`resource_id: 7629344963611872528`, `0.5s`) to Subtitles.
   - **Non-Duplicate Spec Key Points Rule:** Top `Key Points` (`y=0.567`, `size 17`, `scale 0.90`, `#FFFFFF`) must display **concrete product specs** (weight, dimensions, range, material, angle, etc.) that **complement and do NOT repeat** the wording of the bottom `Subtitles` (`y=-0.3084`).
3. **Sync all 3 timeline files** on every write (`draft_info.json`, `template-2.tmp`, `Timelines/<project-id>/draft_info.json`), and back up `draft_info.json` first.

---

## Step 1 — Inspect Raw Footage Visually

1. Read `materials.videos` from `<project-dir>/draft_info.json` to get filenames, durations, resolutions, and source paths.
2. Generate contact sheets with `ffmpeg` (`scale=216:384,tile=colsxrows`) into a scratch folder (never use `drawtext` if `capcut-cli doctor` shows `drawtext=false`).
3. View all contact sheets with `read_file` to identify:
   - **Hook shots** (strongest visual proof / close-up, `0.00s–3.00s`)
   - **Problem / Real-life use case** (`3.00s–8.50s`)
   - **Unbox / What's in the box** (`8.50s–14.50s`)
   - **Features / Design 360°** (`14.50s–19.50s`)
   - **Lifestyle / Scenic outro** (`19.50s–25.00s`)

---

## Step 2 — Story Arc, Cutting Modes & Slow Zoom

Choose the editing mode automatically based on the raw footage:
- **Mode A — B-Roll / Script-First Mode (ปกติ):** When footage is unorganized B-roll / product shots without usable on-camera narration:
  - Target total duration: **~24–26 seconds** (`0.7s–3.0s` per shot, fast-paced).
  - Mute main video track (`attribute: 1`, `volume: 0.0`), `speed: 1.0`, `transform: (0, 0)`.
  - Omit `Subtitles` initially, deliver the synced Thai VO script (Step 4), then sync 1-to-1 + add `Rising Blur-In` subtitles after the user records `Voiceover*` (Step 5).
- **Mode B — Raw Talking-Head Mode (ใช้เสียงดิบในคลิป — แบบ Project 1219):** When the user speaks directly on camera (even with multiple retakes, *"เอาใหม่"*, stumbles, or dead air):
  - Extract the clip audio (`ffmpeg`), listen via `read_file`, and run `silencedetect=noise=-30dB:d=0.15` to locate exact millisecond speech boundaries.
  - Cut out all bad retakes, stumbles, and dead air so only **one clean take per beat** remains in natural chronological flow.
  - **Keep the speaker's real audio unmuted** (`attribute: 0`, `volume: 1.0` on every video segment).
  - Apply the full House Look + Hook + Key Points + `Rising Blur-In` Subtitles + SFX synced directly to the kept speech in one pass (ready to Export immediately).
- **Mode B v2 — Experimental / กำลังพัฒนา (Tight Dead-Air Cut · Natural Filler Trim · `FreeCurveInOut` Face-Tracking · Auto Retouch):** เวอร์ชันทดลองที่พัฒนาต่อยอดจาก Mode B เดิม (คง House Look, Safe-Zone, Subtitles, SFX และสเปกหลักทั้งหมดของ Mode B ไว้ครบ แต่ยกระดับจังหวะตัดต่อ เคิร์ฟกล้อง และการรีทัช):
  - **1. ลดคำฟุ่มเฟือย `"นะครับ"` แบบพอดี — ห้ามตัดออกหมด (Balanced Filler Trim):** ตัดคำลงท้าย *"นะครับ"* ออกแค่บางส่วน (~30–50%) เฉพาะจุดที่พูดซ้ำติดกันถี่เกินไป (เช่น 2–3 ประโยคติดกัน) และ **ต้องเหลือ `"นะครับ"` ไว้เป็นจังหวะธรรมชาติ** (เช่น เปิดคลิป จุดเน้นสำคัญ หรือปิดท้าย) เพื่อให้น้ำเสียงยังสุภาพ เป็นกันเอง และฟังแล้วไม่อึดอัด
  - **2. ตัดเดดแอร์ / ช่วงเงียบภายในคลิปให้ถี่และกระชับจริง (Aggressive Internal Dead-Air Jump-Cuts):** ใช้ `silencedetect=noise=-30dB:d=0.25` ตัดช่วงเงียบ จังหวะหายใจยาว จังหวะอึ้ง หรือช่วงมือขยับที่ไม่มีคำพูด **ภายในแต่ละท่อนที่ยาว ≥ 0.25–0.30 วินาทีออกทั้งหมด** (คง padding แค่ `0.04–0.06s` ให้ต่อคำเนียนไม่ห้วน) พร้อมตัดเกริ่นอ้อมและช่วงน้ำให้เดินเรื่องไวเข้าจุดขายทันที
  - **3. รอบตรวจทานมุมมอง "คนดูจริง" หลังตัดเสร็จ (Mandatory Viewer-First Audit Pass):** หลังประกอบเสียงตัดรอบแรกเสร็จ **ห้ามส่งงานทันที** ให้ฟังเสียงที่ตัดแล้วทวนใหม่อีก 1 รอบโดยสวมบทเป็นคนดู TikTok จริงๆ แล้วตรวจ 3 ข้อพร้อมลงมือแก้คัต + ซับให้ผ่านก่อนปิดงาน:
    1. **พูดวน / ซ้ำประเด็นไหม?** — ถ้าอธิบายจุดขายเดิมซ้ำหลายรอบ ให้เลือกเก็บเฉพาะรอบที่ชัด คม และฟังง่ายที่สุด แล้วตัดรอบที่วนทิ้ง
    2. **ฟังแล้วปวดหัว / อึดอัด / ยืดเยื้อไหม?** — เช็กจังหวะเชื่อมประโยค ช่องว่าง และความเป็นธรรมชาติของน้ำเสียง (ไม่ตัด `"นะครับ"` จนห้วนอึดอัด และไม่เหลือเดดแอร์ให้ยืด)
    3. **ดูแล้วอยากซื้อไหม?** — เช็กว่า 3 วินาทีแรกเปิดประเด็นชัด เห็นภาพ/ผลลัพธ์ของสินค้าเร็ว จุดเด่นจับต้องได้ และปิดท้าย CTA ชวนกดตะกร้าได้จริง
  - **4. Speech-Synced `FreeCurveInOut` Zoom & Face/Product Tracking (แบบ Project `30 (1)`):**
    - ดึงเฟรมของแต่ละคัตมาดูตำแหน่งใบหน้าและจุดโชว์สินค้าจริงก่อนวางคีย์เฟรม
    - ใส่คีย์เฟรม `KFTypeScaleX/Y` + `KFTypePositionX/Y` แบบ **`FreeCurveInOut` (S-Curve)** ผ่าน `capcut-cli keyframe --batch` (ต้องส่งค่าเวลาเป็น **integer microseconds** เสมอ เช่น `1600000` สำหรับ `1.60s`)
    - ใช้ช่วงซูมกำลังดี **`1.00x–1.17x`** (ซูมเข้า-ออกนุ่มๆ ตามคำพูดสำคัญ ไม่ซูมเยอะจนอึดอัด) พร้อมแพนแทร็กใบหน้าหรือจุดโชว์สินค้าแบบ **Safe Clamping (`|pos_x|, |pos_y| ≤ scale - 1.0`)** เพื่อกันขอบดำ 100% และให้ผู้ใช้เปิดปรับเส้นเคิร์ฟใน CapCut Graph Editor ต่อได้ทันที
  - **5. Auto Native Retouch (`type: "figure"`) ทุกคัตบน Track 0:** เนื่องจาก My Preset `tiktok version2` เก็บได้เฉพาะแทร็กเลเยอร์ด้านบนและไม่เก็บ Retouch ที่ผูกกับคลิปวิดีโอ ให้เขียน `materials.effects` (`type: "figure"`, `category_id: "skin_management"`, `item_effect_type: 21`) ผูกเข้า `extra_material_refs` ของทุกวิดีโอเซกเมนต์บน Track 0 อัตโนมัติทุกครั้ง (`Whitening = 0.25` UI 25, `Even = 0.50` UI 50)

### Subtle Slow Zoom In / Slow Zoom Out (Eased Curve)
- On talking-head cuts and longer product shots (≥ 2.0s), add a gentle **Slow Zoom In** (`1.00 → 1.05–1.07`) or **Slow Zoom Out** (`1.05–1.07 → 1.00`) alternating smoothly across cuts — keep the scale delta subtle (never jarring).
- Always animate via CapCut `common_keyframes` (`KFTypeScaleX` + `KFTypeScaleY`) using a smooth **eased Bezier curve** (soft ease-in / ease-out, never harsh linear snaps). For 3:4 still photos scaled to fill 9:16 (e.g. `1.34`), apply the same subtle delta relative to base scale (`1.34 → 1.40` or `1.40 → 1.34`).

---

## Step 3 — House Look (Project 1214 Exact Specs)

### Typography (`LINESeedSansTH_A_Bd.otf`)
- Font: `/Users/dovyqwe/Library/Containers/com.lemon.lvoverseas/Data/Library/Fonts/LINESeedSansTH_A_Bd.otf`
- Alignment: Center (`alignment: 1`)
- Stroke: **none** (`strokes: []`) | Background: **none** (`has_background: None`)
- Shadow: Black (`#000000`), angle `-45°`, distance `5.0`, diffuse `~0.011`, alpha `~0.62–0.67`

| Track | Role | Timing | Size & Scale (Approved) | Color | Position (`x, y`) | Animation | Length & Safe-Zone Rule (No Overflow!) |
|---|---|---|---|---|---|---|---|
| Hook Top | Main hook | `0.00s–3.00s` | `size 28`, `scale 0.88` | White `#FFFFFF` | `(0.0, 0.665)` | None | **≤ 14 base chars** (`est_w ≤ 750px`, e.g. `แม่เหล็ก 2 ด้าน!`) |
| Hook Bottom | Sub-hook | `0.00s–3.00s` | `size 18`, `scale 0.92` | Yellow `#F0FF00` | `(0.0, 0.567)` | None | **≤ 18 base chars** (`est_w ≤ 650px`, e.g. `แปะเสาถ่ายได้จริง!`) |
| Key Points | Spec callouts | Feature shots | `size 17`, `scale 0.90` | White `#FFFFFF` | `(0.0, 0.567)` | None | **≤ 16–18 base chars/line** (`est_w ≤ 600px`, wrap to 2 lines if longer), **≤ 7s** (real specs!) |
| Subtitles | Narration | `0.00s–end` | `size 15`, `scale 1.0` | White `#FFFFFF` | `(0.0, -0.3084)` | **`Rising Blur-In` (`0.5s`)** | **2–3 words per chunk** (~7–18 chars, appearing beat-by-beat; NEVER long sentences), **≤ 20 chars/sec** |

- **Strict Safe-Zone & No-Overflow Rule (ห้ามข้อความล้นเฟรมเด็ดขาด):** Keep all top text (`Hook Top`, `Hook Bottom`, `Key Points`) strictly inside the 9:16 safe zone (≥ 10% left/right margin). Always run an automated base-character width check (`base_chars * (size * scale * 2.1) <= 860px` on 1080px canvas, excluding Thai combining marks) on every text segment before writing `draft_info.json`. Never revert `Key Points` back to `size 20` on long strings.
- **Short 2–3 Word Subtitles Rule (ซับสั้น 2–3 คำ ขึ้นทีละจังหวะ):** Always break narration into bite-sized **2–3 word chunks** (`7–18 chars`, `≤ 20 chars/sec`) synced tightly to speech rhythm. Never put a full sentence or long clause in a single subtitle segment.
- **Word-Level Speech Sync Rule (ซับตรงเสียงเป๊ะ):** Whenever syncing subtitles to speech (Mode B or Step 5), render the exact timeline audio, listen via `read_file` to verify 100% accurate Thai wording (fixing any Whisper mishearings), and combine **user VO cut boundaries + fine-grained `silencedetect=noise=-30dB:d=0.08` + Whisper word-level timestamps** (`whisper` / `whisper-cli`) so every 2–3 word subtitle lands tightly on the spoken beat.
- **Spec-Backed Key Points & Product Link Rule:** Whenever the user provides product URL(s) (Shopee, TikTok Shop, Lazada, brand page, etc.), inspect/extract the exact product specifications from those links first (weight, dimensions, material, load capacity, battery life, range, magnet grade, capacity, etc.) — otherwise look up / verify real specs — and display the matching concrete spec on the top Key Points track right when that feature is shown or spoken (e.g. if the speaker says *"เบามาก"*, show `ตัวไมค์เบาแค่ 9 กรัม!`), keeping every cue inside the safe zone (`size 17`, `scale 0.90`, `≤ 16–18 base chars`, `≤ 7s`). Split any Key Point longer than `7s` into two shorter cues so `capcut-cli lint` stays at `0 warnings`.
- **Script-First Mode (เอาบทมาก่อน ค่อยใส่ซับทีหลัง):** When the user asks for the voiceover script before recording, omit the `Subtitles` track in the initial pass and add `Rising Blur-In` subtitles in Step 5 after syncing to `Voiceover*`.

### Color, Effects & Retouch
- **Retouch (every video clip on Track 0 — Native CapCut 9.9.0 `type: "figure"`):** `Whitening = 0.25` (UI `25`, `resource_id: 7408430474407791877`), `Even = 0.50` (UI `50`, `resource_id: 7408430512072609029`) + `auto_beauty` base (`resource_id: 7406275746551041286`, `value: 0.0`). **ห้ามข้าม!** เพราะ `tiktok version2` preset ไม่ได้บันทึก Retouch รายคลิปไว้ จึงต้องสร้างอ็อบเจกต์ `type: "figure"` ใน `materials.effects` แล้วผูก UUID เข้า `extra_material_refs` ของทุกวิดีโอเซกเมนต์บน Track 0 โดยตรง (`algorithm_artifact_path: ""` เพื่อให้ CapCut สแกนใบหน้าอัตโนมัติเมื่อเปิด)
- **Effect track (full duration):** `Vignette` (`effects_adjust_texture = 0.26`, UI `26`).
- **Filter track (full duration):** `Green Orange` (`value = 0.15`, UI `15`).
- **Adjust track (`Adjust1`, full duration on every reel):** LUT `Pocket 3 D-Log M to Rec.709 V1.cube` (`26%`, `value: ~0.264`) + HSL (`hsl_color_type: 9`, `custom_color: "#2d7166"`, integer `hue: 100`, `saturation: -61`, `lightness: 100`).

### Audio (BGM & SFX from CapCut Cache)
- **BGM:** `Retro Funk1095` (`c5...` / `2f6ee38dcc2209ce46184ed3a586bc32.mp3`), full duration, `volume: 0.018` (~2%).
- **SFX:**
  - `Snap Finger 1` (`volume: 1.0`) on key cut transitions
  - `Boom (sound of waving cloth)` (`volume: 0.34`) on feature/beauty shot
  - `Pipipi: Text sound when displaying names` (`volume: 0.18`) on outro/brand callout

---

## Step 4 — Verify & Output Voiceover Script

1. Run `capcut-cli lint "<project-dir>" -H --no-check-paths` and fix any errors or `caption-too-fast` warnings until **0 errors · 0 warnings**.
2. Deliver to the user:
   - Shot-by-shot timeline summary (`start–end`, clip name, visual action)
   - Synced Thai voiceover script table (`time`, `visual`, `spoken line` in casual friend-recommending tone matching the subtitle chunks) so the user can record directly in CapCut.

---

## Step 5 — Voice-First Sync (When User Records Voiceover)

When the user records or drops their voiceover (`Voiceover*`) into the CapCut project and asks to sync:
1. Check `capcut-cli diagnose "<project-dir>" -H` (ensure CapCut is closed) and inspect ALL `Voiceover*` segments (`source_timerange`, `target_timerange`, `volume`, and file path). Always locate the voiceover track dynamically by material `type == "record"` or `"Voiceover"` in `name` (never a hardcoded track index). If the user already cut multiple `Voiceover*` segments, **preserve all user-edited cuts and volume 100% intact**; if it's a single raw take with retakes/stumbles, cleanly trim out bad takes/dead air and start at `0.00s`.
2. Render the exact timeline voiceover with `ffmpeg`, listen via `read_file` to verify 100% accurate Thai wording, and combine **user VO cut boundaries + fine-grained `silencedetect=noise=-30dB:d=0.08` + Whisper word-level timestamps** (`whisper` / `whisper-cli`) to map exact beat-by-beat timestamps.
3. Look up real product specs matching each spoken feature, then re-sync **all** video shot durations, Hook (`size 28/0.88` + `size 18/0.92`), safe-zone spec-backed Key Points (`size 17`, `scale 0.90`, `≤ 16–18 base chars`, `≤ 7s`), 2–3 word `Rising Blur-In` subtitles (`size 15`, `≤ 20 chars/sec`, verified against actual speech), `Vignette 26`, `Green Orange 15`, `Adjust1`, BGM, and SFX (`Finger patchon`, `Snap Finger 1`, `Boom`, `click`, `Pipipi`) 1-to-1 to the voiceover timing, run the automated Safe-Zone width check (`≤ 860px`), sync all 3 timeline JSON targets, and verify with `capcut-cli lint` (`0 errors · 0 warnings`).

---

## Step 6 — Local FFmpeg Render (Keep All Details, Export Without CapCut Pro)

When CapCut Pro is unavailable or the user asks to render locally (*"เรนเดอร์ด้วยระบบ"*, *"export ให้หน่อย"*), keep **every** detail in `draft_info.json` and render the final `1080×1920`, `60 fps` MP4 (`~/Downloads/<project>_render.mp4`) directly via `ffmpeg`:
1. **Video & Color**: Concat all video segments (`source_timerange`, `scale`, `fps=60,scale=1080:1920`), apply the `.cube` LUT (`lut3d`, if present), warm/teal-orange balance (`colorbalance` / `eq` matching `Green Orange 15` + subtle brightness lift), and `vignette=PI/6` (matching `Vignette 26`).
2. **Text & Subtitles**: Generate an `.ass` subtitle file using `LINESeedSansTH_A_Bd` (`fontsdir=/Users/dovyqwe/Library/Containers/com.lemon.lvoverseas/Data/Library/Fonts`) with Hook Top (`y=0.665`, white), Hook Bottom (`y=0.567`, `#F0FF00`), Key Points (`y=0.567`, white), and Subtitles (`y=-0.308`, white, `\fad(180,0)\blur1.5` simulating `Rising Blur-In`), then burn in with `subtitles=...:fontsdir=...` (or `ass=...`).
3. **Audio Mix**: Mix `Voiceover*` (sliced by `source_timerange` / `target_timerange` at its `volume`), `Retro Funk1095` BGM (`0.018`), and all SFX (`Snap Finger 1`, `Boom`, `Pipipi`) delayed with `adelay` to their exact `target_timerange.start` timestamps (`amix` + `alimiter`).
4. **Verify**: Inspect the rendered `.mp4` duration, resolution (`1080×1920`), audio levels, and extract a contact sheet to visually confirm via `read_file`.
