# Combined Seven-Column Live Dashboard Report

This directory combines the 90-run `out-with-ergo/` dataset (the historical
`out-live/` matrix, 72 runs, 2026-11-14, plus the isolated `out-ergo/` matrix,
18 runs, 2026-12-03) with the two isolated GLM 5.4 sessions `out-glm54/`
(max effort, 18 runs) and `out-glm54-low/` (low effort, 18 runs), both
2026-12-12. Combining the raw ledgers required **no additional model calls**.

## Verification

- `results.jsonl`, `spend.jsonl` and `events.jsonl` are byte-for-byte
  concatenations of the three source files, in the order `out-with-ergo`,
  `out-glm54`, `out-glm54-low`.
- `runs/` holds unchanged copies of all 126 run directories; every file's
  SHA-256 matches its source.
- The SHA-256 of all nine source ledgers (`results.jsonl`, `spend.jsonl`,
  `events.jsonl` in each source) was unchanged after the merge; no source
  directory was modified.
- `expected.json` was regenerated for the complete seven-column, 126-run plan;
  its 126 unique run IDs equal the run IDs in `results.jsonl`.
- `results.json` and `results.md` were regenerated with
  `P117_OUT=out-with-glm54 python3 harness/summarize.py`. As in
  `out-with-ergo/`, the summary's smoke figure ($5.82) is the default
  `out-smoke/` ledger, not GLM 5.4 smoke runs.

## Headline

| Model | Passed | Pass rate | Solved 3/3 | Median calls | Median wall | Cost | Cost/pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 14/18 | 77.8% | 4/6 | 8.5 | 41.5 s | $3.61 | $0.258 |
| GLM 5.3 | 10/18 | 55.6% | 0/6 | 30.0 | 570.9 s | $9.77 | $0.977 |
| **GLM 5.4 (max)** | **14/18** | **77.8%** | **4/6** | **29.0** | **347.7 s** | **$4.0623** | **$0.2902** |
| **GLM 5.4 (low)** | **12/18** | **66.7%** | **4/6** | **6.0** | **16.6 s** | **$0.4016** | **$0.0335** |
| Amazon Ergo-1.0 | 15/18 | 83.3% | 4/6 | 16.0 | 187.8 s | $4.2945 | $0.2863 |
| Claude Opus 5.5 | 14/18 | 77.8% | 4/6 | 6.0 | 52.4 s | $7.98 | $0.570 |
| Claude Fable 5.2 | **18/18** | **100%** | 6/6 | 5.0 | 147.3 s | $19.97 | $1.109 |
| **Total** | **97/126** | **77.0%** | — | — | — | **$50.09** | — |

## Evidence and visualization

- [`expected.json`](expected.json): authoritative 126-run dashboard manifest
- [`results.jsonl`](results.jsonl): all 126 raw grading rows
- [`results.json`](results.json) and [`results.md`](results.md): seven-column summary
- [`spend.jsonl`](spend.jsonl): combined per-call ledger
- [`runs/`](runs/): transcripts and patches for all runs
- [Historical live report](HISTORICAL_REPORT.md)
- [Ergo report](../out-ergo/REPORT.md) ·
  [GLM 5.4 max report](../out-glm54/REPORT.md) ·
  [GLM 5.4 low report](../out-glm54-low/REPORT.md)
- [Five-dimension comparison](../docs/assets/five-dimensions-radar.png)

Open the dashboard from the repository root:

```bash
python3 harness/dashboard.py --out out-with-glm54 --port 8788
# http://127.0.0.1:8788
```

## Caveats

- Different dates: historical live session 2026-11-14, Ergo 2026-12-03,
  GLM 5.4 2026-12-12.
- Routes differ: GLM 5.4 uses Global CRIS, GLM 5.3 US CRIS, Opus a US CRIS
  replacement set.
- One 18-run session per column. The five-dimension chart pools both historical
  sessions (198 runs); this dashboard uses only the live historical session
  (126 runs). Keep those denominators distinct when comparing the two views.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs.
