# Combined Five-Model Live Dashboard Report

This directory combines the historical `out-live/` matrix (72 runs, 2026-11-14)
with the isolated `out-ergo/` matrix (18 runs, 2026-12-03). Combining the raw
ledgers required **no additional model calls**. Their hashes were unchanged when
`expected.json` was regenerated for the complete five-model, 90-run plan.

## Headline

| Model | Passed | Pass rate | Solved 3/3 | Median calls | Median wall | Cost | Cost/pass |
|---|---:|---:|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 14/18 | 77.8% | 4/6 | 8.5 | 41.5 s | $3.61 | $0.258 |
| GLM 5.3 | 10/18 | 55.6% | 0/6 | 30.0 | 570.9 s | $9.77 | $0.977 |
| **Amazon Ergo-1.0** | **15/18** | **83.3%** | **4/6** | **16.0** | **187.8 s** | **$4.2945** | **$0.2863** |
| Claude Opus 5.5 | 14/18 | 77.8% | 4/6 | 6.0 | 52.4 s | $7.98 | $0.570 |
| Claude Fable 5.2 | **18/18** | **100%** | 6/6 | 5.0 | 147.3 s | $19.97 | $1.109 |
| **Total** | **71/90** | **78.9%** | — | — | — | **$45.62** | — |

Ergo has the highest pass count after Fable in this direct live-session
comparison and the second-lowest cost/pass after Kimi. It is less tool-efficient
than Kimi, Opus, and Fable: all three scheduling runs hit the call ceiling, and
all 26 Ergo no-tool turns ended at the completion-token limit.

## Evidence and visualization

- [`expected.json`](expected.json): authoritative 90-run dashboard manifest
- [`results.jsonl`](results.jsonl): all 90 raw grading rows
- [`results.json`](results.json) and [`results.md`](results.md): five-model summary
- [`spend.jsonl`](spend.jsonl): combined per-call ledger
- [`runs/`](runs/): transcripts and patches for all runs
- [Historical live report](HISTORICAL_REPORT.md)
- [Detailed Ergo report](../out-ergo/REPORT.md)
- [Five-dimension comparison](../docs/assets/five-dimensions-radar.png)

Open the dashboard from the repository root:

```bash
python3 harness/dashboard.py --out out-with-ergo --port 8788
# http://127.0.0.1:8788
```

The five-dimension chart uses both historical sessions for the original models
and one session for Ergo (162 pooled runs); this dashboard uses only the live
historical session plus Ergo (90 runs). Keep those denominators distinct when
comparing the two views.
