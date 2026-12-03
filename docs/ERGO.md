# Amazon Ergo-1.0 integration

**Status:** measured on 2026-12-03 — **15/18 passed at $4.2945**. Read the
[full measured report](../out-ergo/REPORT.md). The existing `out/` and
`out-live/` matrices remain the historical four-model measurements; the isolated
`out-ergo/` session, combined `out-with-ergo/` dashboard dataset, and localized
five-dimension assets are now published.

## Verified AWS configuration

Checked against the
[Amazon Ergo-1.0 Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
and [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/)
on 2026-12-03.

| Setting | Value |
|---|---|
| Harness label | `amazon-ergo` |
| Display name | Amazon Ergo-1.0 |
| Open weights | Yes |
| Bedrock Global inference ID | `global.amazon.ergo-1.0` |
| Alternate US inference ID | `us.amazon.ergo-1.0` (not configured) |
| API | OpenAI-compatible Chat Completions through the local SigV4 proxy |
| Client-side tools | Supported; the benchmark uses the same six tool schemas as other models |
| Reasoning | `reasoning_effort="medium"`, fixed for reproducibility |
| Completion budget | `max_completion_tokens=16384`, preserving the shared benchmark limit |
| Context / model maximum output | 1M / 131,072 tokens; the benchmark deliberately keeps its lower shared cap |

Global CRIS Standard on-demand prices per 1M tokens:

| Input | Output | Cache read | Cache write (30-minute TTL) |
|---:|---:|---:|---:|
| $1.00 | $3.00 | $0.03 | $1.25 |

US CRIS costs $1.10 input / $3.30 output / $0.033 cache read / $1.375 cache
write. The harness uses Global CRIS because it is the lower-priced published
route. If switching routes, change both `harness/run_matrix.py:MODELS` and
`harness/meter.py:PRICES`, and document the substitution. Standard, Flex, and
Batch tiers have the same published rate, but this harness uses Standard
on-demand inference.

## Fairness and metering notes

- Prompt, tasks, visible/hidden tests, six tools, 30-call ceiling, 20-minute wall
  clock, and 16,384-token completion cap are unchanged.
- Only wire-format parameters differ: Ergo uses `max_completion_tokens` and an
  explicit medium reasoning effort. Existing Kimi/GLM requests still use
  `max_tokens` with provider-default reasoning behavior.
- Ergo supports implicit and explicit prompt caching. The meter prices fresh
  input, cache reads, cache writes, and output separately; cached tokens are not
  charged again as fresh input.
- Enable `global.amazon.ergo-1.0` in Bedrock and smoke-test the local SigV4 proxy
  before a matrix run. Code generation support in the harness does not prove
  model access or proxy compatibility.

## 1. Smoke run (one paid run)

Run from the repository root after completing the normal setup in
[USERGUIDE.md](USERGUIDE.md):

```bash
P117_OUT=out-ergo-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models amazon-ergo --tasks t1 --reps 1
python3 harness/dashboard.py --out out-ergo-smoke --port 8788
```

Inspect the transcript, tool calls, grading result, token usage, and ledger before
continuing. A code-only/offline check is not a substitute for this smoke gate.

## 2. Isolated 18-run Ergo session

This preserves both historical output directories:

```bash
P117_OUT=out-ergo /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models amazon-ergo --reps 3
python3 harness/dashboard.py --out out-ergo --port 8788
P117_OUT=out-ergo P117_SMOKE_OUT=out-ergo-smoke /tmp/p117/venv/bin/python harness/summarize.py
```

The dashboard and summary contain only Ergo in this isolated workflow. The runner
is resumable; rerunning the same command skips completed Ergo run IDs.

## 3. Five-dimension comparison

Add the isolated session to the two historical matrices with `--extra`:

```bash
# SVG + machine-readable JSON (stdlib only)
python3 harness/radar_chart.py --extra out-ergo/results.jsonl

# Localized high-resolution PNG charts
uv run --python 3.11 --with numpy --with matplotlib \
  python harness/radar_chart_mpl.py --extra out-ergo/results.jsonl
```

The generators omit unmeasured models. When Ergo rows are present, every input
session containing Ergo must be a complete 18-run block (6 jobs × 3 reps).
Requirements, integration, efficiency, and discipline use each model's actual
run denominators: 18 for one Ergo session versus 36 for the existing pooled
models. Correctness continues to use executed hidden tests. This permits a
normalized comparison without inventing a second Ergo session, but the different
sample sizes must be stated when interpreting the result.

These commands overwrite the published chart assets. Run them only after the
Ergo matrix is complete and its raw results have been reviewed.

## 4. Combined five-column live dashboard

To preserve `out-live/` while combining its 72 historical runs with 18 new Ergo
runs, copy it once to a new directory, then invoke the runner with **all five
models**. Completed historical run IDs are skipped; specifying all five is
necessary so the new manifest retains the full 90-run plan.

```bash
test ! -e out-with-ergo && cp -R out-live out-with-ergo
P117_OUT=out-with-ergo /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models kimi-k3.1-pro,glm-5.3,amazon-ergo,claude-opus-5.5,claude-fable-5-2 \
  --reps 3
python3 harness/dashboard.py --out out-with-ergo --port 8788
P117_OUT=out-with-ergo /tmp/p117/venv/bin/python harness/summarize.py
```

The copied spend ledger also preserves the historical spend against the shared
$90 hard stop. Use the isolated workflow instead if Ergo needs a fresh budget.

For five-dimension charts, use the combined directory **instead of** the original
live input—not as an extra input, which would duplicate the historical models:

```bash
python3 harness/radar_chart.py --live out-with-ergo/results.jsonl
uv run --python 3.11 --with numpy --with matplotlib \
  python harness/radar_chart_mpl.py --live out-with-ergo/results.jsonl
```

## 5. Publishing subsequent results

The initial 18-run measurement and five-dimension assets are published in
[`out-ergo/REPORT.md`](../out-ergo/REPORT.md). After additional runs, update the
README result tables, five-dimension tables and localized chart assets, and add
failure/cost analysis based on the new raw transcripts and grading tails. Keep
the original four-model report unchanged as historical evidence. Report the
number of sessions per model alongside pooled scores, and do not rank models on
incomplete or smoke-run data.
