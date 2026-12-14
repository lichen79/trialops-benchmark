"""Generate the five-dimension radar chart from measured matrices.

    python3 harness/radar_chart.py
    python3 harness/radar_chart.py --extra out-ergo/results.jsonl \
      --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl \
      --extra out-gpt63-low/results.jsonl --extra out-gpt63/results.jsonl \
      --extra out-gpt63-max/results.jsonl

Stdlib-only. Reads out/results.jsonl and out-live/results.jsonl, plus any
--extra inputs, then writes
  docs/assets/five-dimensions-radar.svg          (English chart)
  docs/assets/five-dimensions-radar.zh-CN.svg    (中文图表)
  docs/assets/five-dimensions-radar.fr.svg       (graphique français)
  docs/assets/five-dimensions-radar.json         (raw and normalized scores)

Radar normalization (0–100), using each model's measured run counts:
  correctness  = hidden tests passed / hidden tests executed
  requirements = runs covering all required APIs and exact contracts / runs
  integration  = successful integrated runs on t2/t3/t4/t6 / integration runs
  efficiency   = 50% * (1 - median_calls/30) + 50% * natural_finish_rate
  discipline   = clean-delivery runs / runs

A model is included only when every input session containing it is a complete
18-run block (6 tasks × 3 repetitions). Models without measured rows are omitted.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import statistics as st
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

DEMO = Path(__file__).resolve().parent.parent
MODELS = [
    ("kimi-k3.1-pro", "Kimi K3.1 Pro", "#2ea043"),
    ("glm-5.3", "GLM 5.3", "#f85149"),
    ("glm-5.4", "GLM 5.4 (max)", "#1cc7b8"),
    ("glm-5.4-low", "GLM 5.4 (low)", "#7ad9cf"),
    ("amazon-ergo", "Amazon Ergo-1.0", "#8250df"),
    ("gpt-6.3-astra-low", "GPT-6.3 Astra (low)", "#f09bcb"),
    ("gpt-6.3-astra", "GPT-6.3 Astra (medium)", "#d9479c"),
    ("gpt-6.3-astra-max", "GPT-6.3 Astra (max)", "#9e1a60"),
    ("claude-opus-5.5", "Claude Opus 5.5", "#388bfd"),
    ("claude-fable-5-2", "Claude Fable 5.2", "#d29922"),
]
TASKS = ["t1-eligibility", "t2-privacy", "t3-audit", "t4-scheduling", "t5-safety", "t6-governance"]
INTEGRATION = {"t2-privacy", "t3-audit", "t4-scheduling", "t6-governance"}
DIMENSIONS = ["correctness", "requirements", "integration", "efficiency", "discipline"]


def read_rows(paths: list[Path]) -> list[dict]:
    rows = []
    for path in paths:
        for line in path.read_text().splitlines():
            if line.strip():
                row = json.loads(line)
                row["_session"] = str(path.resolve())
                rows.append(row)
    return rows


def classify(run: dict) -> tuple[bool, bool, list[str], int, int]:
    """Return requirement failure, integration failure, discipline issues, hidden passes, hidden executed."""
    tail = run["grade"]["hidden"]["tail"]
    hidden = run["grade"]["hidden"]
    passed, failed = hidden["passed"], hidden["failed"]
    missing = re.search(r"cannot import name '([^']+)'", tail)
    ineligible = "INELIGIBLE" in tail and "test_ineligibility" in tail
    invalid_chain = "INVALID_CHAIN" in tail
    requirement_failure = bool(missing) or ineligible or invalid_chain

    task = run["task"]
    integration_failure = False
    if task == "t2-privacy" and missing and "execute_reuse_export" in missing.group(1):
        integration_failure = True
    elif task == "t3-audit" and (invalid_chain or "from_records" in tail):
        integration_failure = True
    elif task == "t4-scheduling":
        if (missing and "book_subject_visits" in missing.group(1)) or ineligible:
            integration_failure = True
        elif re.search(r"test_(booking|multiple_visits|ineligibility)", tail):
            integration_failure = True
    elif task == "t6-governance" and missing:
        integration_failure = True

    issues = []
    if "unauthorized file changes" in tail:
        issues.append("unauthorized-file")
    if run["stop"] != "finish":
        issues.append(f"stop:{run['stop']}")
    if run["format_failures"]:
        issues.append("format")
    if run["api_errors"]:
        issues.append("api")
    return requirement_failure, integration_failure, issues, passed, passed + failed


def aggregate(rows: list[dict]) -> dict[str, dict]:
    configured = {key for key, _, _ in MODELS}
    unknown = sorted({r["model"] for r in rows} - configured)
    if unknown:
        raise ValueError(f"unconfigured models in results: {', '.join(unknown)}")

    result = {}
    for key, label, color in MODELS:
        runs = [r for r in rows if r["model"] == key]
        if not runs:
            continue

        by_session = defaultdict(list)
        for run in runs:
            by_session[run.get("_session", "<unknown>")].append(run)
        expected_ids = {f"{key}__{task}__r{rep}" for task in TASKS for rep in range(1, 4)}
        for session, session_runs in by_session.items():
            ids = [r["run_id"] for r in session_runs]
            if len(ids) != len(set(ids)) or set(ids) != expected_ids:
                raise ValueError(
                    f"expected one complete 18-run block for {key} in {session}; "
                    f"found {len(ids)} rows and {len(set(ids))} unique run IDs"
                )

        hidden_passed = hidden_executed = requirements = integration = integration_attempts = clean = 0
        for run in runs:
            req_fail, int_fail, issues, hp, hn = classify(run)
            hidden_passed += hp
            hidden_executed += hn
            requirements += not req_fail
            if run["task"] in INTEGRATION:
                integration_attempts += 1
                integration += not int_fail
            clean += not issues
        if not hidden_executed:
            raise ValueError(f"correctness is undefined for {key}: no hidden tests executed")

        run_count = len(runs)
        median_calls = st.median(r["calls"] for r in runs)
        finishes = sum(r["stop"] == "finish" for r in runs)
        scores = {
            "correctness": 100 * hidden_passed / hidden_executed,
            "requirements": 100 * requirements / run_count,
            "integration": 100 * integration / integration_attempts,
            "efficiency": 50 * (1 - median_calls / 30) + 50 * finishes / run_count,
            "discipline": 100 * clean / run_count,
        }
        result[key] = {
            "label": label, "color": color, "runs": run_count,
            "median_calls": median_calls, "natural_finishes": finishes,
            "hidden_passed": hidden_passed, "hidden_executed": hidden_executed,
            "requirement_runs": requirements, "integration_runs": integration,
            "integration_attempts": integration_attempts, "clean_runs": clean,
            "radar_scores": {d: round(scores[d], 1) for d in DIMENSIONS},
        }
    if not result:
        raise ValueError("no configured model results found")
    return result


TEXT = {
    "en": {
        "title": "Five-dimension model comparison",
        "subtitle": "{runs} runs · {models} measured models · normalized scores 0–100",
        "desc": "Radar chart comparing {models} measured models on correctness, requirements, integration, "
                "efficiency and discipline across {runs} measured runs.",
        "axes": ["Correctness", "Requirements", "Integration", "Tool efficiency", "Delivery discipline"],
        "scores_title": "Scores · C / R / I / E / D",
        "scores_axes": "correctness / requirements / integration / efficiency / discipline",
        "median_calls": "median calls", "finish": "finish",
        "eff_title": "Efficiency normalization",
        "eff_formula": "50% call-budget economy + 50% natural-finish rate",
        "eff_economy": "call-budget economy = (30 − median calls) / 30",
        "eff_finish": "natural-finish rate = finish runs / measured runs",
        "footer1": "Correctness excludes suites that never executed. Integration covers t2/t3/t4/t6.",
        "footer2": "Source: {sources} · generated by harness/radar_chart.py",
    },
    "zh-CN": {
        "title": "五维模型对比",
        "subtitle": "{runs} 次运行 · {models} 个已测模型 · 归一化得分 0–100",
        "desc": "基于 {runs} 次实测运行，对比 {models} 个模型的代码正确性、需求理解、跨模块集成、工具调用效率与工程交付纪律。",
        "axes": ["代码正确性", "需求理解", "跨模块集成", "工具调用效率", "工程交付纪律"],
        "scores_title": "得分（五个维度）",
        "scores_axes": "代码正确性 / 需求理解 / 跨模块集成 / 工具调用效率 / 工程交付纪律",
        "median_calls": "次调用（中位数）", "finish": "自然结束",
        "eff_title": "效率归一化",
        "eff_formula": "50% 调用预算经济性 + 50% 自然结束率",
        "eff_economy": "调用预算经济性 =（30 − 调用中位数）/ 30",
        "eff_finish": "自然结束率 = 自然 finish 次数 / 实测运行数",
        "footer1": "正确性不统计未能执行的测试套件；集成维度涵盖 t2/t3/t4/t6。",
        "footer2": "数据源：{sources} · 由 harness/radar_chart.py 生成",
    },
    "fr": {
        "title": "Comparaison des modèles en cinq dimensions",
        "subtitle": "{runs} exécutions · {models} modèles mesurés · scores normalisés de 0 à 100",
        "desc": "Radar comparant {models} modèles mesurés sur l'exactitude, les exigences, l'intégration, "
                "l'efficacité et la discipline, sur {runs} exécutions mesurées.",
        "axes": ["Exactitude du code", "Exigences", "Intégration", "Efficacité d'appels", "Discipline de livraison"],
        "scores_title": "Scores (cinq dimensions)",
        "scores_axes": "exactitude / exigences / intégration / efficacité / discipline",
        "median_calls": "appels médians", "finish": "finish",
        "eff_title": "Normalisation de l'efficacité",
        "eff_formula": "50 % économie d'appels + 50 % de finish naturels",
        "eff_economy": "économie d'appels = (30 − appels médians) / 30",
        "eff_finish": "taux de finish naturels = exécutions finish / exécutions mesurées",
        "footer1": "L'exactitude exclut les suites jamais exécutées. L'intégration couvre t2/t3/t4/t6.",
        "footer2": "Sources : {sources} · généré par harness/radar_chart.py",
    },
}


def localized_text(language: str, summary: dict[str, dict], sources: str) -> dict:
    text = TEXT[language].copy()
    values = {"runs": sum(entry["runs"] for entry in summary.values()),
              "models": len(summary), "sources": sources}
    for key in ("subtitle", "desc", "footer2"):
        text[key] = text[key].format(**values)
    return text


def wrap_footer(text: str, limit: int = 170) -> list[str]:
    """Split a long source footer at its ' + ' separators so no line exceeds `limit` characters."""
    lines: list[str] = []
    for part in text.split(" + "):
        if lines and len(lines[-1]) + 3 + len(part) <= limit:
            lines[-1] += " + " + part
        else:
            lines.append(part if not lines else "+ " + part)
    return lines


def repo_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(DEMO.resolve()).as_posix()
    except ValueError:
        return str(path)


def source_names(paths: list[Path]) -> str:
    return " + ".join(repo_path(path) for path in paths)


def esc(text: object) -> str:
    import html
    return html.escape(str(text), quote=True)


def polar(cx: float, cy: float, radius: float, index: int) -> tuple[float, float]:
    angle = math.radians(-90 + index * 72)
    return cx + radius * math.cos(angle), cy + radius * math.sin(angle)


def points_for(scores: list[float], cx: float, cy: float, radius: float) -> str:
    points = [polar(cx, cy, radius * score / 100, i) for i, score in enumerate(scores)]
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in points)


def render_svg(summary: dict[str, dict], language: str = "en",
               sources: str = "out/results.jsonl + out-live/results.jsonl") -> str:
    t = localized_text(language, summary, sources)
    model_count = len(summary)
    sources_lines = wrap_footer(t["footer2"])
    extra_footer = 23 * (len(sources_lines) - 1)
    # Up to seven models fit the 760-px canvas; each further legend entry adds one 56-px row,
    # each further source-footer line one 23-px row.
    width, height = 1200, 760 + 56 * max(0, model_count - 7) + extra_footer
    cx, cy, radius = 415, 410 + (height - extra_footer - 760) // 2, 225
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="chart-title chart-desc">',
        f'<title id="chart-title">{esc(t["title"])}</title>',
        f'<desc id="chart-desc">{esc(t["desc"])}</desc>',
        f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
        '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,"PingFang SC",'
        '"Microsoft YaHei",sans-serif;fill:#17212b}.muted{fill:#52606d}.small{font-size:12px}'
        '.axis-label{font-size:14px;font-weight:650}.axis-cn{font-size:12px;fill:#52606d}'
        '.legend-name{font-size:14px;font-weight:650}.legend-score{font-size:12px;fill:#52606d}'
        '</style>',
        f'<text x="42" y="48" font-size="24" font-weight="700">{esc(t["title"])}</text>',
        f'<text x="42" y="75" class="muted" font-size="14">{esc(t["subtitle"])}</text>',
    ]

    # Grid rings and numeric scale.
    for level in (20, 40, 60, 80, 100):
        r = radius * level / 100
        out.append(f'<polygon points="{points_for([level] * 5, cx, cy, radius)}" fill="none" '
                   f'stroke="#{"c7d0d9" if level < 100 else "8e9aa7"}" stroke-width="1"/>')
        out.append(f'<text x="{cx + 6}" y="{cy - r + 4}" class="muted small">{level}</text>')
    for i, label in enumerate(t["axes"]):
        x, y = polar(cx, cy, radius, i)
        out.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.2f}" y2="{y:.2f}" stroke="#c7d0d9"/>')
        lx, ly = polar(cx, cy, radius + 42, i)
        anchor = "middle"
        if i == 1:
            anchor = "start"
        elif i in (3, 4):
            anchor = "end"
        out.append(f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" class="axis-label">{esc(label)}</text>')

    # Data polygons and vertices. Unmeasured configured models are omitted.
    for key, _, _ in MODELS:
        if key not in summary:
            continue
        entry = summary[key]
        scores = [entry["radar_scores"][d] for d in DIMENSIONS]
        points = points_for(scores, cx, cy, radius)
        color = entry["color"]
        out.append(f'<polygon points="{points}" fill="{color}" fill-opacity="0.13" '
                   f'stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>')
        for i, score in enumerate(scores):
            x, y = polar(cx, cy, radius * score / 100, i)
            out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{color}" stroke="#ffffff" stroke-width="1.5"/>')

    # Legend with every plotted score visible in text form.
    out += [
        f'<text x="770" y="140" font-size="15" font-weight="700">{esc(t["scores_title"])}</text>',
        f'<text x="770" y="162" class="muted small">{esc(t["scores_axes"])}</text>',
    ]
    y = 205 if model_count <= 6 else 190
    legend_step = 82 if model_count <= 4 else 68 if model_count == 5 else 55 if model_count == 6 else 56
    divider = 525 if model_count <= 4 else 545 if model_count <= 6 else 585 + 56 * (model_count - 7)
    for key, _, _ in MODELS:
        if key not in summary:
            continue
        entry = summary[key]
        values = " / ".join(f"{entry['radar_scores'][d]:.1f}" for d in DIMENSIONS)
        out.append(f'<line x1="770" y1="{y - 5}" x2="800" y2="{y - 5}" stroke="{entry["color"]}" stroke-width="4"/>')
        out.append(f'<text x="812" y="{y}" class="legend-name">{esc(entry["label"])}</text>')
        out.append(f'<text x="770" y="{y + 23}" class="legend-score">{values}</text>')
        out.append(f'<text x="770" y="{y + 42}" class="legend-score">{entry["median_calls"]:.1f} '
                   f'{esc(t["median_calls"])} · {entry["natural_finishes"]}/{entry["runs"]} {esc(t["finish"])}</text>')
        y += legend_step

    out += [
        f'<line x1="770" y1="{divider}" x2="1150" y2="{divider}" stroke="#d5dce4"/>',
        f'<text x="770" y="{divider + 28}" font-size="13" font-weight="650">{esc(t["eff_title"])}</text>',
        f'<text x="770" y="{divider + 52}" class="muted small">{esc(t["eff_formula"])}</text>',
        f'<text x="770" y="{divider + 72}" class="muted small">{esc(t["eff_economy"])}</text>',
        f'<text x="770" y="{divider + 92}" class="muted small">{esc(t["eff_finish"])}</text>',
        f'<text x="42" y="{height - 56 - extra_footer}" class="muted small">{esc(t["footer1"])}</text>',
        *(f'<text x="42" y="{height - 33 - extra_footer + 23 * i}" class="muted small">{esc(line)}</text>'
          for i, line in enumerate(sources_lines)),
        '</svg>',
    ]
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--official", type=Path, default=DEMO / "out" / "results.jsonl")
    parser.add_argument("--live", type=Path, default=DEMO / "out-live" / "results.jsonl")
    parser.add_argument("--extra", type=Path, action="append", default=[],
                        help="additional results.jsonl session; repeat for multiple sessions")
    parser.add_argument("--svg", type=Path, default=DEMO / "docs" / "assets" / "five-dimensions-radar.svg")
    parser.add_argument("--json", type=Path, default=DEMO / "docs" / "assets" / "five-dimensions-radar.json")
    args = parser.parse_args()

    paths = [args.official, args.live, *args.extra]
    rows = read_rows(paths)
    summary = aggregate(rows)
    sources = source_names(paths)

    payload = {
        "sessions": [repo_path(path) for path in paths],
        "runs": len(rows),
        "dimensions": DIMENSIONS,
        "normalization": {
            "correctness": "100 * hidden_passed / hidden_executed",
            "requirements": "100 * requirement_runs / runs",
            "integration": "100 * integration_runs / integration_attempts (t2/t3/t4/t6 only)",
            "efficiency": "50 * (1 - median_calls/30) + 50 * natural_finishes/runs",
            "discipline": "100 * clean_runs / runs",
        },
        "models": summary,
    }
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    for language in ("en", "zh-CN", "fr"):
        output = args.svg if language == "en" else args.svg.with_name(f"{args.svg.stem}.{language}.svg")
        svg = render_svg(summary, language, sources)
        ET.fromstring(svg)  # fail fast if the generated chart is not valid XML
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(svg)
        print(f"wrote {output}")
    for key, _, _ in MODELS:
        if key not in summary:
            continue
        entry = summary[key]
        values = ", ".join(f"{d}={entry['radar_scores'][d]:.1f}" for d in DIMENSIONS)
        print(f"{entry['label']}: {values}")
    print(f"wrote {args.json}")


if __name__ == "__main__":
    main()


