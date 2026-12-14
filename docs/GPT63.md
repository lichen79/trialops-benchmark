# GPT-6.3 Astra integration

**Status:** measured — three isolated 18-run sessions on 2026-12-14 at
`reasoning.effort` `low` ([`out-gpt63-low/REPORT.md`](../out-gpt63-low/REPORT.md)),
`medium`, Bedrock's default and the headline measurement
([`out-gpt63/REPORT.md`](../out-gpt63/REPORT.md)), and `max`
([`out-gpt63-max/REPORT.md`](../out-gpt63-max/REPORT.md)), run one after the
other under a protocol written before the first run
([`out-gpt63/PROTOCOL.md`](../out-gpt63/PROTOCOL.md), no deviation). Historical
matrices and reports are unchanged.

## Measured results (2026-12-14)

| Setting | Label | Passed | Stops | Median calls | Median wall | Cost | Cost/pass | Hidden passed / executed | Reasoning share of output |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| low effort | `gpt-6.3-astra-low` | **18/18** | 18 `finish` | 7.0 | 53.9 s | $1.4836 | $0.0824 | 585/585 | 0.0% |
| **medium effort (default)** | `gpt-6.3-astra` | **18/18** | 18 `finish` | 7.5 | 59.5 s | $2.3099 | $0.1283 | 585/585 | 3.1% |
| max effort | `gpt-6.3-astra-max` | **18/18** | 18 `finish` | 18.0 | 491.9 s | $28.1786 | $1.5655 | 585/585 | 90.9% |

All 54 runs: 0 API errors, 0 malformed tool calls, 0 no-tool turns, 0 incomplete
responses (every one of the 582 responses has `status: completed`), no grader
rejection. Session windows (local time, UTC+1): low 11:30:32–11:35:57, medium
11:36:11–11:43:04, max 11:43:16–12:42:56. The largest input of any call was
6,083 / 8,401 / 27,745 tokens (low / medium / max), far below the 272K-token
long-context threshold, so every call was priced at the short-context rate.
Smoke runs (`out-gpt63-low-smoke/`, `out-gpt63-smoke/`, `out-gpt63-max-smoke/`,
t1 r1 each) all passed 19/19 and are excluded from every metric. Total spend at
list price, including the smoke runs ($0.9891) and the pre-protocol probes
($0.0405): **$33.00**.

| Job | Pass low / medium / max | Median calls low / medium / max | Cost low / medium / max |
|---|---:|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 6 / 10 / 22 | $0.155366 / $0.243291 / $3.306178 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 7 / 11 / 18 | $0.274545 / $0.587052 / $8.195854 |
| t3-audit | 3/3 · 3/3 · 3/3 | 7 / 7 / 13 | $0.302242 / $0.329622 / $2.999461 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 7 / 7 / 15 | $0.343312 / $0.430092 / $4.292095 |
| t5-safety | 3/3 · 3/3 · 3/3 | 5 / 6 / 14 | $0.241102 / $0.268088 / $3.947748 |
| t6-governance | 3/3 · 3/3 · 3/3 | 5 / 8 / 23 | $0.167047 / $0.451738 / $5.437216 |

**Failure and behaviour evidence.** There is no failing run at any setting: every
hidden suite and full suite passed with zero failures, errors or skips. From the
transcripts, low and medium ran the visible tests exactly once per run, after
all their edits, green every time, then called `finish`. Max ran them 2–6 times
per run (63 in total, mean 3.5): the first run came before any edit and was
green (the starter suite passes), 7 of the 63 test runs were red (one each in
seven runs, always in tests the model had added), and every run's last test run
was green with no edit after it.

**Effort comparison.** All three settings pass 18/18, so effort changes cost and
time, not the outcome. Relative to medium, low costs 0.64× at 0.91× the median
wall time and reported no reasoning tokens at all; max costs 12.2× at 8.27× the
median wall time, 2.4× the median calls and 23.8× the output tokens. Max spent
its extra calls reading (249 `read_file` calls vs medium's 86), editing in
smaller steps (177 edit/write calls, 9.8 per run, vs 72 and 4.0 per run at
medium), adding more tests (1,813 added lines
under `tests/` vs 1,090) and re-running the suite between steps (63 `run_tests`
calls vs 18).

**Five-dimension scores** (pooled 252-run chart; correctness / requirements /
integration / efficiency / discipline): low 100.0 / 100.0 / 100.0 / 88.3 /
100.0, medium 100.0 / 100.0 / 100.0 / 87.5 / 100.0, max 100.0 / 100.0 / 100.0 /
70.0 / 100.0. Raw counts at every setting: 585/585 hidden tests, 18/18
requirement runs, 12/12 integration runs, 18/18 natural finishes, 18/18 clean
deliveries; only the median call count (7, 7.5, 18) separates them. Claude Fable
5.2 scores 100.0 / 100.0 / 100.0 / 91.7 / 100.0 over 36 runs.

**Caveats.** One 18-run session per setting versus 36 runs for each historical
model; different dates (historical 2026-11-13/14, Ergo 2026-12-03, GLM 5.4
2026-12-12) and routes; a different API surface (Responses here, Chat
Completions for Kimi, GLM and Ergo, Converse for the Claudes); reasoning is never
replayed for any model, a known handicap against OpenAI's recommendation; the
Claude runs used no prompt caching, while Astra's implicit caching read 82.48%
of medium's input from cache: priced without caching, medium's tokens would cost
$6.3287 ($0.3516 per pass) instead of $2.3099. Costs are Bedrock-reported tokens
× list price, not an AWS bill; one benchmark of six synthetic jobs.

## Verified AWS configuration

Checked on 2026-12-14 against the
[GPT-6.3 Astra Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-3-astra.html),
the [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/openai-gpt-6-3-astra-on-amazon-bedrock/)
(generally available 11 December 2026), the
[OpenAI model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
and the [OpenAI reasoning guide](https://developers.openai.com/api/docs/guides/reasoning),
and by the pre-protocol probes (raw probe log:
[`out-gpt63/probes.jsonl`](../out-gpt63/probes.jsonl)).

| Setting | Value |
|---|---|
| Harness labels | `gpt-6.3-astra-low` (low), `gpt-6.3-astra` (medium), `gpt-6.3-astra-max` (max) |
| Display names | GPT-6.3 Astra (low), GPT-6.3 Astra (medium), GPT-6.3 Astra (max) |
| Bedrock Global inference ID | `global.openai.gpt-6.3-astra` (`bedrock-runtime`, us-west-2) |
| Geo (US) inference ID | `us.openai.gpt-6.3-astra` (not configured here) |
| Routing | Cross-Region inference only on `bedrock-runtime`; Standard tier only |
| API | OpenAI **Responses API** (`/v1/responses`) through the local SigV4 proxy, `harness/agent.py:ResponsesAdapter` |
| Why not Chat Completions | The probes got HTTP 400 for every Chat Completions request with tools: `max_tokens` is `unsupported_parameter`, and with `max_completion_tokens`, with or without `reasoning_effort`, "Function tools with reasoning_effort are not supported for global.openai.gpt-6.3-astra in /v1/chat/completions. To use function tools, use /v1/responses." |
| Reasoning efforts | `low`, `medium`, `high`, `xhigh`, `max` (OpenAI model page); measured: `low`, `medium`, `max` |
| Observed default | `medium`: a Responses request without `reasoning` came back with `"effort": "medium"`; `gpt-6.3-astra` pins it explicitly |
| Completion budget | `max_output_tokens=16384` (reasoning included), the shared benchmark cap; OpenAI's reasoning guide recommends reserving at least 25,000 tokens when starting out, but no call reached 16,384 (largest output 10,671; 0 incomplete responses) |
| Context / model maximum output | 1,050,000 / 130,000 tokens; the benchmark keeps its lower shared cap |
| Prompt caching | Implicit caching observed; usage reports `input_tokens_details.cached_tokens` and `cache_write_tokens`; cache writes are metered at $10.00/M (30-minute TTL). The adapter sets no caching field |
| Access / quota | Tokens-per-minute quota with 10× output burndown; this account: 2,000,000 TPM, global and cross-Region |
| Weight badge | `proprietary` |

Global CRIS Standard on-demand prices per 1M tokens (short context, 272K input
tokens per request or fewer; these are the harness's prices):

| Input | Output | Cache read | Cache write (30-minute TTL) |
|---:|---:|---:|---:|
| $8.00 | $40.00 | $0.40 | $10.00 |

Geo (US) CRIS costs $8.80 input / $44.00 output / $0.44 cache read / $11.00
cache write. Above 272K input tokens per request, Global CRIS charges $16.00
input / $60.00 output / $0.80 cache read / $20.00 cache write; no measured call
came close (largest input 27,745 tokens). If switching routes, change both
`harness/run_matrix.py:MODELS` and `harness/meter.py:PRICES`.

## Fairness and metering notes

- Prompt, tasks, tests, six tools, 30-call ceiling, 20-minute wall clock and
  16,384-token completion cap are unchanged.
- Tools are converted to the Responses function format
  (`{"type": "function", "name", "description", "parameters"}`) with identical
  names, descriptions and JSON schemas; `tool_choice` is `auto`.
- **History parity:** every request carries the visible history only — the
  system prompt, the user request, the assistant's text messages (with the
  `phase` the API gave them preserved), its `function_call` items and the
  `function_call_output` results. The encrypted reasoning items the API returns
  are metered but never sent back, as no model's reasoning re-enters the history
  in this benchmark (the Chat Completions adapter strips reasoning; the Claudes
  run without extended thinking). OpenAI's reasoning guide says: "When doing
  function calling with a reasoning model in the Responses API, pass back the
  reasoning items returned with the function calls along with the tool
  outputs." The harness does not; this is a known, disclosed handicap fixed
  before any run.
- **Output budget:** the same guide says "OpenAI recommends reserving at least
  25,000 tokens for reasoning and outputs when you start experimenting". The
  benchmark keeps its shared 16,384-token cap for parity with every model; no
  Astra call reached it (largest output 10,671 tokens at max; 0 incomplete
  responses in all 54 runs).
- Requests are stateless: `store: false`, no `previous_response_id`, no service
  tier, truncation, caching or verbosity field.
- Malformed tool arguments are replayed as `{}` through the shared
  `_replayable()` helper and counted as format failures, like the other adapters
  (none occurred).
- A response with `status: incomplete` is recorded as finish reason
  `incomplete:<reason>` and a `failed` response as an API error; none occurred.
- The meter prices fresh input (`input_tokens − cached − cache_write`), cache
  reads, cache writes and output separately; reasoning tokens are part of output.
  Each session's token totals in `results.jsonl` equal the per-call sums in
  `spend.jsonl`.
- The Claude adapters set no cache points, while Astra's implicit caching applies
  automatically; compare costs with the no-cache counterfactual above in mind.

## 1. Smoke runs (one paid run per effort)

Run from the repository root after completing [USERGUIDE.md](USERGUIDE.md); the
proxy must be running (Responses requests go to
`http://127.0.0.1:8787/v1/responses`):

```bash
P117_OUT=out-gpt63-low-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra-low --tasks t1 --reps 1
P117_OUT=out-gpt63-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra --tasks t1 --reps 1
P117_OUT=out-gpt63-max-smoke /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra-max --tasks t1 --reps 1
python3 harness/dashboard.py --out out-gpt63-smoke --port 8788
```

Inspect the transcript, tools, grading result, usage and ledger before a
session. A code-only/offline check is not a substitute for this smoke gate.

## 2. Isolated 18-run GPT-6.3 Astra sessions

Run them one after the other, never at the same time (they share the account's
quota):

```bash
P117_OUT=out-gpt63-low /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra-low --reps 3
P117_OUT=out-gpt63-low P117_SMOKE_OUT=out-gpt63-low-smoke \
  /tmp/p117/venv/bin/python harness/summarize.py

P117_OUT=out-gpt63 /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra --reps 3
P117_OUT=out-gpt63 P117_SMOKE_OUT=out-gpt63-smoke \
  /tmp/p117/venv/bin/python harness/summarize.py

P117_OUT=out-gpt63-max /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models gpt-6.3-astra-max --reps 3
P117_OUT=out-gpt63-max P117_SMOKE_OUT=out-gpt63-max-smoke \
  /tmp/p117/venv/bin/python harness/summarize.py

python3 harness/dashboard.py --out out-gpt63 --port 8788
```

Each isolated dashboard and summary contains only its own label. Rerunning a
command skips completed run IDs. The max session took about an hour (59 min 40 s)
and $28.18.

## 3. Five-dimension comparison

Add all isolated sessions to the two historical matrices with `--extra`:

```bash
/tmp/p117/venv/bin/python harness/radar_chart.py --extra out-ergo/results.jsonl \
  --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl \
  --extra out-gpt63-low/results.jsonl --extra out-gpt63/results.jsonl \
  --extra out-gpt63-max/results.jsonl

uv run --python 3.11 --with numpy --with matplotlib \
  python harness/radar_chart_mpl.py --extra out-ergo/results.jsonl \
  --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl \
  --extra out-gpt63-low/results.jsonl --extra out-gpt63/results.jsonl \
  --extra out-gpt63-max/results.jsonl
```

The published pooled analysis has **252 runs**: 36 per original model, 18 Ergo,
18 per GLM 5.4 setting and 18 per GPT-6.3 Astra setting. Rates use each model's
actual denominators; different sample sizes must still be stated when comparing.
With more than seven models, both generators make the canvas taller (one legend
row per extra model) and wrap the source footer, so the ten-entry legend does
not collide with the notes; the three Astra series use one rose family
(`#F09BCB` low, `#D9479C` medium, `#9E1A60` max).

## 4. Ten-column dashboard from recorded sessions (offline)

The published [dashboard screenshot](assets/dashboard.png) (2600 × 1250) shows
the tracked merged dataset [`out-with-gpt63/`](../out-with-gpt63/REPORT.md): the
126-run `out-with-glm54/` dataset plus the three GPT-6.3 Astra sessions, 180
runs, built without any model call. Its ledgers are byte-for-byte
concatenations of the sources, its run directories unchanged copies, and its
`expected.json` the regenerated ten-column plan; the verification is in its
report.

```bash
python3 harness/dashboard.py --out out-with-gpt63 --port 8788
P117_OUT=out-with-gpt63 /tmp/p117/venv/bin/python harness/summarize.py
```

It shows 180 runs (151 passed, $82.06 ledger spend at list price). The dashboard
uses only the live historical session; the five-dimension chart pools both
historical sessions (252 runs).

## 5. Publishing subsequent results

After real runs, update the README tables, five-dimension tables and localized
chart assets, capture a new dashboard screenshot, and document failure and cost
evidence from the raw transcripts. Keep all historical reports unchanged and
report the number of sessions per model. Never publish scores from incomplete
or smoke-run data.
