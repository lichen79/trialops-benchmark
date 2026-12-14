# GPT-6.3 Astra (medium effort) — 18-Run Bedrock Measurement

**Date:** 2026-12-14 (local time, UTC+1)
**Model:** `global.openai.gpt-6.3-astra` (Global CRIS, `bedrock-runtime` us-west-2), harness label `gpt-6.3-astra`
**Harness:** OpenAI **Responses API** through the local SigV4 proxy (`ResponsesAdapter`),
`reasoning: {"effort": "medium"}` (Bedrock's default, pinned explicitly),
`max_output_tokens=16384` (reasoning included), `store: false`, 30-call ceiling,
20-minute wall clock per run, 6 jobs × 3 repetitions on three parallel lanes.
Session window: 11:36:11–11:43:04 local (2026-12-14 10:36:11Z–10:43:04Z);
first/last completion 10:37:11Z–10:43:04Z. It started after the low-effort
session had finished and before the max-effort session.

This is the **headline GPT-6.3 Astra measurement** (Bedrock's default effort).
Pre-registered protocol: [`PROTOCOL.md`](PROTOCOL.md) (no deviation). Companion
sessions: low effort [`../out-gpt63-low/REPORT.md`](../out-gpt63-low/REPORT.md)
and max effort [`../out-gpt63-max/REPORT.md`](../out-gpt63-max/REPORT.md). The
separate t1 smoke run in `out-gpt63-smoke/` is excluded from every metric.

Why the Responses API: Bedrock's Chat Completions surface refuses function tools
for this model (HTTP 400: "Function tools with reasoning_effort are not supported
for global.openai.gpt-6.3-astra in /v1/chat/completions. To use function tools,
use /v1/responses."), and without `reasoning` the Responses API answers with
`"effort": "medium"`, Bedrock's default. Raw probe log:
[`probes.jsonl`](probes.jsonl) (10 pre-protocol requests, 2026-12-14 11:10–11:13
local: 3 HTTP 400 on Chat Completions, 7 successful Responses calls with 2,065
input and 599 output tokens, 405 of them reasoning, $0.0405 at list price;
excluded from every metric). Every other model in this benchmark uses Chat
Completions (Kimi, GLM, Ergo) or Converse (the Claudes).

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **18** | **100%** | 6/6 | 6/6 | 7.5 | 59.5 s | **$2.3099** | **$0.1283** |

There were **0 API errors, 0 malformed tool calls, 0 no-tool turns and 0
incomplete responses** (all 147 responses have `status: completed`). All 18 runs
stopped with `finish`; no run was rejected by the grader. 147 model calls, 212
tool calls, 1,180.7 s total run wall time.

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`events.jsonl`](events.jsonl) · [`console.log`](console.log) · [`runs/`](runs/) ·
probes [`probes.jsonl`](probes.jsonl).
Costs are Bedrock-reported tokens × AWS Global CRIS Standard list prices, not an
AWS bill.

## 2. Per-run results

| Job | Rep | Pass | Stop | Calls | Wall | Cost | Hidden passed / executed | Visible test runs |
|---|---:|:---:|---|---:|---:|---:|---:|---:|
| t1-eligibility | 1 | ✅ | finish | 9 | 59.37 s | $0.066660 | 19/19 | 1 |
| t1-eligibility | 2 | ✅ | finish | 10 | 77.52 s | $0.105165 | 19/19 | 1 |
| t1-eligibility | 3 | ✅ | finish | 10 | 66.78 s | $0.071466 | 19/19 | 1 |
| t2-privacy | 1 | ✅ | finish | 11 | 101.59 s | $0.193930 | 33/33 | 1 |
| t2-privacy | 2 | ✅ | finish | 12 | 108.21 s | $0.200191 | 33/33 | 1 |
| t2-privacy | 3 | ✅ | finish | 11 | 117.54 s | $0.192931 | 33/33 | 1 |
| t3-audit | 1 | ✅ | finish | 7 | 56.45 s | $0.136567 | 57/57 | 1 |
| t3-audit | 2 | ✅ | finish | 7 | 59.58 s | $0.098894 | 57/57 | 1 |
| t3-audit | 3 | ✅ | finish | 7 | 60.62 s | $0.094160 | 57/57 | 1 |
| t4-scheduling | 1 | ✅ | finish | 7 | 58.44 s | $0.160790 | 26/26 | 1 |
| t4-scheduling | 2 | ✅ | finish | 7 | 59.70 s | $0.153929 | 26/26 | 1 |
| t4-scheduling | 3 | ✅ | finish | 8 | 68.87 s | $0.115373 | 26/26 | 1 |
| t5-safety | 1 | ✅ | finish | 6 | 37.58 s | $0.099716 | 15/15 | 1 |
| t5-safety | 2 | ✅ | finish | 6 | 40.40 s | $0.109256 | 15/15 | 1 |
| t5-safety | 3 | ✅ | finish | 6 | 38.94 s | $0.059117 | 15/15 | 1 |
| t6-governance | 1 | ✅ | finish | 8 | 51.75 s | $0.154978 | 45/45 | 1 |
| t6-governance | 2 | ✅ | finish | 8 | 59.04 s | $0.154325 | 45/45 | 1 |
| t6-governance | 3 | ✅ | finish | 7 | 58.29 s | $0.142435 | 45/45 | 1 |

### Per job

| Job | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 10 | 66.8 s | $0.243291 |
| t2-privacy | 3/3 | 99/99 | 11 | 108.2 s | $0.587052 |
| t3-audit | 3/3 | 171/171 | 7 | 59.6 s | $0.329622 |
| t4-scheduling | 3/3 | 78/78 | 7 | 59.7 s | $0.430092 |
| t5-safety | 3/3 | 45/45 | 6 | 38.9 s | $0.268088 |
| t6-governance | 3/3 | 135/135 | 8 | 58.3 s | $0.451738 |
| **Total** | **18/18** | **585/585** | **7.5** | **59.5 s** | **$2.309883** |

Runs the protocol singles out: the fastest passing run is
`gpt-6.3-astra__t5-safety__r1` (6 calls, 37.58 s); the run with the most model
calls is `gpt-6.3-astra__t2-privacy__r2` (12 calls, 108.21 s, unique, so no tie
was broken). There is no failing run.

## 3. Failure evidence

None. Every run passed its hidden suite and the full suite with zero failures,
errors or skips, and the grader rejected no run for unauthorized file changes
(`grade.hidden` and `grade.suite` in [`results.jsonl`](results.jsonl)).

## 4. Visible-test behaviour

From the transcripts (`runs/<id>/transcript.json`, every `run_tests` tool call
and its result): each of the 18 runs called `run_tests` **exactly once**, after
all of its edits, and that run was green (`exit code 0`) every time; the model
then called `finish` without editing again. The per-run count matches
`visible_tests_run` in `results.jsonl`.

## 5. Effort comparison, per job

Same model ID, route, prompt, tools, limits and grader; the three sessions ran
one after the other (low 11:30:32–11:35:57, medium 11:36:11–11:43:04, max
11:43:16–12:42:56 local).

| Job | Pass low / medium / max | Median calls low / medium / max | Median wall low / medium / max | Cost low / medium / max |
|---|---:|---:|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 6 / 10 / 22 | 56.0 s / 66.8 s / 409.4 s | $0.155366 / $0.243291 / $3.306178 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 7 / 11 / 18 | 64.2 s / 108.2 s / 993.8 s | $0.274545 / $0.587052 / $8.195854 |
| t3-audit | 3/3 · 3/3 · 3/3 | 7 / 7 / 13 | 55.0 s / 59.6 s / 336.9 s | $0.302242 / $0.329622 / $2.999461 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 7 / 7 / 15 | 67.9 s / 59.7 s / 482.8 s | $0.343312 / $0.430092 / $4.292095 |
| t5-safety | 3/3 · 3/3 · 3/3 | 5 / 6 / 14 | 39.1 s / 38.9 s / 424.8 s | $0.241102 / $0.268088 / $3.947748 |
| t6-governance | 3/3 · 3/3 · 3/3 | 5 / 8 / 23 | 34.8 s / 58.3 s / 671.7 s | $0.167047 / $0.451738 / $5.437216 |
| **Total** | **18/18 · 18/18 · 18/18** | **7.0 / 7.5 / 18.0** | **53.9 s / 59.5 s / 491.9 s** | **$1.4836 / $2.3099 / $28.1786** |

All three settings pass every run, so effort changes cost and time, not the
result. Relative to medium, low costs 0.64× and takes 0.91× the median wall
time; max costs 12.2× and takes 8.27× the median wall time (8.24× the total run
wall time) with 2.4× the median calls. Reasoning tokens are 0% of output at low,
3.1% at medium and 90.9% at max. Each setting is a single 18-run session.

## 6. Five-dimension scores

From the pooled 252-run chart (36 runs per historical model, 18 Ergo, 18 per
GLM 5.4 setting, 18 per GPT-6.3 Astra setting; each model's rates use its own
denominators):

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra (low) | 100.0 | 100.0 | 100.0 | 88.3 | 100.0 |
| **GPT-6.3 Astra (medium)** | **100.0** | **100.0** | **100.0** | **87.5** | **100.0** |
| GPT-6.3 Astra (max) | 100.0 | 100.0 | 100.0 | 70.0 | 100.0 |
| Claude Fable 5.2 (36 runs) | 100.0 | 100.0 | 100.0 | 91.7 | 100.0 |

Medium raw counts: correctness 585/585; requirements 18/18; integration 12/12;
natural finishes 18/18; clean delivery 18/18. Efficiency is
`50 × (1 − 7.5/30) + 50 × (18/18) = 87.5`. All ten models:
[`../docs/assets/five-dimensions-radar.json`](../docs/assets/five-dimensions-radar.json).

![Five-dimension comparison of ten models, including GPT-6.3 Astra at low, medium and max effort](../docs/assets/five-dimensions-radar.png)

## 7. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 668,495 | 551,402 | 85,929 | 24,518 | 770 (3.1%) | 147 |

Fresh input is `668,495 − 551,402 − 85,929 = 31,164` tokens. Cost:
`31,164 × $8.00/M + 551,402 × $0.40/M + 85,929 × $10.00/M + 24,518 × $40.00/M`
= $0.2493 + $0.2206 + $0.8593 + $0.9807 = **$2.3099**. Cache reads are 82.48% of
input. The token totals in `results.jsonl` equal the per-call sums in
`spend.jsonl`.

The cache is Bedrock's implicit prompt caching (the adapter sets no cache
field). **No-cache counterfactual:** the same tokens priced as fresh input,
`668,495 × $8.00/M + 24,518 × $40.00/M` = **$6.3287** ($0.3516 per pass, 2.74×
the measured cost). The Claude sessions ran without prompt caching, so this is
the closer like-for-like figure when comparing with them.

**Long-context rate:** the largest input of any call was **8,401 tokens**
(`gpt-6.3-astra__t2-privacy__r2`), far below the 272K-token threshold above
which AWS charges the long-context rate; every call was priced at the
short-context rate. The largest output of any call was 1,086 tokens, far below
the 16,384-token cap.

The separate smoke run (`out-gpt63-smoke/`, t1 r1) passed 19/19 hidden tests in
10 calls and 89.43 s for $0.122670. It is excluded from every session metric.

Total spend of the GPT-6.3 Astra measurement at list price: sessions $31.9721
(low $1.4836, medium $2.3099, max $28.1786 by ledger), smoke runs $0.9891, and
the $0.0405 of probes ([`probes.jsonl`](probes.jsonl)): **$33.00**, within the
protocol's $150 cap.

## 8. Protocol compliance

- [`PROTOCOL.md`](PROTOCOL.md) was written before the first smoke run: its file
  was created at 11:21:29 and last modified at 11:21:54 local, and the first
  smoke run started at 11:22:13 (`out-gpt63-low-smoke/events.jsonl`). Its header
  gives "about 11:30"; the file timestamps are the more precise record.
- Order as registered: three smoke runs (11:22:13–11:30:19), then low, medium
  and max, never overlapping.
- No `credentials_expired` stop, no rerun and no deleted run: each session's
  `console.log` lists exactly 18 runs and `results.jsonl` has 18 unique run IDs.
- Reasoning items were never replayed (history parity, below).

## 9. Caveats

- One 18-run session per effort setting versus 36 runs (two sessions) for each
  historical model and 18 for Ergo and each GLM 5.4 setting; a 100% pass rate
  over 18 runs does not rule out failures at a lower rate.
- Different dates and routes: historical models 2026-11-13/14, Ergo 2026-12-03,
  GLM 5.4 2026-12-12, GPT-6.3 Astra 2026-12-14 (Global CRIS).
- Different API surface: Responses for GPT-6.3 Astra, Chat Completions for Kimi,
  GLM and Ergo, Converse for the Claudes. Prompt, tool names, descriptions and
  schemas, limits and grader are identical.
- History parity: reasoning is never replayed for any model. OpenAI recommends
  passing reasoning items back between tool calls; this benchmark does not, a
  known handicap for this model that was fixed before any run.
- Caching asymmetry: Astra's implicit caching read most input from cache, while
  the Claude runs used none (see the no-cache counterfactual above).
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs in one repository.
