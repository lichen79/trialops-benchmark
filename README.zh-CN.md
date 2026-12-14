# trialops-benchmark

**README：[English](README.md) · 中文 · [Français](README.fr.md)**

一个受控的编程智能体（coding agent）基准测试：在 Amazon Bedrock 上对比 Kimi K3.1、GLM 5.3 与 Claude Opus 5.5、Claude Fable 5.2，任务为同一仓库中的六个合成的临床试验运营（trial-operations）Python 作业，由权威的隐藏 pytest 测试套件评分。不涉及任何真实患者数据；不使用任何厂商专属智能体框架——所有模型使用同一提示词、同一工具集、同一组硬性限制。

## 测量内容

每次运行都是一次针对 Amazon Bedrock 的真实智能体会话，由权威的可见与隐藏 pytest 测试评分。token 计数来自 Bedrock 响应；成本为这些 token 乘以 `harness/meter.py` 中的 AWS 公开标价（属标价估算，而非 AWS 账单）。

每次测量为 **72 次运行：6 个作业 × 4 个模型 × 3 次重复**。一次性仓库、提示词、工具、限制与隐藏测试在运行前全部固定。目前已记录两次独立测量：

- `out/` —— 官方矩阵，2026-11-13（57/72 通过，$39.31）
- `out-live/` —— 现场复测，2026-11-14（56/72 通过，$41.33），完整分析见
  [`out-live/REPORT.md`](out-live/REPORT.md)

Amazon Ergo-1.0 已于 2026-12-03 单独完成实测：**18 次运行通过 15 次，成本 $4.2945**。
这些运行不改变四模型历史表格。详见
[Ergo 实测报告](out-ergo/REPORT.md)与[集成指南](docs/ERGO.md)。

GLM 5.4 已于 2026-12-12 以两次独立的 18 次运行会话单独完成实测：**max 推理强度
通过 14/18（$4.0623）**，**low 推理强度通过 12/18（$0.4016）**。这些运行同样不改变
历史表格。详见 [max 强度实测报告](out-glm54/REPORT.md)、
[low 强度实测报告](out-glm54-low/REPORT.md)、事先登记的[测量协议](out-glm54/PROTOCOL.md)
与[集成指南](docs/GLM54.md)。

GPT-6.3 Astra 已于 2026-12-14 经 Bedrock 的 Responses API 以三次独立的 18 次运行会话
单独完成实测：**medium 推理强度（Bedrock 默认值，作为头条结果）通过 18/18（$2.3099）**，
**low 强度通过 18/18（$1.4836）**，**max 强度通过 18/18（$28.1786）**。这些运行同样不改变
历史表格。详见 [medium 强度实测报告](out-gpt63/REPORT.md)、
[low 强度实测报告](out-gpt63-low/REPORT.md)、[max 强度实测报告](out-gpt63-max/REPORT.md)、
事先登记的[测量协议](out-gpt63/PROTOCOL.md)与[集成指南](docs/GPT63.md)。覆盖全部十个已配置
标签（七个模型，其中两个含多种推理强度）的新默认矩阵为
**180 次运行：6 个作业 × 10 个标签 × 3 次重复**。

| 模型 | Bedrock 模型 ID | API | 路由与每百万 token 标准标价 |
|---|---|---|---|
| Kimi K3.1 Pro Highspeed | `global.moonshotai.kimi-k3.1` | 经本地 SigV4 代理的 OpenAI 兼容 Chat Completions | Global CRIS · 输入 $4 / 输出 $20 / 缓存读取 $0.20 |
| GLM 5.3 | `us.zai.glm-5.3` | 经本地 SigV4 代理的 OpenAI 兼容 Chat Completions | US CRIS · 输入 $1.848 / 输出 $5.808 / 缓存读取 $0.3432 |
| GLM 5.4 | `global.zai.glm-5.4` | 经本地 SigV4 代理的 OpenAI 兼容 Chat Completions | Global CRIS · 输入 $1.40 / 输出 $4.40 / 缓存读取 $0.26 / 缓存写入 $1.75（30 分钟） |
| Amazon Ergo-1.0 | `global.amazon.ergo-1.0` | 经本地 SigV4 代理的 OpenAI 兼容 Chat Completions | Global CRIS · 输入 $1 / 输出 $3 / 缓存读取 $0.03 / 缓存写入 $1.25（30 分钟） |
| GPT-6.3 Astra | `global.openai.gpt-6.3-astra` | 经本地 SigV4 代理的 OpenAI Responses API（`ResponsesAdapter`） | Global CRIS · 输入 $8 / 输出 $40 / 缓存读取 $0.40 / 缓存写入 $10（30 分钟） |
| Claude Opus 5.5 | `us.anthropic.claude-opus-5-5` | 经 `ConverseAdapter` 的 Bedrock Converse | US CRIS · $4.40 / $22 / $0.22（Global 标价：$4 / $20 / $0.20） |
| Claude Fable 5.2 | `global.anthropic.claude-fable-5-2` | 经 `ConverseAdapter` 的 Bedrock Converse | Global CRIS · 输入 $8 / 输出 $40 / 缓存读取 $0.20 |

在矩阵运行期间，Opus 的 Global 推理配置反复返回 503 错误。其报告的 18 次运行是在 US CRIS 上以更高路由价格完成的干净替代集；失败的 Global 尝试已排除。在相同已记录 token 上的纯 Global 反事实成本为 $5.700972（每次通过 $0.380065），而官方实测 US CRIS 成本为 $6.271069（每次通过 $0.418071）。该反事实不替代实测结果。

## 结果（两次测量）

| 模型 | 官方 2026-11-13 | 现场 2026-11-14 | 调用中位数 | 耗时中位数 | 每次通过成本 |
|---|---:|---:|---:|---:|---:|
| Kimi K3.1 Pro | 15/18 | 14/18 | 9.5 / 8.5 | 46.7 s / 41.5 s | $0.257 / $0.258 |
| GLM 5.3 | 9/18 | 10/18 | 30.0 / 30.0 | 323.0 s / 570.9 s | $1.021 / $0.977 |
| Claude Opus 5.5 | 15/18 | 14/18 | 6.0 / 6.0 | 57.3 s / 52.4 s | $0.418 / $0.570 |
| Claude Fable 5.2 | **18/18** | **18/18** | 5.0 / 5.0 | 155.6 s / 147.3 s | $1.111 / $1.109 |

Fable 是唯一全胜的模型——两次测量皆然。Kimi 在一个固定错误格式字符串上错失全部持久化调度运行（t4）；Opus 因从未实现集成函数而错失全部治理驱动的导出（t2）；GLM 反复触及 30 次调用上限，并留下被评分器自动判负的临时文件。完整的失败分类与证据见 [`out-live/REPORT.md`](out-live/REPORT.md)。

## Amazon Ergo-1.0 独立测量（2026-12-03）

Ergo 使用 `global.amazon.ergo-1.0`、中等推理强度，以及相同的提示词、工具、限制、
初始仓库和评分器。中位数：**16.0 次调用 / 187.8 秒**；每次通过成本 **$0.2863**。
停止原因：14 次 `finish`、3 次 `max_calls`、1 次 `no_tool_calls`；无 API 错误、无格式错误。

| 作业 | 通过 | 隐藏测试通过 / 执行 |
|---|---:|---:|
| t1-eligibility | 3/3 | 57/57 |
| t2-privacy | 2/3 | 66/66 |
| t3-audit | 3/3 | 171/171 |
| t4-scheduling | 1/3 | 26/26 |
| t5-safety | 3/3 | 45/45 |
| t6-governance | 3/3 | 135/135 |

成本、失败证据和初始基线注意事项见 [`out-ergo/REPORT.md`](out-ergo/REPORT.md)。

## GLM 5.4 独立测量（2026-12-12）

GLM 5.4 使用 `global.zai.glm-5.4`（Global CRIS），以及相同的提示词、工具、限制、
初始仓库和评分器，按首次运行前写定的[测量协议](out-glm54/PROTOCOL.md)先后运行两次会话：
`glm-5.4` 使用 `reasoning_effort="max"`（AWS 默认值），`glm-5.4-low` 使用 `"low"`。
两次会话均无 API 错误、无格式错误。

| 作业 | max 通过 | low 通过 | 隐藏测试通过 / 执行（max · low） |
|---|---:|---:|---:|
| t1-eligibility | 3/3 | 3/3 | 57/57 · 57/57 |
| t2-privacy | 3/3 | 3/3 | 99/99 · 99/99 |
| t3-audit | 3/3 | 0/3 | 171/171 · 168/171 |
| t4-scheduling | 1/3 | 0/3 | 49/52 · 73/78 |
| t5-safety | 1/3 | 3/3 | 15/15 · 45/45 |
| t6-governance | 3/3 | 3/3 | 135/135 · 135/135 |
| **合计** | **14/18** | **12/18** | **526/529 · 577/585** |
| 调用 / 耗时中位数 | 29.0 / 347.7 秒 | 6.0 / 16.6 秒 | |
| 停止原因 | 9 次 `finish`、9 次 `max_calls` | 18 次 `finish` | |
| 成本 · 每次通过成本 | $4.0623 · $0.2902 | $0.4016 · $0.0335 | |

max 强度下，四次失败中有三次是因工作区残留临时文件（`manual_check.py`、
`scratch_probe.py` 等）被评分器判负——与 GLM 5.3 相同的失败类型；第四次触及
30 次调用上限，t4 有 3 个隐藏测试失败。low 强度下每次运行都干净收尾，但三次
t3 运行均漏掉 `from_records` 的一个错误契约，三次 t4 运行均未满足钉死的
`INELIGIBLE:` 格式。注意事项：每种设置仅一次 18 次运行会话，而历史模型各 36 次；
测量日期不同；GLM 5.4 走 Global CRIS，而 GLM 5.3 走 US CRIS；成本为 Bedrock
报告的 token 数 × 公开标价，并非 AWS 账单。详见
[`out-glm54/REPORT.md`](out-glm54/REPORT.md)、
[`out-glm54-low/REPORT.md`](out-glm54-low/REPORT.md) 与
[docs/GLM54.md](docs/GLM54.md)。

## GPT-6.3 Astra 独立测量（2026-12-14）

GPT-6.3 Astra 使用 `global.openai.gpt-6.3-astra`（Global CRIS），以及相同的提示词、工具、
限制、初始仓库和评分器，按首次运行前写定的[测量协议](out-gpt63/PROTOCOL.md)先后运行三次会话：
`gpt-6.3-astra-low` 使用 `reasoning.effort="low"`，`gpt-6.3-astra` 使用 `"medium"`
（Bedrock 默认值，作为头条结果），`gpt-6.3-astra-max` 使用 `"max"`。由于 Bedrock 的
Chat Completions 接口拒绝该模型的函数工具，它改用 OpenAI Responses API（原始探测日志：
[`out-gpt63/probes.jsonl`](out-gpt63/probes.jsonl)）。三次会话均无 API 错误、无格式错误、
无不完整响应。

| 作业 | low · medium · max 通过 | 隐藏测试通过 / 执行（每种设置） |
|---|---:|---:|
| t1-eligibility | 3/3 · 3/3 · 3/3 | 57/57 |
| t2-privacy | 3/3 · 3/3 · 3/3 | 99/99 |
| t3-audit | 3/3 · 3/3 · 3/3 | 171/171 |
| t4-scheduling | 3/3 · 3/3 · 3/3 | 78/78 |
| t5-safety | 3/3 · 3/3 · 3/3 | 45/45 |
| t6-governance | 3/3 · 3/3 · 3/3 | 135/135 |
| **合计** | **18/18 · 18/18 · 18/18** | **585/585** |
| 调用 / 耗时中位数 | 7.0 / 53.9 秒 · 7.5 / 59.5 秒 · 18.0 / 491.9 秒 | |
| 停止原因 | 每种设置均为 18 次 `finish` | |
| 成本 · 每次通过成本 | $1.4836 · $0.0824 / $2.3099 · $0.1283 / $28.1786 · $1.5655 | |
| 推理 token 占输出比例 | 0% · 3.1% · 90.9% | |

任何设置下都没有失败的运行。low 与 medium 每次运行只在全部修改之后运行一次可见测试，
且每次都通过；max 每次运行 2–6 次（平均 3.5 次），先在任何修改之前跑一次通过的基线，
多出的调用用于阅读、分小步修改和补充测试——成本为 medium 的 12.2 倍、耗时中位数为
8.27 倍，结果同样是 18/18。单次调用的最大输入为 27,745 token，远低于 272K token 的
长上下文阈值。注意事项：每种设置仅一次 18 次运行会话，而历史模型各 36 次；测量日期
与 API 接口不同（Responses，对比 Kimi/GLM/Ergo 的 Chat Completions 与 Claude 的
Converse）；任何模型的推理内容都不回放，这与 OpenAI 的建议相悖，是已知的不利因素；
Astra 的隐式提示缓存使 medium 82.48% 的输入来自缓存，而 Claude 运行未使用缓存——若不计
缓存，medium 成本为 $6.3287（每次通过 $0.3516）；成本为 Bedrock 报告的 token 数 × 公开
标价，并非 AWS 账单。详见 [`out-gpt63/REPORT.md`](out-gpt63/REPORT.md)、
[`out-gpt63-low/REPORT.md`](out-gpt63-low/REPORT.md)、
[`out-gpt63-max/REPORT.md`](out-gpt63-max/REPORT.md) 与
[docs/GPT63.md](docs/GPT63.md)。

## 五维视图（合并 252 次运行：历史模型各 36 次 + Ergo 18 次 + GLM 5.4 每种设置 18 次 + GPT-6.3 Astra 每种设置 18 次）

| 模型 | 代码正确性 | 需求理解 | 跨模块集成 | 工具调用效率 | 工程交付纪律 |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 1163/1170 (99.4%) | 30/36 | 17/24 | 9.0 次调用 · 36/36 自然结束 | 36/36 |
| GLM 5.3 | 796/808 (98.5%) | 31/36 | 16/24 | 30.0 次调用 · 7/36 自然结束 | 7/36 |
| GLM 5.4 (max) | 526/529 (99.4%) | 17/18 | 11/12 | 29.0 次调用 · 9/18 自然结束 | 8/18 |
| GLM 5.4 (low) | 577/585 (98.6%) | 13/18 | 6/12 | 6.0 次调用 · 18/18 自然结束 | 18/18 |
| Amazon Ergo-1.0 | 500/500 (100%) | 15/18 | 9/12 | 16.0 次调用 · 14/18 自然结束 | 14/18 |
| GPT-6.3 Astra (low) | 585/585 (100%) | 18/18 | 12/12 | 7.0 次调用 · 18/18 自然结束 | 18/18 |
| GPT-6.3 Astra (medium) | 585/585 (100%) | 18/18 | 12/12 | 7.5 次调用 · 18/18 自然结束 | 18/18 |
| GPT-6.3 Astra (max) | 585/585 (100%) | 18/18 | 12/12 | 18.0 次调用 · 18/18 自然结束 | 18/18 |
| Claude Opus 5.5 | 946/946 (100%) | 30/36 | 17/24 | 6.0 次调用 · 36/36 自然结束 | 35/36 |
| Claude Fable 5.2 | 1170/1170 (100%) | 36/36 | 24/24 | 5.0 次调用 · 36/36 自然结束 | 36/36 |

Ergo、GLM 5.4 每种设置与 GPT-6.3 Astra 每种设置的得分均来自一次 18 次运行会话，其他模型
各有 36 次运行。比较归一化比率时，应注意这一样本量差异。

![十个模型的五维雷达图，含 max 与 low 推理强度的 GLM 5.4，以及 low、medium 与 max 推理强度的 GPT-6.3 Astra](docs/assets/five-dimensions-radar.zh-CN.png)

雷达图中，工具调用效率归一化为
`50 × (1 − 调用中位数 / 30) + 50 × (自然 finish 次数 / 实测运行数)`；
历史模型的结束率分母为 36，Ergo、GLM 5.4 与 GPT-6.3 Astra 每种设置为 18。其余各轴均为实测百分比。[PNG 图](docs/assets/five-dimensions-radar.zh-CN.png) ·
[数据](docs/assets/five-dimensions-radar.json) ·
[生成脚本](harness/radar_chart_mpl.py)。

代码正确性 = 隐藏测试通过数 ÷ 实际执行的隐藏测试数（套件未能运行的不计）；
需求理解 = 实现了全部必需 API 且遵守精确错误契约；跨模块集成 = t2/t3/t4/t6
集成 API 的成功率；工具调用效率 = 调用中位数与自然 `finish` 比例；工程交付
纪律 = 干净交付（无触顶停止、无评分器判负、无格式/API 错误）。逐作业明细表：
[`out-live/REPORT.md`](out-live/REPORT.md)。

- GLM 在代码到达评分器时正确率高达 98.5%，但只有 19% 的运行干净收尾——其
  t1 的 6 次通过中有 4 次是*顶着 30 次调用上限*完成的。它的失败在于收敛与
  整洁，而非推理能力。雷达图右下方的 66.7 是跨模块集成；左下方接近原点的
  9.7 才是工具调用效率。
- Kimi 与 Opus 的失分各集中在一个需求单元：Kimi 是 t4 钉死的 `INELIGIBLE:`
  格式，Opus 是 t2 缺失的集成函数——两者在两次会话中均为确定性复现。
- Ergo 的正确性并列最佳，集成仅落后于 Fable，但三次触顶停止和一次空闲停止
  拉低了效率与交付纪律。每次通过成本 $0.286，仅次于 Kimi；目前仅测量一次 Ergo 会话。
- max 强度下，GLM 5.4 的需求理解（94.4）与跨模块集成（91.7）得分仅次于 Fable，
  但与 GLM 5.3 一样会卡在调用上限并残留临时文件（工具调用效率 26.7，交付纪律 44.4）。
  low 强度下画像反转：工具调用效率 90.0、交付纪律 100.0、跨模块集成 50.0，每次通过
  成本 $0.0335——为已测最低，但仅来自一次 18 次运行会话。
- GPT-6.3 Astra 在每种推理强度下的正确性、需求理解、跨模块集成与交付纪律均与 Fable 同为
  100.0；工具调用效率为 88.3（low）、87.5（medium）与 70.0（max，调用中位数 18），Fable 为
  91.7。medium 在隐式缓存下每次通过成本 $0.1283（不计缓存为 $0.3516），而 Fable 在未使用
  缓存的现场会话中为 $1.109；Astra 每种设置仅来自一次 18 次运行会话。
- Fable 在五个维度上均领先或并列领先（复合效率得分最高：91.7），代价是花费为 Kimi 的 5.4 倍（$39.96 vs $7.46）。

## 仓库结构

```
harness/        基准框架：智能体循环、适配器、评分器、计量器、
                矩阵运行器、汇总器、实时仪表板
tasks/          六个作业的提示词（tasks.json）+ 权威隐藏测试套件
taskrepo/       每次运行起始的一次性初始仓库
reference/      每个作业独立的参考镜像（基准真值；六个镜像全部通过
                195 个隐藏测试用例）
out/            官方矩阵结果（2026-11-13，72 次运行）
out-live/       现场复测结果（2026-11-14，72 次运行）+ REPORT.md
out-ergo/       独立 Ergo 矩阵（2026-12-03，18 次运行）+ REPORT.md
out-glm54/      独立 GLM 5.4 max 强度会话（2026-12-12，18 次运行）+ PROTOCOL.md、REPORT.md
out-glm54-low/  独立 GLM 5.4 low 强度会话（2026-12-12，18 次运行）+ REPORT.md
out-gpt63-low/  独立 GPT-6.3 Astra low 强度会话（2026-12-14，18 次运行）+ REPORT.md
out-gpt63/      独立 GPT-6.3 Astra medium 强度会话（2026-12-14，18 次运行）+ PROTOCOL.md、probes.jsonl、REPORT.md
out-gpt63-max/  独立 GPT-6.3 Astra max 强度会话（2026-12-14，18 次运行）+ REPORT.md
out-gpt63-smoke/ GPT-6.3 Astra 冒烟运行（每种强度 t1 r1，另见 out-gpt63-low-smoke/、out-gpt63-max-smoke/），不计入任何指标
out-with-ergo/  五模型组合仪表板数据集（90 次运行）
out-with-glm54/ 七列组合仪表板数据集：out-with-ergo + 两次 GLM 5.4 会话（126 次运行）+ REPORT.md
out-with-gpt63/ 十列组合仪表板数据集：out-with-glm54 + 三次 GPT-6.3 Astra 会话（180 次运行）+ REPORT.md
out-opus-us/    官方矩阵引用的 Opus US-CRIS 替代运行集
out-smoke/      原始冒烟会话；out-smoke-v2/ 验证性冒烟运行
docs/           USERGUIDE 与 TESTDESIGN 的 English、中文、Français 版本
```

## 文档

| 文档 | English | 中文 | Français |
|---|---|---|---|
| 用户指南（逐步复现） | [docs/USERGUIDE.md](docs/USERGUIDE.md) | [docs/USERGUIDE.zh-CN.md](docs/USERGUIDE.zh-CN.md) | [docs/USERGUIDE.fr.md](docs/USERGUIDE.fr.md) |
| 测试设计文档 | [docs/TESTDESIGN.md](docs/TESTDESIGN.md) | [docs/TESTDESIGN.zh-CN.md](docs/TESTDESIGN.zh-CN.md) | [docs/TESTDESIGN.fr.md](docs/TESTDESIGN.fr.md) |
| 最新测量报告 | [out-live/REPORT.md](out-live/REPORT.md) | — | — |
| Amazon Ergo 集成（配置与新运行流程） | [docs/ERGO.md](docs/ERGO.md) | — | — |
| GLM 5.4 集成（配置与新运行流程） | [docs/GLM54.md](docs/GLM54.md) | — | — |
| GPT-6.3 Astra 集成（配置与新运行流程） | [docs/GPT63.md](docs/GPT63.md) | — | — |
| Amazon Ergo 实测报告（2026-12-03） | [out-ergo/REPORT.md](out-ergo/REPORT.md) | — | — |
| GLM 5.4 实测报告（2026-12-12，max · low） | [out-glm54/REPORT.md](out-glm54/REPORT.md) · [out-glm54-low/REPORT.md](out-glm54-low/REPORT.md) | — | — |
| GPT-6.3 Astra 实测报告（2026-12-14，low · medium · max） | [out-gpt63-low/REPORT.md](out-gpt63-low/REPORT.md) · [out-gpt63/REPORT.md](out-gpt63/REPORT.md) · [out-gpt63-max/REPORT.md](out-gpt63-max/REPORT.md) | — | — |

## 快速开始

```bash
cd demo  # 本仓库根目录
uv venv /tmp/p117/venv --python 3.11
uv pip install --python /tmp/p117/venv/bin/python httpx boto3 pytest "tzdata==2025.2"
# Bedrock OpenAI 接口上的模型所需的 SigV4 代理（Kimi/GLM/Ergo：Chat Completions；
# GPT-6.3 Astra：Responses API）：
k3eval proxy --region us-west-2 --profile <your-aws-profile> --host 127.0.0.1 --port 8787 \
  --model us.moonshotai.kimi-k3 &

P117_OUT=out-smoke-v2 /tmp/p117/venv/bin/python harness/run_matrix.py \
  --models kimi-k3.1-pro --tasks t1 --reps 1     # 冒烟：单次运行，约 $0.10–0.40
python3 harness/dashboard.py --out out-smoke-v2 --port 8788   # 实时观察
/tmp/p117/venv/bin/python harness/run_matrix.py --reps 3      # 全部十个标签，180 次运行矩阵
/tmp/p117/venv/bin/python harness/summarize.py                # 汇总结果
```

完整前置条件（AWS 配置、Bedrock 模型访问权限、代理）与故障排查：
[docs/USERGUIDE.zh-CN.md](docs/USERGUIDE.zh-CN.md)。

## 实时仪表板

![包含 Amazon Ergo、max / low 强度 GLM 5.4 及 low / medium / max 强度 GPT-6.3 Astra 的十列基准仪表板](docs/assets/dashboard.png)

`harness/dashboard.py` 以只读方式实时展示运行进度、各模型通过率与成本、
每次重复的状态、在途调用和生命周期事件。在第二个终端中启动：

```bash
python3 harness/dashboard.py --out out-with-gpt63 --port 8788
# 打开 http://127.0.0.1:8788
```

`--out` 必须指向运行器的 `P117_OUT` 目录，页面每两秒刷新一次。图中为
[`out-with-gpt63/`](out-with-gpt63/REPORT.md)：已记录的 live + Ergo + GLM 5.4 数据集与三次
GPT-6.3 Astra 会话在不调用任何模型的情况下合并而成（180 次运行，通过 151 次，按标价 $82.06），
每个标签各有一张卡片和一列矩阵。七列视图仍可通过 `--out out-with-glm54` 查看，五模型视图
仍可通过 `--out out-with-ergo` 查看。

## 安全说明

- **本仓库不含任何凭证。** AWS 认证在运行时通过你本地的 AWS CLI 配置与本地
  SigV4 代理完成；框架不会把凭证写入磁盘。切勿提交 `.env`、凭证文件或令牌。
- **LLM 生成的代码会在你的机器上执行。** 运行模型编写的代码（经 pytest）正是
  本基准的目的，且**不做沙箱隔离**：请仅在专用、非生产环境中、使用最小权限
  AWS 凭证运行。工作区隔离限制的是智能体的*工具*，而非 pytest 所执行的
  Python 代码。
- **仅含合成数据。** `taskrepo/` 与所有测试数据均为虚构；无真实患者数据、
  无生产系统。
- **漏洞报告：** 请使用 GitHub Security Advisories。

## 局限

这是同一仓库中六个更难但仍被明确规约的 Python 作业，而非长周期软件工程。每个作业 3 次重复足以暴露较大的可靠性差距，但无法可靠地区分相差一次运行的模型。统一的提示词与工具集不偏向任何厂商专属智能体框架；厂商自有的编程智能体表现可能不同。GLM 5.3 与 GLM 5.4 均有企业资格门槛且仅支持跨区域路由；GLM 5.4 的结果在很大程度上取决于推理强度设置。GPT-6.3 Astra 只能经 Bedrock 的 Responses API 使用函数工具，因此其通信格式与其他所有模型不同；其推理内容从不回放（与所有模型相同的历史一致规则，与 OpenAI 的建议相悖），且每种推理强度仅有一次 18 次运行会话。作业、隐藏测试与评分器均为单人编写。
