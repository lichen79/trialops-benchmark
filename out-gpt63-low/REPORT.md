# GPT-6.3 Astra (low effort) — 18-Run Bedrock Measurement

**Date:** 2026-12-14 (local time, UTC+1)
**Model:** `global.openai.gpt-6.3-astra` (Global CRIS, `bedrock-runtime` us-west-2), harness label `gpt-6.3-astra-low`
**Harness:** OpenAI **Responses API** through the local SigV4 proxy (`ResponsesAdapter`),
`reasoning: {"effort": "low"}`, `max_output_tokens=16384` (reasoning included),
`store: false`, 30-call ceiling, 20-minute wall clock per run, 6 jobs × 3
repetitions on three parallel lanes. Session window: 11:30:32–11:35:57 local
(2026-12-14 10:30:32Z–10:35:57Z); first/last completion 10:31:24Z–10:35:57Z.
It was the first of the three sessions; the medium session started after it
finished.

Pre-registered protocol (shared by the three sessions):
[`../out-gpt63/PROTOCOL.md`](../out-gpt63/PROTOCOL.md) (no deviation). Companion
sessions: medium effort, the headline measurement,
[`../out-gpt63/REPORT.md`](../out-gpt63/REPORT.md), and max effort
[`../out-gpt63-max/REPORT.md`](../out-gpt63-max/REPORT.md). The separate t1
smoke run in `out-gpt63-low-smoke/` is excluded from every metric. The
Responses API is used because Bedrock's Chat Completions surface refuses
function tools for this model (see the protocol's probes).

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **18** | **100%** | 6/6 | 6/6 | 7.0 | 53.9 s | **$1.4836** | **$0.0824** |

There were **0 API errors, 0 malformed tool calls, 0 no-tool turns and 0
incomplete responses** (all 115 responses have `status: completed`). All 18 runs
stopped with `finish`; no run was rejected by the grader. 115 model calls, 147
tool calls, 946.9 s total run wall time.

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`events.jsonl`](events.jsonl) · [`console.log`](console.log) · [`runs/`](runs/).
Costs are Bedrock-reported tokens × AWS Global CRIS Standard list prices, not an
AWS bill.

## 2. Per-run results

| Job | Rep | Pass | Stop | Calls | Wall | Cost | Hidden passed / executed | Visible test runs |
|---|---:|:---:|---|---:|---:|---:|---:|---:|
| t1-eligibility | 1 | ✅ | finish | 8 | 67.91 s | $0.079863 | 19/19 | 1 |
| t1-eligibility | 2 | ✅ | finish | 6 | 56.04 s | $0.037042 | 19/19 | 1 |
| t1-eligibility | 3 | ✅ | finish | 6 | 51.66 s | $0.038461 | 19/19 | 1 |
| t2-privacy | 1 | ✅ | finish | 7 | 52.67 s | $0.077896 | 33/33 | 1 |
| t2-privacy | 2 | ✅ | finish | 8 | 64.20 s | $0.079645 | 33/33 | 1 |
| t2-privacy | 3 | ✅ | finish | 7 | 65.36 s | $0.117004 | 33/33 | 1 |
| t3-audit | 1 | ✅ | finish | 7 | 55.03 s | $0.109097 | 57/57 | 1 |
| t3-audit | 2 | ✅ | finish | 7 | 52.39 s | $0.072316 | 57/57 | 1 |
| t3-audit | 3 | ✅ | finish | 7 | 55.10 s | $0.120829 | 57/57 | 1 |
| t4-scheduling | 1 | ✅ | finish | 7 | 65.56 s | $0.083138 | 26/26 | 1 |
| t4-scheduling | 2 | ✅ | finish | 7 | 71.78 s | $0.131318 | 26/26 | 1 |
| t4-scheduling | 3 | ✅ | finish | 7 | 67.94 s | $0.128856 | 26/26 | 1 |
| t5-safety | 1 | ✅ | finish | 5 | 35.68 s | $0.079800 | 15/15 | 1 |
| t5-safety | 2 | ✅ | finish | 5 | 39.12 s | $0.079599 | 15/15 | 1 |
| t5-safety | 3 | ✅ | finish | 6 | 41.31 s | $0.081702 | 15/15 | 1 |
| t6-governance | 1 | ✅ | finish | 5 | 30.65 s | $0.082951 | 45/45 | 1 |
| t6-governance | 2 | ✅ | finish | 5 | 39.66 s | $0.041030 | 45/45 | 1 |
| t6-governance | 3 | ✅ | finish | 5 | 34.80 s | $0.043066 | 45/45 | 1 |

### Per job

| Job | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 6 | 56.0 s | $0.155366 |
| t2-privacy | 3/3 | 99/99 | 7 | 64.2 s | $0.274545 |
| t3-audit | 3/3 | 171/171 | 7 | 55.0 s | $0.302242 |
| t4-scheduling | 3/3 | 78/78 | 7 | 67.9 s | $0.343312 |
| t5-safety | 3/3 | 45/45 | 5 | 39.1 s | $0.241102 |
| t6-governance | 3/3 | 135/135 | 5 | 34.8 s | $0.167047 |
| **Total** | **18/18** | **585/585** | **7.0** | **53.9 s** | **$1.483614** |

Runs the protocol singles out: the fastest passing run is
`gpt-6.3-astra-low__t6-governance__r1` (5 calls, 30.65 s). Two runs tied for the
most model calls (8): `gpt-6.3-astra-low__t1-eligibility__r1` (67.91 s) and
`gpt-6.3-astra-low__t2-privacy__r2` (64.20 s); the protocol's tie-break, longest
wall time, selects **`gpt-6.3-astra-low__t1-eligibility__r1`**. There is no
failing run.

## 3. Failure evidence

None. Every run passed its hidden suite and the full suite with zero failures,
errors or skips, and the grader rejected no run for unauthorized file changes
(`grade.hidden` and `grade.suite` in [`results.jsonl`](results.jsonl)).

## 4. Visible-test behaviour

From the transcripts (every `run_tests` tool call and its result): each of the
18 runs called `run_tests` **exactly once**, after all of its edits; that run was
green (`exit code 0`) every time, and the model then called `finish` without
editing again. The per-run count matches `visible_tests_run` in
`results.jsonl`.

## 5. Low vs medium vs max, per job

| Job | Pass low / medium / max | Median calls low / medium / max | Median wall low / medium / max | Cost low / medium / max |
|---|---:|---:|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 6 / 10 / 22 | 56.0 s / 66.8 s / 409.4 s | $0.155366 / $0.243291 / $3.306178 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 7 / 11 / 18 | 64.2 s / 108.2 s / 993.8 s | $0.274545 / $0.587052 / $8.195854 |
| t3-audit | 3/3 · 3/3 · 3/3 | 7 / 7 / 13 | 55.0 s / 59.6 s / 336.9 s | $0.302242 / $0.329622 / $2.999461 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 7 / 7 / 15 | 67.9 s / 59.7 s / 482.8 s | $0.343312 / $0.430092 / $4.292095 |
| t5-safety | 3/3 · 3/3 · 3/3 | 5 / 6 / 14 | 39.1 s / 38.9 s / 424.8 s | $0.241102 / $0.268088 / $3.947748 |
| t6-governance | 3/3 · 3/3 · 3/3 | 5 / 8 / 23 | 34.8 s / 58.3 s / 671.7 s | $0.167047 / $0.451738 / $5.437216 |
| **Total** | **18/18 · 18/18 · 18/18** | **7.0 / 7.5 / 18.0** | **53.9 s / 59.5 s / 491.9 s** | **$1.4836 / $2.3099 / $28.1786** |

Low effort reported **0 reasoning tokens** in all 115 responses and still passed
every run. It costs 0.64× medium ($1.4836 vs $2.3099) at 0.91× the median wall
time; its cost per pass, $0.0824, is the lowest of the three settings. Each
setting is one 18-run session.

## 6. Five-dimension scores

From the pooled 252-run chart (see
[`../out-gpt63/REPORT.md`](../out-gpt63/REPORT.md#6-five-dimension-scores)):

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| **GPT-6.3 Astra (low)** | **100.0** | **100.0** | **100.0** | **88.3** | **100.0** |
| GPT-6.3 Astra (medium) | 100.0 | 100.0 | 100.0 | 87.5 | 100.0 |
| GPT-6.3 Astra (max) | 100.0 | 100.0 | 100.0 | 70.0 | 100.0 |

Low raw counts: correctness 585/585; requirements 18/18; integration 12/12;
natural finishes 18/18; clean delivery 18/18. Efficiency is
`50 × (1 − 7/30) + 50 × (18/18) = 88.3`.

## 7. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 392,260 | 307,836 | 53,324 | 14,461 | 0 (0.0%) | 115 |

Fresh input is `392,260 − 307,836 − 53,324 = 31,100` tokens. Cost:
`31,100 × $8.00/M + 307,836 × $0.40/M + 53,324 × $10.00/M + 14,461 × $40.00/M`
= $0.2488 + $0.1231 + $0.5332 + $0.5784 = **$1.4836**. Cache reads are 78.48%
of input (implicit caching; the adapter sets no cache field). Priced without
caching, the same tokens would cost $3.7165. The token totals in
`results.jsonl` equal the per-call sums in `spend.jsonl`.

The largest input of any call was **6,083 tokens**
(`gpt-6.3-astra-low__t4-scheduling__r1`), far below the 272K-token long-context
threshold; the largest output of any call was 685 tokens.

The separate smoke run (`out-gpt63-low-smoke/`, t1 r1) passed 19/19 hidden tests
in 6 calls and 45.99 s for $0.071218. It is excluded from every session metric.

## 8. Caveats

- One 18-run session versus 36 runs (two sessions) for each historical model and
  18 for Ergo and each GLM 5.4 setting; 18/18 does not rule out failures at a
  lower rate.
- Different dates and routes: historical models 2026-11-13/14, Ergo 2026-12-03,
  GLM 5.4 2026-12-12, GPT-6.3 Astra 2026-12-14 (Global CRIS).
- Different API surface: Responses for GPT-6.3 Astra, Chat Completions for Kimi,
  GLM and Ergo, Converse for the Claudes.
- History parity: reasoning items are never replayed, for any model, against
  OpenAI's recommendation; at low effort this run reported no reasoning tokens.
- Caching asymmetry: Astra's implicit caching read most input from cache, while
  the Claude runs used none.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs in one repository.
