---
name: minara-guide-video
description: Create Minara product guide/tutorial videos from screen recordings supplied by the operator. Use for /minara-guide-video, “给录屏加字幕配音”, retiming a new recording cut, building a timeline approval player, or correcting caption/product meaning. Drives caption-recording from source analysis through pre-render approval, final verification, and local delivery. Not for synthetic HyperFrames marketing videos.
---

# minara-guide-video

Use this for real Minara screen recordings. the operator records the product; add a detailed but concise
English voiceover and captions. Load and follow the `caption-recording` skill for all mechanics.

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

## Required sequence

1. Probe the new source. Rebuild its timeline even if an older walkthrough looks similar.
2. Extract frames every 3–5 seconds; use 0.5–1 second spacing around every transition. Repeat until
   each screen/panel boundary has a defensible timestamp.
3. Write short sentences in screen order. Explain the visible task and verified product meaning.
   Do not infer relationships between nearby controls.
4. Use explicit `start` anchors for every flat cue. Run:

   ```bash
   python ~/.claude/skills/caption-recording/scripts/caption_footage.py <video_dir> --prepare-only
   python ~/.claude/skills/caption-recording/scripts/make_review_page.py <video_dir> --open
   ```

5. **Stop at the player review page and wait for the operator's confirmation.** Do not encode the MP4
   merely because the timeline looks plausible.
6. Apply every cue/time/product-copy correction and refresh the prepared timing.
7. Only after approval, run `caption_footage.py <video_dir>` to render.
8. Extract an output frame at every cue midpoint. For every adjusted cue, also inspect near its
   start and end. Correct and repeat the render/check loop if any screen, caption, or voice drifts.
9. Deliver the MP4 locally and highlight it in Finder when requested.

The player page is a hard approval gate, not an optional post-render accessory. It defaults to the
raw source, overlays the planned cue live, exposes narration gaps, supports fine seeking and speed,
and copies cue-specific feedback back into chat.

## Copy rules

- Use practitioner language and short TTS-safe sentences.
- Name what is actually visible at that moment.
- Verify product semantics. For example, profit-share rate changes the creator's share, not the
  settlement schedule; Subscriber Overview reports creator subscribers, AUM, and profit share,
  independent of live-run controls.
- A user-specified voice speed overrides the normal default.

## End card (2026-11-27)

After the captioned MP4 is approved and rendered, append the official logo + download QR end card (landscape = brand kit motion clip `end-card/landscape.mp4`, portrait = static `end-card/portrait.svg` on `#141416`):

```bash
~/.claude/skills/minara-video/scripts/append_end_card.sh <captioned>.mp4 <captioned>-end.mp4
```

Deliver the `-end` file. Full rules: `minara-video` → "End card". Skip only if the operator says so.

## Delivery rule

Do **not** send videos to Talos, Feishu, Discord, or any group by default. Send only when the operator
explicitly requests it in the current task. If she says not to send, treat that as absolute.

Project context: `$VIDEO_WORKSPACE/<tutorial-project>/`.
