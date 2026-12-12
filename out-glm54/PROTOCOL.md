# GLM 5.4 measurement protocol (written before any GLM 5.4 run)

Written 2026-12-12, before the smoke runs. Nothing below may change after a run has started; any
deviation is recorded at the end of this file with its time and reason.

## What is measured

Two isolated sessions of the unchanged TrialOps benchmark (`harness/`, `tasks/`, `taskrepo/`): the
same system prompt, six tools, six jobs and hidden suites, 30-call ceiling, 20-minute wall clock per
run, 16,384-token completion cap (`max_tokens`), and grader as every earlier session.

| Session | Output directory | Harness label | Model | Reasoning effort |
|---|---|---|---|---|
| 1 | `out-glm54/` | `glm-5.4` | `global.zai.glm-5.4` | `max` (AWS's default, the harness default) |
| 2 | `out-glm54-low/` | `glm-5.4-low` | `global.zai.glm-5.4` | `low` |

- Each session is 18 runs: 6 jobs × 3 repetitions, one lane per repetition (3 concurrent lanes), the
  same per-model concurrency as the historical matrices.
- Route: Global cross-Region inference through Bedrock's OpenAI-compatible Chat Completions API and
  the local SigV4 proxy (profile read from the proxy process). Prices: AWS GLM 5.4 model card, Global
  CRIS Standard: $1.40 input, $4.40 output, $0.26 cache read, $1.75 cache write per 1M tokens.
- Order: session 1, then session 2. They never run at the same time, so neither competes with the
  other for the account's GLM 5.4 quota (1,000,000 tokens per minute, global; output tokens count 10×).
- Before each session, one smoke run (job t1, repetition 1) in `out-glm54-smoke/` and
  `out-glm54-low-smoke/` checks the route, tools, grading and metering. Smoke runs are not part of
  either session and are never counted.

## What is reported

- All 36 session runs, pass or fail, with cost, calls, stops, hidden-test counts, format failures and
  API errors, from `results.jsonl` and the transcripts.
- No reruns, with one exception: a run that stops with `credentials_expired` (this machine's AWS
  session, not the model) is deleted and run again once, and the rerun is recorded below.
  `api_error` stops and throttling count as measured behavior of the route.
- Comparisons with other models use their recorded sessions as they are: Kimi K3.1 Pro, GLM 5.3,
  Claude Opus 5.5 and Claude Fable 5.2 (2026-11-13 and 2026-11-14, 36 runs each) and Amazon Ergo-1.0
  (2026-12-03, 18 runs). Differences in date, route (GLM 5.3 used US CRIS) and sample size are stated
  wherever numbers are compared.
- Costs are Bedrock-reported tokens × list price, not an AWS bill.

## Which runs the film singles out

The film shows every run. Individual runs it singles out are chosen by these rules only:
the fastest passing run of each session; every failing run; the run with the most model calls in
each session; and, for the effort comparison, each job's three repetitions at max beside its three
at low.

## Deviations

1. **"The run with the most model calls" had no tie-break** (decided 2026-12-12, after both
   sessions had ended; no run, number or grade is affected). At max effort nine runs tied at the
   30-call ceiling. The tie was broken by longest wall time, which selects
   `glm-5.4__t4-scheduling__r2` (30 calls, 682.71 s). At low effort the most-calls run is unique:
   `glm-5.4-low__t4-scheduling__r3` (15 calls, 35.23 s), so no tie-break was needed.

No `credentials_expired` stop occurred; no run was rerun.
