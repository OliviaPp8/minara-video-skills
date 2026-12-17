---
name: youtube-viral
description: YouTube 爆款文案 — research what is getting the most views on YouTube right now in Minara's niche (AI trading, trading bots, quant / no-code strategies, crypto & stock tools, prediction markets), work out WHY those titles, thumbnails and descriptions win, then rewrite the operator's own video packaging with those patterns — 3 title options, thumbnail text, description, tags, a Shorts hook — all kept true to Minara's real features. Public read-only search via yt-dlp (no login, no API key); writes a dated research report plus a per-video 爆款文案.md that video-publish fills and video-cover designs from. Use for /youtube-viral, "YouTube爆款", "爆款标题", "爆款文案", "怎么起标题", "YouTube 流量", "竞品视频调研", "同赛道高播放视频", "优化 YouTube 标题", "YouTube SEO", "make this video go viral on YouTube".
---

# /youtube-viral — YouTube 爆款调研 + 文案复用

Two stages, in order. Stage 1 can be reused for several videos in the same week.

1. **Research** — search recent high-view videos in the niche, separate real signal from noise, and extract the patterns that win (title formulas, thumbnail text, opening lines of descriptions, length, format).
2. **Apply** — rewrite the operator's video packaging with those patterns, every claim checked against what the video actually shows.

This skill writes copy only. It never uploads, edits or publishes anything on YouTube: after approval, hand the copy to `video-publish`; hand the thumbnail text to `video-cover`.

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

- **Borrow the structure, not the words.** Reuse formulas ("I Turned X Into Y", "N Things Tested — Here's What Works"), never copy a competitor's title or thumbnail verbatim.
- **Minara facts only.** Every feature, number, asset or result in a title, thumbnail or description must be shown in the video or come from a source the operator gave (product code, live product data, an approved script). No invented returns ("$10K/month"), no "guaranteed", "risk-free", "get rich". A money or % figure needs its source and date written next to it in the doc.
- **First-person / test formulas only when true.** "I tested…", "I gave AI $1,000…" only if the video actually shows that test. Otherwise use the non-first-person version of the formula.
- **Promise = payoff.** The title and thumbnail promise something the first 30 seconds deliver. Clickbait that the video does not pay off kills retention and hurts the channel more than a dull title.
- **Financial-content safety.** Do not frame anything as financial advice, and never use the word "invest" (see the compliance section); keep a short risk line in descriptions of trading-result videos.
- **No competitor names in Minara titles** (no "better than 3Commas"). Naming the AI models Minara actually uses (Claude, GPT, Gemini, Grok, DeepSeek) is allowed when true — they are high-search terms.
- **Evidence for every pattern.** Each pattern in the report cites ≥2 real videos (title, views, link). No pattern from memory or general "YouTube tips".

## Stage 1 — Research

### 1.1 Inputs
- The video(s) to package: a script doc (`minara-videoscript` output), the folder with the film, an existing YouTube URL, or `发布文案.md`. Read it and write down, in one line each: the feature, who it is for, the one thing the viewer sees happen.
- If a research report from the last 14 days already exists in the working folder (`YouTube爆款调研-*.md`) and covers this topic, reuse it and go to Stage 2.

### 1.2 Queries
Pick 6–10 queries: 3–5 core niche queries from [references/query-bank.md](references/query-bank.md) plus 3–5 derived from this video's feature, phrased the way a viewer would search, not the way Minara names the feature (e.g. "Strategy Studio" → "build trading strategy with ai", "backtest strategy no code").

### 1.3 Run the search
yt-dlp must be available. If `yt-dlp` is not on PATH, create a venv in the scratchpad and `pip install yt-dlp` there (tell the operator); never install globally. Then:

```bash
python3 -I <skill>/scripts/yt_research.py --ytdlp <yt-dlp path> --out <scratchpad>/yt-research-long \
  --window month --english --query "…" --query "…"
python3 -I <skill>/scripts/yt_research.py --ytdlp <yt-dlp path> --out <scratchpad>/yt-research-shorts \
  --window month --english --short --query "…" --query "…"
```

- `--window month` first; if fewer than ~25 relevant videos survive, rerun with `year`. Use `week` for a news-driven topic.
- The script writes `summary.md` (top by views, outliers by views ÷ subscribers, title-feature stats), `results.csv/json`, and `thumbs_sheet.jpg` (top 30 thumbnails).
- Watch pages are often bot-blocked; the search snippet is the only description text available. Do not claim to have read full descriptions.

### 1.4 Clean the set (judgement, not script)
Remove from the pattern analysis, but list them in the report under "Excluded":
- Mainstream news (CNN, Bloomberg, NBC…) and live streams/podcasts — they win on brand, not packaging.
- Off-niche or scam-adjacent (binary options "Pocket Option" bots, signal groups, "get rich" gurus).
- Non-English or region-locked content, unless the operator targets that market.
- **Suspected paid promotion:** a tiny channel (<5k subs) with a views/sub ratio above ~50 and few comments is usually ads. Keep it as a format reference ("product overview with ads") but not as proof that a title works organically.

### 1.5 Analyse
Look at the cleaned top ~30 by views and top ~15 outliers. Read `thumbs_sheet.jpg`. Then fill the report from [references/report-template.md](references/report-template.md):
- **Title formulas** — group titles into formulas (see the starter list in [references/title-patterns.md](references/title-patterns.md); add new ones you find). For each: the formula, why it works, 2–4 real examples with views, share among top videos.
- **Words that recur** in winners (named AI models, "24/7", "No Code", "Step-by-Step", "Tested", year, specific numbers).
- **Thumbnail patterns** — face + emotion vs UI vs chart; how many words of text; colours; what the text adds beyond the title.
- **Description openings** — from the snippets: what the first line does (hook, promise, keyword).
- **Format** — typical length of long-form winners, share of Shorts, tutorial vs experiment vs news.
- **Gaps for Minara** — what is in demand that Minara can show truthfully and few videos cover well.

Save as `YouTube爆款调研-<YYYY-MM-DD>.md` in the operator's YouTube working folder (ask if unclear; default to the folder of the video being packaged). Copy `thumbs_sheet.jpg` next to it.

## Stage 2 — Apply to the operator's video

For each video, using [references/apply-template.md](references/apply-template.md):

1. **3 title options**, each tagged with the formula it borrows and the real winner it is modelled on. Constraints: ≤100 characters, the hook and main keyword in the first ~50 (mobile truncation), "Minara" at the end (or omitted when the hook needs the room), no ALL-CAPS beyond one word. Mark one as recommended and say why in one line.
2. **Thumbnail text**: 2–5 words that add to the title rather than repeat it, plus the key visual (face/emotion, the one UI moment, or a result chart). Hand to `video-cover`.
3. **Description**: line 1–2 = hook + main keyword (shows in search); then what the video shows; links (Minara app, relevant docs); timestamps for anything over 2 minutes; risk line for trading content; 3 hashtags max.
4. **Tags**: 8–15, mixing the exact search phrases that surfaced winners with Minara feature names.
5. **Shorts cut** (when the film has a 15–45s moment that stands alone): hook line for the first second, on-screen text, title.
6. **Fact check table**: every claim in the package → where it is proven (timestamp in the video, code path, data source). Anything unproven gets ⚠ and goes to Open questions; do not ship it.

Save as `爆款文案.md` in that video's folder (or append a section per video when doing a batch, e.g. re-titling the existing channel), then present the recommended package to the operator. After approval:
- Publishing / editing on YouTube → `video-publish` (it treats the approved text as final and fills it as-is).
- Cover → `video-cover` with the thumbnail text and visual.

## Batch mode: existing channel videos
When the operator wants to re-package already-published videos, list each video's current title and views, run Stage 1 once for the whole set, and in Stage 2 keep the content description accurate to each video (watch it or ask when unsure; mark guesses ⚠). Recommend changing titles a few at a time and comparing CTR in YouTube Studio after 7–14 days, rather than all at once with no baseline.
