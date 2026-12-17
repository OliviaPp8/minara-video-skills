# Minara video skills

Eleven [Claude Code](https://claude.com/claude-code) skills for making product videos end to end: brief, script, picture, voiceover, music, cover, packaging, upload. They were built for Minara's launch, promo and tutorial films, and they encode one team's rules (brand palette, Geist type, a signature ease, 2K 60fps delivery). Fork them and swap in your own rules.

| Skill | What it does |
|---|---|
| [`minara-usecase-points`](skills/minara-usecase-points/SKILL.md) | Before the script: verifies the feature against the product code and real screenshots / recordings, pins down what sets it apart and where it fits best, and writes one brief of use cases and 1–3 selling points, each tied to the on-screen moment that proves it. |
| [`minara-videoscript`](skills/minara-videoscript/SKILL.md) | Writes the script before any animation: a keyframe sheet where every still keyframe (rendered from UI code, exported from Figma, or AIGC-generated) carries its picture, voiceover, on-screen text, timing and music. Calm, natural English voice. |
| [`minara-video`](skills/minara-video/SKILL.md) | Marketing / launch / demo films built in HTML with [HyperFrames](https://hyperframes.heygen.com): storyboard board, per-second timeline, local test page with a frame scrubber, render. Product screens are rebuilt in HTML; screen recordings are reference only. |
| [`minara-usecase-video`](skills/minara-usecase-video/SKILL.md) | Use case and beginner tutorial videos that rebuild the product UI faithfully (mobile or desktop), plus cover images. |
| [`minara-guide-video`](skills/minara-guide-video/SKILL.md) | Adds voiceover and captions to a screen recording you supply (uses a separate `caption-recording` skill for the mechanics, not included). |
| [`minara-voiceover`](skills/minara-voiceover/SKILL.md) | Cuts a narration recording into the script's lines, places each one at its scripted time, mixes it into the video and checks every line lands on time. |
| [`minara-music`](skills/minara-music/SKILL.md) | Generates BGM and synced sound effects locally from the script's cue sheet (numpy synth, deterministic): minimal electronic by default, every scene cut hit-synced, ducked under the voiceover. |
| [`video-cover`](skills/video-cover/SKILL.md) | Makes the cover from the script in your brand kit's own fonts, colours and logo: logo, one title, one key visual, no small text. Exports 2560×1440 + 1280×720 with an overlap check, and can put the cover on the film's first 0.1s. |
| [`minara-motion-poster`](skills/minara-motion-poster/SKILL.md) | A 3-second "living still" poster: a finished poster from frame 0 where only 2–4 elements move, built in HyperFrames and exported as 2560×1440 60fps with the cover on the first frames. |
| [`youtube-viral`](skills/youtube-viral/SKILL.md) | Researches recent high-view YouTube videos in your niche (public search via yt-dlp), extracts the title, thumbnail and description patterns that win, and rewrites your video's packaging with them, every claim checked against the video. |
| [`video-publish`](skills/video-publish/SKILL.md) | Uploads a finished video to YouTube, Bilibili and Douyin through Safari with computer use: checks the source files, gets the copy approved, fills each platform's form, saves drafts and verifies them. Written in Chinese. |

Typical order: `minara-usecase-points` → `minara-videoscript` → `minara-video` or `minara-usecase-video` → `minara-voiceover` → `minara-music` → `video-cover` → `youtube-viral` → `video-publish`. `minara-motion-poster` stands alone.

## Install

```bash
git clone https://github.com/OliviaPp8/minara-video-skills.git
mkdir -p ~/.claude/skills
for d in minara-video-skills/skills/*/; do ln -s "$PWD/$d" ~/.claude/skills/; done
```

Then call them in Claude Code, e.g. `/minara-videoscript`.

## Requirements

- `ffmpeg` / `ffprobe`, Python 3 with `numpy`, Google Chrome (headless screenshots)
- Node.js for HyperFrames (`npx hyperframes`) and Playwright for `video-cover`
- `yt-dlp` for `youtube-viral`; macOS, Safari and a computer-use tool for `video-publish`
- `whisper-cli` ([whisper.cpp](https://github.com/ggerganov/whisper.cpp)) and a model in `~/.cache/whisper/` for `minara-voiceover`

## Paths the skills expect

| Variable | Meaning |
|---|---|
| `$VIDEO_WORKSPACE` | Where video projects and reference libraries live (e.g. `~/video-workspace`). `minara-video` reads [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft), and optionally [remocn](https://remocn.dev) and [snapcn](https://snapcn.dev), from here. |
| `$BRAND_DIR` | Your brand's `design.md` (colour, type, spacing tokens) and `logo/` folder. Optional `end-card/landscape.mp4` and `end-card/portrait.svg` for the end card `minara-video` appends. |
| `$PRODUCT_REPO` | The GitHub repo of the product being filmed (`your-org/your-app`), read with `gh` by `minara-usecase-points`. |

## Notes

- Brand assets are not included. The Minara name and logo are trademarks of their owner; bring your own logo.
- The Geist font file in `minara-usecase-video/assets/cover/` is © The Geist Project Authors, licensed under the SIL Open Font License 1.1 (`OFL-Geist.txt`).
- GSAP and CustomEase are not bundled; `minara-motion-poster/scripts/new_poster.sh` downloads the pinned version. They are © GreenSock under the [GSAP standard license](https://gsap.com/standard-license).
- The Geist files in `minara-motion-poster/` are under the same OFL (`assets/base/OFL-Geist.txt`).
- `video-publish` and the report templates of `youtube-viral` are in Chinese. The other skills are written in English. A few Chinese phrases remain on purpose: they are trigger words the operator types and UI labels in the HTML templates.

## License

MIT, see [LICENSE](LICENSE).
