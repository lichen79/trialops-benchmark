# Combined Ten-Column Live Dashboard Report

This directory combines the 126-run `out-with-glm54/` dataset (the historical
`out-live/` matrix, 72 runs, 2026-11-14; the isolated `out-ergo/` matrix, 18
runs, 2026-12-03; the two isolated GLM 5.4 sessions, 36 runs, 2026-12-12) with
the three isolated GPT-6.3 Astra sessions of 2026-12-14: `out-gpt63-low/` (low
effort), `out-gpt63/` (medium effort, the headline) and `out-gpt63-max/` (max
effort), 18 runs each. Combining the raw ledgers required **no additional model
calls**.

## Verification

- `results.jsonl` (180 lines), `spend.jsonl` (2,357 lines) and `events.jsonl`
  (360 lines) are byte-for-byte concatenations of the four source files, in the
  order `out-with-glm54`, `out-gpt63-low`, `out-gpt63`, `out-gpt63-max`
  (checked with `cat … | cmp -`). SHA-256 prefixes: `results.jsonl`
  `aee898e67a553af3`, `spend.jsonl` `2228dc6950d4df91`, `events.jsonl`
  `7c39eeac1ecedc64`.
- `runs/` holds unchanged copies of all 180 run directories (360 files); every
  file's SHA-256 matches its source.
- The SHA-256 of all twelve source ledgers (`results.jsonl`, `spend.jsonl`,
  `events.jsonl` in each source) was unchanged after the merge; no source
  directory was modified.
- `expected.json` was regenerated for the complete ten-column, 180-run plan, in
  `harness/run_matrix.py`'s lane order (repetition, then model, then task) with
  the dashboard's model order; its 180 unique run IDs equal the 180 unique run
  IDs in `results.jsonl`. Its `generated_at` is the last completion,
  2026-12-14T11:42:56Z.
- `HISTORICAL_REPORT.md` is an unchanged copy of
  `out-with-glm54/HISTORICAL_REPORT.md` (the live session's report).
- `results.json` and `results.md` were regenerated with
  `P117_OUT=out-with-gpt63 python3 harness/summarize.py`. As in
  `out-with-glm54/`, the summary's smoke figure ($5.82) is the default
  `out-smoke/` ledger, not the GPT-6.3 Astra smoke runs.
- Totals: 151 of 180 runs passed; `results.jsonl` costs sum to $82.0607 and the
  per-call ledger to $82.0607 ($50.0886 from `out-with-glm54` plus $1.4836,
  $2.3099 and $28.1786 from the three GPT-6.3 Astra sessions).

## Headline

| Model | Passed | Pass rate | Solved 3/3 | Median calls | Median wall | Cost | Cost/pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 14/18 | 77.8% | 4/6 | 8.5 | 41.5 s | $3.61 | $0.258 |
| GLM 5.3 | 10/18 | 55.6% | 0/6 | 30.0 | 570.9 s | $9.77 | $0.977 |
| GLM 5.4 (max) | 14/18 | 77.8% | 4/6 | 29.0 | 347.7 s | $4.0623 | $0.2902 |
| GLM 5.4 (low) | 12/18 | 66.7% | 4/6 | 6.0 | 16.6 s | $0.4016 | $0.0335 |
| Amazon Ergo-1.0 | 15/18 | 83.3% | 4/6 | 16.0 | 187.8 s | $4.2945 | $0.2863 |
| **GPT-6.3 Astra (low)** | **18/18** | **100%** | **6/6** | **7.0** | **53.9 s** | **$1.4836** | **$0.0824** |
| **GPT-6.3 Astra (medium)** | **18/18** | **100%** | **6/6** | **7.5** | **59.5 s** | **$2.3099** | **$0.1283** |
| **GPT-6.3 Astra (max)** | **18/18** | **100%** | **6/6** | **18.0** | **491.9 s** | **$28.1786** | **$1.5655** |
| Claude Opus 5.5 | 14/18 | 77.8% | 4/6 | 6.0 | 52.4 s | $7.98 | $0.570 |
| Claude Fable 5.2 | 18/18 | 100% | 6/6 | 5.0 | 147.3 s | $19.97 | $1.109 |
| **Total** | **151/180** | **83.9%** | — | — | — | **$82.06** | — |

## Evidence and visualization

- [`expected.json`](expected.json): authoritative 180-run dashboard manifest
- [`results.jsonl`](results.jsonl): all 180 raw grading rows
- [`results.json`](results.json) and [`results.md`](results.md): ten-column summary
- [`spend.jsonl`](spend.jsonl): combined per-call ledger
- [`runs/`](runs/): transcripts and patches for all runs
- [Historical live report](HISTORICAL_REPORT.md)
- [Ergo report](../out-ergo/REPORT.md) ·
  [GLM 5.4 max report](../out-glm54/REPORT.md) ·
  [GLM 5.4 low report](../out-glm54-low/REPORT.md) ·
  [GPT-6.3 Astra low report](../out-gpt63-low/REPORT.md) ·
  [GPT-6.3 Astra medium report](../out-gpt63/REPORT.md) ·
  [GPT-6.3 Astra max report](../out-gpt63-max/REPORT.md)
- [Dashboard screenshot](../docs/assets/dashboard.png) ·
  [Five-dimension comparison](../docs/assets/five-dimensions-radar.png)

Open the dashboard from the repository root:

```bash
python3 harness/dashboard.py --out out-with-gpt63 --port 8788
# http://127.0.0.1:8788
```

## Caveats

- Different dates: historical live session 2026-11-14, Ergo 2026-12-03,
  GLM 5.4 2026-12-12, GPT-6.3 Astra 2026-12-14.
- Routes and API surfaces differ: GPT-6.3 Astra uses the Responses API on Global
  CRIS; Kimi, GLM and Ergo use Chat Completions (GLM 5.3 on US CRIS); the Claudes
  use Converse (Opus on a US CRIS replacement set). Reasoning is never replayed
  for any model.
- GPT-6.3 Astra's costs include implicit prompt caching (82.48% of medium's input
  was read from cache); the Claude runs used no caching.
- One 18-run session per column. The five-dimension chart pools both historical
  sessions (252 runs); this dashboard uses only the live historical session
  (180 runs). Keep those denominators distinct when comparing the two views.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs.
