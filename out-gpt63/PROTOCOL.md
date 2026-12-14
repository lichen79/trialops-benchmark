# GPT-6.3 Astra measurement protocol (written before any GPT-6.3 Astra run)

Written 2026-12-14 at about 11:30 local time (UTC+1), after the API probes listed below and before
the first smoke run. Nothing below may change after a run has started; any deviation is recorded at
the end of this file with its time and reason.

## Probes before this protocol (not part of any measurement)

Ten direct requests through the signing proxy on 2026-12-14, 11:10–11:13 local, outside the meter
and excluded from every metric. Seven succeeded: 2,065 input and 599 output tokens (405 of them
reasoning), $0.0405 at list price. They established:

- Chat Completions refuses this model's function tools. `max_tokens` returns HTTP 400
  `unsupported_parameter`. With `max_completion_tokens`, any request with tools returns HTTP 400,
  with or without `reasoning_effort`: "Function tools with reasoning_effort are not supported for
  global.openai.gpt-6.3-astra in /v1/chat/completions. To use function tools, use /v1/responses."
- The Responses API accepts the benchmark's six tools at `low` and at `max` effort, returns
  `function_call` items, and accepts their results in the next request.
- Without `reasoning`, Bedrock answers with `"reasoning": {"effort": "medium", "context": "all_turns"}`:
  medium is the default effort on this route.
- In stateless mode, reasoning items come back with `encrypted_content`. Usage reports
  `input_tokens_details.cached_tokens`, `input_tokens_details.cache_write_tokens` and
  `output_tokens_details.reasoning_tokens`.

## What is measured

Three isolated sessions of the unchanged TrialOps benchmark (`harness/`, `tasks/`, `taskrepo/`):
the same system prompt, six tools (same names, descriptions and JSON schemas), six jobs and hidden
suites, 30-call ceiling, 20-minute wall clock per run, 16,384-token completion cap and grader as
every earlier session.

| Order | Output directory | Harness label | Model | Reasoning effort |
|---|---|---|---|---|
| 1 | `out-gpt63-low/` | `gpt-6.3-astra-low` | `global.openai.gpt-6.3-astra` | `low` |
| 2 | `out-gpt63/` | `gpt-6.3-astra` | `global.openai.gpt-6.3-astra` | `medium` (Bedrock's default, pinned) |
| 3 | `out-gpt63-max/` | `gpt-6.3-astra-max` | `global.openai.gpt-6.3-astra` | `max` |

- **API surface:** the OpenAI Responses API on `bedrock-runtime` (us-west-2) through the local
  SigV4 proxy, because Chat Completions refuses the tools (above). `harness/agent.py:ResponsesAdapter`
  sends the same messages: the system prompt as a `system` input item, the request as a `user` item,
  each tool call as a `function_call` item and each result as a `function_call_output` item. The
  completion cap is `max_output_tokens=16384` (reasoning included, as `max_completion_tokens` for
  Ergo); `store` is `false`; no service tier, truncation, caching or verbosity field is set.
- **History parity:** every request carries the visible history only: the assistant's text (with
  the `phase` the API gave it), its function calls and the tool results. Reasoning items are metered
  but never sent back, as for every other model in this benchmark (the Chat Completions adapter
  strips inline `<reasoning>` blocks and replays no reasoning field; the Claudes run without extended
  thinking). This was decided before any run; it is a known handicap against OpenAI's recommendation
  to replay reasoning, and it is disclosed wherever results appear.
- Each session is 18 runs: 6 jobs × 3 repetitions, one lane per repetition (3 concurrent lanes),
  the same per-model concurrency as every earlier session.
- **Route:** Global cross-Region inference, `global.openai.gpt-6.3-astra`, account credentials
  from the proxy process's profile. **Prices:** AWS GPT-6.3 Astra model card, Global CRIS Standard,
  short context (272K input tokens per request or fewer): $8.00 input, $40.00 output, $0.40 cache
  read, $10.00 cache write (30-minute TTL) per 1M tokens. The report states the largest input of any
  call, so whether the long-context rate ever applied can be checked.
- **Order:** low, then medium, then max; they never run at the same time, so none competes with
  another for the account's quota (2,000,000 tokens per minute, global; output tokens count 10×).
- **Smoke runs:** before each session, one run (job t1, repetition 1) in `out-gpt63-low-smoke/`,
  `out-gpt63-smoke/` or `out-gpt63-max-smoke/` checks the route, tools, grading and metering. Smoke
  runs are not part of any session and are never counted.
- **Spending cap:** $150 for the probes, smoke runs and sessions together. A session starts only if
  the spend so far plus $94 (the meter's $90 hard stop plus one in-flight call per lane) stays within
  $150; otherwise the measurement stops and the user decides.

## What is reported

- All 54 session runs, pass or fail, with cost, calls, stops, hidden-test counts, incomplete
  responses, format failures and API errors, from `results.jsonl`, the ledgers and the transcripts.
- **The headline "GPT-6.3 Astra" figure is the medium session** (Bedrock's default). Low and max are
  reported beside it as separate configurations, never pooled with it and never substituted for it
  because they scored better.
- No reruns, with one exception: a run that stops with `credentials_expired` (this machine's AWS
  session, not the model) is deleted and run again once, and the rerun is recorded below.
  `api_error` stops, throttling and incomplete responses (`status: incomplete`, for example at the
  16,384-token cap) count as measured behavior of the route and the model.
- Comparisons with other models use their recorded sessions as they are: Kimi K3.1 Pro, GLM 5.3,
  Claude Opus 5.5 and Claude Fable 5.2 (2026-11-13 and 2026-11-14, 36 runs each), Amazon Ergo-1.0
  (2026-12-03, 18 runs) and GLM 5.4 at max and low effort (2026-12-12, 18 runs each). Differences in
  date, route, API surface (Responses here; Chat Completions for Kimi, GLM and Ergo; Converse for the
  Claudes) and sample size are stated wherever numbers are compared.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.

## Which runs the film singles out

The film shows every run. Individual runs it singles out are chosen by these rules only: the
fastest passing run of each session; every failing run; the run with the most model calls in each
session, ties broken by the longest wall time; and, for the effort comparison, each job's three
repetitions at low, medium and max side by side.

## Deviations

None in method. (Checked 2026-12-14 after the max session: no `credentials_expired` stop, no rerun
and no deleted run; each session's `console.log` lists exactly 18 runs.)

One correction to this file's own record, made after the sessions (no rule, run or number is
affected): the header says it was written "at about 11:30". It was written at 11:21:29 local time
and edited once at 11:21:54 (the probes' time window and the note on how the other adapters treat
reasoning), both before the first smoke run started at 11:22:13.
