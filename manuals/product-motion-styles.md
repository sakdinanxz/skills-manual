# Product Motion Styles (4 Original Signature Styles)

Reusable library of **4 original, non-copycat 9:16 (`1080×1920`) motion graphics styles** designed to turn static product images + specs into engaging Thai TikTok/Reels/Shorts promos. Built for **HyperFrames** (HTML/CSS/GSAP/SVG) or **Remotion** (React), with seamless handoff to **CapCut** (`capcut-cli` + `whisper-cli`) for voiceover recording and synced subtitles.

## Common Production Rules
- **Canvas:** `1080×1920` (9:16), `30 fps` (or `60 fps`), `20–30s` target duration.
- **Thai Typography:** Always load local `LINESeedSansTH_A_Bd.otf` via `@font-face` (`assets/fonts/LINESeedSansTH_A_Bd.otf`) so Thai glyphs render crisply with zero fallback drift.
- **Safe Zones:** Keep titles/badges inside top `12%–82%` vertical safe area (avoid TikTok/Reels right-side buttons and bottom caption bar).
- **Motion Law:** Every cut lands with a crisp `power4.out` / `expo.out` settle (`0.35s–0.5s`) followed by continuous micro-motion (drift, specular sweep, live meter/counter). Never static slides.
- **Voiceover-Ready:** Export clean visual MP4 (with optional low-volume BGM or silent track) so the user can record voiceover in CapCut and run Whisper sync + `Rising Blur-In` subtitles.

---

## Style 1: Dark Glass & Bento Spec (Apple Event / Tech Review Premium) — *Active Default*
- **Mood:** Sleek, expensive, trustworthy, high-contrast tech showcase.
- **Palette:**
  - Background: Obsidian `#080A0F` with subtle radial ambient orbs (`#1A2640` / `#2A1D12`) and faint 4% grid lines.
  - Cards: Frosted Liquid Glass (`rgba(255,255,255,0.06)`, `1px solid rgba(255,255,255,0.14)`, `backdrop-filter: blur(20px)`, `border-radius: 28px`).
  - Primary Text: `#F8FAFC` | Muted Text: `#94A3B8`
  - Accent: Electric Amber `#F59E0B` & Cyan `#38BDF8` (adaptable per product brand).
- **Signature Elements:**
  - Floating glass product showcase frame with diagonal **Specular Light Sweep**.
  - **Bento Grid Spec Tiles** with rolling animated counters (`48kHz`, `10g`, `49 ชม.`).
  - Live animated audio waveforms, signal bars, battery fill meters, and glowing active pills.
- **Best For:** Gadgets, microphones, headphones, electronics, smart home, high-ticket items.

---

## Style 2: Tactile Paper & Editorial Magazine (Collage Motion)
- **Mood:** Warm, artistic, handcrafted, standout on feed (anti-generic UI).
- **Palette:** Warm cream paper `#F6F1E9`, charcoal ink `#1A1A1A`, highlighter accent `#FFE600` / terracotta `#E05A47`.
- **Signature Elements:** Paper grain texture, Polaroid/magazine cutouts with tape corners, bold editorial serif/sans headlines, highlighter brush sweeps, stop-motion/stepped rotation accents (`±2°`).
- **Best For:** Lifestyle, skincare, home decor, fashion, minimal gadgets.

---

## Style 3: Kinetic Typography + Split-Focus (High-Retention Hook)
- **Mood:** Fast, punchy, rhythmic, zero-fluff sales energy.
- **Palette:** High-contrast matte black `#0D0D0D` + stark white `#FFFFFF` + 1 punchy brand accent (e.g. `#FF5C00` or `#D4FF00`).
- **Signature Elements:** Full-screen kinetic Thai headlines slamming in on beat, rapid split-screen crop into product detail with animated leader-line callouts and giant stat stamps.
- **Best For:** Fast TikTok/Reels affiliate hooks, flash deals, problem-solution reels.

---

## Style 4: Interactive App & Tactile UI (No Character / Live Widget Demo)
- **Mood:** Clean, functional, intuitive, "show don't just tell" product demo.
- **Palette:** Crisp light neutral `#F4F5F7`, pure white cards `#FFFFFF` with soft layered shadows, dark ink `#111827`, interactive accent `#2563EB` or `#F97316`.
- **Signature Elements:** Animated toggle switches (`Noise Reduction ON`), live sliders (`Reverb 1 → 10`), before/after comparison meters, animated cursor taps — zero stickman/copied mascots.
- **Best For:** Feature-rich products, apps, accessories with multiple modes/presets.

---

## Signature Narrator Mascot: Chibi Reviewer (Original Creator Avatar)
- **Approved by user (2026-12-14):** Replaces any stickman ("ไม่เอาไอ้ก้าง") with an original vector **Chibi Creator** SVG mascot wearing sleek glasses, studio headphones (`#F59E0B`), dark creator hoodie (`#1E293B` with `#38BDF8` trim), and a clip-on lavalier mic.
- **Placement:** Persistent bottom-right host (`bottom: 46px; right: 52px; width: 260px`) with a speech bubble (`#chibi-bubble`) to its left; scenes keep `bottom: 290px` inset so the mascot never overlaps product cards or CTA buttons.
- **Seek-Safe Expressions & Poses:** Drive speech bubble text deterministically via a `clock` tween `onUpdate` (never `tl.call`), paired with blinking (`#eyes-normal`), happy arcs (`#eyes-happy`), surprised mouth (`#mouth-wow`), head tilts (`#chibi-head`), waving/pointing arms (`#chibi-arm-l`, `#chibi-arm-r`), and subtle idle bobbing (`#chibi-body-group`).

---

## Workflow (HyperFrames → CapCut)
1. Initialize project: `hyperframes init <project-dir>` (or scaffold `index.html` + `compositions/` + `assets/`).
2. Copy product images, local font (`LINESeedSansTH_A_Bd.otf`), and optional BGM into `assets/`.
3. Author scenes in `1080×1920` following the selected Style (1–4).
4. Validate: `hyperframes check --json` (fix all errors).
5. Visual QA: `hyperframes snapshot` on key timestamps and inspect with `read_file`.
6. Render: `hyperframes render --out <output.mp4>`.
7. Optional CapCut handoff: Import rendered MP4 into a CapCut project via `capcut-cli` for voiceover recording and `whisper-cli` subtitle sync.
