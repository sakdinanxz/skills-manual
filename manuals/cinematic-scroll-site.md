# Cinematic scroll site

Use when the user sends a screen recording or reel of an award-style scroll website (e.g. agency sites built with WebGL/GSAP) and wants the same feel for their own product, often to share with an audience who will open it on their phones.

## 1. Study the reference video

1. Probe it: `ffprobe -v error -show_entries format=duration:stream=width,height -of compact <file>`.
2. Contact sheets at 1 fps to find where the site is on screen: `ffmpeg -i <f> -vf "fps=1,scale=480:-1,tile=4x4" s_%d.jpg`.
3. Crop the site area at 2 fps for detail: `ffmpeg -i <f> -vf "fps=2,crop=W:H:X:Y,scale=300:-1,tile=8x3" r_%d.jpg`. Read every sheet.
4. Write down, scene by scene: what is pinned, what moves with scroll (scrub) vs plays once, transitions between scenes, type style (size, serif or sans), palette, and how text enters.
5. Never copy the reference's artwork, brand or copy. Rebuild the techniques with the user's own product, photos and story.

## 2. Technique catalog (GSAP 3.12.5 + ScrollTrigger from cdnjs)

Every scene is a `section.scene` at `height:100svh; overflow:hidden`, pinned with one timeline:
`gsap.timeline({scrollTrigger:{trigger:'#s2',start:'top top',end:'+=400%',pin:true,scrub:1}})`.
Longer `end` = slower scene. Put ScrollTrigger on the timeline, never on child tweens.

- **Curtain reveal**: two absolutely positioned panels (`repeating-linear-gradient` folds) over a sky scene; tween `xPercent:-104 / 104` with a little `skewY` and `scaleY`, valance moves up. Title fades in behind.
- **Zoom-through (camera dive)**: full-bleed photo `scale` to ~3 with `transformOrigin` on the detail, then cross-fade into a vector drawing (SVG, `preserveAspectRatio="xMidYMid slice"`) and tween a plain object `{x,y,w,h}` that you write into `viewBox` on `onUpdate`. Keep `h = w * innerHeight/innerWidth` so slice framing is exact. One caption card per shot: fade in after the camera arrives, fade out before it leaves. A small inset photo of the real detail sells it.
- **Sky / legend scene**: blue gradient, SVG clouds that part (`x:'-40vw'` / `'40vw'`), stars that stagger in `from:'random'`, a landscape silhouette rising with `yPercent`, stacked text lines that replace each other.
- **Blueprint draws itself**: clone the product SVG, set every shape to `fill:none; stroke:#2C5BA8; pathLength=1; stroke-dasharray:1; stroke-dashoffset:1`, scrub `strokeDashoffset` to 0 with a tiny stagger, then cross-fade to the colored version. Pair with a counter tween for the key number.
- **Silk sweep transition**: an SVG path with a huge `stroke-width` (≈900 in a 1000×1000 `preserveAspectRatio="none"` box) drawn with `stroke-dashoffset` at the end of a scene, in the next scene's background color, so the cut is seamless.
- **Framing elements**: leaves or props enter from the four corners to frame a big number (price, stat).
- **Finale**: wordmark with a period, one line of copy, two CTAs that jump to the interactive part.

## 3. Interactive part (audience plays on phones)

After the film, add a light section: a zoomable product drawing (viewBox pan/zoom with pointer events, two-finger pinch, + / − buttons, hotspots that call `focusPart()` from `getBoundingClientRect` converted with `getScreenCTM().inverse()`), an exploded "layers" toggle, a side panel per part, then option chips, quantity and a demo cart (localStorage in try/catch, checkout says it is a demo).
- Stage: `touch-action:pan-y` until zoomed, then `none`, so phones can still scroll the page.
- Wheel zoom only with ctrlKey or when already zoomed, so desktop scrolling is not trapped.
- Scale hotspot rings by `vb.w/1000` so they stay finger-sized when zoomed.

## 4. Mobile and quality

- `ScrollTrigger.config({ignoreMobileResize:true})`; use `svh`; give grid children `min-width:0`; check `document.documentElement.scrollWidth` equals the viewport width.
- `[hidden]{display:none!important}` so drawers stay closed.
- `prefers-reduced-motion`: skip pins and show final states.
- Test with Playwright at 1366×820 and 390×780: read each pinned trigger's `start/end`, scroll to fractions of each scene, screenshot, contact-sheet them, fix overlaps. CDNs may be blocked in the sandbox: `npm i gsap@3.12.5` and `page.route('**/gsap.min.js', r=>r.fulfill({path}))`.

## 5. Ship for an audience

- Publish as an Artifact (images as supporting `files`), keep one URL across versions.
- Tell the user the link is private until they open Share and allow anyone with the link.
- Make a QR of the link with Python `qrcode` and send it for the presentation slide.