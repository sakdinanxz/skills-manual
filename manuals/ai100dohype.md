# ai100dohype — 60fps HyperFrames Talking-Head & Motion Reel

> **SKILL LOCK RULE:** ห้ามแก้ไขหรือดัดแปลงไฟล์ `SKILL.md` นี้เด็ดขาดจนกว่าจะแจ้งเตือนผู้ใช้และได้รับการยืนยัน "ใช่ / ไม่ใช่" อย่างชัดเจนก่อนทุกครั้ง

## 1. Visual & Audio Identity (Locked Baseline)
- **Canvas & Render:** `1080×1920` (9:16), **`60fps`**, HyperFrames `--quality looks` (CRF 16).
- **Typography:** `LINESeedSansTH_A_Bd.otf` (bundled in `assets/fonts/LINESeedSansTH_A_Bd.otf`).
- **Color Palette:**
  - Cream Paper top board: `#F5F2EB` (`radial-gradient(circle at 30% 18%, #FAF8F3 0%, #EFECE3 100%)`)
  - Accent Orange: `#F25C2A`
  - Forest Green Grid Card: `#1E8E4A` (72px subtle white grid `rgba(255,255,255,0.11)`)
  - Dark Charcoal CTA Card: `#1A1A1A` + Yellow highlight `#FACC15`
  - Dark UI Slate: `#1C1E24`
- **Footage Grade + Vignette (CapCut-inspired house look):**
  - Warm/clean tone: `colorbalance=rs=0.04:gs=0.01:bs=-0.04:rm=0.03:bm=-0.02:rh=0.03:bh=-0.02,eq=contrast=1.05:brightness=0.025:saturation=1.07`
  - Vignette (~CapCut Vignette 26): `vignette=angle=PI/5.2` + CSS `.cam-vignette` (`radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 54%, rgba(0,0,0,0.34) 100%)`)
- **Voice & Sound Design (Tasteful, Never Cluttered):**
  - Voice normalized to `-14 LUFS` (`loudnorm=I=-14:TP=-1.5:LRA=9`), 48kHz AAC 192k.
  - BGM: `assets/sfx/retro_funk.mp3` (`Retro Funk1095`) at `data-volume="0.065"`.
  - SFX (place ONLY on major visual transitions/beats, `data-volume="0.22"`–`"0.26"`, NEVER spam):
    - `assets/sfx/pop.mp3` — Hook entrance
    - `assets/sfx/whoosh.mp3` — Full-screen ↔ Split-screen transitions
    - `assets/sfx/click.mp3` — Camcorder REC HUD snap-in
    - `assets/sfx/boom.mp3` — Transition into full-screen Forest-Green Grid card
    - `assets/sfx/snap.mp3` — Key spec card highlights (e.g., 2nd & 3rd cards)
    - `assets/sfx/pipipi.mp3` — Final Dark Charcoal CTA card reveal

## 2. Step-by-Step Production Pipeline

### Step 1: Transcribe & Tight-Cut Speech (`speaker_tight.mp4`)
1. Transcribe the raw talking-head video with word/phrase timestamps using local `whisper-cli` (`ggml-large-v3-turbo-q5_0.bin`, `-l th`) if no transcript exists yet.
2. Detect silences with `ffmpeg`:
   ```bash
   ffmpeg -i "<RAW_VIDEO>" -af "silencedetect=noise=-25dB:d=0.24" -f null -
   ```
3. Build kept speech segments:
   - Keep `0.06s` natural breathing margin on each side of speech so zero syllables are clipped.
   - Drop tiny noise/breath blips `< 0.22s` and any long dead-air/stumble/fumble gaps between topics.
   - Apply `12ms` audio micro-fades (`afade=t=in:st=0:d=0.012`, `afade=t=out`) at every cut seam so there are zero clicks.
   - Map every transcript phrase's `start`/`end` mathematically to the new tight timeline and save `tight_map.json`.
4. Render `assets/speaker_tight.mp4` (`1080×1920`, `30fps`, `-g 30 -keyint_min 30 -movflags +faststart`, color grade + vignette + `-14 LUFS` voice).

### Step 2: Measure Face Framing BEFORE Writing CSS (Mandatory!)
Never guess the bottom split-screen crop! Always extract a 200px grid reference frame from the speaker video first:
```bash
ffmpeg -v error -y -ss 4.0 -i "<RAW_VIDEO>" -frames:v 1 \
  -vf "drawgrid=w=1080:h=200:t=4:c=yellow@0.6,scale=540:960" face_grid.jpg
```
Inspect `face_grid.jpg` via `read_file`:
- Measure `hair_top_y` and `eyes_y` (in 1920px coordinates).
- In split-screen mode, `#cam-stage` uses GPU `clip-path: inset(880px 40px 50px 40px round 40px)` (exact bottom card: `top: 880px`, `height: 990px`, `width: 1000px`).
- Compute `#speaker-vid` `y` offset so `hair_top_y` sits `~80–110px` below `top: 880px` and `eyes_y` lands at the **upper third** (`~300–350px` from top of the bottom card):
  - Formula: `video_y = 880 - (hair_top_y - 90)` (e.g., if `hair_top_y ≈ 500px`, then `video_y = +470px`).
  - Always keep `transform-origin: 50% 35%` on `#speaker-vid`.

### Step 3: Build HyperFrames Project (`index.html` + `hyperframes.json`)
- Stage bundled `LINESeedSansTH_A_Bd.otf` and `assets/sfx/*.mp3` from this skill's `assets/` folder into the project's `assets/`.
- **HyperFrames Contract Rules (Zero StaticGuard Errors):**
  - Put `class="clip" data-start="0" data-duration="<DUR>" data-track-index="0" data-has-audio="true"` directly on `<video id="speaker-vid">`, NOT on its wrapper `#cam-stage`.
  - Animate `#cam-stage` with GPU `clipPath` (`inset(0px 0px 0px 0px round 0px)` ↔ `inset(880px 40px 50px 40px round 40px)`), NEVER `left`/`top`/`width`/`height`.
  - Match each `<audio>` `data-duration` to its actual file length (or shorter) to avoid compile warnings.
- **Motion Grammar (Rising Blur-In + Subtle Zoom):**
  - **Rising Blur-In** (CapCut-style) on ALL captions and key headlines/cards:
    - Enter: `{ y: 24, opacity: 0, filter: "blur(10px)", scale: 0.96 }` → `{ y: 0, opacity: 1, filter: "blur(0px)", scale: 1, duration: 0.34–0.45, ease: "power3.out" }`
    - Exit: `{ y: -10, opacity: 0, filter: "blur(5px)", duration: 0.20–0.24, ease: "power2.in" }`
  - **Subtle Zoom Breathing (ไม่เยอะ ไม่ลึก):**
    - Full-screen scenes: gentle `1.00 → 1.05` or `1.00 → 1.06` (`sine.inOut` / `power1.inOut`).
    - Split-screen scenes: gentle `1.05 → 1.09 → 1.05` (`sine.inOut`).
- **7 Signature Scenes (Adapt text/metrics to the speaker's actual topic):**
  1. **Hook (Full-screen):** Bold white headline (`76px`, `-webkit-text-stroke: 3px #141518`) + dark pill sub-badge with yellow `#FACC15` text.
  2. **Context / Process (Split-screen):** Warm cream `#F5F2EB` top + orange kicker & pill + dark UI visual card (e.g., animated multi-track timeline with scrubbing playhead or relevant UI).
  3. **One-Take / Proof (Full-screen):** Camcorder corner brackets + `● REC` badge + 2 floating pills (dark + green).
  4. **Hero Feature / Spec (Split-screen):** White rounded spec card + big orange-accent stat + animated progress/signal bar.
  5. **3-Point Summary (Full-screen Forest-Green Grid `#1E8E4A`):** Orange title pill **ABOVE** 3 fanned white spec cards (`-5°`, `0°`, `+5°`) with `padding-bottom: 180px` so captions NEVER overlap the pill or cards; gentle `scale: 1.10` highlight on each card as spoken.
  6. **Problem → Solution (Split-screen):** Dark pill headline + 3 clean icon tiles on cream paper.
  7. **CTA Outro (Full-screen):** Dark Charcoal card (`#1A1A1A`) above speaker with big `#FACC15` yellow keyword.
- **Captions Layer (STRICT SHORT-CHUNK RULE):**
  - **1–3 words / 1 short phrase per beat ONLY** (NEVER 4–6+ words or full long sentences at once, NEVER split mid-word in Thai, always fits cleanly on 1 short line).
  - Position: `top: 1525px`, white `54px–58px`, `-webkit-text-stroke: 3.5px #111111`, `paint-order: stroke fill`, `text-shadow: 0 6px 18px rgba(0,0,0,0.65)`, key words highlighted in `#FACC15`.
  - Fast, musical Rising Blur-In pacing synced tightly to every ~0.9–1.6s spoken phrase.

### Step 4: Mandatory Snapshot Verification Before Full Render
Run `npx hyperframes snapshot` at 4–5 key timestamps (Hook, Split-screen, Green Grid Card, CTA) and inspect `contact-sheet.jpg` via `read_file`:
```bash
npx hyperframes snapshot --at 1.0,4.0,<GREEN_T>,<CTA_T> -o renders/test_frames
```
Verify:
- Zero StaticGuard errors.
- Speaker's face sits cleanly in the upper-middle of the bottom split card (never dropped low).
- Captions sit cleanly below chin / below green-card elements with ZERO overlap.
- Fix any issue immediately before full render.

### Step 5: Final 60fps Render & Delivery
```bash
npx hyperframes render --fps 60 --quality looks -o renders/ai100dohype_60fps.mp4 && \
ffmpeg -v error -y -i renders/ai100dohype_60fps.mp4 -vf "fps=1/6,scale=216:384,tile=8x1" -frames:v 1 renders/contact_sheet.jpg && \
open renders/ai100dohype_60fps.mp4
```
Inspect `renders/contact_sheet.jpg` via `read_file` and deliver clickable links to the finished MP4 and contact sheet.

## 3. Bundled Reference Assets
- Font: `assets/fonts/LINESeedSansTH_A_Bd.otf`
- BGM: `assets/sfx/retro_funk.mp3`
- SFX: `assets/sfx/pop.mp3`, `whoosh.mp3`, `click.mp3`, `boom.mp3`, `snap.mp3`, `pipipi.mp3`
- Golden Reference Implementation: `/Users/dovyqwe/video-agent/edits/hf-img-1668-wandondotcom/index.html`
