# Hybrid 2.5D Ink-Outline & 3D Spherical Orbital Camera Grammar

This skill preserves the exact camera choreography, parallax rules, and 2D-in-3D character rendering rules verified side-by-side against the reference 9:16 video.

## Core Camera Movement Doctrine (NON-NEGOTIABLE)

1. **Always Use Spherical 3D Orbital Arcs — Never Static Flat Push-Ins**
   - Compute camera position around a 3D target point `(tx, ty, tz)` using polar coordinates:
     ```js
     const az = (azDeg * Math.PI) / 180;
     camX = tx + Math.sin(az) * radius;
     camZ = tz + Math.cos(az) * radius;
     ```
   - **Sign rule for background parallax**: Moving `azDeg` from **positive → negative** (`+22° → -26°`) sweeps background props behind the character from **right → left**; moving **negative → positive** (`-24° → +20°`) sweeps background props from **left → right**.
   - Every narrative / talking shot sweeps smoothly through **25°–55° of horizontal orbit** combined with a radius change (`radiusFrom → radiusTo`), creating unmistakable 3D parallax against mid/background props (masts, wheels, lanterns, islands, railings).
   - Use a **curved 360° sky cylinder** (`CylinderGeometry(..., openEnded=true, BackSide)`) instead of a flat sky plane so wide 55° orbital sweeps never expose sky edges.

2. **Mandatory Bright Unlit-Tinted Y-Billboard Characters (NEVER Muddy Lambert!)**
   - Render 2D characters on 3D **`MeshBasicMaterial`** (`transparent: true, alphaTest: 0.08`) planes paired with a **`customDepthMaterial` (`MeshDepthMaterial` + `alphaTest: 0.45`)** so they **cast real 3D silhouette shadows** onto decks/floors while staying **bright, vibrant, and luminous** (never darkened to muddy brown by `N·L`!).
   - Tint characters cleanly per scene mood via `material.color` (`#FFFFFF` Day/Lab, `#FFF0DC` Sunset, `#DCE6FA` Twilight, `#AEBAD1` cool moonlit silver-blue in Dark Hold, `#A6FFB8` Night Vision) + a soft radial dark contact shadow in bright scenes or soft white radial foot spotlight halo in dark scenes.
   - **Character art proportions (768×1024 canvas)**: Sleek uniform `#231B2E` ink outline (`11px`), slimmer capsule torso (`rx: 94, ry: 158`), 2 delicate buttons, **single-stroke curved noodle arms** (no chunky black outer casing), **clean thin straight legs** (no bulky cartoon shoes), and soft radial face/torso inner highlight gradient.
   - Every frame, AFTER positioning the camera (`applyCameraShot`) and calling `camera.updateMatrixWorld(true)`, rotate each character's root group around Y to face the camera:
     ```js
     group.rotation.y = Math.atan2(camera.position.x - group.position.x, camera.position.z - group.position.z);
     ```
   - Project any 2D HUD overlay target (e.g., Night-Vision reticle locked to an eye) from 3D world space using the camera's right vector + `Vector3.project(camera)` AFTER `camera.updateMatrixWorld(true)`.

3. **Clean Low-Contrast 3D World & Un-Stretched 3D Clouds**
   - Use **soft, low-contrast seams** on wood planks (`rgba(68, 34, 12, 0.52)`) and cobblestone/brick floors (`rgba(85, 92, 104, 0.55)`) — never loud thick pure-black grids.
   - Keep the sky cylinder a pure vertical color gradient, and place **un-stretched 3D billboard cartoon cloud sprites** floating around the sky tinted smoothly per mood.
   - Keep mid-ground props (e.g. ship wheel `radius ~0.62`, placed back at `z = -2.55`) scaled politely so they create parallax depth without crowding characters or blocking ocean/island vistas.
   - In dark interior spotlight shots, use a **slim tapered spotlight cone** (`radiusTop ~0.44, radiusBottom ~0.96, opacity ~0.56`) against deep midnight `#05060E` walls so dark left/right frame margins stay dramatic.
   - On hero 3D spheres (e.g. giant eyeball), keep inverted-hull outline thin (`scale: 1.016`).

3. **Signature Shot Arcs & Scale Contrast**
   - **Hook Reveal (Tight CU → Wide Pull-Out + Orbit)**: Start tight (`radius ~3.1`, hat touching frame edges) and pull out smoothly (`radius ~5.5`, `ease: "out"`) while orbiting ~20° to reveal the full environment & props.
   - **Unbroken Mood-Morphing Long Take (Multi-Stage `camStages`)**: Instead of cutting between setup and reveal, run a single continuous 50°+ orbital push-in across 2 stages while smoothly `lerp`-blending sky dome layers, ambient, hemisphere, directional light, and background color (e.g., Golden Sunset → Deep Twilight Navy over `0.8–0.9s`).
   - **White Flash World/Mode Transitions**: On major location or vision-mode jumps (e.g., bright deck → dark interior, or normal dark → emerald Night Vision), trigger a crisp `0.24–0.28s` full-screen white flash peaking on the cut frame.
   - **Tight MCU → Snap-Wide Reveal**: Push tight (`radius ~3.2`) for a key gesture (e.g., sliding eyepatch across face), flash white, then **instantaneously snap back** to a wide two-shot (`radius ~5.0 → 5.5`) revealing the whole room & secondary character.
   - **Hero Outro Crane-Up + Pull-Out**: Stage A holds tight MCU (`radius ~3.3`) with gentle orbit; Stage B performs a dramatic pull-out + upward target lift (`radius 3.25 → 5.85`, `targetY +0.55`, `fov 38 → 44`) placing the character in the lower-left hero zone while a floating emblem descends into the upper sky.
   - **Studio / Infographic Flat Contrast**: Reserve clean straight-in linear push-in (minimal drift `0.01`) for studio proof cards (e.g., MythBusters Lab), and use gentle 3D orbital parallax around 3D hero cutaway objects (e.g., giant dilating eyeball over ocean islands).

4. **Impact Shake & Alive Micro-Drift**
   - Layer deterministic subtle handheld breathing drift (`sin(t * 1.55) * 0.025`, `cos(t * 2.05) * 0.016`) on all shots (except flat studio cards).
   - Sync damped sinusoidal impact camera shakes (`amp * (1 - dt/dur)^2 * sin(dt * 92)`) with comic white-gold impact starbursts and metallic/impact SFX.

## Modular Swappable Architecture Reference

Reference implementation lives in `/Users/dovyqwe/pirate-25d-demo/`:
- `src/engine/cameraRig.js` — Spherical Orbit + Multi-Stage + Shake engine
- `src/engine/world3d.js` — Ink-outlined 3D sets + dual-layer sky mood crossfading
- `src/characters/skins.js` — Drop-in character skin configs (swap character in one file)
- `src/characters/CharacterRenderer.js` — Y-billboarded 2D-on-3D character renderer
- `src/overlay/hudAndFx.js` — 2D HUD reticles, comic bursts, white flashes, badges
- `src/overlay/subtitles.js` — Kanit ExtraBold dynamic yellow-highlight captions
