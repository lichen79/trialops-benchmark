"""Render the enhanced five-dimension radar chart with Matplotlib.

    uv run --python 3.11 --with numpy --with matplotlib \
      python harness/radar_chart_mpl.py
    uv run --python 3.11 --with numpy --with matplotlib \
      python harness/radar_chart_mpl.py --extra out-ergo/results.jsonl \
      --extra out-glm54/results.jsonl --extra out-glm54-low/results.jsonl \
      --extra out-gpt63-low/results.jsonl --extra out-gpt63/results.jsonl \
      --extra out-gpt63-max/results.jsonl

Scores are computed from out/results.jsonl, out-live/results.jsonl and optional
--extra sessions by radar_chart.aggregate (never hardcoded). Produces
high-resolution PNG charts in English, Chinese and French. The original stdlib
SVG generator remains available as harness/radar_chart.py.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D

from radar_chart import (DEMO, DIMENSIONS, MODELS, aggregate, localized_text,
                         read_rows, source_names, wrap_footer)

GUIDE = {
    "en": {
        "breakdown": "SCORE BREAKDOWN",
        "line1": "C  Correctness     R  Requirements     I  Integration",
        "line2": "E  Efficiency        D  Delivery discipline",
        "read_title": "HOW TO READ THIS CHART",
        "read1": "Higher is better on every axis. The radar shows capability scores;",
        "read2": "finish count and median tool calls are shown separately as context.",
        "detail": "Median calls: {calls:g}  |  Finish: {finishes}/{runs}",
        "efficiency": "Efficiency normalization: 50% call-budget economy + 50% natural-finish rate.",
    },
    "zh-CN": {
        "breakdown": "维度得分",
        "line1": "C  代码正确性   R  需求理解   I  跨模块集成",
        "line2": "E  工具调用效率   D  工程交付纪律",
        "read_title": "如何阅读此图",
        "read1": "所有轴均为越高越好。雷达图展示能力得分；",
        "read2": "自然结束次数与调用中位数单独列出，作为效率背景。",
        "detail": "调用中位数：{calls:g}  |  自然结束：{finishes}/{runs}",
        "efficiency": "效率归一化：50% 调用预算经济性 + 50% 自然结束率。",
    },
    "fr": {
        "breakdown": "DÉTAIL DES SCORES",
        "line1": "C  Exactitude     R  Exigences     I  Intégration",
        "line2": "E  Efficacité      D  Discipline de livraison",
        "read_title": "COMMENT LIRE CE GRAPHIQUE",
        "read1": "Plus le score est élevé, mieux c'est sur chaque axe. Le radar montre les capacités ;",
        "read2": "les finish et les appels médians sont indiqués séparément comme contexte.",
        "detail": "Appels médians : {calls:g}  |  Finish : {finishes}/{runs}",
        "efficiency": "Normalisation : 50 % économie d'appels + 50 % de finish naturels.",
    },
}

COLORS = {
    "kimi-k3.1-pro": "#159A62",
    "glm-5.3": "#E45756",
    "glm-5.4": "#1CC7B8",
    "glm-5.4-low": "#7AD9CF",
    "amazon-ergo": "#8250DF",
    "gpt-6.3-astra-low": "#F09BCB",
    "gpt-6.3-astra": "#D9479C",
    "gpt-6.3-astra-max": "#9E1A60",
    "claude-opus-5.5": "#3977D5",
    "claude-fable-5-2": "#E39A16",
}
DRAW_ORDER = ["glm-5.3", "glm-5.4-low", "glm-5.4", "amazon-ergo", "kimi-k3.1-pro", "claude-opus-5.5",
              "gpt-6.3-astra-max", "gpt-6.3-astra-low", "gpt-6.3-astra", "claude-fable-5-2"]
LEGEND_ORDER = ["claude-fable-5-2", "gpt-6.3-astra-low", "gpt-6.3-astra", "gpt-6.3-astra-max", "claude-opus-5.5",
                "kimi-k3.1-pro", "amazon-ergo", "glm-5.4", "glm-5.4-low", "glm-5.3"]
# The 16 × 10 in canvas holds seven legend entries; each further entry adds one 0.82-in row.
ENTRY_IN = 0.82


def configure_fonts(language: str) -> None:
    """Use an installed CJK font for the Chinese chart; DejaVu otherwise."""
    plt.rcParams["axes.unicode_minus"] = False
    if language != "zh-CN":
        plt.rcParams["font.family"] = ["DejaVu Sans"]
        return
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            font_manager.fontManager.addfont(candidate)
            plt.rcParams["font.family"] = font_manager.FontProperties(fname=candidate).get_name()
            return
    plt.rcParams["font.family"] = ["Noto Sans CJK SC", "WenQuanYi Zen Hei", "SimHei", "DejaVu Sans"]


def render(summary: dict[str, dict], language: str, output: Path,
           sources: str = "out/results.jsonl + out-live/results.jsonl") -> None:
    configure_fonts(language)
    t, guide = localized_text(language, summary, sources), GUIDE[language]
    dimensions = t["axes"]
    scores = {key: [summary[key]["radar_scores"][d] for d in DIMENSIONS]
              for key, _, _ in MODELS if key in summary}

    n = len(dimensions)
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False).tolist()
    angles += angles[:1]

    count = len(summary)
    footer_sources = wrap_footer(t["footer2"].replace("harness/radar_chart.py", "harness/radar_chart_mpl.py"))
    footer_extra_in = 0.23 * (len(footer_sources) - 1)
    height_in = 10 + ENTRY_IN * max(0, count - 7) + footer_extra_in

    def top(y: float) -> float:
        """Map a fraction of the 10-in reference canvas, measured from its top, onto this canvas."""
        return 1 - (1 - y) * 10 / height_in

    def bottom(y: float) -> float:
        """Map a fraction of the 10-in reference canvas, measured from its bottom, onto this canvas."""
        return (y * 10 + footer_extra_in) / height_in

    fig = plt.figure(figsize=(16, height_in), facecolor="white")
    # The radar keeps its 6.8-in height and sits centred in the space the taller legend adds.
    radar_bottom_in = 1.0 + footer_extra_in + (height_in - 10 - footer_extra_in) / 2
    ax = fig.add_axes([0.08, radar_bottom_in / height_in, 0.53, 6.8 / height_in], polar=True)
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_ylim(0, 110)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(dimensions, fontsize=12, fontweight="semibold", color="#253247")
    ax.tick_params(axis="x", pad=22)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=9, color="#68758A")
    ax.set_rlabel_position(0)
    ax.yaxis.grid(True, color="#D8DEE8", linewidth=0.9)
    ax.xaxis.grid(True, color="#D8DEE8", linewidth=0.9)
    ax.spines["polar"].set_color("#B9C3D0")
    ax.spines["polar"].set_linewidth(1.0)

    # Weaker historical profiles first; new models sit below the established overlays.
    for key in DRAW_ORDER:
        if key not in scores:
            continue
        values = scores[key]
        closed = values + values[:1]
        color = COLORS[key]
        ax.plot(angles, closed, color=color, linewidth=2.7,
                marker="o", markersize=6, markeredgecolor="white", markeredgewidth=0.9,
                label=summary[key]["label"], zorder=4 if key == "claude-fable-5-2" else 3)
        ax.fill(angles, closed, color=color, alpha=0.055, zorder=2)

    fig.text(0.055, top(0.955), t["title"], fontsize=23, fontweight="bold", color="#172235", ha="left")
    fig.text(0.055, top(0.918), t["subtitle"], fontsize=12, color="#526176", ha="left")

    fig.text(0.665, top(0.855), guide["breakdown"], fontsize=12, fontweight="bold", color="#253247")
    fig.text(0.665, top(0.825), guide["line1"], fontsize=9.5, color="#59677B")
    fig.text(0.665, top(0.802), guide["line2"], fontsize=9.5, color="#59677B")

    y = top(0.755)
    scale = 10 / height_in
    legend_step = scale * (0.145 if count <= 4 else 0.115 if count == 5 else 0.093 if count == 6 else 0.082)
    for key in LEGEND_ORDER:
        if key not in summary:
            continue
        entry = summary[key]
        color = COLORS[key]
        fig.add_artist(Line2D([0.665, 0.695], [y + 0.006 * scale, y + 0.006 * scale],
                              transform=fig.transFigure, color=color, linewidth=4,
                              solid_capstyle="round"))
        fig.text(0.708, y, entry["label"], fontsize=12, fontweight="bold", color="#202B3B")
        scoreline = "  /  ".join(f"{v:.1f}" for v in scores[key])
        fig.text(0.665, y - 0.031 * scale, scoreline, fontsize=11, color="#33445B", family="DejaVu Sans Mono")
        detail = guide["detail"].format(calls=entry["median_calls"], finishes=entry["natural_finishes"],
                                        runs=entry["runs"])
        fig.text(0.665, y - 0.057 * scale, detail, fontsize=10, color="#59677B")
        y -= legend_step

    fig.text(0.665, bottom(0.165), guide["read_title"], fontsize=11, fontweight="bold", color="#253247")
    fig.text(0.665, bottom(0.132), guide["read1"], fontsize=9.5, color="#59677B")
    fig.text(0.665, bottom(0.108), guide["read2"], fontsize=9.5, color="#59677B")

    fig.text(0.055, bottom(0.052), t["footer1"], fontsize=9.5, color="#59677B")
    fig.text(0.055, bottom(0.029), guide["efficiency"], fontsize=9.5, color="#59677B")
    for i, line in enumerate(footer_sources):
        fig.text(0.055, bottom(0.006) - 0.23 * i / height_in, line, fontsize=9.5, color="#59677B")

    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--official", type=Path, default=DEMO / "out" / "results.jsonl")
    parser.add_argument("--live", type=Path, default=DEMO / "out-live" / "results.jsonl")
    parser.add_argument("--extra", type=Path, action="append", default=[],
                        help="additional results.jsonl session; repeat for multiple sessions")
    parser.add_argument("--output", type=Path, default=DEMO / "docs" / "assets" / "five-dimensions-radar.png")
    args = parser.parse_args()

    paths = [args.official, args.live, *args.extra]
    summary = aggregate(read_rows(paths))
    sources = source_names(paths)
    for language in ("en", "zh-CN", "fr"):
        output = args.output if language == "en" else args.output.with_name(
            f"{args.output.stem}.{language}{args.output.suffix}")
        render(summary, language, output, sources)
        print(f"wrote {output}")


if __name__ == "__main__":
    main()


