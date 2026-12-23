# CapCut edit (user's house style)

Values below were read from the user's real CapCut projects (`1031` = vertical talking-head, `1021 (2)-copy` = horizontal long-form), Oct 2026.
In the draft file every slider is stored 0–1; **the CapCut UI shows value × 100**. All numbers here are UI numbers.

## How to work

1. **Drive CapCut with computer use** (load the `computer-use` skill, `request_access` for "CapCut"). Prefer background `app_*` tools.
   If computer-use tools are missing, tell the user to turn on Settings → This computer → Computer use in the Claude app.
2. Apply the preset below for the kind of video.
3. **Verify** after CapCut autosaves (a few seconds) by running the read-only dump:
   `python3 -I ~/.claude/skills/capcut-edit/scripts/dump_draft.py [project-folder]`
   (no argument = most recently saved project). Compare against the preset; fix in the UI if anything differs.
4. Never write to `draft_info.json` by hand — CapCut keeps it open (`.locked`) and overwrites it; edit through the UI only.

Projects live in `~/Movies/CapCut/User Data/Projects/com.lveditor.draft/<name>/`.

## Preset A — Vertical talking-head (9:16, 1080×1920, 60 fps)  ← default

**Cutting**
- Main track: jump cuts on the talking take, remove pauses/retakes. Clip length ~0.9–4.5 s, average ~2.3 s.
- Speed 1.0×, scale 100% on the main track (no punch-in on main clips).
- B-roll / overlay on 1–2 tracks above the main, 1.7–4.2 s each, usually 3 pieces per minute. An end card/overlay may sit at ~77% scale.

**Retouch (Retouch → Face/Skin), applied to every footage clip** — current values from project 1118 (2026-11-18,
"จดจำการรีทัช… ครั้งหน้า"). The user applied them to all 29 clips, b-roll included.
| Setting | UI value |
|---|---|
| Smooth | 36 |
| Whitening | 29 |
| Dewrinkle | 29 |
| Dark circles | 15 |
| Smile lines | 12 |
| everything else (Auto, Even, reshape) | 0 |
| Makeup | off |

For reels finished from the terminal, `capcut-reel-finish` writes this retouch itself (`house_look.py`, CapCut closed).
Older preset (1031, Oct 2026), replaced: Auto 0, Whitening 12, Even 31, Dewrinkle 0.

Tip: set it on the first clip, then select all main clips and apply, or set it before splitting so every cut inherits it.

**Filter:** none. Vivid Glam 20 was removed on 2026-11-18 at the user's request ("vivid glam 20 เอาออกไปเลย"). Don't add a filter unless they ask.

**Effect (effect track, whole video)**
- **Vignette — texture 10**

Confirmed again on reel 1116 (2026-11-16): both run from 0 s to the end of the main video track. For product reels, the
`capcut-reel-finish` skill now writes the filter and vignette from the terminal (`scripts/house_look.py`, with CapCut closed),
together with the captions, so the UI steps above aren't needed there. 1116 had no retouch, because its footage is product B-roll with no face.

## Preset B — Horizontal long-form / vlog (16:9, 1920×1080, 60 fps)

Filters seen (each on its own filter-track section, intensity in brackets):
- Classy Bronze (100) — main look, used most
- 4K (24), Flash CCD (17), Vivid Glam (25), Cinematic Glow (23), Dreamy Fog (50), Olive Film (100) — for specific sections

Adjust track: Brightness −6, Temperature −12 (slightly darker and cooler); saturation/tone left at 0.

Video effects used for accent moments:
- Radial Blur 2 — intensity 17, size 35, luminance 15, filter 15 (shift 50/50)
- FPS Lag — speed 66 (default) or 0
- Camera Shake — speed 21; Blur — 14 or 50; Edge Glow — luminance 25; Noise 1 — speed 33

## When the user wants a different look

Ask which preset or which values to change, then record the new numbers in this file so the next edit uses them.
