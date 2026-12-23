# minecraft-stickman — 2.5D Stickman in Real Minecraft 3D (9:16 • 60fps)

Production-proven pipeline for creating viral 1-minute (54–60s) 9:16 vertical Thai Minecraft storytelling Shorts starring our **Style 3 2.5D Stickman Mascot** inside crisp Vanilla Minecraft 3D worlds using **Three.js + HyperFrames + GSAP** with **100% real Mojang textures & sound effects**.

## 1. Locked Channel Standards (Do NOT deviate unless user requests)

1. **Character — Style 3 (`stickman_rig.js` included in this skill folder):**
   - Cel-shaded warm cream oval head (`#FCFBF7`), thick ink (`#231F32`), cool lavender-gray left crescent shadow (`#D5D7E8`), warm gold top-right rim (`#FCE09B`), 3/4 perspective head turn, glossy vertical oval eyes with double catchlights, mood-reactive top-left ahoge sprout, rosy cheek blushes.
   - Pure tapered **Line Animation** torso, arms, legs, hands, and feet.
   - Compact dynamic **warm-orange mini-scarf** (`#FF8A2B`) with pose-reactive fluttering tails.
   - Crisp **white Sticker Halo** around the entire sprite so dark limbs pop cleanly off dark dirt, stone, caves, and Netherrack.
   - Supports **First-Person POV right-arm viewmodel** (with orange cuff + cartoon fist + held tool/bucket), **real Mojang Shield** (`entity/shield/shield_base_nopattern.png` front `12×22` crop, slim `4–5px` border, both-arm brace when blocking), and **Boots modes** (`none` / `slime` / `slime100` / `wearGoldBoots`).

2. **YouTube Shorts Top-Safe HUD (Locked Layout #2):**
   - **Top Hotbar (`#mc-hotbar-top`):** `top: 186px`, `width: 790px`, `height: 94px` (clears top Shorts bar & avoids bottom caption/music bar + right action rail).
   - **Hearts Row (`#hearts-row` / `#hc-hearts-row`):** `top: 294px` cleanly right below the Top Hotbar.
   - **Crafting UI (`#craft-panel`):** `top: 386–394px`, compact `78px` 3×3 slots (`92px` 2×2) so it sits cleanly between Hearts and the Mascot's head.
   - **NO top-left camera/person badge** (`3RD PERSON` / `FIRST-PERSON POV` banned).
   - **Game Over / `YOU DIED!` screen:** `padding-bottom: 520px` so the red title + button sit cleanly *above* the knocked-out mascot.
   - *Script Reminder:* When narrating HUD items or hearts, always say **"ข้างบน"** (never "ข้างล่าง").

3. **Subtitles (Locked):**
   - Font: `Kanit Black` 900 (`/Users/dovyqwe/Library/Fonts/Kanit-Black.ttf`), pure `#FFFFFF`, `-webkit-text-stroke: 26px #000000; paint-order: stroke fill`, soft drop shadow, `98px`, `letter-spacing: -1.5px`, elastic pop-in.
   - Position: **`top: 1280px`** (safely above YouTube Shorts bottom caption zone `y > 1485`).
   - Pacing: **1–2 natural Thai words** at a time, clean Thai spelling, **NO technical jargon** (`POV` / `3D`).

4. **100% Authentic Mojang Assets & SFX (ZERO AI/Synthetic SFX):**
   - Permanent library: `/Users/dovyqwe/minecraft-asset-library/`
     - Vanilla textures: `resource-pack/textures/` (`4,010` PNGs, always `NearestFilter`, no mipmaps)
     - Real game SFX: `sounds/all_ogg/` (`5,138` OGGs) & `sounds/_quick_picks/` (`152` curated WAVs)
   - Never use synthetic/beepy/AI-generated SFX. Convert needed `.ogg` → 48kHz stereo `.wav` via `ffmpeg`.
   - Dark block cracks: use Vanilla `destroy_stage_0..9.png` with `MeshBasicMaterial({ color: 0x120d08, opacity: 0.84 })`.

5. **3D World Engines:**
   - **Standard Voxel Mode:** Culled Voxel Chunk Mesher + Per-Vertex Voxel Ambient Occlusion + `256×256` Vanilla Texture Atlas + deterministic `InstancedMesh` shatter/particle bursts + blocky 3D Minecraft Mobs (Creeper, Skeleton, Zombie, Piglin, Ghast).
   - **Cursed Round Mode (optional theme):** Instanced `SphereGeometry` + `CylinderGeometry` wrapped in 2×1 tiled Vanilla textures (`NearestFilter`), round sun, spherical clouds, circular Hotbar/Crafting UI, rolling sphere physics.
   - **Billboard Rule (Critical):** Always call `camera.position.set(...)` and `camera.lookAt(...)` **BEFORE** calling `mascot.setTransform({ ..., camera })` at the end of `renderAt(t)` so out-of-order HyperFrames snapshot seeks never turn the mascot sideways.

---

## 2. Script-First Single-Render Workflow (Fastest & Zero Double-Render)

1. **Step 1 — Deliver the 6-Act Thai ElevenLabs Script First:**
   - Write **18 punchy Thai lines** (~175–195 words → ~65–70s raw → ~53–58s after tight-cut → `54–59s` final video).
   - Escalating 6-act structure: Hook → Action/POV → Crafting/Upgrade → Escalation/Twist → Climax → Hilarious Minecraft Callback Ending (`YOU DIED!` / `GAME OVER!`).
   - Save to `<project>/elevenlabs_vo_script.txt` and send directly in chat with ElevenLabs settings (`Zie - Friendly Thai Tech Narrator`, Stability `0.45–0.50`, Similarity `0.75`, Style `0.35–0.45`).

2. **Step 2 — Ingest VO & Parallel Asset Prep:**
   - Copy user's `.mp3` to `<project>/assets/vo_raw.mp3`.
   - Run sandboxed transcription + tight-cut (`-14 LUFS`, dead air trimmed):
     ```bash
     ffmpeg -y -i assets/vo_raw.mp3 -ar 16000 -ac 1 assets/vo_16k.wav -loglevel error
     /opt/homebrew/bin/whisper-cli --no-gpu -t 6 -bs 1 -bo 1 \
       -m /Users/dovyqwe/.cache/whisper-cpp/ggml-large-v3-turbo-q5_0.bin \
       -l th -f assets/vo_16k.wav -osrt -oj -of assets/vo_raw
     python3 /Users/dovyqwe/minecraftv1_portable_kit/tight_cut_vo.py <project>
     ```
   - While Whisper runs (~90s), prepare textures/SFX using `/Users/dovyqwe/.venvs/manim/bin/python3` (has Pillow), copy `stickman_rig.js` from this skill folder, copy local `three_pkg`, `gsap.min.js`, and fonts (`Kanit-Black.ttf`, `LINESeedSansTH_A_Bd.otf`).

3. **Step 3 — Lock `BEATS`, `CAPTIONS`, and Non-Overlapping `<audio>` Tracks:**
   - Map `BEATS` and `CAPTIONS` directly to exact timestamps in `assets/vo_tight_map.json`.
   - Set `#root` `data-duration` to `ceil(tight_duration + 1.2)` (target `54–59s`).
   - Place `<audio id="vo-main" ... data-track-index="2" data-volume="1.00">` and all real Mojang `.wav` SFX across `data-track-index="3..5"` (`0.42–0.78` volume, exact durations, **zero overlaps on the same track**).
   - Keep strictly **ONE** root `index.html` with `data-composition-id="root"` in the project directory.

4. **Step 4 — Visual Snapshot QA & Single 60fps Render:**
   - Run `npx hyperframes snapshot --at <12 key timestamps> --out _snapshots` and inspect `contact-sheet-1.jpg` & `contact-sheet-2.jpg` with `read_file`. Fix any framing, wall backing, or clipping issues before rendering.
   - Render once:
     ```bash
     npx hyperframes render --output <project>/<name>_VO_60fps.mp4 --quality high
     ```
   - Verify with `ffprobe` (`1080×1920`, `60fps`, H.264 + AAC 48kHz stereo).
   - *Hot-fix Audio Patch Trick:* If a single spoken line needs fixing after render, splice the replacement ElevenLabs phrase cleanly at the silence valleys (`atempo` ±5%, RMS-matched, 12ms crossfade) and remux with `ffmpeg -c:v copy` in 2 seconds without re-rendering video!

## 3. Golden Reference Projects on This Machine
- Episode 1 (Nether Survival): `/Users/dovyqwe/mc-nether-60s/`
- Episode 2 (Hardcore 3 Hearts + Mojang Shield): `/Users/dovyqwe/mc-hardcore-3hearts/`
- Episode 3 (Jump Boots Lv.100 + MLG Water Bucket): `/Users/dovyqwe/mc-jump-boots/`
- Episode 4 (Cursed Round Minecraft World): `/Users/dovyqwe/mc-round-world/`
