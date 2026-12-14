# GPT-6.3 Astra (max effort) — 18-Run Bedrock Measurement

**Date:** 2026-12-14 (local time, UTC+1)
**Model:** `global.openai.gpt-6.3-astra` (Global CRIS, `bedrock-runtime` us-west-2), harness label `gpt-6.3-astra-max`
**Harness:** OpenAI **Responses API** through the local SigV4 proxy (`ResponsesAdapter`),
`reasoning: {"effort": "max"}`, `max_output_tokens=16384` (reasoning included),
`store: false`, 30-call ceiling, 20-minute wall clock per run, 6 jobs × 3
repetitions on three parallel lanes. Session window: 11:43:16–12:42:56 local
(2026-12-14 10:43:16Z–11:42:56Z); first/last completion 10:48:08Z–11:42:56Z.
It was the last of the three sessions and started after the medium session had
finished.

Pre-registered protocol (shared by the three sessions):
[`../out-gpt63/PROTOCOL.md`](../out-gpt63/PROTOCOL.md) (no deviation). Companion
sessions: medium effort, the headline measurement,
[`../out-gpt63/REPORT.md`](../out-gpt63/REPORT.md), and low effort
[`../out-gpt63-low/REPORT.md`](../out-gpt63-low/REPORT.md). The separate t1
smoke run in `out-gpt63-max-smoke/` is excluded from every metric. The
Responses API is used because Bedrock's Chat Completions surface refuses
function tools for this model (raw probe log:
[`../out-gpt63/probes.jsonl`](../out-gpt63/probes.jsonl)).

## 1. Headline result

| Runs | Passed | Pass rate | Solved every rep | Solved at least once | Median calls | Median wall | Matrix cost | Cost/pass |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 18 | **18** | **100%** | 6/6 | 6/6 | 18.0 | 491.9 s | **$28.1786** | **$1.5655** |

There were **0 API errors, 0 malformed tool calls, 0 no-tool turns and 0
incomplete responses** (all 320 responses have `status: completed`; none hit the
16,384-token output cap). All 18 runs stopped with `finish`; none reached the
30-call ceiling (maximum 26 calls) or the 20-minute wall clock (longest run
1,092.83 s, `gpt-6.3-astra-max__t2-privacy__r3`). No run was rejected by the
grader. 320 model calls, 525 tool calls, 9,730.9 s total run wall time.

Raw evidence: [`results.jsonl`](results.jsonl) · [`spend.jsonl`](spend.jsonl) ·
[`results.json`](results.json) · [`results.md`](results.md) ·
[`events.jsonl`](events.jsonl) · [`console.log`](console.log) · [`runs/`](runs/).
Costs are Bedrock-reported tokens × AWS Global CRIS Standard list prices, not an
AWS bill.

## 2. Per-run results

| Job | Rep | Pass | Stop | Calls | Wall | Cost | Hidden passed / executed | Visible test runs |
|---|---:|:---:|---|---:|---:|---:|---:|---:|
| t1-eligibility | 1 | ✅ | finish | 22 | 409.36 s | $1.102580 | 19/19 | 4 |
| t1-eligibility | 2 | ✅ | finish | 19 | 292.29 s | $0.724442 | 19/19 | 3 |
| t1-eligibility | 3 | ✅ | finish | 26 | 550.28 s | $1.479156 | 19/19 | 6 |
| t2-privacy | 1 | ✅ | finish | 15 | 650.42 s | $2.041493 | 33/33 | 3 |
| t2-privacy | 2 | ✅ | finish | 18 | 993.75 s | $2.987506 | 33/33 | 3 |
| t2-privacy | 3 | ✅ | finish | 19 | 1092.83 s | $3.166854 | 33/33 | 3 |
| t3-audit | 1 | ✅ | finish | 16 | 372.40 s | $1.085744 | 57/57 | 3 |
| t3-audit | 2 | ✅ | finish | 12 | 309.98 s | $0.946214 | 57/57 | 2 |
| t3-audit | 3 | ✅ | finish | 13 | 336.85 s | $0.967503 | 57/57 | 3 |
| t4-scheduling | 1 | ✅ | finish | 18 | 482.75 s | $1.408773 | 26/26 | 5 |
| t4-scheduling | 2 | ✅ | finish | 13 | 411.78 s | $1.285906 | 26/26 | 3 |
| t4-scheduling | 3 | ✅ | finish | 15 | 501.05 s | $1.597416 | 26/26 | 3 |
| t5-safety | 1 | ✅ | finish | 13 | 424.81 s | $1.225812 | 15/15 | 3 |
| t5-safety | 2 | ✅ | finish | 14 | 408.69 s | $1.091410 | 15/15 | 3 |
| t5-safety | 3 | ✅ | finish | 21 | 592.89 s | $1.630525 | 15/15 | 3 |
| t6-governance | 1 | ✅ | finish | 23 | 724.63 s | $2.086411 | 45/45 | 4 |
| t6-governance | 2 | ✅ | finish | 23 | 671.72 s | $2.005144 | 45/45 | 4 |
| t6-governance | 3 | ✅ | finish | 20 | 504.44 s | $1.345661 | 45/45 | 5 |

### Per job

| Job | Pass | Hidden passed / executed | Median calls | Median wall | Cost |
|---|---:|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 57/57 | 22 | 409.4 s | $3.306178 |
| t2-privacy | 3/3 | 99/99 | 18 | 993.8 s | $8.195854 |
| t3-audit | 3/3 | 171/171 | 13 | 336.9 s | $2.999461 |
| t4-scheduling | 3/3 | 78/78 | 15 | 482.8 s | $4.292095 |
| t5-safety | 3/3 | 45/45 | 14 | 424.8 s | $3.947748 |
| t6-governance | 3/3 | 135/135 | 23 | 671.7 s | $5.437216 |
| **Total** | **18/18** | **585/585** | **18.0** | **491.9 s** | **$28.178552** |

Runs the protocol singles out: the fastest passing run is
`gpt-6.3-astra-max__t1-eligibility__r2` (19 calls, 292.29 s); the run with the
most model calls is `gpt-6.3-astra-max__t1-eligibility__r3` (26 calls,
550.28 s, unique, so no tie was broken). There is no failing run.

## 3. Failure evidence

None. Every run passed its hidden suite and the full suite with zero failures,
errors or skips, and the grader rejected no run for unauthorized file changes
(`grade.hidden` and `grade.suite` in [`results.jsonl`](results.jsonl)).

## 4. Visible-test behaviour and what the extra calls did

From the transcripts (every `run_tests` tool call and its result), max effort
ran the visible tests **2–6 times per run (63 test runs in total, mean 3.5)**:
twice in 1 run, three times in 11, four times in 3, five in 2 and six in 1.
The first test run of every run came **before any edit** and was green (the
starter suite passes); every run's last test run was green, and no run edited a
file after its last test run. Low and medium ran the tests exactly once, after
their edits.

Seven of the 63 test runs were red (`exit code 1`), one each in seven different
runs, always after that run's green baseline and always in tests the model had
added (none of these names exists in the starter's `tests/`); each was fixed
before the next green run. Three of the seven recorded outputs have no pytest
count line: t6-governance r1's output is cut by the transcript's 3,000-character
cap per tool result, and in t4-scheduling r1 and t6-governance r3 the model
added its own `-q` to the harness's `-q`, so pytest ran at `-qq`, which omits
it. The `exit code` prefix is authoritative; the failing tests below are read
from the `F` markers and failure headers:

| Run | Call | Failing visible test |
|---|---:|---|
| t1-eligibility r1 | 12 | `test_malformed_consent_names_the_field_even_with_a_valid_entry` (1 failed, 15 passed) |
| t1-eligibility r2 | 12 | `test_malformed_consent_names_the_field_even_after_a_valid_entry[consent2-version]` (1 failed, 10 passed) |
| t1-eligibility r3 | 23 | `test_invalid_consent_raises_even_with_another_valid_record` (1 failed, 17 passed) |
| t4-scheduling r1 | 13 | `test_booking_decrements_rather_than_adds_to_a_counter` |
| t6-governance r1 | 12 | 3 failures: `test_execution_rechecks_approved_request_before_calling_executor[changes0-SELF_REVIEW]` and two `test_missing_policy_fields_fail_atomically[purpose-METADATA_REQUIRED-…]` parameters |
| t6-governance r2 | 7 | `test_execute_rechecks_separation_of_duties_before_calling_executor` (1 failed, 24 passed) |
| t6-governance r3 | 10 | `test_self_review_cannot_be_approved_or_executed[approved-execute]` |

Tool calls by setting (from the transcripts):

| Setting | `read_file` | `edit_file` | `write_file` | `run_tests` | `list_files` | `finish` | Lines added in `diff.patch` (under `tests/`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| low | 49 | 42 | 2 | 18 | 18 | 18 | 822 (608) |
| medium | 86 | 70 | 2 | 18 | 18 | 18 | 1,403 (1,090) |
| max | 249 | 177 | 0 | 63 | 18 | 18 | 2,245 (1,813) |

Max spent its extra calls reading more (2.9× medium's reads), editing in smaller
steps (177 edit/write calls, 9.8 per run, vs 72 and 4.0 per run at medium),
writing more tests (1.7× medium's added test lines) and re-running the suite
between steps. None of it changed the outcome: all three
settings passed 18/18 with 585/585 hidden tests.

## 5. Max vs medium vs low, per job

| Job | Pass low / medium / max | Median calls low / medium / max | Median wall low / medium / max | Cost low / medium / max |
|---|---:|---:|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 6 / 10 / 22 | 56.0 s / 66.8 s / 409.4 s | $0.155366 / $0.243291 / $3.306178 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 7 / 11 / 18 | 64.2 s / 108.2 s / 993.8 s | $0.274545 / $0.587052 / $8.195854 |
| t3-audit | 3/3 · 3/3 · 3/3 | 7 / 7 / 13 | 55.0 s / 59.6 s / 336.9 s | $0.302242 / $0.329622 / $2.999461 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 7 / 7 / 15 | 67.9 s / 59.7 s / 482.8 s | $0.343312 / $0.430092 / $4.292095 |
| t5-safety | 3/3 · 3/3 · 3/3 | 5 / 6 / 14 | 39.1 s / 38.9 s / 424.8 s | $0.241102 / $0.268088 / $3.947748 |
| t6-governance | 3/3 · 3/3 · 3/3 | 5 / 8 / 23 | 34.8 s / 58.3 s / 671.7 s | $0.167047 / $0.451738 / $5.437216 |
| **Total** | **18/18 · 18/18 · 18/18** | **7.0 / 7.5 / 18.0** | **53.9 s / 59.5 s / 491.9 s** | **$1.4836 / $2.3099 / $28.1786** |

Relative to medium, max costs **12.2×** ($28.1786 vs $2.3099), takes **8.27×**
the median wall time (8.24× the total run wall time), makes 2.4× the median
calls and produces 23.8× the output tokens, for the same 18/18. Each setting is
one 18-run session.

## 6. Five-dimension scores

From the pooled 252-run chart (see
[`../out-gpt63/REPORT.md`](../out-gpt63/REPORT.md#6-five-dimension-scores)):

| Model | Correctness | Requirements | Integration | Efficiency | Discipline |
|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra (low) | 100.0 | 100.0 | 100.0 | 88.3 | 100.0 |
| GPT-6.3 Astra (medium) | 100.0 | 100.0 | 100.0 | 87.5 | 100.0 |
| **GPT-6.3 Astra (max)** | **100.0** | **100.0** | **100.0** | **70.0** | **100.0** |

Max raw counts: correctness 585/585; requirements 18/18; integration 12/12;
natural finishes 18/18; clean delivery 18/18. Efficiency is
`50 × (1 − 18/30) + 50 × (18/18) = 70.0`: only the median call count separates
max from the other two settings.

## 7. Tokens and cost

| Input | Cache read | Cache write | Output | Reasoning in output | Model calls |
|---:|---:|---:|---:|---:|---:|
| 3,890,697 | 3,547,429 | 311,758 | 584,748 | 531,774 (90.9%) | 320 |

Fresh input is `3,890,697 − 3,547,429 − 311,758 = 31,510` tokens. Cost:
`31,510 × $8.00/M + 3,547,429 × $0.40/M + 311,758 × $10.00/M + 584,748 × $40.00/M`
= $0.2521 + $1.4190 + $3.1176 + $23.3899 = **$28.1786**; output is 83.0% of the
cost. Cache reads are 91.18% of input (implicit caching; the adapter sets no
cache field). Priced without caching, the same tokens would cost $54.5155. The
token totals in `results.jsonl` equal the per-call sums in `spend.jsonl`.

The largest input of any call was **27,745 tokens**
(`gpt-6.3-astra-max__t2-privacy__r2`), far below the 272K-token long-context
threshold; the largest output of any call was 10,671 tokens, below the
16,384-token cap.

The separate smoke run (`out-gpt63-max-smoke/`, t1 r1) passed 19/19 hidden tests
in 19 calls and 325.49 s for $0.795182. It is excluded from every session
metric.

## 8. Caveats

- One 18-run session versus 36 runs (two sessions) for each historical model and
  18 for Ergo and each GLM 5.4 setting; 18/18 does not rule out failures at a
  lower rate.
- Different dates and routes: historical models 2026-11-13/14, Ergo 2026-12-03,
  GLM 5.4 2026-12-12, GPT-6.3 Astra 2026-12-14 (Global CRIS).
- Different API surface: Responses for GPT-6.3 Astra, Chat Completions for Kimi,
  GLM and Ergo, Converse for the Claudes.
- History parity: the 531,774 reasoning tokens were metered but never replayed
  into later requests, as for every model here. OpenAI's
  [reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
  says: "When doing function calling with a reasoning model in the Responses
  API, pass back the reasoning items returned with the function calls along with
  the tool outputs." The harness does not; replaying them could change max's
  call count and cost, which this benchmark does not measure.
- Output budget: the same guide says "OpenAI recommends reserving at least
  25,000 tokens for reasoning and outputs when you start experimenting"; the
  benchmark keeps its shared 16,384-token cap. No call reached it (largest
  output 10,671 tokens; 0 incomplete responses in all 54 Astra runs).
- Caching asymmetry: Astra's implicit caching read most input from cache, while
  the Claude runs used none.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.
- One benchmark: six synthetic, single-author Python jobs in one repository.
