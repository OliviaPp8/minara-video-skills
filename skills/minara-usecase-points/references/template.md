# <Feature> — use cases and selling points

> Brief for the <film type> film. Surface: <Mobile App / Desktop / Web> → <portrait 1440×2560 / landscape 2560×1440>.
> Inputs: <PR / doc>, <recordings>, <screenshots>. Checked <YYYY-MM-DD>.
> **Status**: shipped / not shipped (see §6) · **Differentiator**: <one sentence> · **Top vertical**: <segment × market × job> · **Recommended**: use case <A>, lead selling point <1>, <type> film, ~<N>s.

<!-- Layout rule: use cases and selling points come first. Everything after §2 is the reasoning and evidence behind them. -->

## 1. Use cases

### Use case A — <title>

- **Who**: …
- **When**: …
- **Example inputs**: …

| Step | Screen | Action | Exact copy | Evidence |
|---|---|---|---|---|
| 1 | … | … | "…" | ![](evidence/<rec>/f03_034.43s.png) |

- **Vertical**: …
- **Proof moment at step**: …
- **What they get**: …

### Use case B — <title>

(same layout as A)

## 2. Selling points

| Rank | Line | Short form (≤6 words) | Vertical | Proof on screen | Evidence |
|---|---|---|---|---|---|
| Lead (= differentiator) | … | … | … | Use case A, step 4 | f05 65.3s |
| 2 | … | … | … | … | … |

Risk line needed: yes / no — <where>

## 3. Differentiated advantage

**Job**: <the job, in user terms>
**Ordinary way**: <baseline feature / manual routine, step by step>

| Axis | Ordinary way | This feature | Evidence |
|---|---|---|---|
| Steps / time for the user | … | … | … |
| Runs without the user present | … | … | … |
| What it understands | … | … | … |
| Outcome | … | … | … |
| Control & safety | … | … | … |

**Differentiator**: <1–2 plain sentences>
**Proof moment**: <the on-screen moment> — ![](evidence/<rec>/fNN_<t>s.png)

## 4. Vertical scenarios

| Rank | Vertical (segment × market × job) | Why the differentiator matters more here | Supported (verified) | Recurs | Keep |
|---|---|---|---|---|---|
| 1 | … | … | <assets / markets> · <source> | weekly | ✅ |
| 2 | … | … | … | … | ✅ |

## 5. Recommendation for the film

- Target vertical: …
- Film type / length / orientation: …
- Opens on: … · Proof moment at ~<t>s · Lands on: lead selling point
- Extra cut-downs per vertical (optional): …
- **Do not show**: …

## 6. Status

| Check | Result | Evidence |
|---|---|---|
| Merged to `main` | ✅ / ❌ | PR #<n>, merged <date> |
| In a released version | ✅ / ❌ / ⚠️ unknown | <version / release tag> |
| Seen in real UI | ✅ / ❌ | <recording> <t>s / <screenshot> |

## 7. Feature facts

| Fact | Value | Evidence |
|---|---|---|
| Entry point | <where the user starts> | <still / code path> |
| Inputs / options | … | `definition-schema.ts` L… |
| Limits / defaults | … | … |
| Result | … | f06 66.8s |

**UI copy (verbatim)**

| Screen | Copy | Source |
|---|---|---|
| … | "…" | `common.json` → `automation.xxx` / f03 34.4s |

**Code vs real UI differences**: <none / list>

## 8. Use case candidates (scoring)

| # | Vertical | Who · when | Shows differentiator | Visible payoff | Recognisable | Shipped | Short | Keep |
|---|---|---|---|---|---|---|---|---|
| A | 1 | … | 3 | 3 | 3 | 3 | 2 | ✅ |
| B | 2 | … | 1 | … | … | … | … | ❌ <why> |

## 9. Open questions

1. ⚠️ …
