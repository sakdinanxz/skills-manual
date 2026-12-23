# minecraft-stickman-cover — Locked Style C Minimal Editorial Cover (9:16 • 1080×1920)

Creates cohesive, ultra-clean, high-CTR vertical covers (`1080×1920` PNG) in the channel's **locked Style C (Minimal Clean Editorial)** aesthetic, directly using real 3D episode snapshots and Vanilla Mojang item/block assets.

## 1. Locked Style C Visual Recipe

1. **Top Clean Typography (NO Heavy Black Stroke!):**
   - **Line 1 (Setup):** `LINESeedSansTH_Bd.ttf` (`72–78px`), pure white `#FFFFFF`, centered at `y ≈ 148–154px`, soft dark cinema shadow (`GaussianBlur 18`, `dy = 8`).
   - **Line 2 (Big Hook):** `LINESeedSansTH_He.ttf` (`124–146px`), pure white `#FFFFFF`, centered at `y ≈ 246–252px`, soft cinema shadow (`GaussianBlur 22`, `dy = 12`).
   - **Glowing Theme Pill Tag:** `BaiJamjuree-Bold.ttf` (`44–50px`) inside a rounded pill (`y ≈ 434–516px` — leave clean breathing room below Thai lower vowels like `ู`!) with matching `GaussianBlur(18–20)` outer glow:
     - Slime / Jump theme: Neon Lime `#BEF264` pill + dark navy `#0F172A` text (`LEVEL 100`)
     - Hardcore / Danger theme: Crimson Red `#EF4444` pill + white text (`HARDCORE MODE`)
     - Nether / Fire theme: Fiery Orange `#F97316` pill + white text (`NETHER SURVIVAL`)
     - Cursed / Mystery theme: Electric Sky `#38BDF8` pill + dark navy `#0F172A` text (`CURSED ROUND WORLD`)

2. **Center Hero Frame (`y ≈ 520–1260px`):**
   - Start from the cleanest, highest-drama 3D episode snapshot (`_snapshots/*.png`).
   - Repaint any Top HUD (`y = 0..440`) cleanly with matching sky gradient, and patch over burned-in subtitles (`y = 1255..1445`) with clean matching terrain (grass / clouds / Netherrack / round grass).
   - Add subtle radial burst rays (`alpha 18–24`) + soft dark top (`y = 0..540`) & bottom (`y = 1260..1920`) atmospheric vignettes so typography and items pop hard on small mobile grids.

3. **Lower-Middle Hero Pop-Out (`y ≈ 1240–1690px`):**
   - Soft theme-colored radial aura glow (`GaussianBlur 70`).
   - **1–3 pixel-crisp Mojang item or 3D-shaded orb stickers** upscaled with `Image.Resampling.NEAREST`, wrapped in a **10–12px pure white sticker outline** + dark drop shadow.
   - **Bottom Hook Pill Badge (`y ≈ 1592–1688px`):** `LINESeedSansTH_He.ttf` (`46–48px`), dark ink `#09090B` text on vivid gold `#FACC15` rounded pill with `8px` dark outline & hard drop shadow (e.g., `JUMP BOOST X`, `ตายแล้วลบโลก!!`, `เอาชีวิตรอดยังไง?!`, `ผิดกฎหมายมายคราฟ!!`).

## 2. Reusable CLI Script (`make_cover_style_c.py`)

Run with the local Pillow venv (`/Users/dovyqwe/.venvs/manim/bin/python3`):

```bash
/Users/dovyqwe/.venvs/manim/bin/python3 \
  /Users/dovyqwe/.agents/skills/minecraft-stickman-cover/make_cover_style_c.py \
  --hero /path/to/hero_frame.png \
  --line1 "ถ้าผมเกิดมามีแค่" \
  --line2 "3 หัวใจ!!" \
  --tag "HARDCORE MODE" \
  --theme red \
  --bottom "ตายแล้วลบโลก!!" \
  --items /path/to/item1.png /path/to/item2.png /path/to/item3.png \
  --out /path/to/cover_9x16.png
```

Always inspect the output PNG with `read_file` to verify zero vowel/pill collision and zero leftover HUD/subtitle artifacts!

## 3. Matching Copy Deliverable (Always include with Cover)
Whenever generating a cover, also provide copy-pasteable Thai text for:
1. **3 YouTube Shorts Title options** (Curiosity / Twist-Comedy / Short Punchy + `#minecraft #shorts`)
2. **YouTube / TikTok / Reels Description Caption** (2–3 punchy storytelling lines + engagement question + 8 core hashtags)
3. **Pinned Comment** (comment-bait question to boost retention & replies)
