# kinetic-talking-head (Pure Project 1214-4 Style)

Turn raw talking-head + product demo footage in a CapCut project (`9:16`, `1080×1920`, `60 fps`) into a fast-paced kinetic talking-head reel replicating `1214-4` (`export_1797238818607.MOV`), verified with `capcut-cli`.

## Core Visual Elements (from `1214-4`)
1. **Tight Jump-Cuts + Dramatic Punch-In Zooms**:
   - Strip all stumbles, retakes, and dead air (`silencedetect=noise=-30dB:d=0.3`).
   - Alternate `scale: 1.00` and `scale: 1.20–1.22` on emphasis phrases and close-ups.
2. **Yellow Highlight-Box Emphasis (`#FFE600` + Black Text)**:
   - Key punchlines use `background_style: 1`, `background_color: "#FFE600"`, `background_round_radius: 0.08`, and `#000000` text (like `มีข้ออ้าง`), alternating with crisp `#FFFFFF` lead-in phrases.
3. **Tilted Glowing Keywords**:
   - Big keywords (like `ไม่มีเวลา`) use white `#FFFFFF` text with outer glow (`diffuse: 0.35`, `distance: 0.0`, `alpha: 0.9`) and slight tilt (`rotation: -5°`).
4. **PiP B-Roll Overlay Card**:
   - Product/demo moments pop up as a smaller overlay card (`scale: 0.45`, `y: -0.12`) over the zoomed-in speaker with a clean label above it (like `ตั้งกล้อง`).
5. **Standalone by Default**:
   - Do **not** mix `tiktok-workflow` (`Vignette 26`, `Green Orange 15`, `Adjust1` D-Log LUT, `Retro Funk1095`, or bottom `Rising Blur-In` subtitle rail) unless the user explicitly asks to combine them.

## Verification
- Sync all 3 timeline JSON files (`draft_info.json`, `template-2.tmp`, `Timelines/<project-id>/draft_info.json`).
- Run `capcut-cli lint "<project-dir>" -H --no-check-paths` (`0 errors · 0 warnings`) and `capcut-cli diagnose "<project-dir>" -H` (`Diverged: no`).
