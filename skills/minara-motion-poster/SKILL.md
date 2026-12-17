---
name: minara-motion-poster
description: Make a short (≈3s) Minara motion poster — a still poster where only a few elements move (cinemagraph style), with a big title, small subtitle and the Minara wordmark — in the Minara film look (Geist, neutral silk backdrop with a rich, colourful key visual, subtitle large enough to read on a phone, signature "snap" easing). Works from an existing script/plan doc (extracts the feature and its lines) or from a brief the operator types in. Comes up with a creative, playful visual concept for the feature (e.g. a private cloud sandbox floating among drifting 3D clouds), builds it as a HyperFrames composition with real product UI, previews it with a scrubber page, then exports exactly like the Minara launch films — 4K60 master → 2560×1440 60fps H.264, plus the richest frame as a cover held 0.1s at the start. Use for /minara-motion-poster, "动效海报", "动态海报", "KV 动效", "motion poster", "3 秒海报", "做个几秒的宣传动效", "功能海报动起来".
---

# /minara-motion-poster — a 3-second Minara poster that comes alive

**A living still, not a mini film** (the operator, 2026-10-26): frame 0 is already the finished poster — every element in its final place. Nothing builds up, enters, leaves or turns into another picture. Over three seconds only **2–4 chosen elements move** (clouds drift, a boundary flows, a lock clicks, a progress line runs), the rest stays perfectly still, and the last frame matches the first so it loops.

Worked example: Minara Web cloud sandbox poster (2026-10-26), `examples/web-cloud-sandbox/` — `index.html`, `preview.html`. Read it for layout, depth and the cloud / sandbox elements. Note: its 0–1s UI build-up and push-in predate the living-still rule; new posters start complete.

`<skill>` = this skill's installed directory (for example `~/.claude/skills/minara-motion-poster`, `~/.agents/skills/minara-motion-poster` or `~/.codex/skills/minara-motion-poster`).

## Compliance: never say "invest"

Do not use **invest / investing / investor(s) / investment(s)** (or **投资 / 投资者** in Chinese copy) anywhere in the copy this skill produces: scripts, voiceover, on-screen text, titles, subtitles, descriptions, tags, posts, replies, emails, CTAs, alt text. The word can read as investment advice and creates compliance risk. Say what the user actually does instead:

- "Ask Minara how to trade NVDA after earnings", not "invest in NVDA"
- "Ask which stocks look undervalued", not "find stocks to invest in"
- "traders" / "users", not "investors"; "trading ideas" / "market analysis", not "investment ideas"
- Risk lines say "Not financial advice", not "not investment advice"

The only exception is a third-party proper noun cited as a source (for example a company's "Investor Relations" page in a citation link). Never use the word in Minara's own voice. Check the final copy for these words before handing it over.

## Currency: write dollar amounts with $ or USD

When copy states a US-dollar amount (prizes, rewards, credits, budgets, prices, fees, volume, PnL), write it with **$** ("$500 in prizes") or **USD** ("500 USD"). If a stablecoin has to be named, use **USDC**. Do not write **USDT** or the shorthand **U** ("500U", "5 U", "100u"), in English or Chinese copy. When a source page or brief says "300 USDT", write "$300".

The only exception is USDT as the actual asset in product UI or a market name (a USDT deposit option, a BTC/USDT pair on screen): keep it as the product shows it. Check the final copy for USDT and for a bare U after a number before handing it over.

## Fixed style (don't ask, don't change unless the operator says so)

- **Geist only** (500 / 600, files in `assets/base/`), numbers `tabular-nums`.
- **Neutral base, colourful picture** (the operator, 2026-12-17): the backdrop and type stay neutral so the picture can carry the colour. Silk backdrop (white → `#E0E1E4` folds), ink `#15171A`, subtitle `#44474D`, UI dark `#141414/#15171A/#222`.
- **Rich, colourful key visual and decor** (the operator, 2026-12-17; earlier posters read as too grey and too sparse):
  - Pick a palette of **2–3 colours per poster** from the subject itself: the asset's or partner's logo colours, the chart or data colours the product shows, the real colours of the objects in the concept (sky blue for cloud, gold for a coin, the model brand's own gradient). Use them at full saturation on the key visual and decor: 3D objects, glows, light on glass, gradients inside shapes, coloured shadows.
  - Use **more kinds of elements**: 4–6 different decor elements across the three depths (objects, cards, chips, icons, light streaks, particles, small charts), not one shape repeated. Vary size, depth and material (glass, metal, soft matte) so the frame looks designed, not empty.
  - Keep it readable: colour never sits behind the title or subtitle (the left column stays on clean silk), text contrast ≥ 4.5:1, one colour leads and the others support. No rainbow gradients on type, no neon on black, no colour that fights the product UI.
  - Green `#07B56A` still means success / protected / up and red `#F75D5F` means down; don't use them as plain decoration next to numbers.
- **Layout (16:9, 1920×1080 CSS)**: wordmark top-left (120, 76, h64). Big title 124px/600, 2 lines, left column from x=104, centred vertically with the visual. Subtitle **64px/500** `#44474D` under it, 1–2 lines, ≤26 characters a line (the operator, 2026-12-17: it must read on a phone; at feed width the poster is ~390px wide, so 64px lands at ~13px, where 50px was ~10px). Never below 60px; shorten the sentence or break it into two lines rather than shrinking it. Key visual on the right, as big as the frame allows (~860 wide × ~750 tall, roughly x 990–1850, y 160–910), every part (badges included, at max float) ≥70px from the canvas edge and ≥60px from the subtitle's end.
- **Fill the poster, little empty space** (the operator, 2026-11-13): type and pictures go big and fill the frame. Grow the key visual vertically (taller window, stacked decor, objects below / behind it) rather than leaving bands of bare silk above or below; keep only the 70px edge margin and the gap to the title column. If the title column and visual leave a large empty area, scale them up before adding anything else.
- **Text**: only the title, the subtitle and real UI copy. No labels, captions, taglines or feature words floating around — explain with pictures.
- **Product UI is real**: take it from the film / product (HTML in a composition, or a crop of a real screenshot). Never AI-generated UI, logo or text.
- **Motion**: default ease `snap` = `cubic-bezier(0.95,0.03,0,0.98)`; pops may use `back.out`. No `linear` for position/scale. Seek-safe: no `Math.random`, `Date.now`, `repeat:-1`; finite repeats only; seeded `mulberry32` for randomness.
- **Only the key visual and its decor move.** Logo, title, subtitle, silk stay still from frame 0. One picture throughout — no "window turns into a second picture" transitions (the operator rejected that, 2026-10-26).
- **Static base, moving details.** The whole poster is visible and complete from frame 0: no fade-ins, rises, staggered build-ups, camera push-ins or scene changes. Pick 2–4 elements that move, each with one micro-action that says something about the feature; everything else holds still. Moves return to (or cycle back to) their start so the 3s clip loops seamlessly.

## Workflow

### 1. Get the message
- **Script exists** (`docs/*`, plan doc, storyboard, the film's `index.html`): read it and extract a feature table (feature · script line · what the film shows). Use the film's own lines and UI copy.
- **No script**: ask the operator for the brief in one message — which product surface (App / Desktop / Web), which feature, who it's for, any must-say line, where it will be posted. Don't ask about style, colours, fonts, length or format; those are fixed.

### 2. Title + subtitle
Offer 3–4 title options in a table (title · what it stresses), recommend one. Rules: big title 2–6 words that reads in a second; subtitle one short sentence carrying the feature, ≤52 characters so it fits two lines at 64px (e.g. "Same Minara / in your browser." + "Your own private cloud sandbox."). Calm, sentence case, no hype words, no exclamation marks, no "Not just X but Y". If the product wording is unsettled (e.g. per user vs per agent), say which option is safe. Wait for the pick.

### 3. Creative concept (make it fun)
Follow `references/creative-patterns.md`: turn a noun of the title into a world + a payoff symbol. Present the chosen concept in 2–3 lines plus two one-line alternatives, then build (no need to wait unless the operator wants to choose).

### 4. Build
```bash
<skill>/scripts/new_poster.sh <project>/poster-<slug>        # template, preview page, Geist, GSAP, wordmark, avatar
```
- Brand images come only from the current official Minara media kit: set `MINARA_WORDMARK_PATH` (wordmark for light backgrounds, SVG or PNG) and `MINARA_AVATAR_PATH` (avatar PNG). A local install may bundle copies in `assets/base/`; the shared repository does not.
- Fill the `{{TOKENS}}` in `index.html`; copy UI pieces and assets from the film into the poster's own `assets/` (the poster folder must render on its own).
- Key visual = product UI inside a frame that already says the feature (e.g. browser inside a sandbox shell) + payoff symbol badges.
- Decor in `#decorBack` / `#decorFront` (three depths; see the depth recipe).
- Motion: lay out the complete poster first (it must work as a still image), then animate only the chosen elements: ambient ones over the full 3s (drift, flow, float of a few px, `sine.inOut`, yoyo), and one feature action around 1.2–2.2s (click, pulse, fill, light-up) that settles back before 3s. Check the first and last frame look the same.
- Before every revision: `cp index.html _prev/index-vN.html`.

### 5. Preview and check
```bash
cd <poster> && npx -y hyperframes@0.8.164 lint .                      # 0 errors
npx -y hyperframes@0.8.164 snapshot . -o snapshots --no-end --describe false --at 0.6,1.5,2.98
```
Serve the folder (an already running project server, or `python3 -m http.server <port>` — one server at a time) and open `preview.html` (play / pause / scrub / frame step). Look at the snapshots yourself first: nothing over the title column, nothing cut by the edge, payoff readable at phone size, no large empty bands (type and visual fill the frame). **Phone check**: scale the 1.5s still to 390px wide (`sips -Z 390 <still> --out <scratchpad>/phone.png`) and read it; the subtitle must be readable without zooming, and the picture must show its 2–3 colours and several kinds of elements, not a grey window on a grey field. Iterate on the preview until the operator is happy; don't export before.

### 6. Export (same format as the Minara launch films)
```bash
<skill>/scripts/export_poster.sh <poster-dir> <Name> [cover-frame]
```
- 4K 60fps master (HyperFrames, `--workers 1`) → 2560×1440 60fps H.264 yuv420p (lanczos, CRF 14, faststart).
- Cover = **the richest frame**: the moment the feature action shows (e.g. green lock + ripple), or the last frame if the action leaves no trace. Pass its frame index (60fps) as `cover-frame`. → `<Name>-cover-2560x1440.png`, held 0.1s (6 frames) in front → `<Name>-2K-60fps-cover.mp4` (186 frames for a 3s poster).
- **Only that one MP4 is kept** (the operator, 2026-10-27, to save disk): the master is deleted after the cover MP4 passes the size / fps / frame-count check, and no no-cover 2K file is written. A failed check stops the script and leaves the master.
- The script prints frame counts and writes `renders/_check-strip.png` (cover frames 0 and 5, film frames 6 and 66). Look at it.
- `renders/` is in the poster's `.gitignore`; videos don't go into git.

### 7. Deliver
`open -R` the `-cover.mp4`, then report: file table (name · size · duration), which frame became the cover and why, what was checked. Don't post it anywhere.

## Files

| File | What it is |
|---|---|
| `assets/poster-template.html` | Composition skeleton: silk, wordmark, title/subtitle slots, `#vis`, decor layers, living-still timeline skeleton |
| `assets/preview.html` | Scrubber preview page (iframe → `index.html`, 60fps frame step, beat labels) |
| `assets/base/` | Geist 500/600 (OFL). GSAP + CustomEase are downloaded by `new_poster.sh` (pinned 3.14.2); brand wordmark / avatar are injected from the media kit |
| `scripts/new_poster.sh` | Scaffolds a poster folder |
| `scripts/export_poster.sh` | Lint → 4K60 master → cover PNG → 2K60 MP4 with the cover in front → checks → delete the master |
| `scripts/prepend_cover.sh` | Cover in front of the film (copied from `video-cover`) |
| `references/creative-patterns.md` | How to find the idea, pattern library, depth recipe, 3-second motion vocabulary |
| `examples/web-cloud-sandbox/` | The approved Web cloud-sandbox poster source. To render it, add `minara-wordmark.svg`, `avatar.png`, `minara-logo-lg.png` and a wallpaper `office-bg.jpg` from the media kit, plus `gsap.min.js` and `CustomEase.min.js` (GSAP 3.14.2), to its `assets/` |
