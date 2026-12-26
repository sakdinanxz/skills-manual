# Minecraft Shader Studio (Locked Production Skill)

Use this skill whenever creating a **Minecraft 3D Shader video** (9:16 Vertical Short or 16:9 Widescreen) using our locked studio identity, character kit, Sildur's Vibrant WebGL2 shader engine, and pre-production approval workflow.

---

## 1. Ironclad Production Workflow (Never Skip a Gate!)

1. **Pure Comedy Script First (Zero Lecturing):**
   - Write a fun, problem-driven comedic story (~50s for Shorts).
   - **NEVER lecture or explain Minecraft rules aloud** (e.g., never say "wooden pickaxe can't mine iron").
   - **Silently obey 100% real Vanilla Minecraft physics** in every visual beat (real recipes, real block cracks, real damage knockback, real item drops).
   - Get user approval on the script first, then provide a **single-paragraph compact ElevenLabs version** (no timestamps, no stage directions, no blank lines, write acronyms phonetically like `ทีเอ็นที` instead of `TNT`).
2. **Audio Ingest & Exact Sync:**
   - Tight-cut silences + gentle tempo lift (`1.12x–1.15x`) + `-14 LUFS` loudnorm -> `assets/audio/vo_tight.wav`.
   - Transcribe with local Whisper `--model small` (`assets/audio/vo_tight_16k.json`) and map every camera beat & 1–3 word subtitle to exact spoken timestamps.
3. **Mandatory Visual Pre-Production Gate (BEFORE Final MP4 Render!):**
   - Render & visually inspect a **9-Panel Visual Storyboard (`storyboard_9panel.jpg`)** (3×3 grid of real rendered 3D frames).
   - Render **3 distinct vertical High-CTR Cover Thumbnails** (`1080×1920 PNG` + 3-way comparison sheet) using crisp non-blinking hero textures and zero text-on-face overlap.
   - Deliver **strictly 1 final caption** only.
   - **Wait for explicit user approval** before rendering the final 60fps MP4.
4. **Final 60fps Render & Frame Verification:**
   - Run `npx hyperframes check <dir> --json` (must pass with `0 errors`).
   - Render `npx hyperframes render <dir> -o outputs/<name>.mp4` (`60fps`, `CRF 16`, hardware GPU).
   - Verify with `ffprobe` and inspect a multi-frame strip extracted directly from the encoded MP4 before delivering.

---

## 2. Locked Visual & Technical Standards

### A. Sildur's Vibrant Shaders v2.03 Extreme-VL (WebGL2) + 4K Shadows + Lush Vanilla Biomes
- 2-pass HDR `HalfFloatType` `WebGLRenderTarget` post-processing:
  - `deferred` Rayleigh + Mie sky + soft volumetric 3D clouds
  - `gbuffers_water` 3-layer fine animated ripples + caustics
  - `composite` 7-tap Gaussian bloom + screen-space radial godrays (`0.42–0.64`)
  - `final` Uncharted 2 Filmic Tonemapping (`A=0.28..F=0.35`, contrast `1.94`, deep cool shadows vs warm sunlit highlights).
- **4K Shadow Map & Rembrandt 3-Point Lighting:** `4096×4096` `PCFSoftShadowMap`, low diagonal sun casting long crisp tree/mob shadows, warm rim light + soft front sky-bounce fill (keep `castShadow = true` on all characters, `receiveShadow = false` on heads/faces under crowns/helmets so eyes & expressions stay vivid!), plus dynamic flickering `PointLight` for torches, lava trenches, and burning mobs.
- **Authentic Mojang Pixel Fire (`fire_0.png`):** NEVER use solid orange boxes! Use the genuine 32-frame `16×512` Mojang `fire_0.png` vertical spritesheet stepped at 20 FPS inside a 6-plane alpha-cutout flame cage + rising dark voxel smoke & glowing orange embers + brief red fire-damage flashes!
- **Real Living Vanilla Minecraft Biomes:** Always surround clearings/fortresses with 65+ mixed Oak, Birch & conical Spruce trees, stepped 360° voxel mountain ridges, winding Sildur's shader river w/ sandbanks & sugar cane, 500+ crossed tall grass & wildflowers, wild pumpkins, and blocky square voxel trenches/structures.

### B. Locked Mascot Character & Accessory Stock (`src/actors/mcActors.js`)
- **Skin (`streetwear_king`):** 16×16 detailed pixel face (`#FBC696`), **clean short masculine black haircut (NO long side hair locks)**, **3D matte-black over-ear studio headphones w/ titanium ring accents**, lifted charcoal crewneck sweatshirt & cargo pants, Panda sneakers.
- **Cape (`iron_golem`):** Articulated Minecon 2015 Iron Golem Face Cape (plus 4 alternate capes in `CAPE_LIST`: `mc_lever`, `mc_piston`, `mc_pickaxe`, `mc_migrator`).
- **3D Hat Stock (`HAT_LIST`):**
  - `christmas_hat`: 3D voxel Santa hat with fluffy fur brim, holly berries, and bouncy swaying pom-pom.
  - `royal_crown`: Real volumetric 3D gold crown with crimson velvet and emissive gems.
- **Required Tactile Minecraft Action Animations:**
  - **Wood Chopping:** 10-stage pixel crack overlay (`destroy_stage_0..9`), rapid right-arm `punch_run` swing, 3D wood chip burst, and spinning floating log item drop on break.
  - **Block Placing:** Authentic downward `place` arm swing holding mini 3D block -> real 3D block elastic `easeOutBack` pop-up + base dust puff ring.
  - **Blast Knockback:** Parabolic air launch (`knockback` pose) + Minecraft red damage flash (`hurtFlash`) + HUD Hearts drop with red shake glow.
  - **Eating Food:** Front-3/4 framing showing broad-facing 3D extruded pixel food item right at mouth + flying food crumbs + `eat`/`burp` SFX + HP/Hunger recovery.

### C. Mandatory Blockbuster Storytelling Pacing (`1225` Standard — Vertical 9:16 & 16:9 Parity!)
- **NEVER limit a 50–110s clip to 9 slow static shots!** The 9-panel storyboard is only a summary gate; the actual `src/timeline.js` MUST author **20–35 rapid multi-angle shots (new camera angle every 1.2–3.5 seconds)** combining:
  - **High-Angle Crane Pull-Backs** (revealing overflowing mob oceans & forests)
  - **Back-of-Hero 3/4 Orbits** (showcasing the Minecon 2015 Iron Golem Cape + 3D Hat facing the threat)
  - **Low-Angle Ground Dolly Tracking** & **Expressive Hero / Mob Close-Ups**
  - **First-Person POV (`FPVViewModel` + Crosshair + Flying Block Debris)** for chopping, mining, building, door-sealing, and water-bucket clutches
  - **Isometric Timelapse Builds (`00:01 → 00:10` stopwatch)** where structures visibly rise block-by-block
  - **Top-Down Tactical Overhead Maps** with dashed attack vectors, callout boxes, and Minecraft nametags
  - **Western Standoff Ultra-Tight Quick Cuts** before major comedic plot twists
- **Full `1225` Typography, HUD & Transition Toolkit (`src/overlay/hudOverlay.js`):**
  - **Font:** JUNGLE SMP Chiseled 3D Beveled Block (`LINESeedSansTH` Heavy + `MonaDisplay` Black).
  - **Required Dynamic Elements:** Big 3D Chapter Title Cards (`DAY 1..7` / `#1..#3`) + Progress Stepper Bar, Live Rolling Mob Counters (`1,000,000 → 1`), Giant Shaking Pixel Hearts on low HP, Classic Minecraft Floating Nametags, Action-Bar Toasts, Comic Anime Speed-Lines, Vortex Swirl Transitions, and Impact Flash Cuts.
  - **9:16 Safe Zones:** Top-Safe Minecraft Hotbar + Hearts + Hunger at `y = 152..265`; Spoken 1–3 word subtitles at `y = 1320` (clears TikTok/Reels/Shorts bottom UI).

---

## 3. 5-Track Audio Architecture (`index.html`)

Every `<audio>` clip must have a unique `id`, non-overlapping `data-start` + `data-duration` per track, and exact media-fit durations:
1. **Track 1:** ElevenLabs Thai Voiceover (`-14 LUFS`, `volume 1.0`)
2. **Track 2:** Mojang TNT Fuse & Explosion SFX (`creeper_fuse.wav`, `explode1.wav`)
3. **Track 3:** Mojang Action SFX (`punch1/2`, `wood_break`, `pop`, `wood_place`, `classic_hurt`, `eat1`, `burp`, `levelup`)
4. **Track 4:** Bespoke Suspenseful Chase-Countdown BGM (`volume ~0.28`) with **hard silent cuts on comedic plot twists**
5. **Track 5:** Viral Meme SFX (`vine_boom`, `meme_pop_up`, `meme_record_scratch`, `meme_cartoon_boing`, `meme_ding`, `meme_sad_trombone`)
