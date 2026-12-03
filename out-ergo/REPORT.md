# Amazon Ergo-1.0 — 18-Run Bedrock Measurement

**Date:** 2026-12-03
**Model:** `global.amazon.ergo-1.0` (Global CRIS)
**Harness:** OpenAI-compatible Chat Completions through the local SigV4 proxy,
`reasoning_effort="medium"`, `max_completion_tokens=16384`, Python 3.11.13,
6 jobs × 3 repetitions. The separate t1 smoke run is not included.

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **15** | **83.3%** | 4/6 | 6/6 | 16.0 | 187.8 s | **$4.2945** | **$0.2863** |

There were **0 API errors and 0 malformed tool calls**. Stop reasons were 14
`finish`, 3 `max_calls`, and 1 `no_tool_calls`. The first/last completion window
was 15:09:30–15:30:29Z (about 21 minutes across three parallel lanes).

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`runs/`](runs/). Costs are measured tokens × AWS Global Standard list prices,
not an AWS bill.

## 2. Per-task results

| Task | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 11 | 83.0 s | $0.290681 |
| t2-privacy | 2/3 | 66/66 | 17 | 248.9 s | $0.981233 |
| t3-audit | 3/3 | 171/171 | 16 | 138.0 s | $0.512098 |
| t4-scheduling | 1/3 | 26/26 | 30 | 307.0 s | $1.096469 |
| t5-safety | 3/3 | 45/45 | 17 | 210.5 s | $0.724776 |
| t6-governance | 3/3 | 135/135 | 14 | 191.7 s | $0.689197 |
| **Total** | **15/18** | **500/500** | **16.0** | **187.8 s** | **$4.294453** |

Three runs failed while importing the hidden suite, so those suites did not
execute and are excluded from the correctness denominator. The 100% correctness
score means every executed hidden test passed; it does not mean every run passed.

### Starter-baseline caveat

The pristine starter is unchanged from the original benchmark commit. It already
passes t1, t5, and t6 hidden suites without edits; t2/t4 lack integration APIs,
and t3 lacks `AuditChain.from_records`. Thus t1/t5/t6 are preservation and
integration checks, not greenfield implementation measures. Ergo left no diff in
t1 r2/r3 and t6 r2/r3; it edited the other successful runs. All three failed runs
left empty diffs.

## 3. Failure and convergence analysis

### Missing `execute_reuse_export` — privacy r3

`amazon-ergo__t2-privacy__r3` made no file changes and stopped after three
consecutive no-tool turns. Both suites fail at import:
`ImportError: cannot import name 'execute_reuse_export'`. Its final three calls
each emitted exactly 16,384 reasoning tokens with `finish_reason="length"` and no
tool call. Cost: $0.289686; wall: 248.92 s.

### Missing `book_subject_visits` — scheduling r1/r2

`amazon-ergo__t4-scheduling__r1` and `r2` exhausted 30 calls without editing any
file. Both suites fail at import because `book_subject_visits` is absent. Costs
were $0.480867 and $0.247808; wall times were 387.01 s and 226.25 s.

Scheduling r3 implemented the integration and passed all 26 hidden tests, but
also exhausted 30 calls before calling `finish`. It counts as a test pass, not a
clean delivery. Across the whole matrix, all 26 no-tool turns ended at the
completion-token cap, confirming repeated reasoning-without-action loops.

## 4. Five-dimension comparison

The pooled chart contains **162 runs**: 36 per historical model plus 18 Ergo
runs. Ergo rates use 18-run and 12-integration-attempt denominators; historical
models retain their 36-run and 24-attempt denominators.

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 99.4 | 83.3 | 70.8 | 85.0 | 100.0 |
| GLM 5.3 | 98.5 | 86.1 | 66.7 | 9.7 | 19.4 |
| **Amazon Ergo-1.0** | **100.0** | **83.3** | **75.0** | **62.2** | **77.8** |
| Claude Opus 5.5 | 100.0 | 83.3 | 70.8 | 90.0 | 97.2 |
| Claude Fable 5.2 | 100.0 | 100.0 | 100.0 | 91.7 | 100.0 |

Ergo raw counts: correctness 500/500; requirements 15/18; integration 9/12;
natural finishes 14/18; clean delivery 14/18. Efficiency is
`50 × (1 − 16/30) + 50 × (14/18) = 62.2`.

Ergo ties the best correctness score and is behind only Fable on integration in
this measurement. Its convergence metrics are much weaker than Kimi, Opus, and
Fable. One 18-run Ergo session cannot establish a statistically tight ranking
against two 18-run sessions for each historical model.

![Five-dimension comparison including Amazon Ergo](../docs/assets/five-dimensions-radar.png)

## 5. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 4,982,872 | 4,606,912 | 361,696 | 1,229,954 | 1,186,033 (96.43%) | 317 |

Fresh input is `4,982,872 − 4,606,912 − 361,696 = 14,264` tokens. Cost:
`14,264 × $1/M + 4,606,912 × $0.03/M + 361,696 × $1.25/M + 1,229,954 × $3/M`
= **$4.294453**. Cache reads are 92.46% of input. Heavy caching holds down cost,
but long reasoning loops produce high latency and call counts.

The separate successful smoke run cost **$0.149745** (10 calls, 114.31 s,
19/19 hidden and 66/66 full-suite tests). It is excluded from every matrix metric.
