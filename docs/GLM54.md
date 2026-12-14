# GLM 5.4 integration

**Status:** measured — two isolated 18-run sessions on 2026-12-12, one at
`reasoning_effort="max"` ([`out-glm54/REPORT.md`](../out-glm54/REPORT.md)) and
one at `reasoning_effort="low"` ([`out-glm54-low/REPORT.md`](../out-glm54-low/REPORT.md)),
run under a protocol written before the first run
([`out-glm54/PROTOCOL.md`](../out-glm54/PROTOCOL.md)). Historical matrices and
reports are unchanged.

## Measured results (2026-12-12)

| Setting | Label | Passed | Stops | Median calls | Median wall | Cost | Cost/pass | Hidden passed / executed |
|---|---|---:|---|---:|---:|---:|---:|---:|
| max effort | `glm-5.4` | **14/18** | 9 `finish`, 9 `max_calls` | 29.0 | 347.7 s | $4.0623 | $0.2902 | 526/529 |
| low effort | `glm-5.4-low` | **12/18** | 18 `finish` | 6.0 | 16.6 s | $0.4016 | $0.0335 | 577/585 |

Both sessions: 0 API errors, 0 malformed tool calls. Reasoning tokens were 81.6%
of output at max and 9.0% at low. The max session ran 00:34:57–01:12:00 local
time (UTC+1), the low session 01:12:20–01:14:15. Smoke runs (`out-glm54-smoke/`,
`out-glm54-low-smoke/`) passed and are excluded from every metric.

| Job | Pass max | Pass low | Median calls max / low | Cost max / low |
|---|---:|---:|---:|---:|
| t1-eligibility | 3/3 | 3/3 | 9 / 4 | $0.199555 / $0.033447 |
| t2-privacy | 3/3 | 3/3 | 27 / 9 | $0.974131 / $0.125034 |
| t3-audit | 3/3 | 0/3 | 28 / 8 | $0.466814 / $0.069271 |
| t4-scheduling | 1/3 | 0/3 | 30 / 13 | $1.059772 / $0.118752 |
| t5-safety | 1/3 | 3/3 | 30 / 4 | $0.862052 / $0.028108 |
| t6-governance | 3/3 | 3/3 | 14 / 5 | $0.499932 / $0.026949 |

**Failure evidence.** At max effort, three of the four failures are grader
rejections for files left outside the allowed paths before any test ran
(t4-scheduling r3: `manual_check.py`; t5-safety r1: `scratch_probe.py`,
`scratch_tmp.txt`; t5-safety r3: `scratch_probe.py`, `tests/_scratch_probe.py`),
the same failure class as GLM 5.3. The fourth, t4-scheduling r2, hit the 30-call
ceiling and failed 3 of 26 hidden tests (the pinned `INELIGIBLE:` format and two
`test_booking_requires_an_actual_dict_for_capacity` parameters). At low effort,
every run finished and none was rejected; all three t3-audit runs fail
`test_from_records_materialization_failure_is_an_invalid_chain` (56/57), and all
three t4-scheduling runs fail `test_ineligibility_is_ordered_and_does_not_start_planning`
(r2 also fails the two capacity parameters, 23/26).

**Effort comparison.** Max effort solves the integration jobs t3/t4 more often
(4/6 vs 0/6); low effort is about 10× cheaper, about 21× faster by median wall
time, delivers cleanly in every run and passes t5-safety 3/3 where max passed
1/3. Five-dimension scores (pooled 198-run chart): max 99.4 / 94.4 / 91.7 / 26.7
/ 44.4, low 98.6 / 72.2 / 50.0 / 90.0 / 100.0 (correctness / requirements /
integration / efficiency / discipline).

**Caveats.** One 18-run session per setting versus 36 runs for each historical
model; different dates (historical 2026-11-13/14, Ergo 2026-12-03); GLM 5.4 uses
Global CRIS while GLM 5.3 used US CRIS; costs are Bedrock-reported tokens × list
price, not an AWS bill; one benchmark of six synthetic jobs.

## Verified AWS configuration

Checked against the
[GLM 5.4 Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html)
and [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/amazon-bedrock-glm-5-4/)
on 2026-12-04.

| Setting | Value |
|---|---|
| Harness labels | `glm-5.4` (max effort), `glm-5.4-low` (low effort) |
| Display names | GLM 5.4 (max), GLM 5.4 (low) |
| Bedrock Global inference ID | `global.zai.glm-5.4` |
| Alternate US inference ID | `us.zai.glm-5.4` (not configured) |
| API | OpenAI-compatible Chat Completions through the local SigV4 proxy |
| Client-side tools | Supported; the benchmark uses the same six tool schemas |
| Reasoning | `glm-5.4`: `reasoning_effort="max"`, explicitly preserving AWS's default; `glm-5.4-low`: `reasoning_effort="low"` |
| Completion budget | `max_tokens=16384`, preserving the shared benchmark limit |
| Context / model maximum output | 1M / 128K tokens; the benchmark keeps its lower shared cap |
| Prompt caching | Implicit and explicit caching supported |
| Access | Limited to eligible enterprise customers; contact the AWS account team |
| Weight badge | `unverified`; AWS does not explicitly identify GLM 5.4 as open-weight |

Global CRIS Standard on-demand prices per 1M tokens:

| Input | Output | Cache read | Cache write (30-minute TTL) |
|---:|---:|---:|---:|
| $1.40 | $4.40 | $0.26 | $1.75 |

US CRIS costs $1.54 input / $4.84 output / $0.286 cache read / $1.925 cache
write. The harness uses Global CRIS because it is the lower-priced published
route. This differs from GLM 5.3's recorded US route and must be disclosed when
comparing cost or data routing. If switching routes, change both
`harness/run_matrix.py:MODELS` and `harness/meter.py:PRICES`.

## Fairness, license, and metering notes

- Prompt, tasks, tests, six tools, 30-call ceiling, 20-minute wall clock, and
  16,384-token completion cap are unchanged.
- Reasoning is always active for GLM 5.4. The `glm-5.4` label pins `max` (AWS's
  default); `glm-5.4-low` is the same model ID and route at `low`, measured as a
  separate session and reported as a separate model in every table and chart.
- GLM 5.4 uses the existing `max_tokens` request field, not Ergo's
  `max_completion_tokens` variant.
- The meter separately prices fresh input, cache reads, cache writes, and output;
  cached tokens are not charged again as fresh input.
- AWS's model card says the GLM 5.4 license is pending on Hugging Face and the
  GLM 5.3 license applies meanwhile. It does not explicitly call GLM 5.4
  open-weight, so dashboard and summary metadata use `open_weights: null` and the
  label `weights unverified`, not `open weights` or `proprietary`.
- Confirm model eligibility in Bedrock and smoke-test the local SigV4 proxy.
  Inference-profile visibility and code support do not prove runtime access.

## 1. Smoke runs (one paid run per effort)

Run from the repository root after completing [USERGUIDE.md](USERGUIDE.md):

```bash
P117_OUT=out-glm54-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models glm-5.4 --tasks t1 --reps 1
P117_OUT=out-glm54-low-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models glm-5.4-low --tasks t1 --reps 1
python3 harness/dashboard.py --out out-glm54-smoke --port 8788
```

Inspect the transcript, tools, grading result, usage, and ledger before a matrix.
A code-only/offline check is not a substitute for this smoke gate.

## 2. Isolated 18-run GLM 5.4 sessions

These preserve every historical output directory. Run them one after the other,
never at the same time (they share the account's GLM 5.4 quota):

```bash
P117_OUT=out-glm54 /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models glm-5.4 --reps 3
P117_OUT=out-glm54 P117_SMOKE_OUT=out-glm54-smoke \
  /tmp/p117/venv/bin/python harness/summarize.py

P117_OUT=out-glm54-low /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models glm-5.4-low --reps 3
P117_OUT=out-glm54-low P117_SMOKE_OUT=out-glm54-low-smoke \
  /tmp/p117/venv/bin/python harness/summarize.py

python3 harness/dashboard.py --out out-glm54 --port 8788
```

Each isolated dashboard and summary contains only its own label. Rerunning a
command skips completed run IDs.

## 3. Five-dimension comparison

Add both isolated sessions to the three existing measured matrices with `--extra`:

```bash
python3 harness/radar_chart.py --extra out-ergo/results.jsonl \
  --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl

uv run --python 3.11 --with numpy --with matplotlib \
  python harness/radar_chart_mpl.py --extra out-ergo/results.jsonl \
  --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl
```

The generators omit unmeasured models. Each model/session must be a complete
18-run block (6 jobs × 3 reps). The pooled analysis published with GLM 5.4 had
**198 runs**: 36 per original model, 18 Ergo, 18 GLM 5.4 (max) and 18 GLM 5.4
(low). Rates use each model's actual denominators, so GLM 5.4's scores are
unchanged in the current 252-run chart, which adds the three GPT-6.3 Astra
sessions ([GPT63.md](GPT63.md) §3 has the current command); different sample
sizes must still be stated when comparing.

## 4. Seven-column dashboard from recorded sessions (offline)

The dashboard screenshot published with GLM 5.4 showed the tracked merged
dataset [`out-with-glm54/`](../out-with-glm54/REPORT.md) (the current
[screenshot](assets/dashboard.png) shows its ten-column successor
[`out-with-gpt63/`](../out-with-gpt63/REPORT.md)): the 90-run
`out-with-ergo/` dataset plus both GLM 5.4 sessions, 126 runs, built without any
model call. Its ledgers are byte-for-byte concatenations of the sources, its run
directories unchanged copies, and its `expected.json` the regenerated
seven-column plan; the verification is in its report.

```bash
python3 harness/dashboard.py --out out-with-glm54 --port 8788
P117_OUT=out-with-glm54 /tmp/p117/venv/bin/python harness/summarize.py
```

It shows 126 runs (97 passed, $50.09 ledger spend at list price). The dashboard
uses only the live historical session; the five-dimension chart pools both
historical sessions (198 runs).

## 5. Publishing subsequent results

After real runs, update the README tables, five-dimension tables and localized
chart assets, capture a new dashboard screenshot, and document failure and cost
evidence from the raw transcripts. Keep all historical reports unchanged and
report the number of sessions per model. Never publish scores from incomplete
or smoke-run data.
