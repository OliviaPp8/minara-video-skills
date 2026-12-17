---
name: minara-usecase-points
description: Before a Minara video script is written, work out WHAT the film should show — verify the feature against the product code AND real screenshots / screen recordings, then pin down what sets it apart from ordinary features (its differentiated advantage) and the vertical scenarios it fits best, and turn that into concrete use cases (who, when, steps with exact UI copy, visible result) and 1–3 selling points led by the differentiator, each tied to the on-screen moment that proves it. Output is one English brief that minara-videoscript turns into a keyframe script (and that minara-usecase-video, minara-video and minara-motion-poster build from). No competitor comparisons. Use for /minara-usecase-points, "use case", "使用场景", "卖点", "selling point", "功能卖点", "提炼卖点", "这个功能怎么拍", "做视频前先梳理功能", "差异化", "差异化优势", "垂直场景", "适用场景", "feature brief".
---

# /minara-usecase-points — use cases and selling points for a Minara film

Brief only: no script, no keyframes, no animation. The output is one markdown doc (plus an `evidence/` folder of stills) that answers three questions before anyone writes a script:

1. **Is the feature real?** Verified in code and seen in the actual UI.
2. **Why this feature and not an ordinary one?** Its differentiated advantage over the ordinary version of the same job, stated plainly and proven on screen. **This is the centre of the brief.**
3. **Where does it fit best?** The vertical scenarios (user segment × market × job) where that advantage matters most.
4. **Which situations show it best?** Concrete use cases inside those verticals, with real steps and real UI copy.
5. **What should the viewer walk away believing?** 1–3 selling points, the lead one being the differentiator, each proven by something visible on screen.

After the operator approves it, hand off:

| Next step | Skill |
|---|---|
| Keyframe script (always the next step for a film) | `minara-videoscript` — this doc fills its §1 "What this has to land" (the differentiator + target vertical), the user flow + UI copy, and the presentation choices |
| Faithful tutorial / use case film | `minara-usecase-video` (via the script) |
| Marketing / launch film | `minara-video` (via the script) |
| 3-second motion poster of one selling point | `minara-motion-poster` (can take the lead selling point directly) |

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

## Hard rules

- **Only shipped features.** A feature counts only when it is merged to `main` of the product repo (`$PRODUCT_REPO`, e.g. `your-org/your-app`). Open PRs, flags that are off and "coming soon" are excluded. Exception: the operator explicitly asks for a new-features version → write it as a separate file named `…-new-features.md` and mark every unreleased item with its PR number.
- **Merged is not the same as live.** Also check whether users can see it now: is it in a released app version, is it in the operator's recording. Record all three in the status table; if the code is merged but nobody has seen it in a build, say so and ask.
- **Every fact has evidence**: a code path, a screenshot file, or a recording + timestamp. A fact with none gets ⚠️ and goes to Open questions. Never invent UI copy, limits, supported assets, numbers or flows.
- **Trading UI: rebuild it from code; ask for a recording only for what code can't give** (the operator, 2026-12-01). Every trading screen that can be reconstructed from `$PRODUCT_REPO` `main` (trade / order panel, positions, PnL, orders, chart frame, strategy run, swap, confirmation and result states) is rebuilt in code: components, layout, states and verbatim i18n copy. Ask the operator for a screen recording only for the parts code can't settle, and name them exactly in one message (screen, state, surface): for example live-data look, motion and transitions, states behind runtime flags or the backend, third-party widgets (TradingView chart, wallet / signing modal), or anything where the code paths conflict. Don't ask for a recording "just in case", and never put recording frames into the film.
- **When code and the real UI disagree, the real UI wins for what the film shows** (it is what users see); note the difference.
- **No competitor comparisons**, not even implied ("unlike other apps…", "the only…"). Differentiation is measured against the **ordinary way of doing the job** (a plain price alert, a generic chat answer, doing it by hand, a basic one-step order) and against Minara's own simpler features — never against a named or implied competitor product.
- **Differentiation must be visible.** An advantage counts only if a viewer can see it on screen (a step that disappears, something that keeps running after the app is closed, a result an ordinary feature can't produce). Internal or invisible advantages go to Open questions, not to the film.
- **No profit promises.** Returns, backtests or PnL in a use case → note the risk line (`Past performance does not guarantee future results.`).
- **Language**: the doc is English (it feeds an English script, and selling points become voiceover / on-screen text). Chat with the operator in Chinese when they write in Chinese.
- **Voice**: calm, neutral, plain — same rules and banned words as `minara-videoscript` ("Voice" section) and `techblog/AI-writing-patterns-to-avoid.md`. Selling points are sentences a person would say, not slogans.

## Workflow

### 1. Collect inputs (ask once, in one message)

Use what's already in the topic folder first. Ask only for what can't be found:
- Feature name, and the PR / doc / note that describes it
- **Screenshots and screen recordings — only for what code can't give.** Use any already in the folder. Trading UI is rebuilt from code (see Hard rules); request a recording only after step 2a shows a screen or state the code can't settle, and list exactly which (screen, state, surface; Screen Studio at the surface the film will show). Until it arrives those facts stay ⚠️.
- Surface: Mobile App / Desktop / Web (this also fixes orientation: Web / Desktop → landscape, Mobile App → portrait)
- Film type if known (tutorial / launch / motion poster) and length
- Any audience, vertical or case the operator already has in mind, and the ordinary feature they think this one beats (if any)

### 2. Verify the feature

Always do a. Do b with every screenshot / recording already in the folder, and for any screen or state that code can't settle (then ask for exactly that recording); trading UI that code fully defines doesn't need one.

**a. Code** (GitHub `$PRODUCT_REPO`, read with `gh`, default branch `main`):
- Find the feature: `gh search code --repo $PRODUCT_REPO "<keyword>"`, or the PR: `gh pr view <n> --repo $PRODUCT_REPO --json state,mergedAt,title,files`.
- Merged? (`state: MERGED`, and the files exist on `main`). Released? Compare `mergedAt` with the latest release / version tag (`gh release list --repo $PRODUCT_REPO --limit 5`, or the app version the operator reports).
- Exact English UI copy from the repo's i18n files (for example `<frontend package>/src/i18n/en/*.json`) and the component that renders it. Copy the strings verbatim, with their keys. Read a file from `main` with `gh api repos/$PRODUCT_REPO/contents/<path> -H "Accept: application/vnd.github.raw"`; list a folder with `--jq '.[].name'`. Code search misses some words, so fall back to reading the i18n files directly.
- Keep a short list of useful paths for your repo here (feature backend, its schema file, the frontend package, the i18n folder) so the next brief starts faster.
- Limits and options from the schema / types: supported assets, chains, trigger kinds, min/max values, defaults, required permissions.

**b. Real screenshots / recordings** (the step that catches what code doesn't show):
- Recordings: extract stills, then look at every one —
  `python3 <skill dir>/scripts/extract_frames.py "<recording>" "<topic>/evidence/<recording-name>"`
  It writes one still per settled screen (`fNN_<t>s.png`), `index.tsv` and a numbered `contact.png`. Open `contact.png` first, then the individual stills you need. For a step the extractor skipped, grab it by hand: `ffmpeg -ss <t> -i "<recording>" -frames:v 1 out.png`.
- Screenshots: open each one.
- From the images, write down: the entry point (where the user starts), every screen in order, the exact copy visible on each, the result state, loading / confirmation / error states, real numbers shown, and anything that differs from the code.
- Recordings that are marketing cuts (not raw product UI) don't count as evidence for UI copy; use them only for intent.

Produce the **status table** and the **feature facts** (§6–7 of the template). If the feature turns out not shipped, stop and tell the operator before going further.

### 3. Define the differentiated advantage (the core of the brief)

Work out what this feature does that an ordinary feature doesn't. Steps:

1. **Name the job** the feature does, in user terms ("buy more NVDA if it drops to my levels").
2. **Describe the ordinary way** of doing that job: the baseline feature or manual routine most users already have (set a price alert → get pinged → open the app → place each order by hand). Also check Minara's own simpler features that touch the same job (e.g. a one-off chat trade vs an automation).
3. **Compare on concrete axes**, only where the difference is real and verified:

   | Axis | Ordinary way | This feature | Evidence |
   |---|---|---|---|
   | Steps / time for the user | … | … | … |
   | Runs without the user present | … | … | … |
   | What it understands (natural language, context, multi-asset, conditions) | … | … | … |
   | Outcome (an alert vs an executed, checked action) | … | … | … |
   | Control & safety (confirmation, permissions, TP/SL, limits) | … | … | … |

   Drop axes where they're equal. Add axes the feature suggests (data sources, chains, markets covered).
4. **Write the differentiator**: 1–2 sentences, plain, in the viewer's terms — what changes for them, not how it works. Then the **proof moment**: the one on-screen moment where the difference is obvious (the step the ordinary way needs that simply doesn't happen here; the order that fills while the phone is locked).
5. **Check it**: true for every user (not one lucky case)? Visible in the real UI / recording? Free of competitor framing? If not, narrow it until it is.

### 4. Map the vertical scenarios

List the verticals where the differentiator matters most. A vertical = **user segment × market × recurring job**, e.g.:

- US stock swing traders × earnings weeks × scaling into a position at set levels
- Perp traders on Hyperliquid × volatile sessions × entries with TP/SL while away
- On-chain / meme traders × new token launches × reacting to whale wallets
- Long-term holders × DCA × buying on a schedule without remembering
- Busy professionals × market open/close × getting a briefing and acting on it

For each vertical (keep 2–4): why the differentiator matters **more** here than elsewhere (pain of the ordinary way in this vertical), which assets / markets the feature actually supports for it (verified), how often the job recurs, and how big the audience is for Minara's channels. Rank them; the top one or two get the use cases. Don't list verticals the feature can't serve today.

### 5. Find the use cases

Draft 4–6 candidates **inside the top verticals**, then keep the best 2–3. Each use case is one person in one moment, and must show the differentiator happening (the proof moment from step 3):

- **Who**: a specific kind of user (a swing trader holding NVDA, someone who checks the market once a day, a new user with 1,000 USDC)
- **When**: the trigger moment (earnings tomorrow, price drops below a level, Monday open, a whale wallet moves)
- **Steps in Minara**: numbered, each with the exact UI copy and its evidence (`i18n key` / `f04 57.5s`)
- **What they get**: the result as it appears on screen
- **Example inputs**: real tickers / tokens the feature actually supports; realistic but meaningful amounts (e.g. 5,000 USDC per order, not 50); prices and dates that make sense today. If the case cites real market news, verify it.

Score each candidate (1–3) on: **shows the differentiator** (the proof moment is on screen, not implied), **visible payoff** (does the result show on screen within a few seconds?), **recognisable** (would someone in that vertical say "that's me"?), **fully shipped** (every step verified), **short** (fits the film length without cutting key steps). A candidate scoring 1 on "shows the differentiator" is dropped. Drop any candidate with an unverified step. Keep the scores in the doc so the operator sees why.

### 6. Write the selling points

1–3 per feature, ranked. **The lead selling point is the differentiator** (step 3), phrased for the top vertical; the others can be vertical-specific benefits or supporting advantages. For each:

- **The line**: one plain sentence about what the user gets, in the viewer's terms ("Set your levels once. Minara places the orders when price gets there.") — usable as voiceover or on-screen text as is.
- **Proof on screen**: the exact moment in a use case that shows it (use case + step, and the still that shows it).
- **Evidence**: why it's true (code path / recording timestamp).
- **Short form**: ≤ 6 words for on-screen text or a motion-poster title.
- **Vertical**: which vertical it speaks to (or "all").

A selling point with no on-screen proof is cut, or moved to Open questions. A feature description ("supports 3 price levels") is not a selling point; say what it lets the user do. A benefit any ordinary feature also gives ("get notified") can't be the lead.

### 7. Recommend the film

- Which vertical the film is aimed at, which use case(s), and where the differentiator's proof moment sits (it should land in the first half and be the clearest beat of the film); suggested film type and length.
- Optionally, one short version per extra vertical (same feature, different use case) for a cut-down series.
- Surface and orientation (from step 1, not a question).
- The **user flow + UI copy** table for the chosen use case, in the format `minara-videoscript` expects (step, screen, action, exact copy, evidence still).
- What not to show (unshipped options, screens that look broken or unfinished in the recordings, sensitive data visible in recordings).

### 8. Write, check, send

- Write to the topic folder: `00-usecase-points-<slug>.md` using `references/template.md`, stills in `<topic>/evidence/`. Link stills with relative paths.
- **Layout: use cases and selling points first** (operator, 2026-11-26). The workflow runs in the order above (verify → differentiate → verticals → use cases → selling points), but the doc is read in the opposite order: §1 Use cases (the kept ones, full steps), §2 Selling points, then the reasoning and evidence behind them: §3 Differentiated advantage, §4 Vertical scenarios, §5 Recommendation for the film, §6 Status, §7 Feature facts, §8 Use case candidates (scoring), §9 Open questions. The one-line status / differentiator / top vertical / recommendation goes in the header block above §1. Don't put status, facts or scoring tables ahead of the use cases.
- Self-check before sending:
  - [ ] Status table filled; feature merged to `main` (or the file is the `-new-features` version)
  - [ ] Trading UI rebuilt from code; recordings requested only for named screens / states code can't settle, and every existing screenshot / recording looked at
  - [ ] Every UI string verbatim from i18n or a still, with its source
  - [ ] Differentiator written against the ordinary way (not a competitor), verified, with a proof moment on screen
  - [ ] 2–4 verticals ranked, each with why the differentiator matters more there and verified asset / market support
  - [ ] Every kept use case sits in a top vertical and shows the proof moment
  - [ ] Every use case step has evidence; no unverified step in a kept use case
  - [ ] Lead selling point = the differentiator; every selling point has proof on screen, a short form and a vertical; none is a feature description
  - [ ] No competitor comparison, no profit promise, no banned words or AI patterns
  - [ ] Code-vs-UI differences listed
- Send the operator: file path + 3–5 lines, starting with the chosen use case and the lead selling point, then the differentiator in one line, top vertical, feature status, evidence used, and number of open questions. **Wait for approval before writing the script.** On approval, invoke `minara-videoscript` with this doc as its input.
