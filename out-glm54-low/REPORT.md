# GLM 5.4 (low effort) — 18-Run Bedrock Measurement

**Date:** 2026-12-12 (local time, UTC+1)
**Model:** `global.zai.glm-5.4` (Global CRIS), harness label `glm-5.4-low`
**Harness:** OpenAI-compatible Chat Completions through the local SigV4 proxy,
`reasoning_effort="low"`, `max_tokens=16384`, 30-call ceiling, 20-minute wall
clock per run, 6 jobs × 3 repetitions on three parallel lanes. Session window:
01:12:20–01:14:15 local (2026-12-12 00:12:20Z–00:14:15Z); first/last completion
00:12:25Z–00:14:15Z. It started after the max-effort session had finished.

Pre-registered protocol (shared with the max session):
[`../out-glm54/PROTOCOL.md`](../out-glm54/PROTOCOL.md). Companion session at max
effort: [`../out-glm54/REPORT.md`](../out-glm54/REPORT.md). The separate t1 smoke
run in `out-glm54-low-smoke/` is excluded from every metric.

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **12** | **66.7%** | 4/6 | 4/6 | 6.0 | 16.6 s | **$0.4016** | **$0.0335** |

There were **0 API errors, 0 malformed tool calls and 0 no-tool turns**. All 18
runs stopped with `finish`. 135 model calls, 166 tool calls, 320.5 s total run
wall time. Every failure is a hidden-test failure in delivered code; no run was
rejected by the grader.

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`events.jsonl`](events.jsonl) · [`console.log`](console.log) · [`runs/`](runs/).
Costs are Bedrock-reported tokens × AWS Global CRIS Standard list prices, not an
AWS bill.

## 2. Per-run results

| Job | Rep | Pass | Stop | Calls | Wall | Cost | Hidden passed / executed |
|---|---:|:---:|---|---:|---:|---:|---:|
| t1-eligibility | 1 | ✅ | finish | 5 | 5.31 s | $0.010595 | 19/19 |
| t1-eligibility | 2 | ✅ | finish | 4 | 4.61 s | $0.009308 | 19/19 |
| t1-eligibility | 3 | ✅ | finish | 4 | 6.28 s | $0.013544 | 19/19 |
| t2-privacy | 1 | ✅ | finish | 9 | 32.20 s | $0.033265 | 33/33 |
| t2-privacy | 2 | ✅ | finish | 14 | 41.37 s | $0.058354 | 33/33 |
| t2-privacy | 3 | ✅ | finish | 7 | 30.87 s | $0.033415 | 33/33 |
| t3-audit | 1 | ❌ | finish | 8 | 18.87 s | $0.021260 | 56/57 |
| t3-audit | 2 | ❌ | finish | 12 | 24.17 s | $0.027825 | 56/57 |
| t3-audit | 3 | ❌ | finish | 7 | 16.80 s | $0.020186 | 56/57 |
| t4-scheduling | 1 | ❌ | finish | 9 | 28.06 s | $0.032374 | 25/26 |
| t4-scheduling | 2 | ❌ | finish | 13 | 33.06 s | $0.031890 | 23/26 |
| t4-scheduling | 3 | ❌ | finish | 15 | 35.23 s | $0.054487 | 25/26 |
| t5-safety | 1 | ✅ | finish | 5 | 16.49 s | $0.017463 | 15/15 |
| t5-safety | 2 | ✅ | finish | 4 | 4.41 s | $0.004618 | 15/15 |
| t5-safety | 3 | ✅ | finish | 4 | 4.34 s | $0.006027 | 15/15 |
| t6-governance | 1 | ✅ | finish | 5 | 7.67 s | $0.010961 | 45/45 |
| t6-governance | 2 | ✅ | finish | 5 | 5.05 s | $0.005083 | 45/45 |
| t6-governance | 3 | ✅ | finish | 5 | 5.67 s | $0.010904 | 45/45 |

### Per job

| Job | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 4 | 5.3 s | $0.033447 |
| t2-privacy | 3/3 | 99/99 | 9 | 32.2 s | $0.125034 |
| t3-audit | 0/3 | 168/171 | 8 | 18.9 s | $0.069271 |
| t4-scheduling | 0/3 | 73/78 | 13 | 33.1 s | $0.118752 |
| t5-safety | 3/3 | 45/45 | 4 | 4.4 s | $0.028108 |
| t6-governance | 3/3 | 135/135 | 5 | 5.7 s | $0.026949 |
| **Total** | **12/18** | **577/585** | **6.0** | **16.6 s** | **$0.401560** |

The run with the most model calls is `glm-5.4-low__t4-scheduling__r3` (15 calls,
unique). The fastest passing run is `glm-5.4-low__t5-safety__r3` (4 calls, 4.34 s).

## 3. Failure evidence

Quoted from the grader output in `results.jsonl` (`grade.hidden.tail`).

### t3-audit — all three runs, one hidden test (56/57 each)

```
FAILED tests/test_hidden_audit.py::test_from_records_materialization_failure_is_an_invalid_chain
```

`AuditChain.from_records(None, expected_head=GENESIS_HASH, expected_length=0)`
must raise `ValueError("INVALID_CHAIN:MALFORMED_RECORD")`. In r1 and r2 the call
raised `TypeError: 'NoneType' object is not iterable`; in r3 it raised a
`ValueError` with a different code:
`assert 'INVALID_CHAI...D_CHAIN_INPUT' == 'INVALID_CHAI...FORMED_RECORD'`.

### t4-scheduling — all three runs fail the pinned ineligibility format

```
FAILED tests/test_hidden_scheduling.py::test_ineligibility_is_ordered_and_does_not_start_planning - AssertionError: assert 'INELIGIBLE: ...W, LAB_z_HIGH' == 'INELIGIBLE:C...OW,LAB_z_HIGH'
```

The expected message is
`INELIGIBLE:CONSENT_MISSING,CONSENT_VERSION,AGE_BELOW_MIN,EXCLUSION_Z_FLAG,EXCLUSION_A_FLAG,LAB_A_LOW,LAB_z_HIGH`;
the model produced `INELIGIBLE: CONSENT_MISSING, CONSENT_VERSION, …` with spaces.
r1 and r3 fail only this test (25/26). r2 also fails both parameters of the
capacity type contract (23/26):

```
FAILED tests/test_hidden_scheduling.py::test_booking_requires_an_actual_dict_for_capacity[None] - AssertionError: Regex pattern did not match.
FAILED tests/test_hidden_scheduling.py::test_booking_requires_an_actual_dict_for_capacity[capacity1] - Failed: DID NOT RAISE TypeError
```

These are the same three tests the max-effort t4-scheduling r2 failed.

## 4. Low vs max effort, per job

| Job | Pass low | Pass max | Hidden low | Hidden max | Median calls low / max | Median wall low / max | Cost low / max |
|---|---:|---:|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 3/3 | 57/57 | 57/57 | 4 / 9 | 5.3 s / 74.1 s | $0.033447 / $0.199555 |
| t2-privacy | 3/3 | 3/3 | 99/99 | 99/99 | 9 / 27 | 32.2 s / 447.9 s | $0.125034 / $0.974131 |
| t3-audit | 0/3 | 3/3 | 168/171 | 171/171 | 8 / 28 | 18.9 s / 225.5 s | $0.069271 / $0.466814 |
| t4-scheduling | 0/3 | 1/3 | 73/78 | 49/52 | 13 / 30 | 33.1 s / 348.8 s | $0.118752 / $1.059772 |
| t5-safety | 3/3 | 1/3 | 45/45 | 15/15 | 4 / 30 | 4.4 s / 403.3 s | $0.028108 / $0.862052 |
| t6-governance | 3/3 | 3/3 | 135/135 | 135/135 | 5 / 14 | 5.7 s / 197.2 s | $0.026949 / $0.499932 |
| **Total** | **12/18** | **14/18** | **577/585** | **526/529** | **6.0 / 29.0** | **16.6 s / 347.7 s** | **$0.4016 / $4.0623** |

Low effort delivers cleanly (18/18 `finish`, no scratch files) and passes t5
3/3 where max passed 1/3, but it misses the edge-case error contracts on t3 and
t4 in every run. Max effort costs $4.0623, 10.1× more. Each setting is one
18-run session; small pass-count differences are within run-to-run noise.

## 5. Five-dimension scores

From the pooled 198-run chart (see
[`../out-glm54/REPORT.md`](../out-glm54/REPORT.md#5-five-dimension-comparison)
for all seven models):

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| GLM 5.4 (max) | 99.4 | 94.4 | 91.7 | 26.7 | 44.4 |
| **GLM 5.4 (low)** | **98.6** | **72.2** | **50.0** | **90.0** | **100.0** |

Low raw counts: correctness 577/585; requirements 13/18; integration 6/12;
natural finishes 18/18; clean delivery 18/18. Efficiency is
`50 × (1 − 6/30) + 50 × (18/18) = 90.0`.

## 6. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 670,859 | 583,416 | 81,605 | 22,475 | 2,022 (9.0%) | 135 |

Fresh input is `670,859 − 583,416 − 81,605 = 5,838` tokens. Cost:
`5,838 × $1.40/M + 583,416 × $0.26/M + 81,605 × $1.75/M + 22,475 × $4.40/M`
= **$0.4016**. Cache reads are 86.97% of input.

The separate smoke run (`out-glm54-low-smoke/`, t1 r1) passed 19/19 hidden tests
in 3 calls and 4.81 s for $0.008958. It is excluded from every session metric.

## 7. Caveats

- One 18-run session versus 36 runs (two sessions) for each historical model and
  18 for Ergo; rankings one or two runs apart are not meaningful.
- Different dates: historical models 2026-11-13/14, Ergo 2026-12-03, GLM 5.4
  2026-12-12.
- GLM 5.4 uses Global CRIS; GLM 5.3 was measured on US CRIS at different prices.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs in one repository.
