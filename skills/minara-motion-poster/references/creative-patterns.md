# Creative patterns for Minara motion posters

Pick ONE concept per poster. A concept = a literal word from the title turned into a picture, plus the symbol that proves the feature. The silk backdrop and the type stay neutral; the key visual and decor carry a palette of 2–3 saturated colours taken from the subject (logo colours, chart colours, the real colour of the objects), with 4–6 different kinds of decor elements across the depths. Green `#07B56A` is kept for success / protected / up, red `#F75D5F` for down.

## How to find the idea (do this every time)

1. Circle the nouns in the title and subtitle (cloud, sandbox, browser, pocket, background, signal...).
2. For each noun ask: what does it look like as an object? what does it do? Write 3 concepts, each one line: *"<noun> → <picture> → <motion>"*.
3. Score each on: readable in 1 second at phone size · uses real product UI · has a clear payoff in beat 3 · isn't a cliché of crypto ads (no coins raining, no neon, no rockets). Pick the best, offer the other two as alternatives in one line each.
4. The product UI is the hero; the concept is the world it sits in (decor) and the symbol it ends on (payoff).

## Pattern library (proven or ready to use)

| Feature word | World (decor, ambient drift) | Symbol / payoff accent | Notes |
|---|---|---|---|
| cloud, sandbox, private, secure (**worked example**) | Soft 3D white clouds at three depths; near clouds overlap the window edge; sandbox floats a few px | Dark cube badge top-left + dashed isolation boundary that flows; lock clicks shut bottom-right, boundary turns green, one ripple | `examples/web-cloud-sandbox/` |
| browser, web | Silk only, or faint grey window outlines stacked far behind | Address bar `minara.ai` + the real Web homepage assembling | Real UI from the film / product, never AI-drawn |
| pocket, mobile, anywhere | Phone tilts slightly on a soft shadow; grey map grid or time-zone arcs drifting behind | A notification card slides down and settles; green check | Phone with real App screen |
| desktop, expert, studio | Monitor on a stand, light reflections sweeping the bezel | Strategy line draws itself, backtest curve lands, green end dot | Check max drawdown ≤20% before showing a curve |
| automation, background, always on | Clock-hand or orbit rings slowly rotating behind the window (finite rotation, no infinite loop) | Task rows check off one by one; final green tick | Moon/sun arc = runs while you sleep |
| agent, assistant, ask | Speech-bubble shaped silk folds; Minara avatar | Prompt types in, answer card streams, avatar nods (scale pulse) | Typing = `tl.set` per character |
| sync, multi-device, everywhere | Three device outlines orbit and align | Same card appears on all three at once | Desktop / Web / App must look different (monitor, browser chrome, phone) |
| fast, real time, signal | Thin grey ticker lines passing at different speeds (parallax) | Price pill flips to green with a count-up | Numbers: tabular-nums, 3–4 digits, "Illustrative data" if shown |
| data, research, insight | Grey dots condensing into a chart line | Highlighted insight card lifts toward camera | Keep dots seeded (mulberry32), never Math.random |

Where a row says "grey" (outlines, grids, dots, ticker lines), tint it with the poster's palette instead of leaving it grey, and add 2–3 more kinds of elements from the same world (2026-12-17).

## Depth recipe (what made the clouds work)

- Three layers: **far** (blur 3px, brightness .95, opacity .8, top + bottom-left), **mid** (sharp, soft drop shadow, a bank under the key visual), **near** (blur 2–3px, overlaps one corner and one edge of the key visual, `z-index` above it).
- Parallax: drift over the full 3s with `sine.inOut`; far 30–40px, mid 30–45px, near 70–80px, opposite directions for left/right groups.
- Shapes are one SVG `<symbol>` reused with `<use>`; shading by a vertical white→`#D9DBDF` gradient plus a soft highlight ellipse. Same trick works for any soft 3D object (pebbles, bubbles, cards).
- Decor never covers the title column (x < 820, y 380–700) or the payoff symbol.

## Motion vocabulary (3 seconds, living still)

The poster is complete and still at frame 0. Only the chosen elements move; the clip loops.

| Layer | Time | Job | Typical moves |
|---|---|---|---|
| Ambient | 0–3.0s | The world breathes | decor drift with parallax, key visual floats 4–8px, dashed lines flow, `sine.inOut` + yoyo so it returns |
| Feature action | ~1.0–2.2s | The feature visibly does one thing | progress line fills then fades, cards light up in turn and dim, a row ticks, a number counts |
| Payoff accent | ~1.8–2.6s | The proof flashes, then settles back | lock shackle clicks, green rim pulses + one ripple, badge bounces once; back to rest before 3.0s |

Don't: fade or rise elements in, stagger a build-up, push the camera in, or morph one picture into another. Do: make the first frame a finished poster and keep first ≈ last frame.
