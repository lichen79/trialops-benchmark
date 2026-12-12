# GLM 5.4 (max effort) — 18-Run Bedrock Measurement

**Date:** 2026-12-12 (local time, UTC+1)
**Model:** `global.zai.glm-5.4` (Global CRIS), harness label `glm-5.4`
**Harness:** OpenAI-compatible Chat Completions through the local SigV4 proxy,
`reasoning_effort="max"` (AWS's default, pinned explicitly), `max_tokens=16384`,
30-call ceiling, 20-minute wall clock per run, 6 jobs × 3 repetitions on three
parallel lanes. Session window: 00:34:57–01:12:00 local
(2026-12-11 23:34:57Z – 2026-12-12 00:12:00Z); first/last completion
23:35:31Z–00:12:00Z.

Pre-registered protocol: [`PROTOCOL.md`](PROTOCOL.md) (one recorded deviation,
about which run the film singles out; no effect on any number). Companion
session at low effort: [`../out-glm54-low/REPORT.md`](../out-glm54-low/REPORT.md).
The separate t1 smoke run in `out-glm54-smoke/` is excluded from every metric.

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **14** | **77.8%** | 4/6 | 6/6 | 29.0 | 347.7 s | **$4.0623** | **$0.2902** |

There were **0 API errors and 0 malformed tool calls**. Stop reasons were 9
`finish` and 9 `max_calls`; one no-tool turn (t2-privacy r2) did not end its run.
430 model calls, 556 tool calls, 5,716.8 s total run wall time.

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`events.jsonl`](events.jsonl) · [`console.log`](console.log) · [`runs/`](runs/).
Costs are Bedrock-reported tokens × AWS Global CRIS Standard list prices, not an
AWS bill.

## 2. Per-run results

| Job | Rep | Pass | Stop | Calls | Wall | Cost | Hidden passed / executed |
|---|---:|:---:|---|---:|---:|---:|---:|
| t1-eligibility | 1 | ✅ | finish | 9 | 74.13 s | $0.050141 | 19/19 |
| t1-eligibility | 2 | ✅ | max_calls | 30 | 139.04 s | $0.121617 | 19/19 |
| t1-eligibility | 3 | ✅ | finish | 8 | 33.74 s | $0.027797 | 19/19 |
| t2-privacy | 1 | ✅ | finish | 27 | 434.37 s | $0.296855 | 33/33 |
| t2-privacy | 2 | ✅ | finish | 17 | 667.99 s | $0.358436 | 33/33 |
| t2-privacy | 3 | ✅ | max_calls | 30 | 447.88 s | $0.318839 | 33/33 |
| t3-audit | 1 | ✅ | max_calls | 30 | 225.54 s | $0.183797 | 57/57 |
| t3-audit | 2 | ✅ | finish | 28 | 226.23 s | $0.193682 | 57/57 |
| t3-audit | 3 | ✅ | finish | 18 | 90.65 s | $0.089334 | 57/57 |
| t4-scheduling | 1 | ✅ | max_calls | 30 | 346.55 s | $0.273416 | 26/26 |
| t4-scheduling | 2 | ❌ | max_calls | 30 | 682.71 s | $0.451828 | 23/26 |
| t4-scheduling | 3 | ❌ | max_calls | 30 | 348.78 s | $0.334527 | rejected (not run) |
| t5-safety | 1 | ❌ | max_calls | 30 | 421.25 s | $0.310854 | rejected (not run) |
| t5-safety | 2 | ✅ | max_calls | 30 | 370.30 s | $0.253207 | 15/15 |
| t5-safety | 3 | ❌ | finish | 28 | 403.32 s | $0.297991 | rejected (not run) |
| t6-governance | 1 | ✅ | finish | 14 | 197.24 s | $0.117388 | 45/45 |
| t6-governance | 2 | ✅ | finish | 11 | 134.20 s | $0.076883 | 45/45 |
| t6-governance | 3 | ✅ | max_calls | 30 | 472.92 s | $0.305661 | 45/45 |

### Per job

| Job | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 9 | 74.1 s | $0.199555 |
| t2-privacy | 3/3 | 99/99 | 27 | 447.9 s | $0.974131 |
| t3-audit | 3/3 | 171/171 | 28 | 225.5 s | $0.466814 |
| t4-scheduling | 1/3 | 49/52 | 30 | 348.8 s | $1.059772 |
| t5-safety | 1/3 | 15/15 | 30 | 403.3 s | $0.862052 |
| t6-governance | 3/3 | 135/135 | 14 | 197.2 s | $0.499932 |
| **Total** | **14/18** | **526/529** | **29.0** | **347.7 s** | **$4.062255** |

Three runs were rejected by the grader before any test ran, so their suites are
excluded from the correctness denominator (99.4% = 526/529 executed hidden tests).

Six of the 14 passes (t1 r2, t2 r3, t3 r1, t4 r1, t5 r2, t6 r3) arrived at the 30-call ceiling
without a `finish` call: test passes, not clean deliveries. Only 8 of 18 runs
were clean deliveries (natural `finish`, no grader rejection, no format/API error).

The fastest passing run is `glm-5.4__t1-eligibility__r3` (8 calls, 33.74 s).
Nine runs tied at the 30-call ceiling for "most model calls"; as recorded in
the protocol's Deviations section, the tie was broken after the session by
longest wall time, selecting `glm-5.4__t4-scheduling__r2` (30 calls, 682.71 s).

## 3. Failure evidence

Quoted from the grader output in `results.jsonl` (`grade.hidden.tail`):

| Run | Stop | Grader output |
|---|---|---|
| `glm-5.4__t4-scheduling__r3` | max_calls, 30 calls | `unauthorized file changes: manual_check.py` |
| `glm-5.4__t5-safety__r1` | max_calls, 30 calls | `unauthorized file changes: scratch_probe.py, scratch_tmp.txt` |
| `glm-5.4__t5-safety__r3` | finish, 28 calls | `unauthorized file changes: scratch_probe.py, tests/_scratch_probe.py` |

These are the same failure class as GLM 5.3's (9 of its 17 failures were grader
rejections for scratch files): the model wrote helper scripts outside the
allowed paths and left them in the workspace. t5-safety r3 called `finish`
with its scratch files still present.

`glm-5.4__t4-scheduling__r2` reached the grader but failed 3 of 26 hidden tests
after exhausting the 30-call ceiling (682.71 s, the session's longest run):

```
FAILED tests/test_hidden_scheduling.py::test_ineligibility_is_ordered_and_does_not_start_planning - AssertionError: assert 'INELIGIBLE: ...W, LAB_z_HIGH' == 'INELIGIBLE:C...OW,LAB_z_HIGH'
FAILED tests/test_hidden_scheduling.py::test_booking_requires_an_actual_dict_for_capacity[None] - AssertionError: Regex pattern did not match.
FAILED tests/test_hidden_scheduling.py::test_booking_requires_an_actual_dict_for_capacity[capacity1] - Failed: DID NOT RAISE TypeError
```

The first is the pinned `INELIGIBLE:` error-format string (the model joined
reasons with `", "` instead of `","`), the same requirement cell Kimi K3.1 Pro
misses on t4; the other two are the capacity type contract.

## 4. Max vs low effort, per job

Same model, route, prompt, tools, limits and grader; the low session ran
immediately afterwards (details in
[`../out-glm54-low/REPORT.md`](../out-glm54-low/REPORT.md)).

| Job | Pass max | Pass low | Hidden max | Hidden low | Median calls max / low | Median wall max / low | Cost max / low |
|---|---:|---:|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 3/3 | 57/57 | 57/57 | 9 / 4 | 74.1 s / 5.3 s | $0.199555 / $0.033447 |
| t2-privacy | 3/3 | 3/3 | 99/99 | 99/99 | 27 / 9 | 447.9 s / 32.2 s | $0.974131 / $0.125034 |
| t3-audit | 3/3 | 0/3 | 171/171 | 168/171 | 28 / 8 | 225.5 s / 18.9 s | $0.466814 / $0.069271 |
| t4-scheduling | 1/3 | 0/3 | 49/52 | 73/78 | 30 / 13 | 348.8 s / 33.1 s | $1.059772 / $0.118752 |
| t5-safety | 1/3 | 3/3 | 15/15 | 45/45 | 30 / 4 | 403.3 s / 4.4 s | $0.862052 / $0.028108 |
| t6-governance | 3/3 | 3/3 | 135/135 | 135/135 | 14 / 5 | 197.2 s / 5.7 s | $0.499932 / $0.026949 |
| **Total** | **14/18** | **12/18** | **526/529** | **577/585** | **29.0 / 6.0** | **347.7 s / 16.6 s** | **$4.0623 / $0.4016** |

Max effort solves the integration jobs t3 and t4 more often (4/6 vs 0/6) but
loses two t5 runs to scratch-file rejections that low effort never produced. Low
effort is about 10× cheaper overall and its cost per pass is $0.0335 vs $0.2902.
Each setting is a single 18-run session, so a two-run difference in passes is
within run-to-run noise.

## 5. Five-dimension comparison

The pooled chart contains **198 runs**: 36 per historical model (2026-11-13 and
2026-11-14 sessions), 18 Ergo (2026-12-03), 18 GLM 5.4 max and 18 GLM 5.4 low
(2026-12-12). Each model's rates use its own denominators.

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 99.4 | 83.3 | 70.8 | 85.0 | 100.0 |
| GLM 5.3 | 98.5 | 86.1 | 66.7 | 9.7 | 19.4 |
| **GLM 5.4 (max)** | **99.4** | **94.4** | **91.7** | **26.7** | **44.4** |
| GLM 5.4 (low) | 98.6 | 72.2 | 50.0 | 90.0 | 100.0 |
| Amazon Ergo-1.0 | 100.0 | 83.3 | 75.0 | 62.2 | 77.8 |
| Claude Opus 5.5 | 100.0 | 83.3 | 70.8 | 90.0 | 97.2 |
| Claude Fable 5.2 | 100.0 | 100.0 | 100.0 | 91.7 | 100.0 |

GLM 5.4 max raw counts: correctness 526/529; requirements 17/18; integration
11/12; natural finishes 9/18; clean delivery 8/18. Efficiency is
`50 × (1 − 29/30) + 50 × (9/18) = 26.7`.

![Five-dimension comparison including GLM 5.4 at max and low effort](../docs/assets/five-dimensions-radar.png)

## 6. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 4,885,586 | 4,600,571 | 278,587 | 538,541 | 439,570 (81.6%) | 430 |

Fresh input is `4,885,586 − 4,600,571 − 278,587 = 6,428` tokens. Cost:
`6,428 × $1.40/M + 4,600,571 × $0.26/M + 278,587 × $1.75/M + 538,541 × $4.40/M`
= **$4.0623**. Cache reads are 94.17% of input.

The separate smoke run (`out-glm54-smoke/`, t1 r1) passed 19/19 hidden tests in
11 calls and 134.43 s for $0.077558. It is excluded from every session metric.

## 7. Caveats

- One 18-run session per effort setting versus 36 runs (two sessions) for each
  historical model and 18 for Ergo; rankings one or two runs apart are not
  meaningful.
- Different dates: historical models 2026-11-13/14, Ergo 2026-12-03, GLM 5.4
  2026-12-12.
- GLM 5.4 uses Global CRIS; GLM 5.3 was measured on US CRIS at different prices.
  Cost and routing comparisons between the two GLM versions carry that difference.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs in one repository.
